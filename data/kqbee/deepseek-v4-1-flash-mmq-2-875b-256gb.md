# kqbee/DeepSeek-V4.1-Flash-MMQ-2.875b-256GB

## Resumen

DeepSeek-V4.1-Flash-MMQ-2.875b-256GB es una copia cuantizada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kqbee en Hugging Face. La cuantizacion reduce el peso de los expertos enrutados (MoE) a 2,875 bits por peso mediante el formato MMQ-T, mientras que la cabeza de salida se almacena a 6 bits y las proyecciones densas (atencion, expertos compartidos y otras) a 4 bits en formato MMQ-I4. Los tensores pequenos (norms, gates) se conservan del modelo original sin modificar.

El modelo resuelve el problema de desplegar un modelo de gran tamano (el repositorio completo ocupa 213,7 GB en formato safetensors, mas 204,5 GB de ficheros del original que no se copian) en entornos con memoria limitada, manteniendo la arquitectura del modelo base. Es relevante ahora porque demuestra una cuantizacion extrema, sin datos de calibracion para los tensores MMQ-T, sobre un modelo MoE de ultima generacion, aunque la calidad resultante no ha sido medida.

No obstante, la descarga no es autocontenida: requiere cuatro ficheros safetensors del repositorio original de DeepSeek (204,5 GB adicionales) y un motor de inferencia que soporte los formatos MMQ, ya que transformers, mlx-lm y vLLM estandar no pueden cargar estos ficheros. El pipeline, los idiomas y los parametros exactos del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41), cuantizada |
| Parametros totales | No disponible (el nombre indica 2.875b, probablemente bits o parametros activos; no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MMQ-T (2,875 bits/peso en expertos enrutados; 6 bits en cabeza de salida), MMQ-I4 (4 bits en proyecciones densas), sin cuantizar para norms y gates |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MMQ-T y MMQ-I4), 44 ficheros mmq-trunk-*.safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, una arquitectura MoE (etiqueta deepseek_v41) sobre la que no se proporcionan detalles adicionales en la informacion disponible. La cuantizacion aplicada distribuye los 47.232 tensores de expertos enrutados en formato MMQ-T a 2,875 bits por peso, la cabeza de salida (1 tensor) a 6 bits, y 372 tensores de atencion, expertos compartidos y proyecciones densas en MMQ-I4 a 4 bits. Los 872 tensores pequenos (norms, gates y similares) se mantienen sin cuantizar desde el modelo original.

La cuantizacion de los tensores MMQ-T es data-free: no se uso texto de calibracion. El repositorio incluye recibos de verificación (mmq_calibration_receipt.json) con hashes SHA-256, alineacion, error de cada tensor cuantizado frente al original y resultados de comparacion split-against-whole. No se indica en la informacion disponible si el modelo base fue entrenado con RLHF, DPO u otras tecnicas.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, aunque sin medicion de calidad en esta copia.
- Codigo y matematicas: no confirmadas para esta cuantizacion; el autor indica que los benchmarks del modelo original pertenecen a DeepSeek y no a esta copia.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Capacidad especial: cuantizacion extrema de expertos MoE a 2,875 bits sin calibracion, con verificacion de errores tensor a tensor.

## Casos de uso

- Despliegue en memoria reducida de un modelo MoE grande: la cuantizacion a 2,875 bits en expertos permite cargar un modelo que de otro modo ocuparia cientos de gigabytes, usando motores compatibles con MMQ.
- Investigacion en metodos de cuantizacion sin calibracion: el repositorio aporta recibos de error por tensor y comparaciones split-against-whole utiles para evaluar tecnicas data-free.
- Reproduccion y verificacion de integridad: los hashes SHA-256 y passthrough_manifest.json permiten auditar cada fichero descargado y los cuatro ficheros requeridos del original.
- Entornos con almacenamiento limitado: al combinar 213,7 GB del repositorio cuantizado con 204,5 GB del original, se reduce el peso total respecto a una copia completa, aunque sigue exigiendo cientos de gigabytes en disco.
- Pruebas de compatibilidad de motores MMQ: sirve para validar implementaciones de decodificacion y carga de formatos MMQ-T y MMQ-I4 frente a los estandares transformers, mlx-lm o vLLM.
- Construccion de prompts mediante el codificador propio: el directorio encoding/ contiene el encoder de DeepSeek sin modificar y se excluye chat_template.jinja a proposito, por lo que es util para pipelines que requieren control exacto de la tokenizacion y plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad del modelo no se ha medido y que las puntuaciones de la tarjeta original pertenecen al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio cuantizado ocupa 213,7 GB y requiere 204,5 GB adicionales del modelo original, por lo que el espacio en disco total supera los 418 GB.
- GPU recomendadas: no disponibles; un tamaño de estas dimensiones exige GPU de clase servidor (A100/H100 o superiores) o sistemas multi-GPU, pero no se confirma en la informacion.
- Cabe en GPU consumer: improbable por el tamano, aunque no se dispone de dato explicito.
- Opciones de despliegue: los formatos MMQ requieren un motor compatible; transformers, mlx-lm y vLLM estandar no pueden cargar los ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-MMQ-2.875b-256GB | no disponible | no disponible | MIT | safetensors MMQ | Copia cuantizada, calidad sin medir, requiere ficheros del original |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no confirmada | safetensors | Modelo original con benchmarks publicados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de la misma categoria |

## Limitaciones y advertencias

- Calidad no medida: no existe benchmark ni resultado de calidad de texto para esta copia.
- Descarga incompleta: faltan cuatro ficheros safetensors del original (204,5 GB) que deben descargarse de DeepSeek y colocarse en la misma carpeta; passthrough_manifest.json lista sus tamanos y SHA-256.
- Incompatibilidad de motores: transformers, mlx-lm y vLLM estandar no cargan los formatos MMQ.
- Plantilla de chat ausente: chat_template.jinja se omite intencionadamente; los prompts deben construirse con encoding/.
- Cuantizacion sin calibracion: los tensores MMQ-T se cuantizaron data-free, lo que puede degradar la precision, aunque el repositorio incluye recibos de error.
- Sesgos y alucinacion: no disponibles.
- Restricciones de licencia: MIT, igual que el original, sin restricciones comerciales conocidas, pero no se confirma el uso comercial del original.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kqbee/DeepSeek-V4.1-Flash-MMQ-2.875b-256GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del modelo base: 1589ebaad349c28fa53ee02584ff0b48c1728522
