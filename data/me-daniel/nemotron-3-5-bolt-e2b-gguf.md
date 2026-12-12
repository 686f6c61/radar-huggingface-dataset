# Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF

## Resumen

Nemotron 3.5 Bolt E2B GGUF es una cuantización en formato GGUF del modelo multimodal NVIDIA Nemotron 3.5 Bolt E2B, publicada por el usuario Me-Daniel para su uso con llama.cpp. El modelo base, desarrollado por NVIDIA, es un modelo pequeño de razonamiento y tool calling construido sobre la arquitectura Gemma 4 E2B, con capacidad de procesamiento de imagen, texto y audio (pipeline image-text-to-text). Esta versión cuantizada busca ofrecer una calidad superior a los ficheros Q4_K_M estándar manteniendo un tamano igual o menor.

El trabajo de cuantización destaca por su enfoque selectivo: en lugar de aplicar una receta uniforme, el autor analiza qué componentes del modelo sufren más degradación al reducir bits y asigna precisiones diferenciadas. Las claves y valores de atención, las puertas y proyecciones por capa y la salida de atención reciben 8 y 6 bits, mientras que la tabla de embeddings por capa (el 51% de los pesos) se mantiene en memoria de CPU y se cuantiza de forma agresiva.

El resultado son tres ficheros (3.4 GB, 2.5 GB y 2.1 GB) que, según las mediciones del autor, se acercan más al modelo original en BF16 que los Q4_K_M convencionales, medido por divergencia KL en conjuntos de texto retenidos. El fichero de 3.4 GB ocupa un 16% menos que el Q4_K_M oficial de NVIDIA y mantiene resultados prácticamente idénticos en tareas como IFEval, GSM8K y BFCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (modelo base NVIDIA Nemotron 3.5 Bolt E2B) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (3.4 GB), Q3_K_M (2.5 GB), Q2_K (2.1 GB); componentes internos en 8, 6, 5 y 4 bits (Q5_0, Q4_K, IQ4_XS); mmproj en F16 |
| Idiomas soportados | no disponible (la model card menciona evaluación en ingles, aleman y codigo) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Bolt E2B, un transformer pequeno construido sobre la arquitectura Gemma 4 E2B, orientado a razonamiento y tool calling con soporte multimodal (imagen, texto y audio segun el fichero mmproj). Los detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion reside en el proceso de cuantizacion, no en el modelo en si. El autor aplica un analisis de sensibilidad por componente: las claves y valores de atencion (reutilizados por 20 capas posteriores), las puertas de entrada por capa y las proyecciones de salida de atencion, que suman unos 100 MB, se elevan a 8 y 6 bits porque a 4 bits degradan tanto como toda la red feed-forward. La tabla de embeddings por capa (1.8 GiB, 51% de los pesos) se mantiene en CPU y se cuantiza a 3 o 2 bits segun el fichero, con pesos de importancia calculados por columna y amortiguados por raiz cuadrada para el fichero de 2.1 GB. La matriz de importancia (imatrix) se genera a partir de texto mixto renderizado con la plantilla de chat del propio modelo y thinking activado, incluyendo conversaciones de tool calling.

## Capacidades

- Generacion de texto conversacional multi-turno en chat.
- Razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Tool calling y function calling, con evaluacion especifica en BFCL v3.
- Procesamiento de imagen y audio mediante el fichero mmproj F16 (1.0 GB).
- Razonamiento matematico (evaluado en GSM8K).
- Seguimiento de instrucciones estrictas (evaluado en IFEval).
- Capacidades multilingues parciales: la model card reporta evaluacion en ingles, aleman y codigo, aunque no se detalla la lista completa de idiomas.
- Compatible con endpoints de llama.cpp.

## Casos de uso

- Asistente conversacional local en equipos con poca memoria: el fichero de 2.5 GB cabe en Macs de 8 GB y permite mantener conversaciones multi-turno con thinking activado sin conexion a la nube.
- Agente de tool calling en produccion: el modelo mantiene un 88.8% en BFCL simple con el fichero de 3.4 GB, lo que lo hace adecuado para pipelines de automatizacion que requieren invocar funciones externas (APIs, bases de datos, sistemas de ficheros).
- Procesamiento de documentos con imagenes en dispositivos edge: combinando cualquiera de los ficheros GGUF con el mmproj F16, se puede desplegar OCR o descripcion de imagenes en telefonos o dispositivos de bajo consumo usando el fichero de 2.1 GB.
- Razonamiento matematico asistido en entornos educativos o de analisis: con un 89.9% en GSM8K, el modelo puede resolver problemas aritmeticos de varios pasos en local, util para herramientas de tutoria o validacion de calculos.
- Generacion y revision de codigo en IDE local: el fichero de 3.4 GB mantiene una divergencia KL de 0.038 en el conjunto de codigo, lo que indica que las distribuciones de tokens se mantienen cercanas al original en este dominio.
- Despliegue en CI/CD para validacion de instrucciones: con un 87.2% en IFEval, el modelo puede verificar que las salidas de otros sistemas cumplen formatos y restricciones estrictas antes de publicar.
- Prototipado rapido de asistentes multimodales en llama.cpp: la disponibilidad de tres tamanos permite iterar desde un telefono (2.1 GB) hasta un portatil (3.4 GB) sin cambiar de modelo base.

## Benchmarks y rendimiento

Resultados de tareas con decodificacion greedy y thinking activado, segun la model card:

| Tarea | Original (BF16) | Este 3.4 GB | Q4_K_M (NVIDIA), 4.1 GB |
|---|---|---|---|
| IFEval (541 prompts, strict) | 88.9% | 87.2% | 86.0% |
| GSM8K (1,319 problemas) | 90.1% | 89.9% | 88.9% |
| BFCL v3 simple (400 tool calls) | 89.5% | 88.8% | 90.0% |

Divergencia KL respecto al BF16 en texto retenido (menor es mejor, 16 ventanas de 2.048 tokens por conjunto):

| Conjunto | Este 3.4 GB | Este 2.5 GB | Este 2.1 GB | Q4_K_M (mradermacher i1), 3.4 GB | Q4_K_M (NVIDIA), 4.1 GB |
|---|---|---|---|---|---|
| Wikipedia ingles | 0.068 | 0.078 | 0.109 | 0.125 | 0.125 |
| Codigo | 0.038 | 0.042 | 0.054 | 0.065 | 0.067 |
| Wikipedia aleman | 0.082 | 0.102 | 0.172 | 0.155 | 0.153 |
| Libros | 0.085 | 0.090 | 0.133 | 0.141 | 0.143 |
| Chats de tool calling | 0.026 | 0.027 | 0.038 | 0.040 | 0.041 |
| Mismo token top que BF16 | 88-97% | 88-97% | 85-97% | 84-97% | 84-97% |

El fichero de 3.4 GB presenta una KL global de 0.57 veces la de cualquiera de los dos Q4_K_M (intervalo de confianza del 95%: 0.55-0.59). El de 2.5 GB, 0.64 veces (0.61-0.67). El de 2.1 GB, 0.92 veces (0.88-0.96), con aproximadamente 1.1 veces en aleman. En respuestas generadas por el propio modelo con thinking activado, las ratios son 0.59 en 84 prompts de chat y 0.55 en 48 prompts de tool calling para el fichero de 3.4 GB.

Con thinking desactivado, los resultados son: IFEval 83.5% y 84.3%, GSM8K 88.8% y 90.2%, BFCL 94.0% y 94.5%, frente a 82.6 / 89.5 / 94.0% y 84.3 / 90.8 / 92.0% de las referencias.

## Requisitos de hardware

- VRAM estimada: el fichero de 3.4 GB requiere aproximadamente 1.4 GiB en GPU (35 capas, mayoritariamente feed-forward, unos 100 MB de atencion y partes por capa en 8 y 6 bits, y la cabeza de salida en Q5_0); los 1.8 GiB restantes de la tabla de embeddings por capa permanecen en memoria de CPU.
- El fichero de 2.5 GB mantiene la misma parte en GPU y reduce la tabla por capa a 3 bits.
- El fichero de 2.1 GB reduce ligeramente la parte en GPU y almacena la tabla a 2 bits.
- GPU recomendadas: no especificadas en la model card; por el perfil de memoria, cualquier GPU consumer con 2 GB o mas de VRAM libre puede alojar la parte acelerada, incluyendo GTX 1650, RTX 3050, RTX 4060 o superiores. En el extremo alto, A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna, y en Macs de 8 GB (recomendado el fichero de 2.5 GB).
- Opciones de despliegue: llama.cpp (libreria nativa del modelo), Ollama (a traves de importacion de GGUF), y cualquier frontend compatible con GGUF (LM Studio, KoboldCpp, etc.). No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el fichero de 3.4 GB mantiene "el mismo tamano y velocidad" que los Q4_K_M estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E2B GGUF (este, 3.4 GB) | 4.65 B | no disponible | openmdw-1.1 | GGUF | Mejor KL que Q4_K_M estandar, 16% mas pequeno que el oficial |
| Q4_K_M (NVIDIA), 4.1 GB | 4.65 B | no disponible | openmdw-1.1 | GGUF | Cuantizacion oficial de NVIDIA, referencia de comparacion |
| Q4_K_M (mradermacher i1), 3.4 GB | 4.65 B | no disponible | openmdw-1.1 | GGUF | Cuantizacion de la comunidad, mismo tamano que este 3.4 GB |
| Nemotron 3.5 Bolt E2B BF16 (original) | 4.65 B | no disponible | openmdw-1.1 | safetensors | Modelo sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks frente a modelos de otras familias (Llama, Qwen, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; al ser un modelo pequeno (4.65 B), es probable que presente limitaciones en razonamiento complejo y conocimiento factual, aunque no se cuantifican.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion disponible; los benchmarks reportados (IFEval, GSM8K, BFCL) no miden veracidad factual.
- El fichero de 2.1 GB muestra un deterioro notable en aleman (KL 0.172 frente a 0.155 del Q4_K_M de NVIDIA), por lo que no es recomendable para cargas multilingues exigentes.
- Los ficheros de 2.5 GB y 2.1 GB no han sido validados con conjuntos de prueba congelados antes de su construccion en todos los casos: para el de 2.1 GB, el autor selecciono un hiperparametro (amortiguacion de pesos de tabla) tras ver los datos, por lo que sus resultados en tareas son las comprobaciones no ajustadas.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/ pero no se detallan las restricciones en la informacion proporcionada.
- El modelo base es de diciembre de 2026; las evaluaciones de tareas se realizaron el 9 de diciembre y pueden no reflejar versiones posteriores.
- Compatibilidad limitada a llama.cpp y ecosistema GGUF; no hay soporte documentado para vLLM, TGI o TensorRT-LLM.
- El fichero mmproj F16 (1.0 GB) es necesario para imagen y audio; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog de NVIDIA: no disponible en la informacion proporcionada
