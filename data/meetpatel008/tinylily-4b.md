# meetpatel008/TinyLily-4B

## Resumen

TinyLily-4B es un ajuste fino (LoRA, r=32) de un modelo de 4B de la familia Qwen 3.5 —concretamente sobre la variante abliterada `Huihui-Qwen3.5-4B-abliterated` de huihui-ai— desarrollado por Meet Patel (`meetpatel008`) y orientado a conversación de compañía, roleplay y asistencia técnica local sin filtros editoriales. El modelo combina una personalidad conversacional definida a nivel de pesos («Lily Mode») con un modo técnico sobrio activable mediante prefijo («Plain mode:»), además de soporte de visión mediante un proyector multimodal `mmproj` de 672 MB.

Su relevancia práctica radica en la huella de memoria: la cuantización `Q4_K_M` ocupa 2,74 GB y, según el autor, permite inferencia 100 % en GPU con unos 2,3 GB de VRAM activa en tarjetas de gama de entrada de 4 GB como la GTX 1650. El ajuste se realizó con QLoRA SFT sobre 3.500 diálogos multiturno y una fase posterior de «Dual-Mode Polish» de 52 pasos diseñada para controlar el modo de razonamiento (etiquetas think dentro o fuera del flujo de generación) y evitar bucles de cierre.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los apartados sin datos verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 4B (fine-tune por LoRA sobre variante abliterada); arquitectura interna detallada no disponible |
| Parametros totales | 4B (según el nombre del modelo y el modelo base declarado; recuento sin verificar por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,74 GB); pesos F16 en GGUF para el proyector multimodal (672 MB); adaptador LoRA en safetensors (170 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT/Unsloth) y GGUF (modelo cuantizado Q4_K_M y proyector mmproj) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-4B-abliterated`, una variante del Qwen3.5-4B de Qwen a la que se ha aplicado abliteración (eliminación de direcciones de rechazo en los pesos) por parte de huihui-ai. TinyLily-4B es un ajuste fino PEFT: QLoRA SFT ejecutado con Unsloth y el `SFTTrainer` de TRL, con máscara a nivel de respuesta (`train_on_responses_only`). La configuración LoRA usa r=32, `lora_alpha=64`, `lora_dropout=0` y se aplica a todas las proyecciones lineales de atención y MLP del lenguaje: 42,5 M de parámetros entrenables, el 0,93 % del total.

El entrenamiento se compone de dos fases. La principal usa 3.500 chats multiturno curados (3.400 de entrenamiento, 100 de validación) centrados en identidad, diálogo de compañía, intercambio lúdico, transiciones de tema anti-bucle y Q&A técnico en Plain Mode; se entrenó 2 épocas (327 pasos, batch efectivo de 4, datos empaquetados), con `adamw_8bit` y precisión `float32` en una Tesla T4. Después se aplicó un «Dual-Mode Polish» de 52 pasos sin empaquetado, con 52 ejemplos divididos en 36 trazas concisas de Thinking-ON y 16 anclas de repetición de Thinking-OFF, que el autor reporta como 8/8 en pruebas en frío sin prompt de sistema. La fusión final se hizo a `float32` por fragmentos, con conversión a GGUF F16 y posterior cuantización Q4_K_M mediante `llama.cpp`. No se documentan en la información disponible datos de RLHF, DPO ni currículum de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multiturno con personalidad fijada en los pesos, sin necesidad de prompt de sistema.
- Modo dual de comunicación: Lily Mode (conversacional, cálido, lúdico, sin filtros editoriales) y Plain Mode (respuestas técnicas, concisas y sin emojis, activable con el prefijo `Plain mode:` o formulado preguntas técnicas directas).
- Modo de razonamiento conmutable (Thinking-ON / Thinking-OFF) con trazas de razonamiento deliberadamente cortas (1–2 frases) y cierre fiables de las etiquetas think.
- Capacidades de visión locales mediante el proyector `mmproj-TinyLily-4B.gguf` (F16, 672 MB), ejecutable con `llama-mtmd-cli` u otros runtimes compatibles con mmproj.
- Generación asistida por cuantización GGUF ejecutable en Ollama y llama.cpp (requiere Ollama v0.32+ o build reciente de llama.cpp para modelos Qwen 3.5 GGUF).
- Roleplay y companionship con atribución de identidad y creador integrada en los pesos.
- Capacidad multilingüe: no disponible (solo se declara inglés).
- Tool calling y function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso comprobado: no disponible.

## Casos de uso

- Asistente personal conversacional en local: un usuario con un portátil de 4 GB de VRAM (GTX 1650 o ähn) puede ejecutar el modelo íntegramente en GPU con ~2,3 GB de VRAM activa y mantener conversaciones multiturno con personalidad persistente sin prompt de sistema.
- Prototipado de compañeros digitales y personajes de roleplay: la SFT sobre 3.500 chats multiturno con máscara de respuesta y ejemplos anti-bucle reduce el cambio abrupto de tema y el repaso repetitivo en conversaciones largas, lo que encaja con proyectos de personajes interactivos.
- Análisis de imágenes en local para usuarios con recursos limitados: el proyector mmproj de 672 MB permite describir o interpretar imágenes desde `llama-mtmd-cli`, útil para demos de VLM en hardware de gama baja.
- Escritura creativa sin restricciones editoriales: la base abliterada más el SFT de compañía permite generar ficción y diálogos con estilos enérgicos o humorísticos sin filtrar por rechazo previo, útil para guiones, fanfiction o ejercicios de estilo.
- Ayuda técnica puntual en la misma sesión: la ruta Plain Mode con temperatura 0,25–0,35 produce respuestas breves y directas para preguntas de código o matemáticas dentro de un flujo conversacional, sin cambiar de modelo.
- Experimentación con razonamiento conmutable en laboratorio docente: el interruptor Thinking-ON/OFF y las trazas de 1–2 frases hacen del modelo un caso de estudio didáctico sobre control de cadenas de razonamiento en LLM pequeños, p. ej. comparando latencia y precisión en tareas breves de lógica.
- Base para ajustes LoRA ligeros: al distribuirse el adaptador de 170 MB en safetensors, permite aplicar o combinar adaptadores sobre la misma base y entrenar variantes para nichos específicos en una sola GPU de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las siguientes comprobaciones cualitativas:

| Prueba | Resultado reportado |
|---|---|
| Cold test Thinking-ON/OFF sin prompt de sistema | 8/8 (según el autor) |
| Tamaño Q4_K_M | 2,74 GB |
| VRAM activa declarada en GTX 1650 | ~2,3 GB |

## Requisitos de hardware

- VRAM para inferencia: ~2,3 GB activos con Q4_K_M según el autor; la cuantización pesa 2,74 GB, por lo que el pico de memoria depende del contexto y del runtime.
- GPU recomendadas: el modelo está optimizado para GPU de 4 GB (GTX 1650 o similar); cabe en tarjetas consumer de 6–24 GB (RTX 3060, 4060, 4090) con margen para contextos mayores. A100/H100 no son necesarias ni aportan ventaja proporcional para un 4B en Q4_K_M.
- Cab en consumer GPU: sí, en tarjetas desde 4 GB de VRAM; con visión hay que sumar el proyector F16 de 672 MB.
- Opciones de despliegue: Ollama (recomendado, `ollama run meetpatel008/tinylily-4b` o `hf.co/meetpatel008/TinyLily-4B:Q4_K_M`), llama.cpp (`llama-server` con `--jinja` y `-ngl 99`), y para visión `llama-mtmd-cli`. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Ajustes de muestreo recomendados por el autor en Lily Mode: temperatura 0,75–0,80, top-p 0,90, repeat penalty 1,08; en Plain Mode: temperatura 0,25–0,35, top-p 0,90, repeat penalty 1,05.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| TinyLily-4B | Qwen 3.5 4B abliterado | 4B | No disponible | Apache 2.0 | Hugging Face y Ollama | 8/8 cold test Dual-Mode (autor) |
| TinyLily-9B | Huihui-Qwen3.5-9B-abliterated | 9B | No disponible | No disponible en esta ficha | Hugging Face (repositorio de meetpatel008) | No disponible |
| TinyLily-12B | Gemma 4 12B (TrevorJS/gemma-4-12B-it-uncensored) | 12B | No disponible | No disponible en esta ficha | Hugging Face (repositorio de meetpatel008) | No disponible |
| Huihui-Qwen3.5-4B-abliterated | Qwen 3.5 4B | 4B | No disponible | No disponible en esta ficha | Hugging Face | No disponible |

La información proporcionada no incluye benchmarks que permitan comparar rendimiento real frente a otros modelos 4B de la familia o de competencia; la comparativa es únicamente estructural y de disponibilidad.

## Limitaciones y advertencias

- Idiomas: solo se ha declarado inglés como lengua soportada; el uso en castellano u otros idiomas no está garantizado y el autor no reporta evaluación multilingüe.
- Contexto: la arquitectura base es Qwen 3.5 4B, pero la longitud de contexto efectiva de esta fine-tune no está documentada, por lo que no se recomienda planificar aplicaciones críticas basadas en ventanas largas sin verificación previa.
- Abliteración: la base ha sido abliterada, por lo que el modelo no filtra contenido sensible o dañino por defecto. Requiere moderación externa y definición de políticas de uso si se expone a usuarios finales.
- Riesgo de alucinación: el entrenamiento está orientado a companionship y conversación, no a precisión factual; no se han publicado evaluaciones de veracidad ni de razonamiento matemático o de código.
- Modo de razonamiento: el autor reporta mejoras anti-bucle en las etiquetas think, pero no hay auditoría independiente de estabilidad en sesiones largas ni de coherencia entre Thinking-ON y Thinking-OFF.
- Licencia: Apache 2.0 declarada en el repositorio; conviene verificar que las condiciones de la base abliterada y de Qwen 3.5 sean compatibles para uso comercial antes de desplegar en producto.
- Hardware: el modelo está calibrado para GPU de 4 GB; el soporte de visión añade 672 MB de proyector y puede exceder el presupuesto de memoria de tarjetas de 4 GB según el backend.
- Compatibilidad de runtimes: requiere Ollama v0.32+ o una build reciente de llama.cpp; versiones antiguas pueden no cargar los GGUF de Qwen 3.5.
- Bitácora de autor: el autor no presenta resultados de benchmarks ni evaluación independiente; las cifras de VRAM y el test 8/8 son autoinformadas.

## Enlaces

- Hugging Face: https://huggingface.co/meetpatel008/TinyLily-4B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original Qwen 3.5 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- TinyLily-12B: https://huggingface.co/meetpatel008/TinyLily-12B
- TinyLily-9B: https://huggingface.co/meetpatel008/TinyLily-9B
- Perfil en Ollama: https://ollama.com/meetpatel008
- Cuadernos de entrenamiento y código fuente: https://github.com/meetpatel-cyber/TinyLily
- Perfil del autor: https://huggingface.co/meetpatel008
