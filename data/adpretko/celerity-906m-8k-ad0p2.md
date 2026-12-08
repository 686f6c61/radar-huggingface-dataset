# adpretko/celerity-906m-8k-ad0p2

## Resumen

Celerity 906M — 8k — ad0p2 es un checkpoint de un modelo de lenguaje de 906 millones de parámetros desarrollado por el usuario adpretko, publicado en Hugging Face. Se trata de la conversión, desde el formato nativo de Cerebras CS al formato de Hugging Face, de un checkpoint entrenado con el framework Celerity sobre el corpus CommonPile. La variante "ad0p2" indica que el entrenamiento se realizó con attention dropout de 0,2, y el sufijo "8k" fija la longitud de secuencia en 8192 tokens.

El modelo es relevante por dos motivos. Primero, documenta un experimento de entrenamiento reproducible sobre CommonPile (un corpus abierto de datos de dominio público) con una configuración de no repetición de datos ("norepeat"), lo que lo convierte en un caso de estudio útil para investigar el efecto de la composición del dataset en modelos de escala pequeña. Segundo, esta revisión sustituye a una versión anterior del mismo tamaño entrenada sobre un pool HDF5 insuficiente que obligaba a repetir datos, de modo que la ficha representa el estado corregido del experimento.

El modelo emplea código de modelado propio (custom code) bajo el namespace Celerity, por lo que requiere cargarse con `trust_remote_code=True`. No se dispone de información publicada sobre licencia, idiomas soportados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (framework Celerity de Cerebras; detalles internos no disponibles) |
| Parametros totales | 906 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (checkpoint convertido desde formato CS de Cerebras), con código de modelado custom |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer decoder-only de 906 millones de parámetros entrenado con el stack Celerity de Cerebras (runtime cbcore 2.6.0). El checkpoint de origen es `checkpoint_29117`, procedente del experimento `cp_906_msl8k_norepeat`, es decir, un modelo con longitud máxima de secuencia de 8192 tokens entrenado sobre CommonPile sin repetición de datos. La variante ad0p2 aplica attention dropout de 0,2 durante el entrenamiento.

La conversión al formato de Hugging Face se realizó con coincidencia estricta de claves del checkpoint, lo que reduce el riesgo de pesos mal mapeados. Esta revisión corrige una versión anterior entrenada sobre un pool HDF5 de tamaño insuficiente que forzaba repeticiones; las revisiones previas siguen accesibles en el historial del repositorio. No se han publicado detalles sobre el número total de tokens vistos, la composición exacta del dataset, ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con ventana de contexto de 8192 tokens.
- Procesamiento de secuencias largas dentro de los 8k tokens, adecuado para documentos de extensión media.
- Entrenamiento sobre CommonPile, corpus de contenido de dominio público, lo que puede favorecer la cobertura de dominios textuales diversos.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso estructurado.
- No hay evidencia publicada de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- El soporte multilingüe no está documentado; debe asumirse incierto hasta su evaluación.

## Casos de uso

- Investigación sobre recetas de entrenamiento: sirve para estudiar el efecto de eliminar la repetición de datos en CommonPile comparando esta revisión con las anteriores del mismo repositorio, manteniendo constante el tamaño del modelo (906M) y la longitud de secuencia (8k).
- Reproducción de experimentos con Cerebras: al proceder de un checkpoint CS convertido con coincidencia estricta de claves, es útil para validar pipelines de conversión entre el formato nativo de Cerebras y Hugging Face.
- Generación de texto de dominio público: dado que el corpus de entrenamiento es CommonPile, puede emplearse para tareas de continuación y resumen sobre material de licencia abierta, con la cautela de que no hay evaluación publicada.
- Fine-tuning ligero en una sola GPU: con 906M parámetros, el ajuste con LoRA o adaptadores cabe en GPUs de consumo con 24 GB, lo que lo hace apropiado para prototipos académicos.
- Base para ablaciones de dropout: la variante ad0p2 permite comparar frente a otras variantes de attention dropout del mismo autor para medir su impacto en la calidad del modelo.
- Experimentos de contexto largo en laboratorio: la ventana de 8192 tokens permite probar tareas de recuperación de información en pasajes largos sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 5 GB según longitud de secuencia y batch.
- VRAM estimada en fp32: aproximadamente 3,6 GB solo para pesos, en línea con el tamaño del repositorio (3,6 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en precisión reducida; A100 o H100 no son necesarias para este tamaño, pero aceleran el fine-tuning.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB), RTX 4080 (16 GB) y RTX 4090 (24 GB), así como en GPUs de 8 GB con cuantización o batch pequeño.
- Opciones de despliegue: al requerir código custom (`trust_remote_code=True`), la integración con vLLM, TGI o llama.cpp no está garantizada y no se documenta; la vía más segura es PyTorch con Transformers y código remoto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M — 8k — ad0p2 | 906M | 8192 | No disponible | Hugging Face, código custom | Checkpoint de investigación, sin benchmarks publicados |
| GPT-2 XL | 1,5B | 1024 | MIT | Hugging Face, Transformers nativo | Referencia clásica de escala similar; contexto mucho menor |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face, amplio ecosistema | Entrenado sobre corpus mayor y con evaluación publicada |
| Pythia 1B | 1B | 2048 | Apache 2.0 | Hugging Face, Transformers nativo | Suite de investigación con checkpoints intermedios y benchmarks |

La comparación es aproximada: no existen resultados de evaluación de Celerity 906M que permitan contrastar calidad frente a estas alternativas. Su principal ventaja diferencial es la procedencia Cerebras y el corpus CommonPile sin repetición; sus desventajas son la ausencia de licencia declarada, de benchmarks y de soporte en ecosistemas de inferencia estándar.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- No hay benchmarks ni evaluaciones publicadas; se desconoce su calidad real en tareas estándar.
- Riesgo de alucinación inherente a un modelo de 906M sin alineamiento documentado (no se mencionan RLHF ni DPO).
- Sesgos potenciales derivados de CommonPile; no se documenta ningún análisis de sesgo.
- Idiomas soportados sin especificar: no debe asumirse un buen rendimiento en castellano sin evaluación previa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código de modelado antes de usarlo en producción.
- La integración con vLLM, llama.cpp, Ollama o TGI no está verificada; el soporte de herramientas de inferencia rápida es incierto.
- El contexto está limitado a 8192 tokens; no se documenta ninguna técnica de extensión.
- Es un checkpoint de investigación derivado de un experimento concreto, no un modelo orientado a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p2
- CommonPile (corpus de entrenamiento): https://huggingface.co/datasets/common-pile/common-pile
- Cerebras (framework y runtime cbcore): https://www.cerebras.ai/
- Repositorio de Cerebras Model Zoo: https://github.com/Cerebras/modelzoo
