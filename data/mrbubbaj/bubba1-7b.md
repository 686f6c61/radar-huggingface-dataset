# MrBubbaJ/Bubba1.7b

## Resumen

Bubba 1.7B es un repositorio publicado por el usuario MrBubbaJ que contiene los pesos base sin modificar de LiquidAI/LFM3-1.7B en formato Hugging Face, junto con cuantizaciones GGUF del mismo modelo. No se trata de un modelo entrenado por Bubba: la propia model card indica explicitamente que no hay pesos propios y que el entrenamiento no ha comenzado, por lo que el repositorio es un punto de partida para un futuro fine-tuning.

El modelo subyacente, LFM3-1.7B de Liquid AI, es un modelo de lenguaje de aproximadamente 1,7 mil millones de parametros con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Segun la model card, fue preentrenado con 22 billones de tokens (15T de web y datos sinteticos, 3T de codigo, matematicas y ciencia, y 3T de mid-training con datos agenticos), seguido de extensiones de contexto de 500B tokens hasta 128K y 50B tokens hasta 256K, mas 1,75T tokens de SFT y etapas de refuerzo.

Su relevancia practica es limitada como asistente: al ser un modelo base sin post-entrenamiento especifico para seguir instrucciones, su utilidad real es como base para fine-tuning o para experimentar con cuantizaciones GGUF en hardware de consumo. La licencia LFM Open License v1.0 no es open source y establece un limite de ingresos anuales de 10 millones de dolares para uso gratuito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia de Liquid AI; codigo propio `modeling_lfm3.py`, `lfm3_conv.py`), transformer con modulos de convolucion; detalles internos no disponibles |
| Parametros totales | Aproximadamente 1,7B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (compartida entre entrada y salida) |
| Tipos de cuantizacion | bfloat16 (safetensors); GGUF en Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16 |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol e hindi |
| Licencia | LFM Open License v1.0 (no open source; limite de 10M USD de ingresos anuales) |
| Formato de pesos | safetensors (bfloat16, ~3,5 GB) y GGUF (1,10 a 3,47 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM3 de Liquid AI, distribuida con codigo propio (`modeling_lfm3.py`, `configuration_lfm3.py` y `lfm3_conv.py`) que requiere `trust_remote_code=True` y `transformers` 5.12.1 o superior. La presencia de un modulo de convolucion (`lfm3_conv.py`) sugiere un diseno hibrido con capas convolucionales, aunque la model card no detalla la composicion exacta de capas ni el mecanismo de atencion.

El entrenamiento fue realizado integramente por Liquid AI: 22 billones de tokens de preentrenamiento (15T de web y datos sinteticos, 3T de codigo, matematicas y ciencia, 3T de mid-training agentico), con extensiones de contexto de 500B tokens hasta 128K y 50B tokens hasta 256K, seguido de 1,75T tokens de supervised fine-tuning y etapas de reinforcement learning. MrBubbaJ no ha entrenado ningun peso: el repositorio contiene los archivos base tal como se descargaron, sin modificaciones, mas cuantizaciones GGUF derivadas.

## Capacidades

- Generacion de texto autoregresiva en once idiomas, incluido espanol.
- Continuacion de texto y finalizacion de secuencias: es un modelo base, no un asistente ajustado para seguir instrucciones.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de plantilla de chat (`chat_template.jinja`) y tokens especiales, aunque el comportamiento conversacional no esta garantizado al no haber post-entrenamiento de tipo instruct.
- Sin capacidades de vision: el modelo es solo de texto.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento (etiquetas think) en la informacion disponible.
- Capacidades multilingues derivadas del preentrenamiento de Liquid AI; no se detalla el nivel de calidad por idioma.

## Casos de uso

- Punto de partida para fine-tuning: el repositorio sirve como base limpia para entrenar un asistente propio con SFT o LoRA, ya que los pesos son identicos a los de LFM3-1.7B y la licencia permite derivados bajo las mismas condiciones.
- Experimentacion con cuantizaciones GGUF en local: cargar `Bubba1.7b-Q4_K_M.gguf` (1,10 GB) en LM Studio o llama.cpp permite probar el modelo base en un portatil o GPU de 12 GB sin infraestructura en la nube.
- Investigacion sobre modelos hibridos con convolucion: el codigo `lfm3_conv.py` permite estudiar el comportamiento de la arquitectura LFM3 en tareas de continuacion de texto y comparar con transformers clasicos.
- Generacion de texto en entornos con restricciones de memoria: con 3,5 GB en bfloat16 o 1,85 GB en Q8_0, el modelo cabe en GPUs de consumo como RTX 3060 de 12 GB o RTX 4070, y en CPU con float32 aunque con latencia alta.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite alimentar contratos, informes o libros completos para tareas de continuacion y resumen extractivo, siempre que se acepte la falta de ajuste instruccional.
- Evaluacion comparativa de bases: util como referencia para medir cuanto mejora un fine-tuning propio respecto al modelo base de Liquid AI antes de invertir en entrenamiento.
- Prototipado multilingue: al cubrir once idiomas, permite generar borradores o completar texto en espanol, frances, aleman, arabe, chino, japones, coreano, portugues, hindi e italiano antes de decidir si se necesita un modelo instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hace ninguna afirmacion de rendimiento ni de benchmark, y que los archivos GGUF no han sido medidos en LM Studio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bfloat16 (pesos), 1,85 GB en Q8_0, 1,43 GB en Q6_K, 1,26 GB en Q5_K_M y 1,10 GB en Q4_K_M. Hay que sumar el espacio para la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4-Q8; para bfloat16 con contexto largo se recomienda 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizacion Q4_K_M o Q5_K_M; la model card recomienda Q4_K_M para una GPU de 12 GB.
- Opciones de despliegue: `transformers` 5.12.1 o superior con `trust_remote_code=True` y `torch`; llama.cpp y LM Studio para los archivos GGUF; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible. La model card no proporciona cifras de velocidad y advierte de que en CPU con float32 la salida sera lenta.
- Nota sobre el contexto: con 262.144 tokens de ventana, la cache KV puede consumir varios GB adicionales; para contextos muy largos conviene reducir la longitud efectiva o usar cuantizacion agresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bubba 1.7B (base LFM3-1.7B) | ~1,7B | 262.144 | LFM Open License v1.0 (limite 10M USD) | Hugging Face, GGUF en el mismo repo |
| LiquidAI/LFM3-1.7B | ~1,7B | 262.144 | LFM Open License v1.0 | Hugging Face, modelo original |
| Qwen2.5-1.5B | 1,5B | 32.768 (128K en variantes) | Apache 2.0 | Hugging Face, amplio ecosistema GGUF |
| Llama 3.2 1B | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face, amplio ecosistema GGUF |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms of Use | Hugging Face, amplio ecosistema GGUF |

La ventaja diferencial de Bubba 1.7B frente a alternativas de tamano similar es la ventana de contexto de 262.144 tokens y el soporte de once idiomas, aunque su licencia es mas restrictiva que Apache 2.0 y su condicion de modelo base sin ajuste instruccional lo hace menos util directamente en produccion. No se dispone de datos de benchmark para comparar rendimiento real.

## Limitaciones y advertencias

- Es un modelo base, no un asistente entrenado: continua texto y no sigue instrucciones de forma fiable. No debe desplegarse como chatbot sin fine-tuning previo.
- Sin vision: solo procesa texto.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Licencia no open source: LFM Open License v1.0 limita el uso gratuito a empresas con ingresos anuales de 10 millones de dolares o menos; por encima se requiere licencia comercial de Liquid AI.
- El codigo del modelo es propiedad de Liquid AI y la model card pide no editarlo; los avisos de copyright, marca y atribucion deben conservarse.
- Riesgo de alucinacion: al ser un modelo base sin RLHF, la tendencia a generar contenido plausible pero incorrecto es alta.
- Contexto muy largo con coste de memoria: la cache KV para 262.144 tokens puede exceder la VRAM de GPUs de consumo; hay que planificar la longitud efectiva.
- Calidad multilingue desigual: aunque se listan once idiomas, no se documenta el nivel de competencia por idioma.
- Los archivos GGUF no han sido medidos en LM Studio; el rendimiento real en llama.cpp no esta cuantificado.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrBubbaJ/Bubba1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Archivos de aviso y derivacion en el repositorio: `NOTICE.md` y `DERIVATIVE_STATEMENT.md` (dentro del repo de Bubba1.7b)
