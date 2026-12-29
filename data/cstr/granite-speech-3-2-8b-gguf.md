# cstr/granite-speech-3.2-8b-GGUF

## Resumen

`cstr/granite-speech-3.2-8b-GGUF` es la redistribución en formato GGUF del modelo `ibm-granite/granite-speech-3.2-8b` de IBM, un modelo de reconocimiento automático del habla (ASR) con 8.684.862.330 parámetros. La conversión la realiza el usuario cstr y está pensada para su uso con CrispASR, un runtime de inferencia de código abierto para modelos de voz en formato GGUF.

El modelo resuelve la transcripción de audio a texto en inglés, empaquetando los pesos en cuantizaciones de 8, 5 y 4 bits para reducir los requisitos de memoria frente al modelo original. Es relevante porque permite ejecutar un modelo ASR de casi 9.000 millones de parámetros en hardware más modesto mediante cuantización, manteniendo la licencia Apache 2.0 del modelo base.

Esta ficha describe la versión GGUF; la arquitectura, los datos de entrenamiento y las capacidades subyacentes corresponden al modelo original de IBM, cuya documentación detallada no está incluida en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de IBM para ASR; detalles en la model card upstream) |
| Parametros totales | 8.684.862.330 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (8 bits), q5_0 (5 bits), q4_k (4 bits K-quant; 6 bits en `ffn_down` y `attn_v`, 8 bits en embedding y salida) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `ibm-granite/granite-speech-3.2-8b` (tipo de transformer, mecanismo de atención, codificador de audio, etc.). Lo que sí se documenta es que este repositorio realiza únicamente conversión de formato y cuantización a GGUF: no hay entrenamiento, fine-tuning, merging ni destilación, y no se modifica la arquitectura, el vocabulario ni las capacidades del modelo upstream. Solo cambia la representación numérica de los pesos.

Los datos de entrenamiento del modelo original están documentados, en la medida en que lo estén, por el proveedor upstream (IBM) en su model card; este repositorio no ha utilizado, añadido ni seleccionado datos de entrenamiento. No se dispone de información sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Ejecución mediante CrispASR, runtime de inferencia en GGUF para modelos de voz.
- Cuantizaciones de 8, 5 y 4 bits para ajustar el equilibrio entre calidad y memoria.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones en inglés: el modelo convierte grabaciones de audio a texto mediante `crispasr -m granite-speech-3.2-8b-q4_k.gguf -f audio.wav`, con la cuantización q4_k recomendada para reducir memoria.
- Subtitulado de contenido audiovisual en inglés: generación de transcripciones para vídeos o podcasts usando el runtime CrispASR en local.
- Procesamiento de audio en entornos con GPU limitada: la versión q4_k (6,7 GB) permite desplegar un modelo de 8,7B parámetros en hardware consumer de gama alta.
- Integración en pipelines de datos: transcripción por lotes de ficheros WAV en inglés como paso previo a indexación o análisis de texto.
- Prototipado de aplicaciones de voz: evaluación local del modelo ASR de IBM sin depender de APIs externas, gracias a la licencia Apache 2.0.
- Despliegue en entornos con requisitos de soberanía de datos: inferencia local de ASR en inglés con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,1 GB con q8_0, 7,0 GB con q5_0 y 6,7 GB con q4_k (tamaños de fichero; la VRAM real depende del runtime y del audio de entrada).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, encajan GPU con 8-12 GB o más de VRAM.
- Cabe en GPU consumer: la cuantización q4_k (6,7 GB) es compatible con GPU consumer de gama alta con 8 GB o más de VRAM; q8_0 requiere alrededor de 10 GB.
- Opciones de despliegue: CrispASR (runtime documentado en la model card, comando `crispasr -m <fichero.gguf> -f audio.wav`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| cstr/granite-speech-3.2-8b-GGUF | 8.684.862.330 | no disponible | Apache 2.0 | GGUF |
| ibm-granite/granite-speech-3.2-8b (upstream) | 8.684.862.330 | no disponible | Apache 2.0 | no disponible |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en transcripción: la model card advierte de que las versiones de `q4_k` anteriores al 2026-12-29 tenían 4 bits en todos los tensores e insertaban palabras que nadie dijo en 3 de 7 grabaciones probadas. Hay que usar los ficheros actualizados.
- La versión `q8_0` anterior al 2026-12-29 no cargaba.
- La descarga de `q5_0` con la librería de Hugging Face se cortaba a los 3,0 GB en versiones anteriores; conviene verificar la integridad del fichero descargado.
- La cuantización introduce pérdida de calidad frente al modelo original en precisión completa; no se han publicado métricas cuantitativas de esa degradación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero este repositorio no otorga derechos adicionales a los de la licencia upstream.
- Bajo el Reglamento (UE) 2024/1689 (EU AI Act, art. 53), el proveedor del modelo sigue siendo el autor upstream (IBM); este repositorio solo cambia el formato de serialización.
- No se documentan sesgos conocidos del modelo base en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/granite-speech-3.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-3.2-8b
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
