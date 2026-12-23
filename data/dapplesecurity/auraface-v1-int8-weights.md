# dapplesecurity/auraface-v1-int8-weights

## Resumen

AuraFace-v1-int8-weights es una versión cuantizada a int8 de los pesos del modelo de reconocimiento facial `glintr100.onnx` de fal/AuraFace-v1, publicada por Dapple Security Inc. bajo el identificador `dapplesecurity/auraface-v1-int8-weights`. No es un modelo de lenguaje, sino un modelo de visión por computador especializado en extracción de embeddings faciales mediante una arquitectura ArcFace, exportado en formato ONNX (opset 13) y distribuido con licencia Apache-2.0.

La modificación consiste en almacenar cada peso de las capas Conv y Gemm como int8, con cuantización simétrica por canal de salida (zero point 0) y un nodo `DequantizeLinear` previo al cálculo, que permanece en fp32. El resto del grafo no se altera. El objetivo es reducir el tamaño del artefacto (el repositorio ocupa aproximadamente 0,1 GB) manteniendo la semántica numérica del modelo original, lo que facilita su despliegue en entornos con restricciones de memoria o ancho de banda.

Su relevancia es acotada pero práctica: permite integrar un reconocimiento facial ArcFace en pipelines ONNX Runtime con menor huella de almacenamiento, con reproducibilidad verificable mediante hashes SHA-256 del fichero base y del fichero generado. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ArcFace (red convolucional de reconocimiento facial, exportada a ONNX opset 13) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos int8 simétricos por canal de salida (zero point 0) con `DequantizeLinear`; cómputo en fp32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`glintr100_w8.onnx`), opset 13 |

## Arquitectura y entrenamiento

El modelo base, `glintr100.onnx` de fal/AuraFace-v1, es un reconocimiento facial basado en ArcFace, una familia de redes convolucionales entrenadas con una función de pérdida de margen angular (additive angular margin) que busca separar embeddings de identidades distintas en una esfera hiperbólica. La información disponible no detalla el número de capas, los canales por bloque, el dataset de entrenamiento ni el número de identidades utilizadas; tampoco se indica si hubo aumentos de datos o fases de refinamiento.

La versión publicada por Dapple Security no reentrena el modelo: aplica una cuantización post-entrenamiento de solo pesos. Cada tensor de peso de las capas Conv y Gemm se convierte a int8 de forma simétrica por canal de salida, con punto cero 0, y se inserta un nodo `DequantizeLinear` que devuelve el tensor a fp32 antes de la operación. El cómputo, por tanto, sigue siendo fp32 y no se beneficia de kernels int8 acelerados; la ganancia es de tamaño en disco y en memoria de pesos. El proceso de construcción está fijado con un entorno Python concreto y `PYTHONHASHSEED=0`, y el script rechaza cualquier fichero base cuyo SHA-256 no coincida con `a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60`, pudiendo además borrar la salida si el hash esperado no se cumple.

## Capacidades

- Extracción de embeddings faciales para reconocimiento y verificación de identidad (comparación 1:1) e identificación (búsqueda 1:N).
- Generación de vectores de características a partir de imágenes de rostros alineados, aptos para indexación en bases vectoriales.
- Ejecución en ONNX Runtime y otros motores compatibles con ONNX opset 13.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multimodales más allá del procesamiento de imagen facial.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües ni modo de razonamiento extendido.
- La cuantización reduce el tamaño de los pesos, pero no acelera el cómputo al mantenerse en fp32.

## Casos de uso

- Verificación de identidad en control de accesos: el modelo genera un embedding del rostro capturado y se compara por similitud coseno con el embedding registrado del usuario; la reducción a int8 disminuye el tamaño del artefacto desplegado en dispositivos de borde.
- Deduplicación de rostros en bases de imágenes: se extraen embeddings de un conjunto de fotografías y se agrupan por similitud para detectar apariciones repetidas de la misma persona.
- Moderación de contenido en plataformas: comparación de rostros de usuarios contra listas de identidades bloqueadas mediante búsqueda 1:N en un índice vectorial.
- Kioscos de autenticación sin contacto en comercios o edificios: inferencia local con ONNX Runtime en CPU, donde el menor tamaño de pesos facilita la distribución del binario.
- Anonimización de vídeo: detección y seguimiento de rostros para aplicar desenfoque selectivo en grabaciones antes de su publicación.
- Análisis forense y peritaje de imágenes: extracción de embeddings para cotejar rostros entre fuentes y documentar coincidencias con métricas de similitud.
- Integración en pipelines de visión existentes: sustitución directa del fichero `glintr100.onnx` original por `glintr100_w8.onnx` sin cambios en el código de preprocesado, ya que el grafo mantiene la misma interfaz de entrada y salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, por lo que el peso en memoria es del orden de decenas o cientos de megabytes según el número real de parámetros, no indicado.
- GPU recomendadas: no disponible. Al ser un modelo ONNX con cómputo fp32, puede ejecutarse en cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) o en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con unos pocos cientos de megabytes libres, dado el tamaño del artefacto; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), y cualquier runtime compatible con ONNX opset 13. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dapplesecurity/auraface-v1-int8-weights | ArcFace ONNX int8 (pesos) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| fal/AuraFace-v1 (`glintr100.onnx`) | ArcFace ONNX fp32 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos ArcFace (p. ej. InsightFace) | ArcFace ONNX | no disponible | no aplica | no disponible | varía según modelo | repositorios públicos |

La única diferencia documentada frente al modelo base es la cuantización de pesos a int8 con cómputo en fp32; no se aportan métricas comparativas de precisión ni de velocidad.

## Limitaciones y advertencias

- La cuantización int8 introduce un error numérico en los pesos; no se publican evaluaciones de precisión (por ejemplo, tasas de verificación) que confirmen la degradación respecto al modelo fp32.
- El cómputo permanece en fp32, por lo que no se obtiene aceleración por kernels int8; la ventaja es únicamente de tamaño.
- Es un modelo de reconocimiento facial y puede heredar sesgos demográficos del dataset de entrenamiento del modelo base, no documentado en la información disponible.
- Riesgo de falsos positivos y negativos en verificación e identificación; no se proporcionan umbrales recomendados ni curvas ROC.
- Uso comercial permitido por la licencia Apache-2.0, con obligación de conservar avisos de copyright y licencia; el modelo base también es Apache-2.0.
- El tratamiento de datos biométricos faciales está sujeto a normativas de protección de datos (RGPD en la UE); el despliegue requiere base legal y evaluación de impacto.
- No se especifican requisitos de alineación de rostros ni el formato exacto de entrada; deben obtenerse del modelo base `fal/AuraFace-v1`.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada es 2026-12-23, lo que conviene verificar antes de adoptarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dapplesecurity/auraface-v1-int8-weights
- Modelo base: https://huggingface.co/fal/AuraFace-v1
- Fichero base `glintr100.onnx` (SHA-256 `a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60`)
- Fichero generado `glintr100_w8.onnx` (SHA-256 `fc6c8e2eb8477be994fa107f678fe5e717cc2b012aeba9514afe620f1a149c6b`)
- Script de construcción: `tools/auraface-quantize/build.sh` (incluido en el repositorio)
