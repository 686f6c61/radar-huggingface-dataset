# freakyskittle/DualDet-v3-9B-Merged

## Resumen

DualDet-v3-9B-Merged es un checkpoint de deteccion de texto generado por IA que fusiona (merge) el detector DualDet-v3-9B de EcoGPT sobre el backbone de texto de Qwen3.5-9B-Base. Lo publica el usuario freakyskittle como conversion independiente: integra en un unico paquete los 248 adaptadores LoRA del detector original, el tokenizador, la capa de pooling, tres cabezas de clasificacion y los parametros de calibracion, de modo que el modelo funciona sin descargar el modelo base ni un paquete PEFT aparte.

El modelo no es un generador de texto, sino un clasificador (pipeline `text-classification`) orientado a puntuar documentos en ingles y estimar si son humanos, IA sin procesar o IA "humanizada". Devuelve probabilidades calibradas frente a dos detectores externos (gz5 y pg41) y una etiqueta final (`human`, `mixed` o `ai`).

Su relevancia actual radica en que ofrece una alternativa local y offline a los servicios de deteccion de IA, con pesos autocontenidos y verificacion byte a byte de la fusion. La nomenclatura "9B" proviene de la familia Qwen original, pero el modelo utiliza solo el backbone de texto y sus propias cabezas, con unos 8.000 millones de parametros efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto Qwen3.5-9B-Base) con capa de pooling y tres cabezas de clasificacion |
| Parametros totales | 7.936.684.544 (aprox. 8,00 mil millones segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.535 tokens de entrada (truncado; se anade el token de fin original) |
| Tipos de cuantizacion | BF16 en este repo; existe variante GGUF Q8_0 en otro repo del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | ecogpt-attribution-v1.0 (pesos Qwen originales bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16), 4 shards, ~16,2 GB de repo (~15,03 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen3.5-9B-Base y le aplica las 248 actualizaciones LoRA del detector DualDet-v3-9B de EcoGPT. Cada actualizacion LoRA usa rango 32 y alpha 64; la fusion se calculo como `W + 2 × (B @ A)` en FP32 y se redondeo a BF16. Los pesos de pooling y clasificacion se mantuvieron en FP32 original. El checkpoint resultante conserva 426 tensores del backbone y 24 tensores de pooling y cabezas, verificados byte a byte frente al cargador original del adaptador.

La arquitectura de inferencia usa el backbone de texto para extraer representaciones, una capa de pooling y tres cabezas de clasificacion que producen estimaciones de origen (`human`, `raw_ai`, `humanized_ai`) y probabilidades calibradas (`p_gz5_human`, `p_pg41_human`). El codificador de vision, la proyeccion de salida de lenguaje y los pesos de prediccion multi-token del Qwen original no se utilizan. No se detalla en la informacion disponible el dataset de entrenamiento del detector original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto en ingles para detectar contenido generado por IA.
- Estimacion de probabilidad de origen con tres categorias: `human`, `raw_ai` y `humanized_ai`.
- Salida calibrada frente a dos detectores externos (gz5 y pg41) sin realizar llamadas a esos servicios.
- Etiquetado final con umbrales: `human` >= 0,70; `ai` <= 0,35; `mixed` en el rango intermedio.
- Flags `passes_gz5` y `passes_pg41` basados en umbrales de logit originales.
- Procesamiento por lotes de varios documentos cargando el motor una sola vez (`DualDetV3Engine.score_texts`).
- Inferencia offline en CPU o GPU CUDA.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.

## Casos de uso

- Moderacion de contenido en plataformas educativas: puntuar ensayos o trabajos en ingles para marcar posibles casos de texto generado por IA, usando `p_human` y la etiqueta `mixed` como senal de revision humana posterior, nunca como prueba definitiva.
- Auditoria editorial de articulos y blogs: procesar por lotes documentos en ingles con `score_texts` para clasificar borradores como humanos, IA o mixtos antes de publicar.
- Deteccion de contenido sintetico en foros y redes: integrar el modelo en un pipeline de moderacion que puntue publicaciones entrantes y derive las que caigan por debajo del umbral `ai` a revision.
- Analisis de corpus academicos o periodisticos: estimar la proporcion de texto con origen IA en un conjunto de documentos para estudios de prevalencia, usando `origin_probs` para distinguir IA bruta de IA humanizada.
- Filtrado de datos de entrenamiento: descartar o etiquetar muestras en ingles que el modelo clasifique como `ai` antes de incorporarlas a un dataset propio, reduciendo contaminacion sintetica.
- Revision de solicitudes o formularios: puntuar respuestas largas en ingles (hasta 4.000 palabras y 24.000 unidades UTF-16) para detectar respuestas generadas automaticamente en procesos de evaluacion.
- Comparacion con detectores externos: usar `p_gz5_human` y `p_pg41_human` como proxy local de los detectores gz5 y pg41 para prefiltrar documentos antes de enviarlos a esos servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas verifican la fusion byte a byte, pero no establecen la precision de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 15,03 GiB solo para pesos, mas espacio para activaciones, sistema operativo y otras aplicaciones.
- GPU recomendadas: GPU con al menos 16 GB de VRAM para BF16; en consumer GPU encajan RTX 4090 (24 GB) y modelos equivalentes, pero no GPUs de 8-12 GB en BF16.
- Opcion de cuantizacion: existe una variante GGUF Q8_0 en `freakyskittle/DualDet-v3-9B-GGUF` con un scorer en NumPy para las cabezas originales, pensada para descargas mas pequenas.
- Despliegue en CPU: soportado por defecto con PyTorch CPU (probado con Python 3.12, PyTorch 2.14.1, Transformers 5.17.0, Accelerate 1.16.0 y Safetensors 0.8.0).
- Despliegue en GPU: se activa con `--device cuda:0` si hay memoria suficiente.
- Frameworks de servido: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la model card solo documenta el script `score.py` y la clase `DualDetV3Engine`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros detectores de IA en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen3.5-9B-Base (Apache 2.0) y en el detector original ecogpt/dualdet-v3-9b; no hay cifras de rendimiento comparativo disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DualDet-v3-9B-Merged | ~7,94 mil millones | 1.535 tokens | ecogpt-attribution-v1.0 | Hugging Face (este repo) |
| ecogpt/dualdet-v3-9b (original) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B-Base | ~9 mil millones (familia) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede clasificar mal textos; una puntuacion aislada no establece autoria ni justifica decisiones disciplinarias.
- `p_human` es el minimo de dos estimaciones calibradas y no mide la probabilidad real de que un humano haya escrito el texto.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- La entrada se trunca a los primeros 1.535 tokens, por lo que documentos largos solo se evaluan parcialmente.
- Limites de entrada: se rechazan documentos vacios y se aplican limites de 4.000 palabras y 24.000 unidades UTF-16.
- Licencia `ecogpt-attribution-v1.0`: exige atribucion prominente a EcoGPT y a ecogpt/dualdet-v3-9b tanto en uso comercial como no comercial, y conservar la licencia al redistribuir derivados. Los pesos Qwen originales siguen bajo Apache 2.0.
- EcoGPT no patrocina ni respalda esta conversion independiente.
- Riesgo de sesgo y de alucinacion en la clasificacion no cuantificado en la informacion disponible.
- El repo tiene solo 5 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/freakyskittle/DualDet-v3-9B-Merged
- Variante GGUF Q8_0: https://huggingface.co/freakyskittle/DualDet-v3-9B-GGUF
- Detector original: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Revision Qwen usada: https://huggingface.co/Qwen/Qwen3.5-9B-Base/tree/68c46c4b3498877f3ef123c856ecfde50c39f404
- Revision EcoGPT usada: https://huggingface.co/ecogpt/dualdet-v3-9b/tree/6dcbd4103af63df7f14a3d9e655ee3a311fdf222
- EcoGPT: https://ecogpt.com
- Perfil del autor original del detector: https://huggingface.co/karsten-ml
