# Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX es una cuantizacion GGUF en formato ROCmFPX de un modelo de razonamiento y vision-lenguaje de 9B parametros. El modelo original es un fine-tune de Qwen3.5-9B desarrollado por Jackrong, destilado a partir de respuestas de DeepSeek-V4-Pro y orientado a matematicas y disciplinas STEM. Sobre esa base, xtools-at aplico el proceso Heretic para eliminar el entrenamiento de seguridad y el comportamiento de rechazo, y Harsha001 publica ahora las versiones cuantizadas optimizadas para hardware AMD, en particular Strix Halo.

La relevancia de esta ficha radica en dos factores. Primero, ofrece una alternativa de 9B con capacidades de vision y razonamiento que cabe en GPUs de consumo y en APUs con memoria unificada. Segundo, introduce el formato ROCmFPX, que segun el autor logra una fidelidad respecto a BF16 superior a la de las cuantizaciones estandar de llama.cpp en el mismo rango de bits (KL de 0,00018 en 8 bits frente a 0,00026 de un Q8_0 estandar).

Es importante senalar que el modelo ha sido deliberadamente descensurado: no incorpora capas de seguridad y puede responder a peticiones daninas o ilegales. Su uso en produccion exige moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con vision encoder (multimodal image-text-to-text) y cabeza de prediccion multi-token (MTP) de una capa |
| Parametros totales | 9.197.094.144 (~9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX (6 bits), Q4_0 ROCmFP4 Strix O8 (4 bits); vision encoder en F16 |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B realizado por Jackrong, destilado a partir de respuestas de DeepSeek-V4-Pro y especializado en matematicas y STEM. Sobre esa version, xtools-at aplico el proceso Heretic, una tecnica de abliteration que elimina la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a peticiones que un modelo con entrenamiento de seguridad rechazaria. La arquitectura subyacente es un transformer decoder-only con un encoder de vision separado para tareas image-text-to-text, e incluye una cabeza de prediccion multi-token (MTP) de una sola capa que, segun el autor, no ha sido probada en estas cuantizaciones.

El trabajo de Harsha001 consiste exclusivamente en la cuantizacion. Los archivos ROCmFPX emplean kernels especificos para AMD y se midieron con `llama-perplexity --kl-divergence` frente a un GGUF BF16 convertido de los pesos de xtools-at (perplejidad 7,13), usando 40 fragmentos de 512 tokens de wikitext-2 en una GPU NVIDIA GB10 tras expandir cada archivo a F16. Los resultados de fidelidad son: Q8_0 ROCmFPX con KL 0,00018 y 99,3% de coincidencia en el token top; Q6_K ROCmFPX con KL 0,0020 y 97,7%; y Q4_0 ROCmFP4 Strix O8 sin medicion de KL todavia. Como referencia, un Q8_0 estandar obtiene KL 0,00026 y un Q6_K estandar KL 0,0019. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con bloque de pensamiento previo a la respuesta (etiquetas think).
- Razonamiento matematico y resolucion de problemas STEM, herencia del fine-tune destilado de DeepSeek-V4-Pro.
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el encoder de vision en F16.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Prediccion multi-token (MTP) incluida en los pesos, aunque no verificada en estas cuantizaciones.
- Comportamiento sin rechazos: responde a peticiones que un modelo con entrenamiento de seguridad declinaria (verificado con 0 rechazos en 10 peticiones daninas y 0 en 8 preguntas inofensivas de apariencia arriesgada).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistencia en resolucion de problemas matematicos y STEM: el modelo incorpora un modo de razonamiento con bloque de pensamiento que permite descomponer problemas en pasos intermedios antes de dar la respuesta final, adecuado para tutoria tecnica o generacion de soluciones paso a paso.
- Analisis de imagenes tecnicas: gracias al encoder de vision puede describir figuras, diagramas o fotografias; el autor verifico la descripcion correcta de una figurilla de zorro y de un casco de bicicleta en pruebas manuales.
- Despliegue en equipos AMD Strix Halo: las cuantizaciones ROCmFPX estan disenadas para APUs con memoria unificada, lo que permite ejecutar un modelo multimodal de 9B en un equipo compacto sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: al carecer de entrenamiento de seguridad, sirve como referencia para estudios comparativos sobre comportamiento de rechazo frente a modelos alineados.
- Generacion de contenido creativo sin filtros: util en entornos controlados donde el operador asume la responsabilidad del contenido, como prototipos de escritura o generacion de dialogos.
- Evaluacion de tecnicas de cuantizacion: los datos de KL y coincidencia en el token top permiten comparar ROCmFPX frente a cuantizaciones estandar de llama.cpp en condiciones equivalentes.
- Procesamiento multilingue en seis idiomas: adecuado para tareas de traduccion o generacion en ingles, chino, coreano, japones, espanol y ruso, aunque el rendimiento por idioma no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo original (Jackrong) incluye benchmarks STEM, pero no se reproducen en esta ficha. Los unicos datos numericos son las metricas de fidelidad de cuantizacion:

| Archivo | Tamano | KL a BF16 | Coincidencia token top |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 9,6 GB | 0,00018 | 99,3% |
| Q6_K ROCmFPX | 7,6 GB | 0,0020 | 97,7% |
| Q4_0 ROCmFP4 Strix O8 | 6,8 GB | No medido | No medido |
| Q8_0 estandar (referencia) | 9,9 GB | 0,00026 | 99,2% |
| Q6_K estandar (referencia) | 7,6 GB | 0,0019 | 97,8% |
| Q4_K_M estandar (referencia) | 5,8 GB | 0,014 | 94,4% |

## Requisitos de hardware

- VRAM estimada: entre 6,8 GB (Q4_0 ROCmFP4) y 9,6 GB (Q8_0 ROCmFPX) para los pesos de texto, mas 0,9 GB del encoder de vision en F16. Con overhead de contexto, el Q8_0 requiere aproximadamente 12-14 GB y el Q4_0 aproximadamente 9-11 GB.
- GPU recomendadas: el autor menciona explicitamente AMD Strix Halo con memoria unificada; las mediciones de KL se realizaron en una NVIDIA GB10. No se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM para las cuantizaciones de 6 y 8 bits, y en GPUs de 8-10 GB para la version de 4 bits.
- Opciones de despliegue: los archivos ROCmFPX requieren el fork HV3002/ROCmFPX compilado a partir del 7 de noviembre de 2026 o posterior. No cargan en llama.cpp estandar, LM Studio, Ollama ni versiones antiguas de ROCmFPX. El autor indica que los archivos no han sido probados en hardware AMD todavia.
- Latencia y throughput: no disponibles. El Q4_0 Strix esta orientado a velocidad en Strix Halo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX | 9,2B | No disponible | Si | Apache-2.0 | Cuantizacion ROCmFPX para AMD; sin seguridad |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2B | No disponible | Si | Apache-2.0 | Pesos originales sin cuantizar del que deriva esta ficha |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,2B | No disponible | Si | Apache-2.0 | Modelo base con entrenamiento de seguridad intacto |
| Qwen3.5-9B (original) | ~9B | No disponible | No disponible | Apache-2.0 | Modelo del que parte el fine-tune; referencia de arquitectura |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: el proceso Heretic suprime el comportamiento de rechazo, por lo que el modelo puede cumplir peticiones daninas, ilegales o poco eticas. Es responsabilidad del operador anadir capas de moderacion antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como cualquier modelo de 9B, es propenso a inventar datos en tareas factuales.
- Sin pruebas en AMD: el autor advierte explicitamente de que los archivos no se han probado en hardware AMD, y solicita informes de velocidad y calidad en la pestana Community.
- Dependencia de un fork: los archivos ROCmFPX solo cargan en HV3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior). llama.cpp estandar, LM Studio y Ollama no son compatibles.
- Cabeza MTP sin verificar: los pesos incluyen una cabeza de prediccion multi-token de una capa que no ha sido probada.
- Contexto no documentado: no se especifica la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- Cuantizacion de 4 bits sin medicion: el archivo Q4_0 ROCmFP4 Strix O8 no tiene KL medido; solo paso una prueba corta de respuesta.
- Las metricas de KL se calcularon sobre texto general en ingles (wikitext-2), no sobre matematicas ni razonamiento, por lo que no predicen el rendimiento en las tareas STEM para las que fue entrenado.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de seguridad hace que el cumplimiento legal dependa del despliegue concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX
- Modelo base (xtools-at): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original (Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
