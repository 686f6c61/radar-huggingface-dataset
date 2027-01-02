# mdobricic/ewt-finetuned

## Resumen
ewt-finetuned es un adaptador LoRA publicado por el usuario mdobricic sobre el modelo base Qwen2.5-1.5B-Instruct de Alibaba Qwen. Se trata de un ajuste fino realizado con la libreria PEFT (version 0.14.0) y el entrenador de Transformers, orientado a una tarea no especificada en la model card (el dataset de entrenamiento figura como desconocido).

El modelo hereda la arquitectura y las capacidades del Qwen2.5-1.5B-Instruct original, un transformer decoder-only de 1.500 millones de parametros con soporte para generacion de texto, razonamiento, codigo y tool calling. El adaptador ocupa aproximadamente 0,2 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

Su relevancia es limitada: no cuenta con descargas ni likes, la model card es auto-generada y no documenta el dominio de aplicacion, los datos de entrenamiento ni evaluaciones de benchmarks. Resulta util unicamente como ejemplo de flujo de fine-tuning con PEFT sobre Qwen2.5 o como punto de partida para inspeccionar el adaptador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador ocupa unos 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento
El modelo es un ajuste fino con LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros. El adaptador se entreno con PEFT 0.14.0, Transformers 4.48.0, PyTorch 2.4.0, Datasets 3.2.0 y Tokenizers 0.21.0.

Los hiperparametros documentados son: learning rate de 0,0002, batch size de entrenamiento de 1 con acumulacion de gradiente de 8 (batch efectivo de 8), 3 epocas, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal, semilla 42 y precision mixta con AMP nativo. El entrenamiento registro 48 pasos en total. La perdida de validacion evoluciono de 0,9695 en la epoca 1 a 0,9485 en la epoca 2 y 0,9465 en el paso 48, lo que indica una mejora marginal entre la segunda y la tercera epoca. La perdida de entrenamiento paso de 8,6062 a 6,7621 y 6,6327. No se documenta el dataset empleado, su tamano ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Generacion de texto en el dominio para el que se ajusto el adaptador, que no esta documentado.
- Hereda del modelo base las capacidades de razonamiento, generacion de codigo y matematicas de Qwen2.5-1.5B-Instruct, aunque el ajuste fino puede degradarlas si el dataset es muy especifico.
- Soporte de tool calling y function calling heredado del modelo base.
- Soporte de agentes y razonamiento multi-paso heredado del modelo base.
- Capacidades multilingues heredadas del modelo base (Qwen2.5 cubre mas de 29 idiomas), aunque el adaptador no declara idiomas propios.
- No se documentan capacidades especiales adicionales como modo thinking, vision o audio.

## Casos de uso
- Evaluacion de adaptadores LoRA: sirve para inspeccionar como se integra un adaptador PEFT con Qwen2.5-1.5B-Instruct en un pipeline de Transformers.
- Prototipado rapido de tareas especificas de dominio: el adaptador puede cargarse sobre el modelo base con `PeftModel.from_pretrained` para probar un ajuste ligero sin reentrenar.
- Experimentacion academica con PEFT: util como referencia de hiperparametros (lr 2e-4, 3 epocas, acumulacion 8) en experimentos de fine-tuning de bajo coste.
- Generacion de texto asistida en entornos con recursos limitados: el modelo base de 1,5B cabe en GPU de consumo y el adaptador anade solo 0,2 GB.
- Base para continuar el fine-tuning: el adaptador puede servir de inicializacion para nuevos ajustes en el mismo dominio.
- Pruebas de regresion de pipelines de entrenamiento: permite reproducir un entrenamiento con semilla 42 y comparar perdidas de validacion.
- No se recomienda su uso en produccion para tareas concretas sin documentacion adicional, dado que se desconoce el dataset y el dominio objetivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un model-index vacio (`results: []`) y solo reporta la perdida de validacion final de 0,9465.

## Requisitos de hardware
- VRAM estimada para inferencia del modelo base en fp16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache (en torno a 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1-1,5 GB para los pesos, lo que permite ejecucion en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060 Ti, RTX 4090); A100 o H100 no son necesarias para un modelo de 1,5B.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador; vLLM y TGI para servicio del modelo fusionado; llama.cpp u Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ewt-finetuned (adaptador sobre Qwen2.5-1.5B) | 1,5B base + adaptador 0,2 GB | No disponible (base: 32K) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Benchmarks oficiales publicados por Qwen | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,23B | 128K tokens | Benchmarks oficiales publicados por Meta | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8K tokens | Benchmarks oficiales publicados por Google | Gemma Terms of Use | Hugging Face |

El adaptador no aporta mejoras verificables frente al modelo base, ya que no hay evaluaciones publicadas y la perdida de validacion no es comparable con benchmarks estandar.

## Limitaciones y advertencias
- Model card auto-generada: no documenta dataset, dominio de aplicacion, idiomas ni limitaciones, por lo que el comportamiento real del adaptador es incierto.
- Riesgo de alucinacion: heredado de un modelo de 1,5B, con mayor propension que modelos de mayor tamano.
- Sesgos conocidos: no documentados; los del modelo base Qwen2.5 no se mitigan con un fine-tuning de 48 pasos.
- Limitaciones de contexto e idioma: el adaptador no declara idiomas; el fine-tuning puede haber reducido las capacidades multilingues del modelo base si el dataset era monolingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de los terminos del modelo base Qwen2.5, tambien Apache 2.0.
- Caveat de produccion: sin datos de evaluacion ni de dominio, no es recomendable desplegarlo en produccion sin una validacion propia exhaustiva.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/mdobricic/ewt-finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
