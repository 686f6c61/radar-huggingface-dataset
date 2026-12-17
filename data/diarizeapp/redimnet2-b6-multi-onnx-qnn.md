# diarizeapp/redimnet2-b6-multi-onnx-qnn

## Resumen

ReDimNet2-B6-Multilingual-Fbank en formato QNN es una exportación precompilada del modelo de diarización y verificación de hablante PalabraAI/redimnet2 (variante b6-multi), empaquetada por diarizeapp para ejecutarse íntegramente en la NPU Hexagon HTP de los SoC Qualcomm Snapdragon X Elite (HTP v73, SoC model 60). El modelo recibe un espectrograma log-mel de 72 canales con ventana de 3,00 segundos a 100 fps y devuelve un embedding de hablante de 192 dimensiones normalizado en L2, que se usa para agrupar y verificar voces en tareas de diarización.

La relevancia de esta ficha es de despliegue: el paquete incluye un wrapper ONNX (`EPContext`) y un binario de contexto Hexagon HTP de 67,70 MB (70.987.776 bytes) con el 100 % de los nodos descargados a la NPU (`other_nodes=0`, cero nodos de respaldo en CPU). El autor reporta una latencia medida de 188,4 ms p50 (189,1 ms p95) en Snapdragon X Elite, 12,3 veces más rápida que la ejecución en CPU SIMD (2316,4 ms), con una paridad de coseno de 0,99999 de media y 0,99999 mínima frente al modelo de referencia FP32 sin cuantizar.

El repositorio ocupa 0,1 GB, se publica bajo licencia MIT y está etiquetado con el pipeline `audio-to-audio`. El modelo base es PalabraAI/redimnet2 y las etiquetas indican soporte multilingüe en la variante b6-multi, aunque la ficha de Hugging Face no enumera los idiomas concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de embeddings de hablante ReDimNet2 (variante b6-multi, fbank); exportada como grafo ONNX con contexto QNN para Hexagon HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 3,00 s a 100 fps (entrada `[1, 1, 72, 300]`) |
| Tipos de cuantizacion | Contexto QNN precompilado para Hexagon HTP (cuantizacion interna gestionada por el compilador QNN); paridad frente a FP32 reportada por el autor |
| Idiomas soportados | no disponible (etiqueta "multi" en el nombre de la variante, sin listado de idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`redimnet2_b6_multi_lm_fbank_qnn_ctx.onnx`) + binario de contexto QNN (`redimnet2_b6_multi_lm_fbank_qnn_ctx_qnn.bin`, 67,70 MB) |
| Entrada | `feats` `[1, 1, 72, 300]` float32, espectrograma log-mel de 72 canales |
| Salida | `embedding` `[1, 192]` float32, normalizado en L2 |
| Offload a hardware | 100 % Hexagon HTP (`other_nodes=0`), 0 nodos en CPU |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es ReDimNet2, una arquitectura de red neuronal para representaciones de hablante (speaker embeddings) orientada a diarización y verificación de voz. La variante b6-multi emplea características fbank (log-mel de 72 canales) como entrada y produce un vector de 192 dimensiones normalizado en L2, que es la representación sobre la que se calculan similitudes de coseno para segmentar y agrupar intervenciones de distintos hablantes.

Esta ficha no contiene información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos datos corresponden al modelo base PalabraAI/redimnet2 y no se detallan en la model card de esta exportación. La innovación técnica destacable de este paquete es de despliegue: la compilación completa del grafo a un contexto `EPContext` de QNN que se ejecuta íntegramente en la NPU Hexagon HTP, sin nodos de respaldo en CPU, lo que elimina la sobrecarga de particionado en tiempo de ejecución.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones normalizados en L2 a partir de ventanas de audio de 3,00 segundos.
- Diarización de hablantes: agrupación de segmentos de audio por identidad de voz mediante similitud de coseno entre embeddings.
- Verificación de hablante: comparación de embeddings para confirmar o descartar que dos segmentos pertenecen a la misma persona.
- Procesamiento multilingüe según la variante b6-multi del modelo base (idiomas concretos no disponibles).
- Ejecución acelerada por hardware en la NPU Hexagon HTP de Qualcomm Snapdragon X Elite, con 100 % de offload y sin respaldo en CPU.
- Pipeline `audio-to-audio` en Hugging Face, con entrada y salida tensoriales definidas.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo es exclusivamente de representación de audio.

## Casos de uso

- Diarización de reuniones en portátiles con Snapdragon X Elite: el modelo procesa ventanas de 3 s y genera embeddings que un algoritmo de clustering agrupa por hablante; la latencia de 188,4 ms p50 por ventana permite transcripción etiquetada por interlocutor en tiempo casi real sin cargar la CPU.
- Verificación de identidad en llamadas de atención al cliente: se compara el embedding de la voz entrante con el embedding de referencia del cliente almacenado, usando la similitud de coseno como puntuación de verificación.
- Transcripción de entrevistas y podcasts con etiquetado de hablantes: se segmenta el audio en ventanas de 3 s, se extraen embeddings y se agrupan para asignar cada fragmento a un participante antes de pasar el texto a un ASR.
- Sistemas de actas automáticas en dispositivos edge: al ejecutarse íntegramente en la NPU, el modelo puede integrarse en aplicaciones de grabación y resumen que corren en local sin enviar audio a la nube.
- Análisis forense y archivístico de grabaciones: extracción de embeddings por segmento para localizar intervenciones de un mismo hablante a lo largo de horas de audio mediante búsqueda por similitud vectorial.
- Control de calidad de centros de llamadas: agrupación de llamadas por agente para medir tiempos de habla, solapamientos e intervenciones a partir de los embeddings generados en el dispositivo.
- Investigación en biometría de voz: uso del modelo como extractor de características de 192 dimensiones para entrenar clasificadores o evaluar protocolos de verificación de hablante.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (como VoxCeleb EER o DER en conjuntos de diarización). Los únicos datos de rendimiento disponibles son métricas de despliegue medidas por el autor:

| Metrica | Valor |
|---|---|
| Latencia p50 en Snapdragon X Elite NPU | 188,4 ms |
| Latencia p95 en Snapdragon X Elite NPU | 189,1 ms |
| Latencia en CPU SIMD (referencia) | 2316,4 ms |
| Aceleracion frente a CPU SIMD | 12,3x |
| Paridad de coseno media vs. FP32 | 0,99999 |
| Paridad de coseno minima vs. FP32 | 0,99999 |
| Nodos descargados a NPU | 100 % (`other_nodes=0`) |

No se han publicado resultados de benchmarks de precision (EER, DER) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v73 de Qualcomm Snapdragon X Elite (SoC model 60). El binario de contexto QNN está compilado específicamente para esta NPU y no es portable a otras.
- VRAM/RAM: no disponible; el contexto QNN ocupa 67,70 MB y el repositorio completo 0,1 GB.
- GPU: no aplica; el paquete está orientado a la NPU Hexagon, no a GPU NVIDIA o AMD.
- Ejecución en CPU: posible solo con el modelo base en otro formato (por ejemplo, ONNX sin contexto QNN), no con este paquete precompilado; el autor reporta 2316,4 ms por ventana en CPU SIMD como referencia.
- Opciones de despliegue: runtime de ONNX Runtime con el proveedor de ejecución QNN (QNN Execution Provider) sobre Windows on ARM con Snapdragon X Elite. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia estimada: 188,4 ms p50 y 189,1 ms p95 por ventana de 3,00 s en la NPU objetivo.
- Throughput: no disponible de forma explícita; a partir de la latencia p50, el procesamiento secuencial de ventanas de 3 s ronda las 5,3 ventanas por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/redimnet2-b6-multi-onnx-qnn | Embeddings de hablante ReDimNet2, QNN para Hexagon HTP | no disponible | Ventana de audio de 3,00 s | MIT | Hugging Face |
| PalabraAI/redimnet2 (modelo base) | Embeddings de hablante ReDimNet2 | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de speaker embedding (p. ej. ECAPA-TDNN, WavLM-based) | Embeddings de hablante | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparativos entre esta exportación y alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a formato, licencia y plataforma de ejecución.

## Limitaciones y advertencias

- El paquete está compilado exclusivamente para la NPU Hexagon HTP v73 (SoC model 60) de Snapdragon X Elite; no funcionará en otras NPU, GPU o CPU sin recompilar el contexto QNN.
- No se documentan sesgos conocidos del modelo, pero al ser un modelo de biometría de voz es sensible a condiciones de audio (ruido, canal, distancia al micrófono) y a la variabilidad entre hablantes.
- Riesgo de confusión entre hablantes con voces similares; la verificación se basa en similitud de coseno y no incluye umbrales calibrados en la documentación.
- La variante se etiqueta como multilingüe, pero no se enumeran los idiomas soportados ni se aportan métricas por idioma.
- La licencia MIT permite uso comercial, pero el modelo base PalabraAI/redimnet2 debe verificarse por separado antes de su uso en producción.
- La cuantizacion del contexto QNN puede introducir pequeñas diferencias frente a FP32; el autor reporta paridad de coseno de 0,99999, pero no se detallan métricas de precisión de diarización tras la cuantizacion.
- El modelo solo produce embeddings; la diarización completa requiere un algoritmo de clustering y un sistema ASR externos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b6-multi-onnx-qnn
- Modelo base: https://huggingface.co/PalabraAI/redimnet2
- Perfil del autor: https://huggingface.co/diarizeapp
