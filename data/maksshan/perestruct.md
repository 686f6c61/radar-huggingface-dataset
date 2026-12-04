# makSShan/PereStruct

## Resumen

PereStruct block recogniser es un ajuste fino (LoRA) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario makSShan dentro del proyecto PereStruct. Su proposito es el reconocimiento optico de caracteres (OCR) sobre bloques de texto de periodicos sovieticos historicos, un dominio con tipografias degradadas, columnas densas y ortografia de epoca. El modelo no intenta detectar bloques ni reconstruir la maqueta: recibe un recorte de un unico bloque ya localizado y devuelve su texto transcrito en una sola linea.

El ajuste se realiza sobre las 87 paginas de entrenamiento del benchmark PereStruct (70 publicas y 17 no publicables), usando como objetivo los textos de referencia de cada bloque. La innovacion practica es doble: por un lado, el modelo se entrena con recortes ampliados 1,5 veces mediante Lanczos, de modo que la ampliacion debe replicarse en inferencia; por otro, se distribuye en tres formatos (bf16 fusionado, MLX 4-bit y adaptador LoRA suelto) que cubren CUDA y Apple Silicon.

La relevancia actual radica en su tasa de error de caracteres: 0,34 % en bf16 y 0,37 % en MLX 4-bit sobre los bloques de referencia de las 15 paginas de test, frente al 0,87 % del modelo base sin ajustar. Es un modelo de nicho, con 0 descargas en el momento de la consulta, pero con un caso de uso muy bien delimitado y metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) heredada de Qwen3-VL-8B-Instruct, con adaptador LoRA fusionado |
| Parametros totales | 8 mil millones (aproximado, segun el modelo base Qwen3-VL-8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors fusionado) y 4-bit (MLX); adaptador LoRA en precision original |
| Idiomas soportados | rusoo (ru); el prompt de inferencia esta en ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 16 GB), MLX 4-bit (5,4 GB), adaptador LoRA PEFT (167 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje de 8 mil millones de parametros. Sobre el se aplica un ajuste fino mediante LoRA, cuyos pesos se fusionan en la variante bf16 y se convierten a 4-bit en la variante MLX. No se documentan cambios en la arquitectura base ni innovaciones como atencion lineal o decodificacion especulativa; la decodificacion es greedy.

Los datos de entrenamiento son los bloques de titulo y de texto de las 87 paginas de entrenamiento del benchmark PereStruct, con los textos de referencia como objetivo. La entrada es un recorte de un unico bloque ampliado 1,5 veces con Lanczos, y el prompt de inferencia es fijo en ruso, solicitando transcripcion literal en una sola linea, uniendo palabras partidas por salto de linea y preservando ortografia, puntuacion y mayusculas. El codigo de entrenamiento esta en `experiments/ocr/server/` del repositorio PereStruct. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el ajuste es supervisado sobre pares imagen-texto.

## Capacidades

- Transcripcion OCR de bloques de texto de periodicos historicos, preservando ortografia, puntuacion y mayusculas originales.
- Union de palabras partidas por salto de linea en una unica cadena de salida.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Manejo de tipografias de epoca y degradaciones propias de documentos escaneados.
- Salida estrictamente literal: no corrige ni anade contenido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidad multilingue limitada al ruso segun la model card.
- No se documentan capacidades de audio ni de vision general mas alla del OCR de bloques.

## Casos de uso

- Digitalizacion de hemerotecas sovieticas: el modelo transcribe bloque a bloque los recortes previamente segmentados de cada pagina, con una tasa de error de caracteres inferior al 0,4 %, adecuada para generar texto buscable a partir de escaneos.
- Construccion de corpus linguisticos historicos: al preservar ortografia y puntuacion originales, permite estudiar variantes ortograficas de epoca sin normalizacion automatica.
- Pipelines de OCR en Apple Silicon: la variante MLX 4-bit (5,4 GB) es el valor por defecto del pipeline PereStruct y permite ejecutar la transcripcion en portatiles con chip Apple sin GPU dedicada.
- Integracion en entornos CUDA de produccion: la variante bf16 fusionada (16 GB) se carga con transformers o vLLM para procesar lotes de recortes en servidores con GPU.
- Reentrenamiento o adaptacion a otras colecciones: el adaptador LoRA suelto (167 MB) se aplica con peft sobre Qwen3-VL-8B-Instruct, lo que facilita ajustes adicionales sobre nuevos fondos documentales sin partir del modelo completo.
- Evaluacion comparativa de sistemas OCR: al publicarse la tasa de error de caracteres sobre las 15 paginas de test del benchmark PereStruct, sirve como linea base reproducible frente a otros motores de OCR en documentos historicos.
- Verificacion de calidad en procesos de archivo: la salida literal sin correcciones permite detectar discrepancias entre la transcripcion y el original en flujos de control de calidad.

## Benchmarks y rendimiento

| Metrica | PereStruct bf16 | PereStruct MLX 4-bit | Qwen3-VL-8B-Instruct base |
|---|---|---|---|
| Tasa de error de caracteres (bloques de referencia, 15 paginas de test) | 0,34 % | 0,37 % | 0,87 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para la variante bf16 fusionada; unos 5,4 GB para la variante MLX 4-bit.
- GPU recomendadas para CUDA: A100, H100 o RTX 4090 para la variante bf16; tarjetas con al menos 16-24 GB de VRAM para margen operativo.
- Cabe en GPU de consumo: si, la variante bf16 en RTX 4090 (24 GB) y modelos con 16 GB o mas; la variante MLX 4-bit esta pensada para Apple Silicon.
- Opciones de despliegue: transformers y vLLM para CUDA (segun la model card), MLX para Apple Silicon y peft para cargar el adaptador LoRA sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR historico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PereStruct block recogniser | 8 mil millones | no disponible | 0,34 % CER (bf16) en test PereStruct | Apache-2.0 | Hugging Face, 3 variantes |
| Qwen3-VL-8B-Instruct (base) | 8 mil millones | no disponible | 0,87 % CER en test PereStruct | Apache-2.0 | Hugging Face |
| Otros modelos OCR de documentos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base, que mejora en mas de la mitad la tasa de error de caracteres. No se dispone de datos de otros sistemas OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo transcribe bloques ya recortados; no realiza deteccion de bloques ni reconstruccion de maqueta, tareas que corresponden al resto del pipeline PereStruct.
- Requiere replicar en inferencia la ampliacion de 1,5 veces con Lanczos y el prompt fijo en ruso; usar otra entrada degrada el rendimiento.
- Decodificacion greedy fija: no se documentan ajustes de muestreo alternativos.
- Idioma limitado al ruso segun la model card; no se garantiza comportamiento en otros idiomas.
- Entrenado sobre 87 paginas de un unico tipo de documento (periodicos sovieticos); el rendimiento en otras tipografias o epocas no esta validado.
- Riesgo de alucinacion y de correccion implicita del texto pese a la instruccion de literalidad, especialmente en recortes de baja calidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tambien es Apache-2.0, por lo que no se anaden restricciones adicionales.
- Con 0 descargas y creado en diciembre de 2026, no hay validacion comunitaria independiente de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makSShan/PereStruct
- Repositorio PereStruct: https://github.com/makSShandybo/PereStruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
