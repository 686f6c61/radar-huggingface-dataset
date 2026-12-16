# LiamCarter/Qwen2.5-7B-SliceGPT-50pct-20261214

## Resumen

Qwen2.5-7B-SliceGPT-50pct-20261214 es una variante podada estructuralmente del modelo Qwen2.5-7B de Alibaba, publicada por el usuario LiamCarter en Hugging Face. La poda se ha realizado con la tecnica SliceGPT aplicada a un ratio nominal del 50%, lo que reduce el flujo residual y las dimensiones internas del transformer mediante proyecciones aprendidas que sustituyen a las dimensiones eliminadas. El resultado es un checkpoint de 4.297.259.008 parametros (frente a los aproximadamente 7.600 millones del modelo original) almacenado en safetensors fragmentados, con un tamano de repositorio de 8,6 GB.

El modelo conserva la arquitectura Qwen2 subyacente (transformer decoder-only con atencion por grupos de consulta y RoPE) pero no puede cargarse como un Qwen2.5-7B denso estandar: requiere el paquete SliceGPT y el adaptador `slicegpt_qwen` junto con `slicing_config.json` y los atajos de proyeccion del flujo residual. Esta pensado como linea base de investigacion para estudiar el compromiso entre reduccion de parametros y degradacion de capacidades en modelos de 7B, no como sustituto listo para produccion del modelo original.

Su relevancia actual radica en que permite comparar tecnicas de poda estructurada sobre un modelo ampliamente utilizado, con licencia Apache 2.0 y trazabilidad completa del proceso (fechas, duracion, checksums y metadatos de procedencia). No obstante, la ausencia de evaluaciones publicadas y de descargas registradas limita su uso inmediato fuera de entornos de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con poda estructural SliceGPT (flujo residual recortado con proyecciones aprendidas) |
| Parametros totales | 4.297.259.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero no se confirma para esta variante podada) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5-7B, que cubre mas de 29 idiomas, pero no se declara en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados (sharded safetensors) con `model.safetensors.index.json` y `slicing_config.json` |

## Arquitectura y entrenamiento

La arquitectura de partida es Qwen2.5-7B, un transformer decoder-only con atencion de consulta agrupada (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). Sobre esa base se ha aplicado SliceGPT, una tecnica de poda estructurada que elimina filas y columnas de las matrices de pesos (incluida la dimension del flujo residual) y compensa la perdida introduciendo proyecciones ortogonales aprendidas en los atajos residuales. El checkpoint resultante tiene 4.297.259.008 parametros, lo que corresponde a un recorte efectivo cercano al 43-44% respecto al Qwen2.5-7B original, pese a que el ratio nominal declarado sea del 50%.

El proceso de poda se ejecuto el 14 de diciembre de 2026 en horario de Pekin (UTC+08:00), con una duracion de 3838 segundos (aproximadamente 64 minutos). No se especifica en la model card que datos se usaron para calibrar SliceGPT (numero de muestras, composicion del conjunto de calibracion) ni si hubo un ajuste fino posterior a la poda. Tampoco se documenta ningun tipo de entrenamiento adicional como RLHF o DPO: la model card indica explicitamente que los pesos y la arquitectura se han modificado mediante SliceGPT, sin mencionar fases de recuperacion. El repositorio incluye `provenance.json`, `SHA256SUMS` y la licencia Apache 2.0, lo que facilita la reproducibilidad y verificacion de integridad.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-7B, aunque con posible degradacion por la poda del 50% nominal.
- Razonamiento, matematicas y generacion de codigo: capacidades presentes en el modelo original, pero sin evaluacion publicada en esta variante.
- Soporte de tool calling y function calling: heredado teoricamente del formato de chat de Qwen2.5, no verificado tras la poda.
- Capacidades multilingues: el modelo base cubre mas de 29 idiomas; esta variante no declara idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).
- Carga mediante el adaptador `slicegpt_qwen` y el paquete TransformerCompression SliceGPT; no es compatible con carga estandar como Qwen2 denso.

## Casos de uso

- Investigacion en tecnicas de poda estructurada: sirve como linea base reproducible para comparar SliceGPT al 50% frente a otros metodos (Wanda, SparseGPT, LLM-Pruner) sobre un mismo modelo base Qwen2.5-7B, gracias a los metadatos de procedencia y checksums incluidos.
- Estudio del compromiso parametros-calidad: permite medir la degradacion en tareas de razonamiento, codigo y matematicas respecto al Qwen2.5-7B original, aunque requiere ejecutar evaluaciones propias porque no hay benchmarks publicados.
- Experimentos de despliegue en entornos con memoria limitada: al reducir el checkpoint a 4,3 mil millones de parametros, puede caber en GPUs consumer con cuantizacion adicional (por ejemplo, RTX 4090 en FP16 o BF16 con margen), siempre que se instale el adaptador SliceGPT.
- Docencia y formacion en compresion de modelos: ilustra de forma practica como funciona SliceGPT y por que un checkpoint podado no es compatible con cargadores estandar, con la configuracion `slicing_config.json` y los atajos residuales como material didactico.
- Evaluacion de pipelines de compresion automatizada: el registro de tiempos (3838 segundos) y el formato de salida sirven para validar herramientas de poda en produccion de checkpoints, no para inferencia real de usuarios.
- Pruebas de integracion con el ecosistema Transformers 4.51.0: el entorno de evaluacion declarado permite verificar la compatibilidad del adaptador `slicegpt_qwen` con versiones concretas de la libreria antes de adoptar la tecnica en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 8,6 GB solo de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits (si se generara) rondaria 4,3-5 GB, y en 4 bits unos 2,5-3,5 GB, aunque no hay cuantizaciones publicadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia comoda en precision completa; RTX 4090 (24 GB) es suficiente en BF16 para el checkpoint sin cuantizar.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 12-16 GB si se aplica cuantizacion adicional, siempre que el adaptador SliceGPT sea compatible con el runtime elegido.
- Opciones de despliegue: carga mediante `slicegpt_qwen.load_slicegpt` con el paquete TransformerCompression SliceGPT y Transformers 4.51.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no existir GGUF no es desplegable directamente en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SliceGPT-50pct-20261214 | 4.297.259.008 | no disponible (base: 131.072) | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B (original) | ~7.600 millones | 131.072 tokens | benchmarks publicados por Alibaba (MMLU, HumanEval, GSM8K) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B | ~3.100 millones | 32.768 tokens (ampliable) | benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |
| Meta Llama 3.1 8B | ~8.000 millones | 128.000 tokens | benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face |

La comparativa directa con el Qwen2.5-7B original es la mas relevante: esta variante reduce parametros en torno al 43-44% pero carece de evaluaciones que cuantifiquen la perdida de calidad. Frente a Qwen2.5-3B, el modelo podado tiene mas parametros pero no ofrece la misma madurez de soporte ni cuantizaciones GGUF publicadas.

## Limitaciones y advertencias

- No es cargable como un Qwen2.5-7B denso estandar: requiere el paquete SliceGPT, el adaptador `slicegpt_qwen`, `slicing_config.json`, `model.safetensors.index.json` y todos los shards en la raiz del repositorio. Cargarlo con un pipeline convencional de Transformers producira errores o resultados incorrectos.
- Dependencias externas no empaquetadas: el adaptador `slicegpt_qwen` y TransformerCompression SliceGPT son dependencias externas, lo que anade friccion y riesgo de incompatibilidad con versiones futuras de Transformers.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multilingues para esta variante, por lo que se desconoce la magnitud real de la degradacion causada por la poda.
- Riesgo de alucinacion incrementado: la poda estructural al 50% nominal suele degradar el razonamiento y la fidelidad factual; sin evaluaciones no puede acotarse el riesgo en produccion.
- Sin cuantizaciones GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita su despliegue en infraestructuras estandar.
- Idiomas soportados no declarados en esta ficha: aunque el modelo base es multilingue, no se garantiza el mantenimiento de esas capacidades tras la poda.
- Repositorio sin descargas ni likes registrados y con fecha de creacion posterior a la poda (16 de diciembre de 2026 frente a la poda del 14 de diciembre de 2026): no hay evidencia de validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluaciones y de soporte del autor desaconseja su uso en produccion sin validacion propia.
- El ratio nominal del 50% no coincide con la reduccion efectiva de parametros (~43-44%), por lo que conviene no asumir cifras de compresion basadas solo en la etiqueta del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-20261214
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio del modelo (metadatos de procedencia y checksums): https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-20261214/blob/main/provenance.json
- Paper de SliceGPT: no disponible en la informacion proporcionada
- Paquete TransformerCompression SliceGPT: no disponible en la informacion proporcionada
- Repositorio del adaptador `slicegpt_qwen`: no disponible en la informacion proporcionada
