# BombyxNetwork/Qwen3.5-2B-bombyx

## Resumen

BombyxNetwork/Qwen3.5-2B-bombyx es un ajuste derivado de Qwen/Qwen3.5-2B, un modelo de generacion de texto de aproximadamente 1.882 MB de parametros (1.881.825.088 parametros segun los metadatos del Hub) orientado a inferencia en precision reducida. El autor, BombyxNetwork, publica pesos calibrados mediante SmoothQuant y QAT-LoRA para cuantizacion int7 con cuantizacion simetrica por fila en el rango [-63, 63], con el objetivo de reducir la perdida de calidad frente al modelo base en BF16.

La propuesta del proyecto Bombyx (PoUW, proof of useful work) es servir como pesos "int7-ready" listos para ejecutarse con los runtimes bombyx-worker, bombyx-cuda y bombyx-metal, manteniendo compatibilidad con transformers y vLLM. Los pesos se exportan como safetensors en BF16 estandar, con los deltas de QAT y la calibracion SmoothQuant fusionados en capas nn.Linear y RMSNorm convencionales, de modo que no hay sobrecoste en tiempo de ejecucion y no se requiere codigo personalizado para cargar el modelo.

Su relevancia actual es acotada: es un artefacto reciente (creado el 28 de diciembre de 2026) con muy poca traccion (108 descargas, 1 like) y documentacion centrada en metricas de calibracion, no en capacidades. Resulta util para quien necesite evaluar una ruta de cuantizacion int7 sobre Qwen3.5-2B sin modificar el modelo base, pero no sustituye a las fuentes oficiales para datos de arquitectura, contexto o licencia aplicada al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tipo de pesos qwen3_5_text); detalles de la arquitectura base no disponibles |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int7 simetrico por fila [-63, 63] calibrado (SmoothQuant + QAT-LoRA); pesos publicados en BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, nn.Linear y RMSNorm estandar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B (tipo de pesos `qwen3_5_text`, libreria `bombyx` en el Hub). La model card no detalla dimensiones de capas, atencion, contexto nativo ni composicion del dataset del modelo base, por lo que esos datos deben consultarse en la ficha oficial de Qwen.

El entrenamiento declarado por BombyxNetwork consiste en una fase de calibracion y ajuste de cuantizacion: SmoothQuant con `alpha=0.0` y `alpha_down=0.5`, seguido de un LoRA de rango 64 (`lora_alpha=128.0`) entrenado sobre 3.061 secuencias con 62.624.000 parametros entrenables durante 969,2 segundos en CUDA, evaluado sobre cuantizacion int7 exacta por fila. Los resultados notificados son una KL media frente a BF16 de 0,042861 (Top-1 match 62,174 %) frente a 0,046624 de SmoothQuant sin QAT y 0,078587 de int7 sin calibrar, lo que supone una reduccion del 45,46 % del KL respecto a la cuantizacion ingenua. No se informa de RLHF, DPO ni datos de preentrenamiento propios. El SHA-256 del safetensors publicado es `482a37aff0129632cc17e1380439833cc2847dc9715ab02a34328a56a16107bf`.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen/Qwen3.5-2B; la model card no detalla las capacidades especificas del base.
- Ejecucion en precision mixta BF16 y en int7 calibrado mediante los runtimes bombyx (worker, cuda, metal).
- Compatibilidad declarada con transformers y vLLM para inferencia estandar con pesos BF16.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (no se declara lista de idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible, con la salvedad de que el modelo base pertenece a la familia Qwen3.5 y la ficha no aclara que capacidades conserva.

## Casos de uso

- Evaluacion de pipelines de cuantizacion int7: usar este checkpoint como referencia calibrada frente a Qwen3.5-2B en BF16 para medir KL y Top-1 match en tareas propias antes de desplegar int7 en produccion.
- Despliegue en nodos Bombyx PoUW: los pesos encajan en los runtimes bombyx-worker/cuda/metal sin cambios de codigo, al exportarse como nn.Linear y RMSNorm estandar.
- Servidor de texto en GPU de gama media: al ser un modelo de ~1.900 millones de parametros, cabe en memoria de GPUs consumer para pruebas de generacion a baja concurrencia.
- Prototipado con vLLM o transformers: la compatibilidad declarada permite integrar el checkpoint en servidores de inferencia existentes sin adaptadores personalizados.
- Bateria de pruebas de regresion de calidad: comparar las salidas del modelo calibrado con las del base Qwen3.5-2B en BF16 para detectar degradaciones introducidas por la cuantizacion.
- Integracion en herramientas de terceros que consumen safetensors BF16 (pipelines de evaluacion, harness de benchmarks).
- Usos conversacionales o de codigo en produccion: solo adecuados tras validar las capacidades del modelo base, ya que esta ficha no documenta tool calling, agentes ni contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion numérica presente es el impacto de la cuantizacion:

| Etapa | KL media vs BF16 | Top-1 match |
|---|---|---|
| Int7 naive (sin calibrar) | 0,078587 | 53,613 % |
| SmoothQuant int7 (alpha=0.0, alpha_down=0.5) | 0,046624 | 65,788 % |
| SmoothQuant + QAT-LoRA (fusionado) | 0,042861 | 62,174 % |

Reduccion total de KL frente a int7 naive: -45,46 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 3,8 GB para pesos (coincide con el tamano del repo, 3,8 GB), mas cache KV.
- VRAM estimada en int7: no confirmada en la informacion proporcionada; el formato int7 reduce el peso teorico a aproximadamente la mitad del BF16.
- GPU recomendadas: no especificadas por el autor. Para BF16, cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente para un batch pequeno, asumiendo que el contexto lo permita (valor de contexto no disponible).
- GPU consumer: un modelo de 1,9 B en BF16 a 3,8 GB deberia caber en GPUs consumer de 8 GB o superiores (por ejemplo, seria esperable en RTX 3060/4060/4090); sin datos oficiales publicados.
- Opciones de despliegue: bombyx-worker, bombyx-cuda, bombyx-metal (declarados), transformers y vLLM (declarados compatibles). Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BombyxNetwork/Qwen3.5-2B-bombyx | 1.881.825.088 | no disponible | Sin benchmarks de tarea; KL 0,042861 vs BF16 en int7 | apache-2.0 | Hugging Face (108 descargas) |
| Qwen/Qwen3.5-2B (base) | ~1.900 M (mismo orden) | no disponible en la informacion proporcionada | Referencia BF16; sin datos aquí | no disponible en la informacion proporcionada | Hugging Face (modelo oficial) |
| Otras variantes cuantizadas de Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas ni comportamiento del modelo base; cualquier evaluacion de sesgo debe heredarse del estudio de Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de ~2 B suelen degradar tareas de razonamiento largo y hechos.
- La cuantizacion int7 reduce calidad frente a BF16 (KL 0,042861, Top-1 match 62,174 % segun el autor); para tareas sensibles es preferible BF16.
- Longitud de contexto no disponible: limita planificar cargas con contexto largo.
- Licencia declarada apache-2.0 en el Hub, pero no se incluye el contenido del archivo de licencia en la informacion proporcionada; para uso comercial conviene verificar los terminos del modelo base Qwen3.5-2B.
- Proyecto incipiente: 108 descargas y 1 like, creado el 28 de diciembre de 2026; sin garantias de mantenimiento ni soporte.
- Compatibilidad con llama.cpp/Ollama no confirmada.
- La metrica Top-1 match empeora ligeramente con QAT-LoRA frente a SmoothQuant puro (62,174 % frente a 65,788 %) aunque la KL media mejora; el autor no analiza esta discrepancia.
- No se especifican requisitos de licencia o atribucion adicionales para los runtimes bombyx.

## Enlaces

- Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-2B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
