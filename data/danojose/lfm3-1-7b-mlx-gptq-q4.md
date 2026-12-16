# danojose/LFM3-1.7B-MLX-GPTQ-Q4

## Resumen

LFM3-1.7B-MLX-GPTQ-Q4 es una conversión cuantizada a 4 bits mediante GPTQ del modelo LiquidAI/LFM3-1.7B, publicada por el usuario danojose. El modelo base es un transformer de 1.700 millones de parámetros con arquitectura tri-híbrida desarrollado por Liquid AI, orientado a agentes locales y aplicaciones especializadas en el borde (edge), con una ventana de contexto de 256.000 tokens. Esta versión concreta está pensada para ejecutarse en Macs con Apple Silicon mediante la librería MLX.

La relevancia de esta conversión radica en el ahorro de memoria: los pesos pasan de 3,46 GB en 16 bits a 0,97 GB en 4 bits, lo que permite ejecutar el modelo en cualquier portátil o teléfono. El autor reporta una aceleración de 2,9× respecto al original y una caída de perplejidad del 6,7 %. No obstante, el propio autor advierte de que GPTQ no superó a la cuantización 4-bit simple en las pruebas realizadas, con una precisión de MMLU del 73,5 % frente al 76,0 % de la cuantización simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido (LFM3) |
| Parametros totales | 1.700 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | 4-bit GPTQ (esta versión); el original en 16-bit |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia "other") |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura tri-híbrida propietaria de Liquid AI, que combina mecanismos de atención con componentes de estado (SSM) y capas lineales, según la descripción de la familia LFM3. El modelo está post-entrenado específicamente para entornos agénticos como Hermes Agent, Pi y OpenClaw, lo que implica un ajuste orientado a uso de herramientas y razonamiento multi-paso. La ventana de contexto de 256.000 tokens está diseñada para sostener sesiones agénticas largas.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información sobre el proceso de cuantización GPTQ sí está documentada: se agrupan los pesos y se ajustan iterativamente para compensar el error de redondeo, según el paper de GPTQ (arXiv:2210.17323). El autor reporta que esta conversión mantiene el 83,5 % de las predicciones del siguiente token idénticas al original, frente al 80,2 % de la cuantización 4-bit simple.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluido el español.
- Razonamiento y matemáticas: el modelo original obtiene un 90,0 % en GSM8K (50 preguntas) y un 78,5 % en MMLU (200 preguntas); la versión GPTQ 4-bit baja a 88,0 % y 73,5 % respectivamente.
- Entrenamiento agéntico: post-entrenado para harnesses como Hermes Agent, Pi y OpenClaw, lo que sugiere soporte de tool calling y razonamiento multi-paso.
- Ventana de contexto de 256.000 tokens para conversaciones y tareas largas.
- Diseñado para especialización mediante fine-tuning rápido en una sola GPU.
- Capacidades multimodales (visión, audio, omni, decisión) existen en la familia LFM3, pero esta versión concreta es solo de texto.

## Casos de uso

- Atención al cliente automatizada en dispositivos: con 256.000 tokens de contexto y menos de 1 GB de memoria, el modelo puede gestionar conversaciones multi-turno largas directamente en un portátil o teléfono sin depender de la nube.
- Agentes locales de automatización: su post-entrenamiento para harnesses agénticos (Hermes Agent, Pi, OpenClaw) lo hace adecuado para ejecutar tareas multi-paso con uso de herramientas en entornos de escritorio.
- Asistente de código en el editor: la aceleración de 2,9× respecto al original permite completar y editar código con latencia baja en Macs con Apple Silicon mediante MLX.
- Traducción y procesamiento multilingüe: con 16 idiomas soportados, puede usarse para traducción y resumen en aplicaciones de oficina que requieran privacidad local.
- Prototipado de aplicaciones especializadas: el modelo está pensado para fine-tuning rápido en una sola GPU, lo que permite adaptarlo a dominios concretos (formatos propietarios, herramientas internas) antes de desplegarlo en el borde.
- Educación y tutoría offline: al caber en cualquier dispositivo, puede ofrecer asistencia matemática y de razonamiento sin conexión, útil en entornos con conectividad limitada.
- Análisis de documentos largos: la ventana de 256.000 tokens permite resumir y consultar contratos, informes o expedientes completos en local.

## Benchmarks y rendimiento

Datos reportados por el autor de la conversión (muestras pequeñas: 200 preguntas de MMLU, 50 de GSM8K):

| Metrica | Original 16-bit | GPTQ 4-bit | Plain 4-bit |
|---|---|---|---|
| Tamano de pesos | 3,46 GB | 0,97 GB | 0,97 GB |
| Mismo next word-piece | 100,0 % | 83,5 % | 80,2 % |
| MMLU (200 preguntas) | 78,5 % | 73,5 % | 76,0 % |
| GSM8K (50 preguntas) | 90,0 % | 88,0 % | 90,0 % |
| Cambio de perplejidad | baseline | +6,7 % | +9,3 % |
| Velocidad | 1,0× | 2,9× | no medido |

El autor advierte de que la muestra es pequeña y que diferencias de pocos puntos pueden deberse al azar. La medición de velocidad se realizó con prompts de edición de código, una petición a la vez y el mismo motor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB en 4-bit (0,97 GB de pesos), según el autor; el modelo original en 16-bit ocupa 3,46 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX, que es la librería objetivo de esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el modelo base está diseñado para caber en teléfonos y portátiles.
- Opciones de despliegue: MLX (librería nativa de esta versión); para el modelo base original se mencionan API y playground de Liquid AI y documentación de despliegue, aunque no se detallan motores como vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: el autor reporta una velocidad 2,9× superior al original en prompts de edición de código, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-GPTQ-Q4 | 1,7B | 256K | 73,5 % (200 preguntas) | lfm1.0 | Hugging Face (MLX) |
| LiquidAI/LFM3-1.7B (original) | 1,7B | 256K | 78,5 % (200 preguntas) | lfm1.0 | Hugging Face |
| LFM3-1.7B Plain 4-bit | 1,7B | 256K | 76,0 % (200 preguntas) | lfm1.0 | No disponible como repo separado en la información |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GPTQ 4-bit reduce la precisión: MMLU cae 5 puntos respecto al original y la perplejidad aumenta un 6,7 %.
- El autor señala que GPTQ no superó a la cuantización 4-bit simple en las pruebas realizadas, por lo que esta conversión no es necesariamente la mejor opción de cuantización.
- Las muestras de evaluación son pequeñas (200 y 50 preguntas), por lo que los resultados tienen margen de error.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no se han publicado tasas específicas.
- La licencia lfm1.0 es una licencia "other" con términos propios; es necesario revisar el archivo LICENSE antes de uso comercial.
- Esta versión está orientada a MLX y Apple Silicon; no se garantiza su funcionamiento en otros motores o plataformas.
- El modelo es solo de texto; no incluye las capacidades de visión o audio de otros miembros de la familia LFM3.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento (datos, RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danojose/LFM3-1.7B-MLX-GPTQ-Q4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
