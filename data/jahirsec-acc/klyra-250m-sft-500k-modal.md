# jahirsec-acc/Klyra-250M-SFT-500K-Modal

## Resumen

Klyra-250M-SFT-500K-Modal es un modelo de lenguaje de 250,4 millones de parametros desarrollado por el usuario jahirsec-acc, resultado de un ajuste supervisado (SFT) de parametros completos en CUDA sobre el checkpoint Klyra-250M-Mid-6K. Se trata de un modelo derivado de la familia Qwen3, entrenado especificamente como modelo de completado de codigo en Python y no como asistente conversacional general.

El entrenamiento se realizo sobre el dataset OpenCodeInstruct de NVIDIA (licencia CC BY 4.0), con 500.000 ejemplos de entrenamiento y 5.000 de validacion, durante dos epocas y 5.920 pasos de optimizador, usando perdida causal solo sobre los tokens de completado. El checkpoint seleccionado (5920) alcanza una entropia cruzada de 0,180666 en los tokens de completado del conjunto de validacion.

Su relevancia es limitada pero concreta: es un ejemplo de SFT a escala pequena con contexto de 6.144 tokens orientado a completado de codigo, util como caso de estudio de pipelines de ajuste y como modelo ligero para tareas de autocompletado en entornos con recursos muy restringidos. No dispone de benchmarks independientes publicados ni de validacion como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3, segun tags) |
| Parametros totales | 250.392.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6.144 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | jahirsec-acc/Klyra-250M-Mid-6K |
| Dataset de entrenamiento | nvidia/OpenCodeInstruct (CC BY 4.0, revision 8f3ba5bafe4d6e8db46082cf7ae6741bc370604d) |
| Tamano del repo | 1,0 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, con 250.392.064 parametros totales y una ventana de contexto de 6.144 tokens. El ajuste se realizo como SFT de parametros completos en CUDA partiendo del export fijado Klyra-250M-Mid-6K, sin indicacion de tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

El entrenamiento empleo 500.000 ejemplos de entrenamiento y 5.000 ejemplos reservados (held-out), con dos epocas y 5.920 pasos de optimizador. La funcion de perdida fue causal y restringida a los tokens de completado (completion-only causal loss), lo que orienta el modelo a predecir continuaciones de codigo dado un prefijo. El checkpoint seleccionado fue el paso 5920, con una entropia cruzada de 0,180666 sobre los tokens de completado del conjunto held-out. Los datos provienen de OpenCodeInstruct (NVIDIA, CC BY 4.0), filtrados, reformateados y tokenizados por el pipeline SFT de Klyra.

## Capacidades

- Completado de codigo en Python: el modelo esta entrenado explicitamente como modelo de completado, no como asistente de chat.
- Generacion de texto condicionada a un prefijo de codigo con perdida solo en tokens de completado.
- Contexto de 6.144 tokens para prefijos y continuaciones de codigo de longitud moderada.
- Idioma: ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking), vision, audio ni capacidades multimodales.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Autocompletado de codigo en editores: dado un prefijo de funcion o clase en Python, el modelo genera la continuacion gracias a su entrenamiento con perdida solo en tokens de completado, adecuado para sugerencias inline en entornos con GPUs de baja capacidad.
- Relleno de fragmentos de codigo en pipelines de documentacion: puede completar ejemplos de codigo en documentacion tecnica en ingles, aprovechando la ventana de 6.144 tokens para incluir contexto de archivo.
- Generacion de tests unitarios a partir de firmas de funciones: el modelo puede producir esqueletos de tests en Python como continuacion de un prefijo que incluya la funcion objetivo.
- Prototipado de herramientas de analisis estatico asistido: integrado como generador de candidatos de parche o de linea siguiente en un linter, con verificacion posterior por el propio linter.
- Experimentacion academica en SFT de modelos pequenos: sirve como referencia reproducible de un pipeline de ajuste supervisado con 500.000 ejemplos y checkpoint seleccionado por validacion.
- Inferencia en dispositivos con recursos muy limitados: con 250 millones de parametros, es viable en CPU o en GPUs consumer de gama baja para tareas de completado offline por lotes.
- Generacion de codigo en entornos air-gapped: al ser un modelo pequeno y con pesos safetensors, puede desplegarse localmente sin dependencias de servicios externos, siempre que se respete la licencia (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la entropia cruzada de 0,180666 sobre tokens de completado del conjunto held-out de 5.000 ejemplos. La model card indica explicitamente que el rendimiento en benchmarks y la contaminacion no se han establecido de forma independiente para esta ejecucion en CUDA.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,5 GB solo para pesos (250 M de parametros), mas overhead de activaciones y cache KV para 6.144 tokens; en la practica, menos de 2 GB en la mayoria de configuraciones.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,25 GB de pesos; en 4 bits, alrededor de 0,13 GB (cuantizaciones no publicadas oficialmente, estimacion a partir del numero de parametros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: al estar en safetensors con arquitectura Qwen3, es compatible con librerias de la familia Transformers; para llama.cpp/Ollama seria necesario convertir a GGUF, conversion no publicada en la informacion disponible. vLLM y TGI son viables en GPU, aunque el modelo es demasiado pequeno para aprovechar su paralelismo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-250M-SFT-500K-Modal | 250,4 M | 6.144 | Completado de codigo Python (SFT) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Klyra-250M-Mid-6K (modelo base) | 250 M (aprox.) | 6.144 | Modelo base previo al SFT | no disponible | Hugging Face |
| Qwen3 de menor tamano de la familia | no disponible en la informacion | no disponible | Modelo general de la familia Qwen3 | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas concretas de la misma categoria; la unica comparacion directa posible es con su propio modelo base, del que no se publican metricas en esta ficha.

## Limitaciones y advertencias

- El propio autor indica que es un modelo de completado de Python y no un asistente conversacional validado; no debe usarse como chatbot general.
- No se han establecido de forma independiente el rendimiento en benchmarks ni la contaminacion del dataset de entrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Contexto limitado a 6.144 tokens, insuficiente para archivos grandes o conversaciones multi-turno extensas.
- Riesgo de alucinacion en codigo no evaluado; al ser un modelo de 250 M de parametros, la fidelidad sintactica y semantica del codigo generado sera inferior a la de modelos de mayor tamano.
- Sesgos conocidos no documentados.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de uso comunitario ni de validacion externa.
- El dataset fuente OpenCodeInstruct tiene licencia CC BY 4.0; el modelo derivado deberia respetar las condiciones de atribucion, aunque la licencia del modelo en si no esta declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jahirsec-acc/Klyra-250M-SFT-500K-Modal
- Modelo base: https://huggingface.co/jahirsec-acc/Klyra-250M-Mid-6K
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Revision del dataset: 8f3ba5bafe4d6e8db46082cf7ae6741bc370604d
