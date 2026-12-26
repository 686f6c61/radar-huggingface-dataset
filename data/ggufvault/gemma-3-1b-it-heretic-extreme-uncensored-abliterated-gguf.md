# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF

## Resumen

`ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` es un repositorio de cuantizaciones GGUF estáticas (K-Quants) generadas con `llama.cpp` a partir del modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, que a su vez deriva de `google/gemma-3-1b-it`. Se trata, por tanto, de un modelo de 1.000 millones de parámetros de la familia Gemma 3 en su variante de texto (`gemma3_text`, arquitectura `Gemma3ForCausalLM`), sometido a un proceso de "abliteration" y ajuste fino orientado a eliminar los filtros de rechazo del modelo original.

El modelo resuelve el problema de ejecutar localmente, en hardware muy modesto, un asistente conversacional de 1B con ventana de contexto de 32.768 tokens y sin las restricciones de contenido típicas del modelo base de Google. Su relevancia práctica radica en que los ficheros GGUF permiten desplegarlo en `llama.cpp`, Ollama, LM Studio, Jan u Open WebUI con menos de 1 GB de RAM/VRAM en la cuantización recomendada (Q4_K_M, 0,81 GB).

El repositorio está publicado por el usuario `ggufvault` (cuantizador, no autor del ajuste fino), con licencia `other` heredada de la cadena de modelos base, 2.082 descargas y un tamaño total de 3,7 GB repartidos entre las distintas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Gemma3ForCausalLM` (`gemma3_text`) |
| Parametros totales | 999.885.952 (~1.000 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `-i1-GGUF` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | `other` (heredada de la cadena Gemma 3 / DavidAU) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |
| Tamano del repo | 3,7 GB |
| Plantilla de chat | Gemma (`<start_of_turn>`, `<end_of_turn>`, EOS `<end_of_turn>`) |
| Sampling por defecto (origen) | top_p = 0,95; top_k = 64 |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Gemma 3 en su variante solo texto (`gemma3_text`), con 999.885.952 parámetros y una ventana de contexto máxima de 32.768 tokens. La model card no detalla el número de capas, dimensión oculta, número de cabezas de atención ni si emplea atención con ventana deslizante o atención global alternada, por lo que esos datos deben considerarse no disponibles en la información proporcionada.

El linaje de entrenamiento es el siguiente: `google/gemma-3-1b-it` (modelo instructivo original de Google) → `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` (ajuste fino con técnica de abliteration y "heretic" para eliminar comportamientos de rechazo) → este repositorio (cuantización GGUF). La model card no documenta el número de tokens de entrenamiento del ajuste fino, la composición del dataset de abliteration ni si se usó RLHF o DPO en esa etapa.

La innovación técnica del repositorio es la calibración de las K-Quants: se emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código, pensada para que la cuantización preserve el rendimiento en esos cuatro dominios en lugar de calibrar solo con texto genérico. La plantilla Jinja2 de chat está embebida en el GGUF (`tokenizer.chat_template`, 1.577 caracteres) y es compatible con `--jinja` en `llama.cpp`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Gemma (`<start_of_turn>user` / `<start_of_turn>model`).
- Razonamiento y matemáticas básicas: el corpus de calibración incluye `openai/gsm8k` y cadena de pensamiento, lo que sugiere soporte para problemas aritméticos de varios pasos.
- Generación de código: el corpus de calibración incorpora `python_code_instructions_18k_alpaca`, orientado a instrucciones de código Python.
- Soporte de tool calling / function calling: el corpus de calibración incluye datos de herramientas, y la plantilla de chat admite mensajes de sistema y contenido estructurado.
- Capacidades multilingües: no disponibles (no declaradas en la model card).
- Modo "sin censura": el ajuste fino "heretic extreme uncensored abliterated" elimina los mecanismos de rechazo del modelo instructivo original.
- Capacidades de visión: la plantilla Jinja2 contempla el token `<start_of_image>` y contenido de tipo imagen, pero el modelo es `gemma3_text` (solo texto), por lo que no debe asumirse visión real.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el soporte de tool calling del corpus de calibración es el único indicio.

## Casos de uso

- Asistente conversacional local en equipos de gama baja: con la cuantización Q4_K_M (0,81 GB) el modelo cabe en cualquier portátil con 4 GB de RAM y puede ejecutarse en CPU vía `llama.cpp` u Ollama, lo que permite un chatbot privado sin conexión ni coste de API.
- Generación de código en entornos aislados: el corpus de calibración incluye instrucciones de Python, por lo que el modelo puede usarse como autocompletado o generador de scripts en un IDE local (por ejemplo, vía LM Studio o la extensión de Ollama) sin enviar código a servicios externos.
- Prototipado de agentes con tool calling: la plantilla de chat admite mensajes de sistema y el corpus de calibración incluye datos de function calling, lo que permite probar flujos de llamada a herramientas en local antes de escalar a modelos mayores.
- Investigación sobre alineación y seguridad: al ser una versión "abliterated", sirve para estudiar cómo cambia la tasa de rechazo y la calidad de respuesta al eliminar los filtros de seguridad de un modelo instructivo de 1B.
- Filtrado y clasificación de texto en pipelines de datos: con 32K de contexto y bajo coste de inferencia, el modelo puede etiquetar o resumir lotes de documentos en procesos batch ejecutados en CPU.
- Educación y experimentación con cuantización: el repositorio ofrece cuatro niveles K-Quant (Q8_0 a Q4_K_M) calibrados con un corpus híbrido, lo que permite medir la degradación de calidad frente a tamaño de fichero en un caso reproducible.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con Ollama o `llama.cpp`, encaja en escenarios donde el texto no puede salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos; únicamente describe el corpus de calibración empleado para las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM mínima para inferencia: aproximadamente 0,81 GB para Q4_K_M, cifra que la propia model card indica como "Min RAM / VRAM" para esa cuantización. Las cuantizaciones superiores (Q5_K_M, Q6_K, Q8_0) requieren más memoria, aunque la model card no publica la cifra exacta de cada una en la información disponible.
- GPU recomendadas: no disponibles en la model card. Por tamaño (1B de parámetros), el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y también en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas con al menos 4 GB de VRAM; también funciona solo en CPU.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI, según la model card. El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. No se publican cifras de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` (este) | ~1.000 M | 32.768 | `other` | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Ajuste "abliterated" sin censura, calibrado con corpus híbrido chat/tool/code/CoT |
| `google/gemma-3-1b-it` | ~1.000 M | 32.768 | Gemma Terms of Use | safetensors | Modelo instructivo original, con filtros de seguridad activos |
| `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` | ~1.000 M | 32.768 | `other` | safetensors | Modelo base del que se derivan estas cuantizaciones |
| `ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF` | ~1.000 M | 32.768 | `other` | GGUF (iQuants: IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantización iMatrix iQuants del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al derivar de Gemma 3, es previsible que herede sesgos del modelo base, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado. Un modelo de 1B de parámetros tiene una capacidad de razonamiento limitada y una tendencia mayor a fabricar datos que modelos de mayor tamaño; no hay benchmarks que lo confirmen en este repositorio.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens, pero no se declara la lista de idiomas soportados ni la calidad por idioma. El modelo es `gemma3_text`, por lo que no procesa imágenes aunque la plantilla incluya el token `<start_of_image>`.
- Restricciones de licencia: la licencia es `other`, heredada de la cadena Gemma 3 / DavidAU. No se detallan los términos exactos en la información proporcionada; antes de uso comercial debe revisarse la licencia del modelo base de Google y la del ajuste fino de DavidAU.
- Caveat de seguridad: el ajuste "heretic extreme uncensored abliterated" elimina deliberadamente los mecanismos de rechazo del modelo instructivo, por lo que puede generar contenido que el modelo original bloquearía. No es adecuado para aplicaciones orientadas al público sin una capa adicional de moderación.
- Caveat de producción: el repositorio es una cuantización de terceros (`ggufvault`), no una publicación oficial de Google ni de DavidAU; la calidad de las K-Quants depende del corpus de calibración y no se han publicado evaluaciones que la respalden.
- El modelo base de DavidAU no documenta el proceso de abliteration (número de tokens, dataset, método exacto), lo que dificulta evaluar su impacto en la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base (ajuste fino): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-3-1b-it
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M recomendado: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-Q4_K_M.gguf
