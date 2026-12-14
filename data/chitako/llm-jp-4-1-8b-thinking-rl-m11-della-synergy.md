# ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy

## Resumen

`llm-jp-4.1-8b-thinking-rl-m11-della-synergy` es un modelo de lenguaje de 8.590 millones de parámetros publicado por el usuario ChiTako en Hugging Face, derivado del checkpoint `llm-jp/llm-jp-4.1-8b-thinking` del consorcio japonés LLM-jp. No se trata de un entrenamiento desde cero, sino de una fusión de pesos (model merging) de tres checkpoints especializados del proyecto LLM-jp-4-RL mediante una técnica propia denominada `synergy_3way`, que combina un ancla exacta (`val_ckpt/v4`), un primario podado con DELLA (`sft_v2`) y un secundario ortogonalizado selectivamente (`biz_a2_v2/best`).

El modelo está orientado a tareas de agente con uso de herramientas (tool calling), razonamiento matemático y operación de terminal, y declara soporte para japonés e inglés. Según la model card, alcanza el 87,50 % en la evaluación de herramientas de negocio limpia y 0,690 en Math500, a costa de retroceder en GPQA Diamond (0,490) y LiveCodeBench v6 (0,340) frente a sus hermanos `rl-v4` y `rl-m4-della`.

Es relevante ahora porque ejemplifica una línea de trabajo emergente: obtener especialización funcional mediante composición de pesos en lugar de reentrenamiento, con un checkpoint intermedio explícitamente marcado como no final. La licencia es Apache 2.0 y el repositorio ocupa 17,2 GB en formato safetensors con arquitectura Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tag `llama` del Hub) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de despliegue con vLLM; la model card menciona una futura extensión a 128K aún no aplicada) |
| Tipos de cuantizacion | no disponible (el autor solo documenta pesos en `bfloat16` y una proyección de soporte `bf16`) |
| Idiomas soportados | japonés (`ja`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`) |

## Arquitectura y entrenamiento

El modelo parte de `llm-jp/llm-jp-4.1-8b-thinking`, un transformer decoder-only de 8,6 mil millones de parámetros en la estela de la familia Llama. Sobre esa base, el autor aplica una receta de fusión sin entrenamiento adicional: toma `val_ckpt/v4` (etapa de RL denso) como ancla con peso 1.0, incorpora `sft_v2` (especialista en operación de terminal) con peso 0.35 y poda DELLA (`density=0.5`, `epsilon=0.15`) para evitar colisiones a tres bandas, y añade `biz_a2_v2/best` (especialista en herramientas de negocio) con peso 1.0 aplicando ortogonalización únicamente sobre componentes con producto interno negativo.

El argumento técnico central es preservar la dirección de sinergia positiva detectada por forense de pesos (`cos(Δ_sft, Δ_v4)` entre +0,22 y +0,36) en lugar de destruirla con ortogonalización indiscriminada. La receta se cierra con una proyección de soporte `bf16` (`--support-mask`) que evita el colapso por redondeo de 1 ULP y que el autor reporta con una tasa de supervivencia de norma del 100,0 %. La plantilla de chat se mantiene intacta respecto al modelo base (md5 `85a654879f153ec4216bbcc935c799df`). No se documentan volúmenes de tokens, composición del dataset ni detalles del RLHF/DPO original, más allá de que el checkpoint es previo a una fase DPO planificada para mejorar la naturalidad del japonés.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento extendido (thinking), heredado del sufijo `thinking` del modelo base.
- Uso de herramientas y function calling, con soporte de `--enable-auto-tool-choice` y parser `openai` en vLLM.
- Operación de terminal y ejecución de comandos en entornos de agente (checkpoint `sft_v2` integrado).
- Razonamiento matemático de competición (Math500 evaluado en modo `[high]`).
- Juicio de irrelevancia en llamadas a herramientas (BFCL Irrelevance), es decir, decidir cuándo no invocar ninguna función.
- Razonamiento multi-paso orientado a tareas de negocio.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Automatización de soporte interno con acceso a herramientas: el modelo puede decidir cuándo invocar una API y cuándo responder directamente, gracias a su puntuación de 0,910 en BFCL Irrelevance, que reduce llamadas innecesarias en producción.
- Agentes de operación de terminal: con el checkpoint `sft_v2` fusionado, es adecuado para tareas de administración de sistemas donde el modelo debe emitir comandos y encadenar pasos, con un 53,04 % en la suite no duplicada de terminal s3.
- Asistentes de negocio con catálogo de funciones acotado: su 87,50 % en herramientas de negocio limpias lo hace apto para flujos de CRM, facturación o gestión de tickets donde la precisión de la llamada importa más que la creatividad.
- Tutoría y resolución de problemas matemáticos: el 0,690 en Math500 permite usarlo en entornos educativos japoneses para explicar pasos intermedios en modo thinking.
- Enrutamiento y clasificación de intenciones con salida estructurada: la ventana de 65.536 tokens permite incluir historiales largos de conversación y esquemas de herramientas extensos en el prompt.
- Prototipado de agentes multi-paso en investigación: al ser un checkpoint intermedio con licencia Apache 2.0, sirve para experimentar con recetas de fusión y comparar contra los hermanos `rl-v4` y `rl-m4-della`.
- Generación de documentación técnica bilingüe japonés-inglés en dominios donde no se requiere código de producción de alta calidad.

## Benchmarks y rendimiento

| Benchmark | A'' (SFT original) | rl-v4 (D*) | rl-m11-della-synergy | Delta vs rl-v4 |
|---|---:|---:|---:|---:|
| Herramientas de negocio limpias x3 (360 eps) | 86,11 % | 85,00 % | 87,50 % | +2,50 pt |
| Terminal no duplicada s3 (115 tareas) | no disponible | 43,48 % | 53,04 % | +9,56 pt |
| BFCL 800 (Irrelevance) | 0,752 | 0,733 (0,900) | 0,741 (0,910) | +0,008 |
| Math500 [high] (x1) | 0,640 | 0,640 | 0,690 | +0,050 |
| GPQA Diamond [high] (x1) | 0,537 | 0,540 | 0,490 | -0,050 |
| LiveCodeBench v6 [high] (x1) | 0,403 | 0,383 | 0,340 | -0,043 |

Los datos provienen exclusivamente de la model card del autor. Las evaluaciones se realizaron con cero errores de infraestructura y `HARBOR_REUSE=0`. Los valores marcados como x1 son referencias de una sola pasada, no medias.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: unos 17,2 GB solo para pesos, más caché KV; con 65.536 tokens de contexto la demanda adicional puede superar los 20 GB según el lote.
- GPU recomendadas para servicio en producción: A100 80 GB, H100 80 GB o L40S 48 GB para aprovechar la ventana completa.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con contexto reducido o cuantización, y en RTX 3090 (24 GB) con margen ajustado; para contextos largos conviene cuantizar a 8 o 4 bits, aunque el autor no publica recetas de cuantización.
- Despliegue recomendado: vLLM con `--dtype bfloat16 --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser openai --trust-remote-code`, según el ejemplo de la model card.
- Alternativas de despliegue: llama.cpp u Ollama requerirían conversión a GGUF, no publicada por el autor; TGI es viable si se valida la plantilla de chat.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Herramientas negocio | Math500 | GPQA | LCB v6 | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| rl-m11-della-synergy | 8,59 B | 65.536 | 87,50 % | 0,690 | 0,490 | 0,340 | Apache 2.0 |
| rl-m4-della | no disponible | no disponible | no disponible | no disponible | superior según el autor | superior según el autor | Apache 2.0 |
| rl-v4 | no disponible | no disponible | 85,00 % | 0,640 | 0,540 | 0,383 | Apache 2.0 |

La comparación se limita a los modelos hermanos del mismo autor, que son los únicos con datos publicados en la información disponible. No se dispone de cifras de alternativas externas de tamaño similar (por ejemplo, Qwen, Llama o Gemma en la franja de 7-9 B) medidas con la misma metodología, por lo que una comparación cruzada sería engañosa.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor lo marca explícitamente como trabajo en curso, previo a DPO, conversión arquitectónica, extensión a 128K y RL de tareas largas; no debe tratarse como versión final.
- Retroceso medido en GPQA Diamond (-0,047 respecto al SFT original) y LiveCodeBench v6 (-0,063), por lo que no es la opción adecuada para código de producción ni para preguntas científicas de alto nivel.
- Riesgo de alucinación no cuantificado: no se publican tasas de fidelidad ni evaluaciones de sesgo.
- Cobertura lingüística limitada a japonés e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Ventana efectiva de 65.536 tokens en el ejemplo de despliegue; la extensión a 128K está anunciada pero no implementada.
- Sin datos de sesgos conocidos ni de comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero al ser una fusión de checkpoints del proyecto LLM-jp conviene verificar las condiciones de los modelos base y de los datasets originales antes de desplegar en producción.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validación externa independiente de los resultados.
- La receta de fusión no está publicada como código reproducible en la información disponible, lo que dificulta auditar los pesos resultantes.

## Enlaces

- Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Hermano `rl-m4-della`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
- Hermano `rl-v4`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Organización LLM-jp: https://huggingface.co/llm-jp
