# namuguru/namu-1b

## Resumen

Namu-1b es un modelo de lenguaje de aproximadamente 1.010 millones de parametros (1.009.659.904 exactamente, segun los pesos en safetensors) desarrollado por el usuario namuguru. Se distribuye como un checkpoint de preentrenamiento publicado en Hugging Face, con la particularidad de que el repositorio incluye artefactos de TensorBoard y multiples checkpoints intermedios, lo que lo orienta mas a la investigacion sobre dinamica de entrenamiento que al uso directo en produccion. La arquitectura declarada es del tipo Llama, con pesos en formato safetensors.

El modelo se entrena sobre el dataset `namuguru/canopy` y esta etiquetado unicamente para ingles. Su relevancia es limitada fuera del ambito de estudio de curvas de aprendizaje y comportamiento de checkpoints: no hay pipeline declarado, no se publican resultados de benchmarks y el acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa aproximadamente 4 TB, coherente con la acumulacion de checkpoints y logs de entrenamiento.

No se dispone de informacion sobre la longitud de contexto, el numero de tokens de entrenamiento ni el proceso de alineacion (RLHF/DPO). Cualquier evaluacion practica del modelo requerira descargarlo y ejecutar pruebas propias una vez concedido el acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tags) |
| Parametros totales | 1.009.659.904 (~1,01 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF declarado) |
| Idiomas soportados | ingles (en) |
| Licencia | other (condiciones no detalladas; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta `llama`, que indica una arquitectura transformer decoder-only con atencion causal, previsiblemente con normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios posicionales, si sigue la convencion de la familia Llama. No se confirma ningun detalle adicional: ni numero de capas, ni dimension oculta, ni numero de cabezas de atencion, ni vocabulario.

El modelo se presenta como un experimento de preentrenamiento (`pretraining`, `training-dynamics`, `checkpoints`) sobre el dataset `namuguru/canopy`. El repositorio incluye registros de TensorBoard y checkpoints intermedios, lo que sugiere que el interes principal es documentar la evolucion del entrenamiento mas que ofrecer un modelo final pulido. No hay evidencia de fases de instruccion, RLHF o DPO, ni datos sobre el volumen o composicion del corpus de entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo base de preentrenamiento.
- Continuacion de texto y modelado de lenguaje puro; no se declara ajuste por instrucciones.
- Capacidad de razonamiento y codigo: no verificada ni documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el repositorio incluye logs de TensorBoard y checkpoints intermedios, lo que permite estudiar curvas de perdida, estabilidad y evolucion de representaciones a lo largo del preentrenamiento.
- Experimentos de scaling a pequena escala: con ~1 B de parametros, sirve como punto de comparacion frente a modelos de tamano similar en estudios academicos de eficiencia.
- Analisis de checkpoints intermedios: los multiples puntos de guardado permiten evaluar como emergen capacidades concretas durante el entrenamiento.
- Fine-tuning academico: al ser un modelo base en ingles, puede ajustarse con datasets propios para tareas de clasificacion o generacion en entornos de laboratorio.
- Reproducibilidad de pipelines: el dataset `canopy` y los artefactos publicados permiten replicar parcialmente el proceso de entrenamiento.
- Docencia: util como ejemplo practico de publicacion de checkpoints y gestion de repositorios grandes (4 TB) en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2 GB solo para pesos (1,01 B parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 4 GB para pesos.
- VRAM estimada en int8: aproximadamente 1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento o fine-tuning se recomienda A100 o H100 por comodidad, aunque no es imprescindible.
- Cabe en GPU consumer: si, con amplio margen en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers con PyTorch como via principal; llama.cpp u Ollama requeririan conversion a GGUF, no publicada. vLLM y TGI son viables si el checkpoint es compatible con la arquitectura Llama estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-1b | ~1,01 B | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | ~1,1 B | 2048 tokens | Apache 2.0 | Abierto |
| Llama 3.2 1B | ~1,24 B | 128k tokens | Llama 3.2 Community License | Abierto con condiciones |
| Qwen2.5-1.5B | ~1,54 B | 32k tokens | Apache 2.0 (mayoria de variantes) | Abierto |

La comparativa se basa en caracteristicas publicas de modelos de tamano equivalente; no hay datos de rendimiento de namu-1b que permitan contrastar calidad.

## Limitaciones y advertencias

- Modelo base sin alineacion: no se documenta instruccion, RLHF ni DPO, por lo que puede generar contenido incoherente o inapropiado.
- Riesgo de alucinacion elevado, propio de un modelo de ~1 B sin ajuste y con datos de entrenamiento no verificados.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas es impredecible.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Licencia "other" con acceso gated: es imprescindible revisar las condiciones antes de cualquier uso comercial; no se garantiza permiso de explotacion.
- Repositorio de 4 TB con multiples checkpoints: la descarga completa es costosa en almacenamiento y ancho de banda; conviene descargar solo los ficheros necesarios.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas establecidas.
- Fecha de creacion futura (2026) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
