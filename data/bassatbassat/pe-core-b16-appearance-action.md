# bassatbassat/pe-core-b16-appearance-action

## Resumen

PE-Core-B/16 for text-to-video person retrieval es un ajuste fino de `timm/PE-Core-B-16`, un modelo de vision-lenguaje basado en open_clip, orientado a la recuperacion de personas en video mediante consultas en lenguaje natural que combinan apariencia y accion. Lo ha publicado el usuario de Hugging Face `bassatbassat` bajo licencia Apache-2.0 y esta pensado para clasificar tracklets de personas (secuencias cortas de recortes de una misma persona) frente a frases como "un hombre con chaqueta negra hablando por telefono".

El modelo parte de los pesos de PE-Core-B/16 (arquitectura ViT-B/16 con codificador de texto emparejado) y aplica LoRA de rango 16 sobre ambos codificadores y la proyeccion de imagen, entrenado con perdida InfoNCE + SDM sobre descripciones publicas de apariencia y accion de personas. Emplea WiSE-FT con alpha = 0.5, es decir, el modelo reportado es la media entre los pesos ajustados y los originales, lo que mejora la generalizacion respecto a usar solo los pesos afinados.

Su relevancia radica en que demuestra que un ajuste fino ligero (2,4 GPU-horas en dos Tesla T4) permite mejoras sustanciales en recuperacion de personas con descripciones textuales: en RSTPReid pasa de 33,5 a 54,4 de Rank-1 y en TVPReid PRID de 34,5 a 58,1. Ademas, incluye variantes cuantizadas en ONNX (INT8 e INT4) para despliegue en CPU y GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 con codificador de texto emparejado (open_clip, base `timm/PE-Core-B-16`) |
| Parametros totales | No disponible (el codificador de imagen FP32 ocupa 360 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de recuperacion texto-imagen, no generativo) |
| Tipos de cuantizacion | FP32 (referencia), INT8 PTQ (ONNX), INT4 PTQ (ONNX), LoRA rango 16 en entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con advertencia del autor de uso solo para investigacion, sujeto a las licencias de los datasets de entrenamiento) |
| Formato de pesos | PyTorch `best.pt` (state dict de open_clip), ONNX (`vision_int8_ptq.onnx`, `vision_int4_ptq.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en PE-Core-B/16, una arquitectura de tipo CLIP con codificador de imagen ViT-B/16 y codificador de texto, utilizable mediante la libreria `open_clip`. El ajuste fino aplica LoRA de rango 16 sobre ambos codificadores y sobre la proyeccion de imagen, con perdida combinada InfoNCE + SDM, tamano de batch 512 repartido en dos Tesla T4, tasa de aprendizaje 0,00028 y hasta 30 epocas con parada temprana, lo que supone aproximadamente 2,4 GPU-horas de entrenamiento.

Los datos de entrenamiento provienen de las particiones de entrenamiento de BenSMOT, las descripciones de personas en video de Yamaguchi et al., HC-STVG, RSTPReid y las partes PRID e iLIDS de TVPReid. El autor indica explicitamente que no se uso DukeMTMC. El modelo reportado aplica WiSE-FT con alpha = 0,5, promediando los pesos afinados con los originales, lo que en la practica requiere descargar `best.pt` y mezclarlo antes de la inferencia.

## Capacidades

- Recuperacion texto-video de personas: puntua tracklets (secuencias de recortes de una persona) frente a descripciones textuales de apariencia y accion.
- Clasificacion zero-shot de imagenes (pipeline `zero-shot-image-classification`).
- Busqueda de personas por texto (text-based person search), combinando atributos de apariencia y acciones descritas.
- Comparacion de similitud coseno entre embeddings de imagen y de texto mediante `encode_image` y `encode_text`.
- Procesamiento por ventanas temporales: muestreo a 8 fps (maximo 16 fotogramas), promedio en ventanas de 8 fotogramas con stride 4 y puntuacion por la mejor ventana.
- No es un modelo generativo: no produce texto ni razonamiento conversacional.

## Casos de uso

- Recuperacion de personas en archivos de CCTV: dado un tracklet extraido por un detector y un rastreador, el modelo puntua la similitud con la descripcion textual y permite localizar candidatos en minutos de video. Es adecuado porque esta afinado precisamente sobre dominios de videovigilancia (Campus CCTV, GroOT-MOT17).
- Investigacion en re-identificacion de personas: sirve como componente de ranking textual sobre conjuntos como RSTPReid o TVPReid, donde el ajuste fino mejora el Rank-1 de 33,5 a 54,4 y de 34,5 a 58,1 respectivamente.
- Sistemas de busqueda "habia un hombre con chaqueta negra": en aplicaciones donde un operador necesita filtrar detecciones por descripcion en lenguaje natural, el modelo aprovecha la combinacion de apariencia y accion.
- Despliegue en entornos sin GPU: la variante `vision_int8_ptq.onnx` ocupa 94 MB y procesa a 168 ms/fotograma en CPU frente a 233 ms en FP32, lo que permite integrar el codificador de imagen en servidores modestos.
- Filtrado previo de tracklets en pipelines de analitica de video: el modelo puede actuar como primera fase de ranking antes de un re-identificador mas pesado, reduciendo el numero de candidatos a revisar.
- Evaluacion comparativa de atributos de apariencia frente a accion: los resultados desglosados permiten caracterizar que parte de una consulta aporta mas informacion en un dominio concreto, util para disenar consultas efectivas.

## Benchmarks y rendimiento

El autor reporta Tracklet Rank-1 (%) con un protocolo fijo, una semilla (0), comparando antes del ajuste fino, alpha = 0,5 (modelo reportado), alpha = 0,7 y alpha = 1.

| Test set | Antes del ajuste | alpha = 0,5 (reportado) | alpha = 0,7 | alpha = 1 |
|---|---:|---:|---:|---:|
| Campus CCTV, 129 consultas (held out, privado) | 76,0 | 82,9 | 81,4 | 76,7 |
| GroOT-MOT17 combined (held out) | 27,0 | 32,0 | 32,3 | 27,6 |
| GroOT-MOT17 appearance (held out) | 24,1 | 29,4 | 27,6 | 25,9 |
| GroOT-MOT17 action only (held out) | 1,5 | 2,9 | 2,4 | 1,5 |
| RSTPReid test | 33,5 | 54,4 | 55,6 | 54,3 |
| TVPReid PRID test | 34,5 | 58,1 | 60,9 | 59,5 |
| TVPReid iLIDS test | 19,3 | 34,7 | 43,3 | 40,0 |

Rendimiento de las variantes del codificador de imagen respecto al FP32 (medido en ONNX Runtime):

| Codificador de imagen | Tamano (MB) | Campus Rank-1 | GroOT combined Rank-1 | T4 ms/frame | CPU ms/frame |
|---|---:|---:|---:|---:|---:|
| FP32 (referencia, no incluido en el repo) | 360 | 82,9 | 32,0 | 11,5 | 233 |
| `vision_int8_ptq.onnx` | 94 | 82,2 | 33,1 | 13,2 | 168 |
| `vision_int4_ptq.onnx` | 53 | 79,8 | 31,7 | 13,8 | 227 |

Notas del autor: la cuantizacion INT8 acelera la inferencia en CPU pero en T4 ahorra memoria sin acelerar de forma significativa. El conjunto Campus tiene 129 consultas, por lo que cada consulta vale 0,78 puntos y diferencias de pocos puntos son ruido. Los resultados de GroOT usan las captions originales; el autor anuncia una version corregida que cambiara esas filas.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador de imagen FP32 ocupa 360 MB, y el INT8 en ONNX 94 MB; sumando el codificador de texto, la huella de memoria es inferior a 1 GB.
- GPU recomendadas: Tesla T4 (11,5 ms/frame en FP32, 13,2 ms/frame en INT8), y por extension cualquier GPU con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: si, tanto en graficas de gama baja como en RTX 3060/4090, aunque el modelo es pequeno y no las aprovecha intensamente.
- Opciones de despliegue: `open_clip` con PyTorch para el modelo completo; ONNX Runtime para los codificadores de imagen cuantizados; no hay soporte nativo declarado para vLLM, llama.cpp ni Ollama, al no ser un LLM.
- Latencia y throughput: 11,5 ms/fotograma en T4 (FP32), 13,2 ms/fotograma en T4 (INT8 ONNX), 168 ms/fotograma en CPU (INT8). No se reporta throughput agregado por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rank-1 destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bassatbassat/pe-core-b16-appearance-action` | No disponible (codificador de imagen 360 MB) | No aplica | RSTPReid 54,4; TVPReid PRID 58,1 | Apache-2.0 | Hugging Face |
| `timm/PE-Core-B-16` (base sin ajustar) | No disponible | No aplica | RSTPReid 33,5; TVPReid PRID 34,5 | No disponible | Hugging Face |
| Otros modelos de recuperacion de personas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos de re-identificacion o recuperacion texto-persona (como CLIP-ReID o modelos de la familia RDE) no figura en la informacion proporcionada; el unico punto de comparacion documentado es el propio modelo base `timm/PE-Core-B-16`, que el ajuste supera en todas las metricas reportadas salvo en GroOT action only, donde la mejora es minima (1,5 a 2,9).

## Limitaciones y advertencias

- Uso solo para investigacion segun el autor: los pesos heredan la licencia Apache-2.0, pero los datasets de entrenamiento se publicaron con fines de investigacion y sus terminos deben revisarse antes de cualquier otro uso.
- Las consultas basadas solo en acciones fallan casi siempre: en GroOT-MOT17 action only el Rank-1 es de 2,9, lo que indica que el entrenamiento se apoya mayoritariamente en apariencia.
- Riesgo de sesgo y privacidad: la tecnologia puede emplearse para vigilancia; el autor solo contempla su uso en contextos legales, con personas informadas y sin identificar o seguir a nadie sin consentimiento.
- Las diferencias de pocos puntos en Campus CCTV deben interpretarse con cautela por el reducido numero de consultas (129).
- Los resultados de GroOT pueden cambiar cuando se publique la version corregida de las captions.
- No hay informacion sobre idiomas soportados, por lo que no se puede asumir un rendimiento multilingue.
- Es un modelo de recuperacion y ranking, no un generador: no produce explicaciones ni texto, y sus salidas son puntuaciones de similitud coseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-appearance-action
- Modelo base `timm/PE-Core-B-16`: https://huggingface.co/timm/PE-Core-B-16
- Paper o repositorio de open_clip: no disponible en la informacion proporcionada
- Documentacion de datasets (BenSMOT, HC-STVG, RSTPReid, TVPReid): no disponible en la informacion proporcionada
