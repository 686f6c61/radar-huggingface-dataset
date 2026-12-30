# KrynexAI/SmolLM2-135M-FI-Instruct

## Resumen

SmolLM2-135M-FI-Instruct es un ajuste fino por instrucciones en finés del modelo base SmolLM2-135M de HuggingFaceTB, publicado por KrynexAI. Con 135 millones de parámetros y una arquitectura transformer de 30 capas y dimensión oculta de 576, el modelo está orientado a generar respuestas conversacionales en finés siguiendo el formato ChatML de SmolLM2.

El ajuste se realizó mediante LoRA (rango 16, alfa 32) sobre todos los módulos de proyección lineal, entrenando 4.884.480 parámetros (3,63 % del modelo base) sobre el conjunto `jejeso/suomi-instruct-2747`, con 2.747 ejemplos en 12 categorías que cubren charla cotidiana, conocimiento general, matemáticas, traducción, redacción, código y conversación multiturno.

Su relevancia es acotada pero clara: demuestra que es posible adaptar un modelo de 135M a un idioma de bajos recursos como el finés con un presupuesto computacional mínimo y sin PyTorch, usando una implementación de LoRA en NumPy puro. Es un modelo de investigación y de despliegue en entornos muy restringidos, no un asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), 30 capas, hidden size 576 |
| Parametros totales | 135 millones (modelo base); 4.884.480 parámetros entrenables en LoRA (3,63 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento; el modelo base soporta 8192 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); adaptador LoRA en la carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura de SmolLM2-135M: 30 capas y dimensión oculta de 576. El ajuste se hizo con LoRA de rango 16 y alfa 32 sobre todos los módulos de proyección lineal, con una implementación propia en NumPy puro, sin PyTorch. Se entrenó 1 época con tasa de aprendizaje máxima de 1,5e-3, warmup y decaimiento coseno, durante 1.296 pasos de optimizador y aproximadamente 463,7 minutos. El adaptador se fusionó en el modelo base y también se distribuye por separado.

Los datos son `jejeso/suomi-instruct-2747`: 2.747 ejemplos (2.591 de entrenamiento y 156 de evaluación) en 12 categorías, con 936 ejemplos de matemáticas, 719 de traducción y 314 de procesamiento de texto como bloques mayoritarios. Los 431 ejemplos originales fueron escritos a mano; el resto son generados programáticamente y revisados. La pérdida se computó únicamente sobre las respuestas del asistente, incluido el token `<|im_end|>`. Se reporta pérdida de evaluación de 1,8523 y pérdida final de entrenamiento de 0,1484.

## Capacidades

- Generación de texto conversacional en finés en formato ChatML (`<|im_start|>`, `<|im_end|>`), con prompt de sistema por defecto en finés.
- Capacidad matemática básica: el autor muestra una suma correcta (17 + 25 = 42) en la evaluación.
- Capacidades muy limitadas y frágiles: las muestras publicadas revelan respuestas incoherentes en conocimiento general (capital de Finlandia), bucles de repetición en poesía y respuestas degeneradas en instrucciones de cocina y traducción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta despliegue como agente ni razonamiento multi-paso.
- Conversación multiturno limitada por el contexto de entrenamiento de 256 tokens.
- No tiene visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre adaptación de modelos a idiomas de bajos recursos: el modelo sirve como referencia reproducible de un ajuste LoRA en NumPy para finés, útil para validar pipelines de fine-tuning sin PyTorch.
- Prototipado de asistentes en finés en entornos sin GPU: con 135M parámetros y pesos en bfloat16 cabe en CPU, lo que permite probar plantillas de chat y prompts de sistema en un portátil.
- Efecto de "hola mundo" para aprendizaje de LLM en finés: sus 2.747 ejemplos y 12 categorías documentadas sirven para demostrar el ciclo completo de datos, entrenamiento, evaluación y publicación de un modelo pequeño.
- Generación de respuestas cortas para pruebas unitarias de infraestructura: el modelo puede alimentar tests de integración de pipelines de inferencia (vLLM, llama.cpp, transformers) sin coste relevante.
- Ensayos de cuantización y comparación de formatos (GGUF, bfloat16, fp16) en un modelo diminuto donde las diferencias de calidad son medibles con pocos recursos.
- Evaluación de seguridad y filtrado: la categoría de seguridad del dataset permite experimentar con respuestas controladas en finés, aunque no se recomienda para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta pérdida de evaluación (1,8523), pérdida final de entrenamiento (0,1484) y muestras cualitativas de la split de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 270 MB en bfloat16 o fp16 para 135M parámetros; en cuantización de 4 bits, por debajo de 100 MB, aunque el autor no documenta cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU moderna sirve; no se recomienda hardware de gama alta. Una RTX 3060 o incluso una iGPU es más que suficiente. Modelos como A100, H100 o RTX 4090 están sobredimensionados.
- Cabe en GPU consumer: sí, sin ninguna duda, y también en CPU y dispositivos edge (Raspberry Pi 5 o superior).
- Opciones de despliegue: transformers, PEFT para cargar el adaptador, llama.cpp y Ollama si se convierte a GGUF (no se distribuye en ese formato), vLLM y TGI, ambos compatibles con arquitectura llama.
- Latencia y throughput estimados: no disponible en la información proporcionada. Por tamaño, la inferencia en CPU debería resolver decenas de tokens por segundo y en GPU más de mil, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-FI-Instruct | 135M | 256 en entrenamiento (8192 base) | Finés | Apache 2.0 | Ajuste LoRA en NumPy sobre SmolLM2-135M |
| SmolLM2-135M-Instruct | 135M | 8192 | Inglés | Apache 2.0 | Mismo modelo base, instruct oficial en inglés |
| SmolLM2-135M | 135M | 8192 | Inglés | Apache 2.0 | Modelo base sin ajuste de instrucciones |
| TinyLlama-1.1B-Chat | 1.1B | 2048 | Inglés | Apache 2.0 | Alternativa más grande, mayor calidad, no finés |

La comparación con el modelo base y con la variante instruct en inglés es la más directa; no se dispone de otros modelos públicos equivalentes ajustados específicamente al finés con este tamaño en la información consultada.

## Limitaciones y advertencias

- Tamaño muy reducido (135M parámetros): el autor reconoce errores factuales y repeticiones, y las muestras de evaluación muestran respuestas incoherentes (por ejemplo, la capital de Finlandia o una haiku degenerada en bucles).
- El conocimiento es limitado y no se actualiza; no debe usarse para datos factuales sin verificación externa.
- El contexto de entrenamiento es de solo 256 tokens: las conversaciones largas o instrucciones extensas degradarán el rendimiento, aunque el modelo base admita 8192.
- No es un asistente médico, legal o financiero y no debe usarse para decisiones críticas.
- Soporte únicamente en finés: no se ha entrenado para castellano ni otros idiomas.
- Licencia Apache 2.0 permisiva, sin restricciones para uso comercial, pero la calidad del modelo hace inviable su uso en producción sin revisión humana.
- Los benchmarks no están publicados y las únicas métricas son pérdida de evaluación y muestras cualitativas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/KrynexAI/SmolLM2-135M-FI-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Adaptador LoRA separado: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Split de evaluación: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Demo Space: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
