# HadrianLabs/Muse-Glimmer-1.5-30B-Aether

## Resumen

Muse-Glimmer-1.5-30B-Aether es una cuantización NVFP4 del modelo base meta-models/Muse-Glimmer-1.5-30B (30.000 millones de parámetros) desarrollada por HadrianLabs bajo licencia Apache 2.0. Su objetivo es ejecutar un modelo multimodal de 30B en una única GPU consumer de la serie RTX 50 (Blackwell) con tan solo 16 GB de VRAM, reduciendo el peso del checkpoint a 15,90 GB (texto) o 17,63 GB (visión) frente a los 29,6 GB de la versión 8-bit del mismo modelo.

El paquete incluye el motor de decodificación especulativa DFlash 2 (drafter) integrado en los propios ficheros de pesos, lo que permite tasas de generación de entre 63 y 171 tokens por segundo en una RTX 5060 Ti. Según el autor, la cuantización mantiene el 88,2 % de la precisión agregada de la suite de pruebas frente al 88,6 % de la versión 8-bit, un compromiso de pérdida mínima a cambio de una huella de memoria un 46 % menor.

Es relevante ahora porque demuestra que la cuantización de 4 bits en formato NVFP4 nativo de Blackwell, combinada con un drafter especulativo del mismo checkpoint y un motor propio (Aether, fork de Basalt), hace viable la inferencia local de un modelo de razonamiento y visión de 30B en hardware de gama media de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); decodificacion especulativa DFlash 2 integrada en el checkpoint |
| Parametros totales | 30B (segun nombre del modelo y modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de servicio; maximo real no disponible |
| Tipos de cuantizacion | NVFP4 (nativo de Blackwell), KV cache en int8; GGUF disponible en repo aparte |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base tampoco lo indica en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (formato propio del motor Aether); text-only 15,90 GB (14,81 GiB) y con vision 17,63 GB (16,42 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se indica si emplea atención estándar o variantes lineales, ni el numero de capas, cabezales o dimensiones. Si se especifica la estrategia de cuantizacion: los pesos se almacenan en NVFP4, un formato de 4 bits con escalado por bloques y precisión de activaciones en FP4/FP8 diseñado para los Tensor Cores de quinta generación de NVIDIA (Blackwell). El checkpoint incorpora además un drafter DFlash 2 para decodificación especulativa, derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, de modo que la propuesta de tokens y la verificación ocurren dentro del mismo fichero cargado.

No hay datos publicados en esta ficha sobre el numero de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otros métodos de alineación. Si se documenta el mecanismo de razonamiento: el modelo emite etiquetas think antes de responder, controlables mediante el parámetro `reasoning_effort` con valores `none`, `low`, `medium`, `high` y `xhigh` (por defecto en aplicaciones). Todos los benchmarks declarados se midieron con `effort=low`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`).
- Razonamiento matemático avanzado y científico (GPQA Diamond, MATH-500, MMLU-Pro con esfuerzo bajo).
- Generacion y completado de codigo en Python y otros lenguajes (HumanEval, HumanEval+, MBPP+).
- Capacidades de visión en modalidad image-text-to-text, solo en el fichero Vision y activando `--vision dynamic`; no soporta vídeo.
- Tool calling / function calling mediante etiquetas propias de la familia Muse-Glimmer; con herramientas activas puede seguir emitiendo razonamiento aunque `reasoning_effort=none`.
- Seguimiento de instrucciones a nivel de prompt (IFEval 91,13 % con esfuerzo bajo).
- Integración con agentes y bucles multi-paso mediante la API HTTP expuesta por Aether (`serve` en 127.0.0.1:8090 con alias compatible).
- Decodificacion especulativa transparente al usuario gracias al drafter DFlash 2 incluido en el checkpoint.
- Ejecución de un solo flujo concurrente recomendada (`--max-running 1`) en configuraciones de 16 GB.

## Casos de uso

- **Asistente de investigación científica en un PC local**: el modelo obtiene 81,12 % en GPQA Diamond (esfuerzo bajo), por lo que puede verificar hipótesis y responder preguntas de dominio experto sin enviar datos a la nube; útil en entornos con restricciones de confidencialidad.
- **Programación asistida en escritorio**: con 98,78 % en HumanEval y 93,90 % en HumanEval+, el modelo puede generar, completar y revisar código directamente en el IDE a través de la API HTTP de Aether en localhost, reduciendo coste y latencia de red frente a APIs externas.
- **Procesamiento de documentos con imágenes**: usando el fichero Vision (`--vision dynamic`) el modelo transcribe capturas, diagramas o pantallazos y responde sobre ellos; útil enflujos de digitalización de informes técnicos sin conexión.
- **Agentes de automatización con herramientas**: el soporte de tool calling y la ventana de 32K permiten cadenas largas de llamadas (consulta a base de datos, cálculo, resumen) en tareas de operaciones internas.
- **Evaluación de cuantizaciones y motores de inferencia**: este checkpoint sirve como referencia pública para medir el impacto de NVFP4 frente a 8-bit (88,2 % vs 88,6 % de precisión agregada) y validar el rendimiento de DFlash 2 en tarjetas Blackwell de 16 GB.
- **Asistencia matemática técnica**: con 96,6 % en MATH-500 (esfuerzo bajo) es adecuado para resolver ejercicios de cálculo, derivadas e integrales en herramientas educativas con inferencia local.
- **Chatbot interno con razonamiento controlado**: permite ajustar el esfuerzo de razonamiento por petición (`low` para respuestas rápidas, `xhigh` para consultas complejas) y sirve como backend de un asistente corporativo desplegado en una única RTX 5060 Ti.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con `effort=low`, sin verificación independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GPQA Diamond (n=196) | Accuracy | 81,12 |
| MATH-500 | Accuracy | 96,60 |
| MMLU-Pro (estratificado n=700, 50/area x 14, seed=42) | Accuracy | 81,57 |
| IFEval | Prompt-Level Strict Accuracy | 91,13 |
| HumanEval | pass@1 | 98,78 |
| HumanEval+ (EvalPlus) | pass@1 | 93,90 |
| MBPP+ (EvalPlus) | pass@1 | 81,48 |

Dato agregado de rendimiento publicado por el autor: 88,2 % en su suite de pruebas frente al 88,6 % de la versión 8-bit de 29,6 GB del mismo modelo. Velocidad en una RTX 5060 Ti: entre 63 y 171 tokens por segundo. No se han publicado resultados de benchmarks comparativos con otros modelos de referencia en la información disponible.

## Requisitos de hardware

- **VRAM mínima**: 16 GB obligatorios para el fichero de texto; el fichero Vision (17,63 GB en disco) requiere el mismo límite de GPU pero deja menos margen para el KV cache con contexto largo, recomendando la opción `--kv int8` mostrada en la documentación.
- **GPU compatibles**: exclusivamente NVIDIA RTX 50 (Blackwell) y RTX PRO Blackwell. Las RTX 5060 Ti y similares vendidas con 8 GB no son viables.
- **Disco**: 16 a 18 GB libres según la variante descargada.
- **Restricción de motor**: los ficheros `.aether` solo se abren con Aether v1.0.4+ (texto) o v1.1.0+ (visión). No funcionan en llama.cpp, Ollama ni LM Studio; para esos motores el autor publica GGUF aparte.
- **Dependencias**: Python 3.12 o superior y cuBLAS de NVIDIA incluida en CUDA Toolkit 13.
- **Throughput medido**: 63–171 tokens/s en una RTX 5060 Ti con un único flujo; la latencia concreta no está publicada.
- **Configuración de ejemplo**: `--gpu 0 --kv int8 --max-context 32768 --max-running 1 --temperature 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Peso en disco | Hardware minimo | Licencia | Motor |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Aether (texto) | 30B | NVFP4 | 15,90 GB | GPU Blackwell 16 GB | Apache 2.0 | Aether |
| Muse-Glimmer-1.5-30B-Aether (vision) | 30B | NVFP4 | 17,63 GB | GPU Blackwell 16 GB | Apache 2.0 | Aether |
| Muse-Glimmer-1.5-30B (8-bit, mismo autor) | 30B | 8-bit | 29,6 GB | GPU con ~30 GB o multi-GPU | Apache 2.0 | Aether |
| Muse-Glimmer-1.5-30B-Hadrian-GGUF | 30B | GGUF (varias) | no disponible | depende de cuantizacion | Apache 2.0 | llama.cpp, Ollama, LM Studio |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (por ejemplo, familias Qwen, Llama o Mistral de tamaño similar).

## Limitaciones y advertencias

- **Restricción de hardware severa**: solo funciona en GPUs NVIDIA Blackwell con 16 GB o más; queda excluida la generación anterior (RTX 40, A100, H100).
- **Restricción de motor**: los ficheros `.aether` no son portables a llama.cpp, Ollama, LM Studio, vLLM ni TGI; el ecosistema disponible es únicamente Aether (fork de Basalt).
- **Idiomas no documentados**: la model card no declara soporte multilingüe, por lo que el comportamiento en español no está verificado.
- **Riesgo de alucinación**: los benchmarks declarados son de esfuerzo `low` y ninguno mide tasa de alucinación o veracidad factual en abierto.
- **Benchmarks no verificados**: todos los resultados del model-index figuran con `verified: false`, además con muestreos reducidos (n=196 en GPQA Diamond, n=700 en MMLU-Pro), lo que amplía el intervalo de confianza.
- **Visión limitada**: solo imágenes estáticas, sin soporte de vídeo; requiere el fichero específico Vision (17,63 GB) y la opción `--vision dynamic` con Aether ≥ v1.1.0.
- **Razonamiento con herramientas**: aunque `reasoning_effort=none` desactiva el pensamiento en chat ordinario, con tool calling el modelo puede seguir emitiendo etiquetas think, incrementando tokens consumidos.
- **Concurrencia reducida**: la configuración recomendada en 16 GB (`--max-running 1`) serializa las peticiones, con lo que el despliegue en producción debe apilar peticiones o usar varias GPUs.
- **Licencia Apache 2.0**: permite uso comercial y modificación, sin restricciones adicionales declaradas, aunque no se ofrecen garantías ni soporte por parte del autor.
- **Repositorio con 0 descargas y 0 likes**: el modelo es reciente (creado el 24 de diciembre de 2026), carece de validación independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Aether
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Modelo base del drafter: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Aether (repositorio): https://github.com/hadrian-labs/aether
- Repositorio de releases de Aether: https://github.com/hadrian-labs/aether/releases
- Instalador Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
- Motor Base del que deriva Aether (Basalt): https://github.com/jesdga95/basalt
- Version GGUF del modelo: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
