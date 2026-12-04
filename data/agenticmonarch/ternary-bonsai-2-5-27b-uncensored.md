# AgenticMonarch/Ternary-Bonsai-2.5-27B-Uncensored

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored es una variante "decensored" (abliterated) del modelo Ternary Bonsai 27B, publicada por el usuario AgenticMonarch sobre la base de un modelo original de PrismML. El modelo base es un transformer de 27.356.728.560 parametros (unos 27.4 mil millones) entrenado originalmente en formato ternario empaquetado, del que esta publicacion ofrece una version descomprimida en safetensors FP16 para poder ejecutarse con herramientas estandar de Hugging Face que aun no soportan el formato ternario empaquetado.

La modificacion principal es una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada con Heretic v2.1.0 entre las capas 6 y 64, que elimina los comportamientos de rechazo del modelo original. Segun la model card, los rechazos pasan de 99/100 en el modelo original a 2/100 en esta version, con una divergencia KL de 0.1093 respecto al original.

Es relevante ahora porque el ecosistema de modelos de muy baja precision (ternarios, 1-2 bits) esta empezando a producirse, pero las herramientas upstream (llama.cpp, MLX) aun no soportan los kernels empaquetados; esta publicacion actua como puente temporal. Sin embargo, el propio autor advierte que la version empaquetada es la recomendada: 7.2 GB desplegados frente a 54 GB, reteniendo el 95% de la inteligencia del FP16 y alcanzando 26 tok/s en un M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family qwen3_5 segun tags), atencion hibrida con kernels ternarios de 2 bits en el modelo original |
| Parametros totales | 27.356.728.560 (~27.4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (esta publicacion); el modelo original soporta ternario empaquetado (2-bit) y variante 1-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, descomprimido) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 27.4 mil millones de parametros con atencion hibrida, disenado para ejecutarse en formato ternario empaquetado (2 bits por peso) mediante kernels especificos implementados en forks de MLX, mlx-swift y llama.cpp del proyecto PrismML. Esta publicacion concreta es una expansion a FP16 del modelo ternario original, por lo que conserva la topologia de la red pero pierde las ventajas de compresion y velocidad del formato empaquetado.

Sobre el entrenamiento original no se proporciona informacion en la model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta version es la aplicacion de Arbitrary-Rank Ablation (ARA) mediante Heretic v2.1.0, con los parametros start_layer_index=6, end_layer_index=64, preserve_good_behavior_weight=0.0920, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9980 y neighbor_count=10. Esta tecnica modifica los pesos de las capas indicadas para suprimir las respuestas de rechazo, manteniendo (segun el autor) el comportamiento general medido por la divergencia KL.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica un ajuste orientado a dialogo multi-turno.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen 3.5 de 27B; no se aportan detalles especificos en la informacion disponible.
- Modo sin censura: la ablacion elimina practicamente todos los rechazos (2/100 segun la model card), lo que permite respuestas a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el tag qwen3_5 sugiere la familia base, pero no se confirma ninguna capacidad multimodal.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo original frente a esta variante abliterated permite estudiar como la ablacion de rangos afecta a la distribucion de respuestas y a la divergencia KL (0.1093 en este caso), en entornos controlados de laboratorio.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaria; el modelo esta disenado explicitamente para no rechazar estas peticiones.
- Prototipado rapido en Hugging Face: al estar en safetensors FP16 estandar, se puede cargar con transformers y herramientas convencionales sin necesidad de kernels ternarios, lo que facilita pruebas iniciales antes de migrar a la version empaquetada.
- Evaluacion de robustez de pipelines: usar esta variante como caso extremo para probar sistemas de moderacion, filtros de contenido y clasificadores de seguridad en produccion.
- Experimentos de destilacion o merging: el formato FP16 descomprimido permite aplicar tecnicas de merge de pesos o fine-tuning con frameworks que no soportan pesos ternarios.
- Docencia y divulgacion: ilustrar en talleres el funcionamiento de la ablacion de rechazos y el impacto de la cuantizacion extrema en modelos de 27B.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (sobre 100) | 2/100 | 99/100 |
| Divergencia KL | 0.1093 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye las metricas de rechazo y divergencia KL de la ablacion, ademas de datos de rendimiento del modelo empaquetado (7.2 GB desplegados, 95% de la inteligencia FP16 retenida, 26 tok/s en M5 Pro), que no aplican a esta version descomprimida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 54.7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 60-70 GB en funcion de la longitud de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 24 GB con tensor parallelism, 2x L40S 48 GB).
- GPU de consumo: no cabe en una sola GPU consumer de 24 GB en FP16; seria necesario cuantizar a 8 o 4 bits con herramientas externas (no se proporcionan pesos GGUF para esta variante).
- Opciones de despliegue: transformers con safetensors, vLLM o TGI en configuracion multi-GPU. Para el formato ternario original se usan los forks de MLX y llama.cpp de PrismML, pero esta version FP16 no se beneficia de esos kernels.
- Latencia y throughput: no disponibles para esta variante. Como referencia, el modelo empaquetado alcanza 26 tok/s en un M5 Pro; la version FP16 sera sustancialmente mas lenta y con mayor huella de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored (esta ficha) | ~27.4 B | no disponible | safetensors FP16 | Apache 2.0 | Abliterated, 54.7 GB en disco |
| Ternary-Bonsai-27B-mlx-2bit (PrismML) | ~27 B | no disponible | MLX ternario | no disponible en la informacion | 7.2 GB desplegados, 26 tok/s en M5 Pro, sin ablacion |
| Ternary-Bonsai-27B-gguf (PrismML) | ~27 B | no disponible | GGUF Q2_0_g128 | no disponible en la informacion | Para llama.cpp en CUDA, Metal y CPU |
| Bonsai-27B-mlx-1bit (PrismML) | ~27 B | no disponible | MLX 1-bit | no disponible en la informacion | ~3.9 GB, cabe en iPhone 17 Pro Max |

## Limitaciones y advertencias

- La ablacion elimina los rechazos de forma casi total (2/100), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La divergencia KL de 0.1093 respecto al original indica que la ablacion altera la distribucion de salida de forma medible; puede degradar sutilmente capacidades como razonamiento o coherencia, aunque no se aportan benchmarks que lo cuantifiquen.
- Esta version FP16 descomprimida pierde las ventajas del formato ternario (tamano, velocidad, eficiencia energetica) y ocupa 54.7 GB, lo que la hace impractical para despliegues en consumer o edge.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el modelo hereda los sesgos y limitaciones del base Qwen 3.5, no documentados en la informacion disponible.
- Idiomas soportados sin especificar: el campo de idiomas esta vacio, por lo que no se garantiza un rendimiento multilingue concreto.
- Longitud de contexto desconocida: no se indica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, publicado por un usuario individual y no por el equipo original de PrismML; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgenticMonarch/Ternary-Bonsai-2.5-27B-Uncensored
- Modelo original ternario para MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-mlx-2bit
- Modelo original ternario en GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-gguf
- Variante 1-bit para movil: https://huggingface.co/prism-ml/Bonsai-27B-mlx-1bit
- Heretic (herramienta de ablacion): https://heretic-project.org
- Fork de MLX de PrismML: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift de PrismML: https://github.com/PrismML-Eng/mlx-swift
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
