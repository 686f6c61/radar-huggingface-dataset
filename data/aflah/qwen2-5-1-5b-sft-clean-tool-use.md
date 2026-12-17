# aflah/Qwen2.5-1.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario aflah. Su proposito declarado no es ofrecer un asistente generalista, sino servir como artefacto de investigacion para estudiar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas ("tool deference"), es decir, si aceptan como cierta una salida de herramienta incorrecta en lugar de detectar el error.

El modelo se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y ventana de contexto nativa de Qwen2.5, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens.

Su relevancia es acotada y experimental: no presenta benchmarks publicados, no declara licencia ni idiomas en los metadatos del Hub, y cuenta con cero descargas y cero likes en el momento de la consulta. Resulta util unicamente como linea base reproducible para experimentos de robustez en tool calling y como ejemplo de receta de SFT completa documentada con hiperparametros concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag qwen2 del Hub) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento se limito a 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 3,1 GB, checkpoint consolidado con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543.714.304 parametros. El ajuste fue de parametros completos (full-parameter SFT) en precision BF16, ejecutado en una sola GPU con FlashAttention 2 y gradient checkpointing para reducir memoria de activaciones. No se aplico packing de secuencias y el microbatch por GPU fue de 1 con acumulacion de gradientes de 16 pasos, resultando en un tamano de batch efectivo de 16.

La receta concreta es: 10.000 ejemplos de entrenamiento, 1 epoca, 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, learning rate de 1e-5 con scheduler coseno, weight decay de 0,1 y semilla 42. Los datos provienen de aflah/dolci-tool-use-10k-clean, un subconjunto de trayectorias de uso de herramientas filtradas como "limpias" y muestreadas deterministicamente. No se documenta en la informacion disponible el uso de RLHF, DPO, decodificacion especulativa ni innovaciones tecnicas adicionales mas alla de la receta de SFT descrita.

## Capacidades

- Generacion de texto conversacional en formato chat, con chat template incluido en el repositorio.
- Tool calling / function calling, objetivo principal del ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de herramienta, limitado a la ventana de entrenamiento de 4.096 tokens.
- Capacidades generales heredadas de Qwen2.5-1.5B-Instruct (generacion de codigo, matematicas basicas, comprension lectora), aunque no se han verificado tras el ajuste.
- Soporte multilingue: no disponible en los metadatos; el modelo base Qwen2.5 es multilingue, pero no se declara para este checkpoint.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre "tool deference": el checkpoint sirve como linea base para medir con que frecuencia el modelo acepta respuestas incorrectas de una herramienta cuando se le presenta evidencia contradictoria en el historial de conversacion, usando el repositorio del proyecto para generar y evaluar trayectorias.
- Analisis de robustez en pipelines de agentes: permite comparar el comportamiento del modelo ajustado frente al Qwen2.5-1.5B-Instruct original ante errores simulados de API (codigos de error, payloads malformados, resultados vacios) en entornos controlados.
- Reproduccion de experimentos de SFT completo: la receta documentada (hiperparametros, semilla, dataset) permite replicar el entrenamiento en una unica GPU con BF16 y FlashAttention 2, lo que resulta util para validar metodologias de ajuste en modelos de 1,5B.
- Prototipado de asistentes con llamadas a funciones en entornos de bajo presupuesto: al ser un modelo de 1,5B, puede ejecutarse en GPU de consumo para pruebas de integracion de esquemas de tool calling antes de pasar a modelos mayores.
- Generacion de datos sinteticos de trayectorias de herramienta: el modelo puede usarse para producir borradores de llamadas a funciones que luego se filtran y revisan, aprovechando su entrenamiento especifico en ese formato.
- Evaluacion comparativa de checkpoints intermedios: al existir una coleccion asociada de modelos de analisis de errores de herramientas, este checkpoint sirve como punto de referencia "limpio" frente a variantes entrenadas con datos ruidosos o contradictorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8-1 GB de pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4). Para cuantizacion de 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta con 8 GB o mas en BF16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (uso documentado en la model card con torch_dtype=bfloat16 y device_map="auto"), text-generation-inference (tag text-generation-inference y endpoints_compatible), y en principio llama.cpp u Ollama si se generan conversiones GGUF, aunque no se publican en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-1.5B-SFT-Clean-Tool-Use | 1,5B | No disponible (entrenado a 4.096) | SFT completo en tool calling limpio | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (nativo Qwen2.5) | Instruct generalista con soporte de tool calling | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens | Base preentrenado | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante Instruct, ya que no se dispone de informacion sobre otros checkpoints de la misma coleccion ni sobre modelos de terceros equivalentes en tool deference. Frente a Qwen2.5-1.5B-Instruct, este checkpoint sacrifica generalidad y ventana de contexto efectiva (4.096 tokens en entrenamiento) a cambio de especializacion en trayectorias de herramienta limpias.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en los metadatos del Hub, por lo que el uso comercial no esta autorizado de forma explicita y requiere contactar con el autor o verificar la licencia del modelo base (Apache 2.0 en Qwen2.5-1.5B-Instruct, pero el checkpoint derivado no la declara).
- Idiomas no disponibles: no se documenta que idiomas conserva tras el ajuste; el dataset de entrenamiento parece orientado a trayectorias de herramienta en ingles, lo que puede degradar el rendimiento en castellano.
- Riesgo de alucinacion: como todo modelo de 1,5B, la tasa de alucinacion es alta, especialmente en razonamiento multi-paso y en tool calling con esquemas complejos.
- Ventana de contexto efectiva reducida: aunque el modelo base soporta 32.768 tokens, el ajuste se realizo con secuencias de 4.096 tokens, por lo que el comportamiento mas alla de esa longitud no esta garantizado.
- Objetivo experimental: el checkpoint esta disenado para estudiar tool deference, no para produccion; su comportamiento ante errores de herramienta es precisamente el fenomeno que se pretende medir, no una garantia de robustez.
- Sin benchmarks: no hay evaluaciones publicadas que respalden su rendimiento en MMLU, HumanEval, GSM8K ni en tareas de tool calling, por lo que cualquier uso en produccion requeriria evaluacion propia.
- Cero traccion en el Hub: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni soporte de la comunidad.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del checkpoint ni del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-1.5B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos de analisis de errores de herramientas: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
