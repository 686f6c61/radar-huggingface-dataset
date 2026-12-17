# harshini8283/visual-anomaly-reasoner-qwen3.5-9b-lora

## Resumen

Visual Anomaly Reasoner es un adaptador LoRA sobre el modelo vision-lenguaje Qwen3.5-9B, desarrollado por harshini8283 y entrenado con la plataforma Adaption AI. Su objetivo es la inspeccion visual de calidad industrial: clasificar productos como normales o anomalos, identificar el tipo de defecto, localizar la region afectada mediante bounding boxes normalizadas y generar informes estructurados de inspeccion. A diferencia de un clasificador convencional que solo devuelve una etiqueta, este modelo produce una salida en texto con veredicto, categoria, tipo de defecto, area afectada y resumen en lenguaje natural.

El adaptador se entrena con supervised fine-tuning sobre el dataset VisA (12 categorias de producto) y congela el encoder visual, ajustando unicamente capas de proyeccion del modelo de lenguaje mediante LoRA (rank 16, alpha 32, unos 29,1 millones de parametros entrenables y 116 MB de pesos). El repo pesa 0,1 GB y se distribuye en formato PEFT/safetensors.

Es relevante porque propone un enfoque interpretable para la inspeccion automatizada en fabricacion, donde la trazabilidad del defecto importa tanto como la deteccion. No obstante, se trata de un adaptador experimental con evaluacion limitada (48 imagenes) y sin licencia declarada, por lo que su uso en produccion requiere validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (Qwen3.5-9B) con adaptador LoRA sobre capas de proyeccion del modelo de lenguaje; encoder visual congelado |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; adaptador LoRA con aproximadamente 29,1 millones de parametros entrenables) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3.5-9B) |
| Tamano del repo | 0,1 GB (adaptador de aproximadamente 116 MB) |
| Pipeline | image-text-to-text |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B como backbone vision-lenguaje. El encoder visual permanece congelado y el ajuste se aplica mediante LoRA sobre capas de proyeccion seleccionadas del modelo de lenguaje, con rank 16, alpha 32 y dropout 0,05. Se realizaron 3 epocas de supervised fine-tuning sobre 1.304 muestras de entrenamiento (de un conjunto preparado de 1.320), con un conjunto de validacion de 120 muestras y un subconjunto de evaluacion de 48 imagenes; el split oficial de test de VisA (4.328 muestras) se mantuvo intacto. La perdida final de entrenamiento fue de 0,0916.

Los datos provienen del dataset VisA (Visual Anomaly), con 12 categorias de producto y anotaciones que incluyen clasificacion de defectos, tipos de defecto, bounding boxes derivadas de mascaras, regiones afectadas y porcentajes de area. Se comprobo que no hubiera solapamiento exacto de imagenes entre entrenamiento y validacion para reducir fuga de datos. El flujo de trabajo empleo Adaption AI (Adaptive Data para preparar muestras multimodales, AutoScientist para el fine-tuning supervisado y Visualize para analisis exploratorio del dataset).

## Capacidades

- Clasificacion de productos como normales o anomalos.
- Identificacion de tipos de defecto especificos del dominio industrial.
- Localizacion espacial de defectos mediante bounding boxes normalizadas en el rango 0-1000 con formato [xmin, ymin, xmax, ymax] y origen en la esquina superior izquierda.
- Estimacion del area afectada como porcentaje.
- Generacion de informes estructurados de inspeccion con campos Verdict, Object Category, Defect Types, Affected Area, Defect Regions, Bounding Boxes y Summary.
- Generacion de resumenes de inspeccion en lenguaje natural.
- Capacidad multimodal imagen-texto a texto (image-text-to-text).
- Soporte conversacional basico segun los tags del modelo.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Inspeccion de calidad en linea de produccion: el modelo recibe una imagen de un producto y devuelve un informe estructurado con veredicto, tipo de defecto y region afectada, integrable en un sistema de control de calidad que registre y audite cada lote.
- Clasificacion automatica de piezas defectuosas: permite separar productos normales de anomalos en categorias como macaroni1, con un recall del 70,83% en la evaluacion realizada, util como primera etapa de filtrado antes de revision humana.
- Localizacion de defectos para trazabilidad: las bounding boxes normalizadas permiten senalar en la imagen la zona del defecto, facilitando el registro documental y la revision por operarios.
- Generacion de informes de inspeccion auditables: la salida estructurada con campos fijos (veredicto, categoria, tipo de defecto, area, regiones) se puede almacenar en bases de datos o sistemas MES para cumplimiento normativo.
- Asistencia a operarios de planta: el resumen en lenguaje natural del defecto detectado sirve como apoyo en la toma de decisiones, especialmente cuando el operario necesita contexto rapido sobre la anomalia.
- Prototipado de sistemas de vision para nuevas categorias industriales: al ser un adaptador LoRA ligero (116 MB) sobre Qwen3.5-9B, es viable reentrenar o ajustar el adaptador para nuevas categorias de producto con conjuntos de datos pequenos.
- Analisis exploratorio de datasets de anomalias: los informes generados permiten revisar y comparar anotaciones de defectos en conjuntos como VisA.

## Benchmarks y rendimiento

Evaluacion comparativa sobre un subconjunto equilibrado de 48 imagenes de VisA (12 categorias, 24 normales y 24 anomalas), con el modelo base Qwen3.5-9B como referencia:

| Metrica | Baseline (Qwen3.5-9B) | Fine-tuned (Visual Anomaly Reasoner) |
|---|---:|---:|
| Accuracy | 81,25% | 83,33% |
| Precision | 100% | 94,44% |
| Recall | 62,50% | 70,83% |
| F1-score | 76,92% | 80,95% |
| Schema compliance | 0% | 100% |
| Defect-type exact match | 0% | 29,17% |
| Mean bounding box IoU | 0,274 | 0,205 |
| Mean inference latency | 66,96 s | 73,65 s |

El fine-tuning mejora el recall de deteccion de anomalias, el F1-score, la identificacion del tipo de defecto y la consistencia del informe estructurado, pero reduce la precision (de 100% a 94,44%) y el IoU medio de las bounding boxes (de 0,274 a 0,205). La latencia media de inferencia es de 73,65 s por muestra, lo que limita el uso en tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador LoRA sobre Qwen3.5-9B, los requisitos son los del modelo base (aproximadamente 18-20 GB en FP16/BF16, o menos con cuantizacion de 8 o 4 bits, aunque no se documentan cuantizaciones probadas).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, se requeririan GPU con al menos 24 GB de VRAM en precision completa (A100, H100, RTX 4090) o configuraciones con cuantizacion para GPUs de menor capacidad.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB seria necesario cuantizar, sin datos confirmados.
- Opciones de despliegue: no disponible. El adaptador es compatible con la libreria PEFT y requiere cargar el modelo base Qwen/Qwen3.5-9B; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: latencia media de inferencia de 73,65 s por muestra segun la evaluacion del autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La unica referencia cuantitativa es el modelo base sin ajustar, Qwen3.5-9B, incluido en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Rendimiento (F1 en VisA subset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visual Anomaly Reasoner (LoRA sobre Qwen3.5-9B) | Base 9B + adaptador de 29,1M entrenables | No disponible | 80,95% | No disponible | Hugging Face (repo PEFT) |
| Qwen3.5-9B (baseline) | 9B | No disponible | 76,92% | No disponible | Hugging Face (Qwen/Qwen3.5-9B) |

## Limitaciones y advertencias

- Evaluacion muy limitada: los resultados provienen de un subconjunto de 48 imagenes; no hay evaluacion completa sobre el split oficial de test de VisA (4.328 muestras).
- El IoU medio de las bounding boxes empeora tras el fine-tuning (0,205 frente a 0,274 del baseline), lo que indica localizacion espacial poco fiable.
- El defect-type exact match es solo del 29,17%, por lo que la identificacion del tipo de defecto es debil.
- La precision cae del 100% al 94,44% tras el ajuste, con mas falsos positivos.
- La latencia media de 73,65 s por imagen es incompatible con inspeccion en tiempo real sin optimizacion.
- El ejemplo de salida de la model card indica que la bounding box y el area predichas no han sido verificadas de forma independiente contra las anotaciones reales.
- Solo soporta ingles.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial.
- El modelo es un adaptador LoRA y requiere cargar el modelo base Qwen3.5-9B; no es un modelo autonomo.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo generativo de lenguaje puede producir descripciones no fundamentadas en la imagen.
- El repo tiene 0 descargas y 1 like, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/harshini8283/visual-anomaly-reasoner-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
