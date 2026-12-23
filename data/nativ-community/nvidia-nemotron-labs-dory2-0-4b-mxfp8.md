# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp8

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B en formato MXFP8 es una conversion a MLX, publicada por la comunidad nativ-community, del checkpoint BF16 original de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`). El modelo esta disenado para generacion de texto en ingles sobre Apple Silicon (Macs con chip M), con un total de 4.120 millones de parametros y un formato de pesos MXFP8 con tamano de grupo 32 (cuantizacion solo de pesos en 8 bits). Su arquitectura combina Gated DeltaProduct, atencion de query agrupada (GQA) y activacion ReLU al cuadrado, con 24 capas compartidas que pueden ejecutarse entre una y cuatro veces por token mediante un controlador de bucle.

La caracteristica diferencial es esa recurrencia configurable: el mismo conjunto de 24 capas se itera N veces por token (por defecto 4), de modo que reducir `n_recurrent_loops` a 1 acelera la inferencia a costa de capacidad de computo. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, aunque la conversion solo se ha verificado con prompts cortos. Es relevante ahora porque demuestra una via practica de ejecutar modelos de razonamiento y codigo de NVIDIA en hardware de consumo de Apple sin GPU dedicada, usando cuantizacion MXFP8 y la libreria MLX-VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con atencion de query agrupada (GQA) y ReLU al cuadrado; 24 capas compartidas con bucle recurrente configurable (1 a 4 pasadas por token, 4 por defecto) |
| Parametros totales | 4,12 mil millones (4.120 millones) |
| Parametros activos | no disponible (no es un modelo MoE; la recurrencia no cambia el numero de parametros activos) |
| Longitud de contexto | hasta 262.144 tokens segun NVIDIA; verificado localmente solo con prompts cortos |
| Tipos de cuantizacion | MXFP8, tamano de grupo 32; cuantizacion solo de pesos en 8 bits |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 para el modelo original; la implementacion MLX se distribuye bajo licencia MIT |
| Formato de pesos | safetensors (MXFP8), libreria MLX / MLX-VLM; 4,643 GB en ficheros de pesos |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (relacion: quantized) |
| Tamano del repositorio | 4,7 GB |
| Libreria / pipeline | mlx / text-generation |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura es un modelo hibrido no estandar: emplea Gated DeltaProduct como mecanismo de estado recurrente, atencion de query agrupada (GQA) y activacion ReLU al cuadrado en las capas feed-forward. El bloque central consta de 24 capas compartidas que se ejecutan de una a cuatro veces por token; el controlador de bucle decide cuantas pasadas aplicar, y el valor por defecto es 4. La cuantizacion MXFP8 (grupo 32) se aplica solo a los pesos de embeddings de tokens, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward. Se mantienen en BF16 original el controlador de bucle y los adaptadores, las proyecciones de actualizacion de estado, el decaimiento GDP y las compuertas (`a_proj`, `b_proj`, `z_proj`), las convoluciones, los sesgos y los pesos de normalizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card de la conversion tampoco detalla innovaciones de decodificacion especulativa: de hecho, indica que el reparto de KV del ultimo bucle y la decodificacion auto-especulativa no estan disponibles en esta implementacion MLX. El checkpoint incluye un fichero `dory2.py` que debe revisarse antes de habilitar `trust_remote_code`; las versiones probadas son `mlx-vlm==0.8.6`, `mlx==0.33.0` y `transformers==5.27.1`. La conversion se genero directamente desde el checkpoint BF16 de NVIDIA y paso comprobaciones de carga estricta, inferencia con prompt completo y con cache para uno a cuatro bucles, ademas de prompts cortos de geografia y aritmetica en modo greedy con uno y cuatro bucles.

## Capacidades

- Generacion de texto en ingles: respuestas conversacionales y de preguntas y respuestas.
- Razonamiento: modo de pensamiento activable con `enable_thinking=True` en la plantilla de chat (etiquetas think), pensado para tareas que requieren mayor presupuesto de tokens.
- Generacion de codigo: la model card lo presenta como uso valido junto con razonamiento y respuesta a preguntas.
- Matematicas basicas: verificada con prompts cortos de aritmetica en modo greedy.
- Control de computo por token: el numero de pasadas del bucle recurrente (1 a 4) permite intercambiar velocidad y capacidad de computo.
- Conversacional multi-turno mediante `apply_chat_template` con roles de usuario y asistente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles; el modelo es de texto y MLX-VLM puede registrar un aviso de procesador de imagen opcional no soportado.

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot de preguntas y respuestas en ingles completamente en local sobre Apple Silicon con MLX-VLM, sin GPU dedicada ni conexion a la nube, aprovechando el formato MXFP8 de 4,643 GB de pesos.
- Razonamiento con presupuesto de tokens ajustable: activar `enable_thinking=True` y aumentar el limite de tokens para problemas que requieren cadenas de razonamiento, y desactivarlo para respuestas rapidas de una sola pasada.
- Generacion de codigo en un IDE o CLI local: integrar el modelo mediante MLX-VLM para autocompletado y explicacion de fragmentos de codigo en ingles, con `n_recurrent_loops = 1` cuando se prioriza la latencia.
- Evaluacion rapida de arquitecturas recurrentes: usar el modelo como banco de pruebas para investigar el efecto del numero de bucles (1 frente a 4) en calidad y velocidad, ya que el controlador de bucle es configurable en tiempo de ejecucion.
- Prototipado de pipelines de texto en ingles: tareas de resumen, reescritura o clasificacion de documentos cortos en un entorno de desarrollo sobre macOS, con la ventaja de no requerir infraestructura de servidor.
- Demostraciones educativas de cuantizacion MXFP8: ilustrar como se mantienen en BF16 las proyecciones criticas (compuertas, decaimiento, normalizacion) mientras se cuantizan embeddings y matrices feed-forward, util para estudiar el impacto de la cuantizacion selectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no se evaluaron; las comprobaciones realizadas se limitan a carga estricta, inferencia con y sin cache para uno a cuatro bucles, y prompts cortos de geografia y aritmetica en modo greedy.

## Requisitos de hardware

- VRAM / memoria unificada estimada: los ficheros de pesos ocupan 4,643 GB en MXFP8; el repositorio completo son 4,7 GB. La memoria total necesaria depende ademas de las cachés de atencion y estado recurrente, que no se cuantifican, y del contexto usado, no disponible como cifra concreta.
- GPU recomendadas: el modelo esta pensado para Apple Silicon mediante MLX; no se indica soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversion.
- Cabe en hardware de consumo: si, en Macs con chip de la familia M que dispongan de al menos ~5 GB libres de memoria unificada para los pesos, mas el margen de contexto y estados.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y transformers 5.27.1, con `trust_remote_code=True` tras revisar `dory2.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles como cifras. La model card indica que `n_recurrent_loops = 1` ofrece una pasada mas rapida que el valor por defecto de 4, y que debe usarse una cache nueva al cambiar el numero de bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B MXFP8 (esta ficha) | 4,12 mil millones | hasta 262.144 tokens segun NVIDIA (no verificado en contexto largo) | Gated DeltaProduct + GQA + ReLU al cuadrado, 24 capas con bucle 1-4 | OpenMDW 1.1 (modelo) y MIT (implementacion MLX) | Hugging Face, formato MLX/MXFP8 para Apple Silicon |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (original) | 4,12 mil millones | hasta 262.144 tokens segun NVIDIA | Identica, en BF16 sin cuantizar | OpenMDW 1.1 | Hugging Face, checkpoint BF16 |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la version cuantizada frente a su checkpoint base BF16.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de benchmarks; las unicas comprobaciones son prompts cortos de geografia y aritmetica.
- La ventana de 262.144 tokens es una especificacion de NVIDIA que no se ha verificado en la conversion; la model card advierte que la precision en contexto largo no se evaluo.
- Requiere `trust_remote_code=True` para importar `dory2.py`, lo que implica ejecutar codigo incluido en el repositorio; debe revisarse antes de habilitarlo.
- MLX-VLM 0.8.6 puede registrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.
- Esta implementacion mantiene estados de atencion y recurrentes separados para cada bucle; no dispone de reparto de KV del ultimo bucle ni de decodificacion auto-especulativa.
- Al cambiar `n_recurrent_loops` debe usarse una cache nueva; reutilizar la cache con otro numero de bucles puede dar resultados incorrectos.
- Licencia OpenMDW 1.1 para el modelo original: deben revisarse sus terminos antes de uso comercial; la implementacion MLX es MIT.
- El recuento de parametros de Hugging Face figura como no verificado; el dato de 4,12 mil millones proviene de la model card.
- Conversion comunitaria (nativ-community) con 0 descargas y 0 likes en el momento de la consulta; no es un artefacto oficial de NVIDIA.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp8
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint base usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Pagina del proyecto Nativ: https://runnativ.ai/
- Licencia OpenMDW 1.1: fichero LICENSE del repositorio
- Licencia MIT de la implementacion MLX: fichero LICENSE-MLX del repositorio
