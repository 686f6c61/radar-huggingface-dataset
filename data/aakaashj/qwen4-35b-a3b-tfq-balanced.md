# aakaashj/Qwen4-35B-A3B-TFQ-Balanced

## Resumen

Qwen4-35B-A3B-TFQ-Balanced es una cuantizacion del checkpoint Qwen4-35B-A3B publicada por el usuario aakaashj bajo el esquema TFQ (TensorFold Quantization) 4.2.0. Se trata de una variante de 43,04 GB en la que las 40 capas de expertos enrutados se han cuantizado a 3,5 bits por peso (formato TFP5) partiendo directamente del checkpoint BF16 original de Qwen, mientras que el codificador de vision, los pesos MTP y el resto de tensores conservan su precision de origen. El modelo base es un MoE de Qwen con 24.611.007.124 parametros reales en safetensors, aunque la nomenclatura comercial del repositorio lo etiquete como 35B-A3B.

La particularidad tecnica de esta publicacion es la inclusion de ocho ficheros FP8 de n-gramas (20,48 GB en total, 128 partes de tabla) disenados para busquedas respaldadas por SSD, un mecanismo que TensorFold emplea para acelerar la generacion mediante decodificacion asistida por n-gramas. El checkpoint esta pensado para ejecutarse con TensorFold nativo, ya sea sobre NVIDIA DGX Spark con CUDA o sobre Apple M5 Max con Metal, y declara una ventana de contexto de 1.048.576 tokens en el comando de servicio.

Es relevante ahora porque demuestra la viabilidad de servir modelos MoE de gran tamano con expertos a muy baja precision (3,5 bits) en hardware de un solo dispositivo, combinando cuantizacion agresiva de expertos con tablas de n-gramas en FP8 y manteniendo intactos los tensores sensibles como vision o MTP. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta qwen4_moe), con capas de expertos enrutados y pesos MTP |
| Parametros totales | 24.611.007.124 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun el comando de servicio de la model card) |
| Tipos de cuantizacion | TFP5 a 3,5 bits por peso en 40 capas de expertos enrutados; vision encoder, MTP y otros tensores en precision de origen (BF16); n-gramas en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye 8 ficheros FP8 de n-gramas y shards TFP5 de expertos) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) del linaje Qwen4, con 40 capas de expertos enrutados y pesos MTP (multi-token prediction) presentes en el checkpoint original. TFQ Balanced aplica cuantizacion a 3,5 bits por peso exclusivamente a los expertos enrutados, manteniendo el codificador de vision y los tensores MTP en BF16, lo que preserva la calidad en las rutas mas sensibles del modelo mientras reduce drasticamente el peso de la parte dominante en parametros.

El proceso de conversion se realizo con TFQ 4.2.0 y un adaptador de layout de expertos especifico para Qwen4 BF16, partiendo del commit c06f0c19d9411aba77f8d5948f69ae825c7161cb del repositorio Qwen/Qwen4-35B-A3B. La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que el autor solo publica el artefacto cuantizado. La innovacion destacable es la combinacion de expertos a 3,5 bits con ocho ficheros FP8 de n-gramas (128 partes de tabla, 20,48 GB) disenados para lecturas posicionales sobre SSD, un esquema de decodificacion asistida por n-gramas que TensorFold integra en su runtime nativo.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE conversacional; la cuantizacion conserva la ruta de expertos enrutados a 3,5 bits.
- Vision: el codificador de vision se mantiene en su precision de origen (BF16), por lo que las capacidades multimodales del modelo base deberian conservarse.
- Pesos MTP: se preservan intactos, lo que habilita la prediccion multi-token del modelo original.
- Decodificacion asistida por n-gramas: los ocho ficheros FP8 de n-gramas permiten lookups bajo demanda para acelerar la generacion.
- Contexto largo: el comando de servicio declara `--context 1048576`, es decir, 1.048.576 tokens.
- Tool calling y agentes: no disponible en la informacion proporcionada; depende de las capacidades del modelo base Qwen4-35B-A3B, no documentadas en esta ficha.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en un solo dispositivo: el checkpoint esta disenado para ejecutarse con TensorFold nativo en NVIDIA DGX Spark (CUDA) o Apple M5 Max (Metal), lo que permite servir un MoE de 24,6 mil millones de parametros reales sin cluster multi-GPU.
- Despliegue con contexto muy largo: la ventana de 1.048.576 tokens configurada en el comando de servicio permite procesar documentos extensos, expedientes completos o historiales de conversacion largos en una sola pasada.
- Generacion de texto acelerada por n-gramas: los ocho ficheros FP8 de n-gramas (20,48 GB) estan pensados para lookups sobre SSD, lo que resulta adecuado para cargas interactivas donde la latencia de decodificacion es critica.
- Procesamiento multimodal: al conservar el codificador de vision en BF16, el checkpoint puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis de capturas, siempre que el runtime TensorFold exponga esa ruta.
- Investigacion sobre cuantizacion extrema de MoE: el artefacto sirve como referencia reproducible para estudiar el impacto de 3,5 bits por peso en expertos enrutados frente al BF16 original, con verificacion de checksums documentada.
- Evaluacion de decodificacion especulativa con n-gramas: util para medir la ganancia de throughput de las tablas FP8 frente a decodificacion autoregresiva estandar en el mismo hardware.
- Prototipado en estaciones de trabajo Apple Silicon: la ruta Metal nativa (PR #6287) permite experimentar con un MoE de este tamano en un M5 Max sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de integridad: los 40 shards TFP5 de expertos pasaron checksum, las 128 partes de n-gramas pasaron comprobaciones de cabecera y tamano de safetensors, y una prueba separada en Spark 1 sobre 4.096 filas muestreadas de n-gramas verifico lecturas posicionales en SSD y coincidencia byte a byte entre CUDA y el decodificador de referencia en CPU. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,0 GB en disco, de los cuales 20,48 GB corresponden a los ficheros FP8 de n-gramas. La VRAM necesaria para inferencia no esta publicada; con expertos a 3,5 bits y el resto en BF16, el peso en memoria del modelo es sustancialmente menor que el del checkpoint BF16 original, pero no se dispone de una cifra oficial.
- GPU recomendadas: NVIDIA DGX Spark con CUDA nativo (plataforma validada en la model card). No se documentan otras GPU.
- Consumer GPU: no disponible. La model card solo menciona DGX Spark y Apple M5 Max; no confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: TensorFold nativo (`tensorfold-native serve`), compilado desde los PR #6286 (CUDA) o #6287 (Metal). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que los PR reportan "short text generation" con el checkpoint companion Ultra en un solo dispositivo, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Balanced | 24.611.007.124 reales (etiqueta 35B-A3B) | 1.048.576 tokens | TFP5 3,5 bits en expertos + FP8 n-gramas | Apache 2.0 | Hugging Face, runtime TensorFold |
| Qwen/Qwen4-35B-A3B (base) | no disponible en esta ficha | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Checkpoint companion Ultra (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al checkpoint companion citado.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: la calidad final depende de la del checkpoint Qwen4-35B-A3B original y de la perdida introducida por los 3,5 bits en expertos enrutados, que no se ha cuantificado en benchmarks publicos.
- Dependencia de un runtime no estandar: requiere TensorFold nativo compilado desde pull requests en borrador (PR #6286 y #6287), lo que implica riesgo de inestabilidad, cambios de API y soporte limitado.
- Plataformas validadas muy restringidas: solo NVIDIA DGX Spark (CUDA) y Apple M5 Max (Metal); no hay confirmacion de funcionamiento en otras GPU ni en entornos cloud convencionales.
- Los 20,48 GB de n-gramas FP8 estan disenados para lectura sobre SSD; un almacenamiento lento degradara la latencia de los lookups.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no disponible; no se publican evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado; conviene revisar la licencia del modelo base Qwen4-35B-A3B.
- Advertencia de produccion: al tratarse de un checkpoint de un autor individual con 76 descargas y 2 likes, la madurez y el mantenimiento del artefacto son limitados; para produccion se recomienda validar checksums y realizar evaluaciones propias antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-TFQ-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- TensorFold PR #6286 (NVIDIA DGX Spark, CUDA): https://github.com/ashhart/TensorFold/pull/6286
- TensorFold PR #6287 (Apple M5 Max, Metal): https://github.com/ashhart/TensorFold/pull/6287
- TFQ 4.2.0: https://github.com/ashhart/TFQ/tree/4acdaa3a31450e6df10d6bf7dcb519b380fb99b4
