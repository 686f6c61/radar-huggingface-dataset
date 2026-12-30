# kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B de 27B parámetros, orientada específicamente al chip AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) mediante el formato ROCmFP4/ROCmFP5 y un motor propietario denominado Super Roc. El modelo parte de la variante abliterada de 0bserverx (Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF), que a su vez deriva de la abliteración original de Tim Rohrbaugh sobre el modelo base de Qwen.

El problema que resuelve es doble: por un lado, ofrece pesos cuantizados de 14,6 a 18,4 GB que permiten ejecutar un modelo de 27B con contexto de hasta 131.072 tokens en una APU con memoria unificada de 128 GB, sin GPU discreta; por otro, elimina los mecanismos de rechazo de contenido (abliteration), lo que lo hace útil para investigación sobre alineación y evaluación de salvaguardas.

Su relevancia actual radica en el soporte de decodificación especulativa con un drafter DFlash2 de z-lab, que eleva la generación hasta 75,0 tok/s en su variante LEAN (15,3 GB) sobre Strix Halo a ~140 W, con hasta 734 tok/s de procesamiento de prompt. Es un artefacto de investigación, no un modelo recomendado para producción por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); cuantización ROCmFP4/ROCmFP5 sobre llama.cpp |
| Parametros totales | 26.895.998.464 (~26,9B) según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (configurable mediante `--context`) |
| Tipos de cuantizacion | ROCmFP4 (LEAN, w3) y ROCmFP5 (FAST, COHERENT, w3); lector GGUF de llama.cpp |
| Idiomas soportados | No disponible (la ficha del Hub no declara idiomas; el modelo base Qwen3.8-27B es multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con archivo `.recipe.json` por variante para ajustes de inferencia |

Variantes publicadas:

| Variante | Archivo | Tamano | Prompt (hasta) | Generacion (hasta) | Coincidencia con el original |
|---|---|---:|---:|---:|---:|
| LEAN | `Qwen3.8-27B-Uncensored-ROCmFP4-LEAN-w3.gguf` | 15,3 GB | 734 tok/s | 75,0 tok/s | 93,6 % |
| FAST | `Qwen3.8-27B-Uncensored-ROCmFP5-FAST-w3.gguf` | 17,4 GB | 601 tok/s | 68,0 tok/s | 95,6 % |
| COHERENT | `Qwen3.8-27B-Uncensored-ROCmFP5-COHERENT-w3.gguf` | 18,4 GB | 576 tok/s | 65,0 tok/s | 96,5 % |
| Anterior | `Qwen3.8-27B-Uncensored-ROCmFP4-STRIX_LEAN.gguf` | 14,6 GB | no disponible | no disponible | 90,1 % |

La métrica "misma siguiente palabra" se calcula sobre 10.341 posiciones de prosa en inglés, código y conversaciones, comparando contra los pesos en precisión completa de 0bserverx.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso Qwen3.8-27B con 26.895.998.464 parámetros. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de atención (no hay referencias a attention lineal ni a SSM).

El proceso posterior al entrenamiento que sí está documentado es la abliteración: Tim Rohrbaugh eliminó los mecanismos de rechazo del modelo original y 0bserverx refinó el resultado en su repositorio Heretic-Abliterated. La cuantización se realizó con el pipeline ROCmFPX, diseñado para el formato ROCmFP4/ROCmFP5, y cada archivo incluye un `.recipe.json` con los ajustes con los que se midió. El paquete más reciente incorpora soporte MTP (Multi-Token Prediction) y decodificación especulativa mediante el drafter DFlash2 de z-lab (archivo `Qwen3.8-27B-DFlash2-Q4_K_M.gguf`), junto con un proyector multimodal `mmproj-Qwen3.8-27B-BF16.gguf` para capacidades de visión. La ejecución requiere el motor Super Roc (versión 0.27.4 o superior para LEAN y FAST; 0.28.1 o superior para COHERENT, que corrige un fallo de lectura de dos tablas pequeñas).

## Capacidades

- Generación de texto conversacional en modo chat, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento de múltiples pasos y modo "thinking" desactivable (los benchmarks se midieron con thinking off, temperatura 0).
- Generación y análisis de código; el rendimiento medido es superior en tareas de código que en prosa.
- Capacidad multimodal de imagen a texto mediante el archivo `mmproj-Qwen3.8-27B-BF16.gguf` (se carga con `--mmproj`), aunque la ficha del Hub no la declara de forma explícita.
- Decodificación especulativa asistida con drafter DFlash2 (MTP), activable con `--dflash-model`.
- Soporte de contexto largo de hasta 131.072 tokens, con degradación medida en prompts de 32K (por ejemplo, LEAN pasa de 734 a 647 tok/s de prompt).
- Ausencia deliberada de rechazo de contenido por abliteración: no activa respuestas de negativa ante peticiones que el modelo original rechazaría.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el servidor de Super Roc, que expone una API HTTP local en el puerto 8080.

## Casos de uso

- Investigación sobre alineación y técnicas de abliteración: permite evaluar en local qué comportamientos cambian al eliminar las capas de rechazo, con un modelo de 27B ejecutable en una APU de 128 GB. La comparañia con el original Qwen3.8-27B hace de referencia controlada.
- Análisis de prompts largos en local: la ventana de 131.072 tokens y los 576-734 tok/s de procesamiento de prompt permiten procesar documentos de decenas de miles de tokens (revisión de contratos, resúmenes de código repositorio completo) sin depender de la nube.
- Programación asistida en escritorio: con generación de 42,8-50,4 tok/s en código a 4K y 32,8-42,8 tok/s a 32K, es viable un asistente de autocompletado y chat integrado en un entorno de desarrollo local sobre hardware Strix Halo.
- Chat conversacional de larga duración: la combinación de contexto 131K y caché de prompt persistente permite mantener sesiones extensas con baja latencia, útil en prototipos de asistentes personales con memoria de conversación.
- Evaluación de riesgos y jailbreaks: el modelo abliterado sirve como banco de pruebas para medir la eficacia de filtros externos (guardrails) en pipelines de producción, comparando la tasa de cumplimiento de peticiones antes y después de añadir capas de moderación.
- Generación de texto creativo sin censura de temas sensibles: escritura de ficción o guiones con temáticas que los modelos alineados rechazan, en entornos privados y sin uso comercial, sujeto a la licencia apache-2.0 y a las restricciones legales aplicables.
- Inferencia offload en APU sin GPU discreta: prototipos de agentes con tool calling ejecutados en un Ryzen AI Max+ 395 a ~140 W, donde una GPU de 24 GB no sería suficiente para un 27B con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son las mediciones de inferencia y fidelidad de cuantización:

| Metrica | LEAN | FAST | COHERENT |
|---|---:|---:|---:|
| Prompt, prosa 4K (tok/s) | 734 | 601 | 576 |
| Generacion, prosa 4K (tok/s) | 29,4 | 23,2 | 23,4 |
| Prompt, codigo 4K (tok/s) | 725 | 589 | 561 |
| Generacion, codigo 4K (tok/s) | 50,4 | 38,8 | 41,4 |
| Prompt, prosa 32K (tok/s) | 647 | 536 | 519 |
| Generacion, prosa 32K (tok/s) | 26,4 | 21,6 | 21,2 |
| Prompt, codigo 32K (tok/s) | 616 | 515 | 498 |
| Generacion, codigo 32K (tok/s) | 42,8 | 38,8 | 32,2 |
| Coincidencia con el original (%) | 93,6 | 95,6 | 96,5 |

Máximos declarados: hasta 75,0 tok/s de generación y 734 tok/s de prompt en LEAN. Medición previa con Super Roc 0.27.1 en Lemonade (Ryzen AI Max+ 395, gfx1151, 128 GB, ROCm 7.13): 768 tok/s de prompt en prompts de 14.400 a 22.100 tokens y 46,2 tok/s de generación en peticiones cortas de código (rango 45,8-54,8), medianas de tres primeras ejecuciones. Con Super Roc 0.26.6 y drafter MTP (4 tokens de draft) más prompt lookup: 720 tok/s de prompt y 44,4 tok/s de generación. Medición más antigua con Super Roc 0.20.0: 610,8 tok/s de prompt y 14,73 tok/s de generación (14,8 tok/s en código).

Condiciones de medida: prompts públicos de 3.200 a 46.000 tokens, thinking off, temperatura 0, una petición a la vez, caché de prompt vacía, 128 tokens generados, perfil de energía "performance" a ~140 W.

## Requisitos de hardware

- VRAM/RAM estimada: los archivos pesan entre 14,6 y 18,4 GB para los pesos, pero hay que añadir la caché KV de hasta 131.072 tokens y el drafter DFlash2 Q4_K_M (tamaño no disponible). La orientación es a memoria unificada de 128 GB; el README indica que reducir `--context` reduce el consumo.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) con 128 GB es el único hardware validado en la información disponible. No se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay confirmación explícita. El formato ROCmFP4/ROCmFP5 y el motor Super Roc están diseñados para ROCm sobre gfx1151; una RTX 4090 (24 GB) tendría problemas de VRAM por la caché KV y el proyector, y no es un objetivo soportado.
- Opciones de despliegue: Super Roc (motor propio, servidor compatible con endpoints, integrable en Lemonade) como vía principal; llama.cpp/GGUF como formato base, aunque el soporte de los ftypes ROCmFP4/FP5 y del drafter DFlash2 depende de parches. Ollama, vLLM y TGI no constan como soportados.
- Latencia y throughput: hasta 734 tok/s de prompt y 75,0 tok/s de generación (LEAN); 576 tok/s y 65,0 tok/s (COHERENT). Con drafter en Lemonade: 768 tok/s y 46,2 tok/s. En CPU o GPUs CUDA no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Hardware |
|---|---:|---:|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP (este) | ~26,9B | 131.072 | GGUF, ROCmFP4/FP5 | apache-2.0 | 734/75,0 tok/s (LEAN, Strix Halo) | Ryzen AI Max+ 395, gfx1151 |
| kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF | ~26,9B | 131.072 (declarado) | GGUF, ROCmFP4 | apache-2.0 | No disponible en esta información | Strix Halo (mismo pipeline) |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | ~26,9B | No disponible | GGUF (precisión más alta) | no disponible en la ficha citada | No disponible; es el original en precisión completa con el que se compara | Requiere más memoria que las cuantizaciones ROCmFP |
| Qwen/Qwen3.8-27B | ~26,9B | No disponible | safetensors/GGUF (según repo) | no disponible en la ficha citada | No disponible | GPU de mayor capacidad o memoria unificada |

La comparativa se limita a la familia derivada; no se dispone de datos de modelos de terceros comparables (Llama, Gemma, Mistral de tamaño similar) en la información proporcionada, por lo que no se ofrecen cifras de esos modelos.

## Limitaciones y advertencias

- El propio autor etiqueta el modelo como "artefacto de investigación" y advierte explícitamente de que la abliteración no añade capacidad: "Do not ship this as a product default".
- La abliteración elimina los rechazos de contenido, lo que implica riesgo legal y reputacional si se usa en productos o servicios públicos sin filtros externos; puede generar contenido peligroso, ofensivo o ilegal.
- Riesgo de alucinación no medido: no hay datos de benchmarks estándar ni de evaluación de factualidad.
- La fidelidad frente al original oscila entre el 93,6 % (LEAN) y el 96,5 % (COHERENT) de coincidencia en la siguiente palabra, lo que supone una degradación del 3,5-6,4 % que puede afectar a tareas de razonamiento fino y código complejo.
- Licencia apache-2.0 declarada en el Hub, pero la cadena de derivación (Qwen → abliteración de Tim Rohrbaugh → refinado de 0bserverx → cuantización de kingjones777) implica términos heredados no detallados en la información disponible; conviene revisar la licencia del modelo base Qwen3.8-27B antes de uso comercial.
- Compatibilidad restringida: COHERENT produce resultados incorrectos en versiones de Super Roc anteriores a 0.28.1 cuando un paso escribe una sola palabra (por ejemplo, sin drafter). Requiere 0.27.4 o superior en general.
- Idiomas soportados no declarados en la ficha del Hub; el rendimiento en castellano no está medido.
- Las mediciones se realizaron con thinking off y temperatura 0; los modos de razonamiento activado y otras temperaturas no están evaluados.
- El repositorio pesa 129,1 GB (múltiples variantes), lo que requiere espacio de almacenamiento considerable para descargar todo el conjunto.
- No hay datos de seguridad (tasa de jailbreak, sesgo demográfico, toxicidad) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF
- Modelo base (cuantizado): https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Abliteración de Tim Rohrbaugh: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Drafter DFlash2 de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Variante ROCmFP4 no uncensored: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Motor Super Roc (repositorio): https://github.com/kingjones30/superroc
- Super Roc v0.27.4: https://github.com/kingjones30/superroc/releases/tag/v0.27.4
- Super Roc v0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de rendimiento: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b-uncensored.mp4
