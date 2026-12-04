# jaydeepb/pythia-1.4b-enron-run1

## Resumen

pythia-1.4b-enron-run1 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, publicado por Jaydeep Borkar en el marco del articulo "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo destinado a uso general, sino un artefacto de investigacion concebido para estudiar la memorizacion de datos de entrenamiento: se ha entrenado una epoca sobre una muestra de un millon de secuencias de 128 tokens del corpus de correos de Enron (corbt/enron-emails), con el objetivo de identificar que secuencias memoriza el modelo y usar esa informacion para entrenar un clasificador que prediga la memorizacion a partir del modelo base, antes del ajuste.

El modelo conserva la arquitectura GPT-NeoX del Pythia original, con 1.414.647.808 parametros (aproximadamente 1,4 mil millones) y pesos en formato safetensors. El repositorio ocupa 2,8 GB y esta publicado bajo licencia Apache 2.0. La relevancia actual es metodologica: ofrece un punto de referencia reproducible para investigar privacidad, filtracion de datos y memorizacion en modelos de lenguaje de escala pequena, un tema central en el debate sobre el entrenamiento con datos personales.

No debe confundirse con un modelo conversacional o de proposito general: su valor reside en ser un instrumento controlado para medir que aprende de memoria un transformer al ajustarse sobre texto sensible, y en servir de base para el clasificador de prediccion de memorizacion descrito en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1,4 mil millones de parametros. El ajuste fino se realizo durante una unica epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas del dataset corbt/enron-emails, con tasa de aprendizaje 5e-5 y planificador coseno. No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado estandar orientado a la memorizacion de secuencias concretas.

La innovacion no esta en la arquitectura sino en el uso experimental del modelo: las secuencias que memoriza se emplean para entrenar un clasificador que predice, a partir del modelo base y antes del ajuste, que ejemplos seran memorizados. Esto convierte al modelo en una pieza de un pipeline de investigacion sobre prediccion de memorizacion, no en un producto final.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer decoder-only de 1,4 mil millones de parametros.
- Memorizacion de secuencias del corpus de Enron, que es precisamente el comportamiento que el modelo esta disenado para exhibir y estudiar.
- Capacidad de servir como referencia controlada para experimentos de privacidad y filtracion de datos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue especifica; el entrenamiento se realiza sobre correos en ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: analizar que secuencias concretas reproduce el modelo tras una epoca de ajuste y correlacionarlas con caracteristicas del corpus, como longitud, repeticion o entidades nombradas.
- Entrenamiento de clasificadores de prediccion de memorizacion: usar las secuencias memorizadas como etiquetas positivas para entrenar el clasificador descrito en el paper y evaluar su capacidad predictiva sobre el modelo base.
- Auditoria de privacidad en pipelines de datos: reproducir el experimento con otros corpus para medir el riesgo de filtracion de informacion personal antes de ajustar modelos mayores.
- Estudios de extraccion de datos de entrenamiento (data extraction): comprobar la eficacia de tecnicas de ataque que intentan recuperar texto del corpus a partir de consultas al modelo.
- Docencia y formacion: ilustrar de forma reproducible como un ajuste fino breve sobre texto sensible induce memorizacion medible en un modelo pequeno.
- Reproducibilidad de resultados academicos: servir como Run 1 de referencia para replicar o contrastar los resultados del articulo en EACL 2027.
- Evaluacion de mitigaciones: comparar tasas de memorizacion antes y despues de aplicar tecnicas de deduplicacion o filtrado sobre el corpus de Enron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 5,6 GB solo para pesos, mas memoria para activaciones y cache.
- VRAM estimada en fp16/bf16: aproximadamente 2,8 GB para pesos, con margen adicional para el contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,4 GB; en 4 bits, en torno a 0,7-0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16, como RTX 3060, RTX 4060 o superiores; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye la etiqueta endpoints_compatible), llama.cpp y Ollama si se generan pesos GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-enron-run1 | 1,4 B | no disponible | Investigacion de memorizacion | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1,4 B | 2048 tokens (modelo base original) | Modelo base de proposito general para investigacion | Apache 2.0 | Hugging Face |
| Otros ajustes de Pythia sobre Enron | no disponible | no disponible | Experimentos de memorizacion | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado para memorizar y reproducir contenido del corpus de Enron; puede generar texto que corresponda a correos reales, con implicaciones de privacidad.
- No es adecuado para uso en produccion como asistente conversacional: su calidad general fuera del dominio de correos no esta evaluada.
- Riesgo elevado de alucinacion y de reproduccion literal de fragmentos del corpus de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Pythia y los del corpus de Enron, que contiene comunicaciones corporativas de una empresa estadounidense.
- Limitacion de contexto: el ajuste se realizo con secuencias de 128 tokens, por lo que el rendimiento en contextos mas largos no esta garantizado.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero el contenido memorizado del corpus de Enron puede estar sujeto a restricciones legales y de privacidad ajenas a la licencia.
- El modelo esta vinculado a un articulo academico concreto; su utilidad fuera del contexto de ese experimento es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-enron-run1
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset: https://huggingface.co/datasets/corbt/enron-emails
