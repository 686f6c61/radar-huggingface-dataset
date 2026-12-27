# HadrianLabs/Muse-Glimmer-1.5-30B-Aether

## Resumen

Muse-Glimmer-1.5-30B-Aether es una cuantización del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por Meta Models) publicada por Hadrian Labs el 24 de diciembre de 2026. El objetivo es ejecutar un modelo de 30.000 millones de parámetros con capacidades de texto, razonamiento y visión en una única GPU de consumo con 16 GB de memoria, algo impensable sin cuantización agresiva.

El modelo emplea un esquema de cuantización propietario denominado STQ-Pair1 con formato de pesos NVFP4, orientado específicamente a las GPU Blackwell de NVIDIA (RTX 50-series y RTX PRO). Además integra un borrador de decodificación especulativa DFlash 2 embebido en el propio archivo de pesos, lo que según el autor reduce la latencia sin necesidad de un modelo auxiliar externo.

Su relevancia actual radica en dos factores: la aparición de NVFP4 como formato nativo en Blackwell y la publicación de un motor de inferencia propio (Aether, fork de Basalt) que permite servirlo mediante API compatible con OpenAI y Anthropic. El autor reporta puntuaciones de Excelencia cercanas a la versión 8-bit de 29,6 GB (88,2% frente a 88,6% en su batería propia de pruebas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 30.000 millones (nomenclatura del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens sin pantalla activa; 32.768 tokens recomendado con uso de escritorio (según pruebas del autor) |
| Tipos de cuantizacion | NVFP4 (STQ-Pair1), cuantización de KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aether` (propietario); versión GGUF disponible en otro repositorio |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (transformer, MoE, híbrido, etc.). Lo que sí se explicita es que el modelo base es multimodal de tipo image-text-to-text, derivado de Meta Models, y que esta versión es una cuantización del mismo.

La innovación técnica más destacable es el empaquetado STQ-Pair1 con pesos en formato NVFP4, que aprovecha las unidades de cuantización de 4 bits nativas de Blackwell. A esto se suma la inclusión del drafter DFlash 2 de decodificación especulativa dentro del propio archivo (`model-index` y tags lo confirman), lo que permite acelerar la generación sin modelo auxiliar. El cuantizador usa el modelo base `Muse-Glimmer-1.5-30B-NVFP4-assistant` como referencia para el drafter.

Los datos de entrenamiento del modelo base no están disponibles. El autor indica también que el modelo tiene "modo de pensamiento" (etiquetas think en la model card) con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh` o `none`).

## Capacidades

- Generación de texto en conversaciones multi-turno con contexto de hasta 131.072 tokens en escenarios sin uso gráfico simultáneo.
- Razonamiento científico, matemático y de conocimiento general (según benchmarks: GPQA, MATH-500, MMLU-Pro).
- Generación de código en múltiples lenguajes (HumanEval, MBPP+).
- Seguimiento de instrucciones estricto (IFEval 91,13% en prompt-level strict accuracy).
- Visión imagen-a-texto mediante el archivo `Muse-Glimmer-1.5-30B-Vision.aether` y la opción `--vision dynamic` de Aether; no soporta vídeo.
- Soporte de tool calling y function calling (tag explícito `tool-calling`).
- Modo de razonamiento configurable mediante `reasoning_effort` con los niveles low, medium, high, xhigh y desactivación total (`none`).
- Decodificación especulativa incorporada vía DFlash 2.
- Compatibilidad de API con OpenAI y Anthropic para integración con aplicaciones cliente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente técnico en un PC con GPU RTX 50 de 16 GB: el usuario puede desplegar el modelo localmente con Aether y usar la API compatible con OpenAI para conversaciones con contexto de hasta 32.768 tokens mientras usa el escritorio; adecuado por el bajo consumo de VRAM (15,9 GB para texto, 17,6 GB para visión).
- Generación de código en IDE local: soporta tool calling y dobla la generación especulativa, con HumanEval 98,78% pass@1 según el autor; útil para autocompletado, refactorizaciones y generación de tests sin enviar código a la nube.
- Análisis de imágenes en flujo de preproducción: el archivo Vision permite pasar prompts con imágenes (capturas, diagramas, documentos escaneados) mediante `--vision dynamic`; apropiado para depuración visual o clasificación de contenido.
- Razonamiento matemático y científico asistido: MATH-500 al 96,6% y GPQA Diamond al 81,12% en effort=low, lo que permite usarlo como tutor en problemas de nivel universitario en local.
- Agentes multi-paso con function calling: para pipelines que requieren invocar herramientas externas (búsqueda, cálculos, APIs), el soporte nativo de tool calling y las APIs compatible con OpenAI/Anthropic permiten integrarlo con frameworks tipo LangChain o similares.
- Prototipado en un único nodo para investigación: con 30B parámetros comprimidos a 15,9 GB cabe en un servidor con una RTX PRO Blackwell de 16 GB, evitando costes de A100/H100 para tareas de evaluation o fine-tuning ligero de prompts.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados independientemente; todos con `effort=low`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento cientifico | GPQA Diamond (n=196) | Accuracy | 81,12 |
| Razonamiento matematico | MATH-500 | Accuracy | 96,60 |
| Conocimiento general | MMLU-Pro (estratificado n=700) | Accuracy | 81,57 |
| Seguimiento de instrucciones | IFEval | Prompt-level strict accuracy | 91,13 |
| Generacion de codigo | HumanEval | pass@1 | 98,78 |
| Generacion de codigo (EvalPlus) | HumanEval+ | pass@1 | 93,90 |
| Generacion de codigo (EvalPlus) | MBPP+ | pass@1 | 81,48 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- GPU obligatoria: RTX 50-series o RTX PRO Blackwell con al menos 16 GB de VRAM. Las RTX 5060 Ti de 8 GB no son compatibles.
- VRAM estimada: ~15,9 GB (texto, archivo `Muse-Glimmer-1.5-30B.aether`) o ~17,6 GB (visión, `Muse-Glimmer-1.5-30B-Vision.aether`).
- Disco: 16-18 GB libres.
- Contexto máximo: 131.072 tokens sin pantalla conectada; 32.768 tokens cuando el escritorio consume hasta ~1 GB de VRAM.
- Cuantización de KV cache: int8 (`--kv int8`) según la línea de comandos de ejemplo.
- No funciona en llama.cpp, Ollama ni LM Studio: requiere el motor Aether (v1.1.0+ para visión, v1.0.4+ para texto). Existe una versión GGUF separada para otros motores.
- Dependencias del motor: Python 3.12+, cuBLAS de CUDA Toolkit 13.
- Throughput declarado por el autor: 43 a 128 tokens/s en una RTX 5060 Ti.
- Servicio expuesto en `http://127.0.0.1:8090` vía API compatible con OpenAI y Anthropic.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Aether (cuantizado NVFP4) | 30B | 131.072 tokens (según pruebas) | Apache-2.0 | Hugging Face (HadrianLabs) |
| Muse-Glimmer-1.5-30B (versión 8-bit) | 30B | No disponible | Apache-2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Hadrian-GGUF | 30B | No disponible | Apache-2.0 | Hugging Face (HadrianLabs) |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Solo se ejecuta en el motor Aether; no es compatible con llama.cpp, Ollama, LM Studio ni vLLM sin usar la versión GGUF separada.
- Requiere hardware Blackwell con 16 GB o más de VRAM: no es posible ejecutarlo en A100, H100 ni RTX 4090.
- La versión Vision no procesa vídeo; solo imágenes.
- Los benchmarks están marcados como `verified: false`: proceden del autor y todos con `reasoning_effort=low`; el comportamiento con otros niveles puede variar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; el modelo base incluye modo de pensamiento configurable.
- Idiomas soportados no documentados en la model card; precaución antes de desplegarlo en producción multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta Models y del motor Aether (fork de Basalt).
- El modelo tiene tags `single-gpu` y `16gb`: no está diseñado para despliegues multiproceso ni batching, con `--max-running 1` en el ejemplo de lanzamiento.
- El archivo de pesos es propietario (`.aether`); la portabilidad a otras herramientas exige conversión o usar la versión GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Aether
- Repositorio GGUF: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
- Motor Aether (GitHub): https://github.com/hadrian-labs/aether
- Releases de Aether: https://github.com/hadrian-labs/aether/releases
- Fork origen (Basalt): https://github.com/jesdga95/basalt
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (repositorio Hugging Face)
- Modelo base NVFP4-assistant: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (repositorio Hugging Face)
