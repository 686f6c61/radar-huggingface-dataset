# Attahir/AfribSenti

## Resumen

AfriSenti-AfriBERTa-Large-MFT es un modelo de clasificación de sentimiento multilingüe desarrollado por el usuario Attahir y publicado en Hugging Face. Se construye sobre el encoder castorini/afriberta_large, un transformer preentrenado específicamente para lenguas africanas, y se afina mediante una estrategia de ajuste fino multilingüe completo (Multilingual Fine-Tuning, MFT) sobre el conjunto de datos AfriSenti. El modelo resuelve la clasificación de sentimiento en tres clases (positivo, negativo y neutro) para 14 lenguas africanas y variantes lingüísticas, incluyendo amhárico, árabe argelino, árabe marroquí, hausa, igbo, kinyarwanda, oromo, pidgin nigeriano, portugués mozambiqueño, suajili, tigriña, xitsonga, twi y yoruba.

El modelo tiene 125.633.283 parámetros totales y un tamaño de repositorio de 0,5 GB, con pesos en formato safetensors. Su relevancia radica en que aborda la clasificación de sentimiento en lenguas de bajos recursos, un ámbito donde los modelos multilingües genéricos rinden de forma desigual. El autor lo presenta como la línea base convencional de parámetros compartidos frente a cinco configuraciones basadas en mezcla de expertos (MoE) evaluadas en la misma investigación, lo que permite comparar si la especialización por expertos aporta ventajas frente al aprendizaje multilingüe compartido.

La arquitectura es un transformer encoder con un único cabezal de clasificación compartido, sin expertos específicos por lengua. El modelo se distribuye con licencia MIT y está pensado para investigación y aplicaciones de análisis de opiniones en texto africano multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (AfriBERTa-large) con cabezal de clasificación compartido |
| Parametros totales | 125.633.283 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión completa; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Multilingüe: amh, arq, ary, hau, ibo, kin, orm, pcm, por, swa, tir, tso, twi, yor |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder transformer con parámetros compartidos. El encoder preentrenado AfriBERTa-large extrae representaciones contextuales del texto y la representación agrupada del token [CLS] se pasa a un único cabezal de clasificación que produce logits para las tres clases de sentimiento; tras aplicar softmax se obtienen las probabilidades de clase. No hay enrutamiento por expertos ni cabezales específicos por lengua: todos los idiomas comparten el mismo encoder y el mismo cabezal, lo que favorece la transferencia de conocimiento entre lenguas.

El ajuste fino es completo (full fine-tuning) sobre un corpus multilingüe unificado que combina los datos de las 14 lenguas del dataset AfriSenti (112.515 instancias). La configuración de entrenamiento documentada incluye longitud máxima de secuencia de 256 tokens, optimizador AdamW, tasa de aprendizaje de 1e-5, 5 épocas, tamaño de lote de 16 en entrenamiento y 32 en evaluación. La métrica principal es el Macro-F1, elegida para compensar desequilibrios en la distribución de clases. El modelo forma parte de un estudio comparativo entre ajuste fino multilingüe y especialización por expertos; según la model card, el ajuste fino multilingüe supera a las cinco configuraciones MoE evaluadas con AfriBERTa-large en AfriSenti.

## Capacidades

- Clasificación de sentimiento en tres clases (positivo, negativo, neutro) con salida de probabilidades por clase.
- Cobertura de 14 lenguas y variantes africanas en un único modelo compartido.
- Transferencia cross-lingual gracias al encoder multilingüe y al cabezal compartido.
- Procesamiento de textos de hasta 256 tokens por muestra.
- Inferencia estándar con la librería transformers (pipeline text-classification) y compatibilidad con endpoints.
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No dispone de modo de razonamiento ni capacidades de agente multi-paso.
- No tiene capacidades de visión ni audio.

## Casos de uso

- Análisis de opiniones en redes sociales africanas: clasificar tuits y comentarios en suajili, hausa o yoruba para monitorizar la percepción de marca, aprovechando la cobertura multilingüe en un solo modelo.
- Moderación de contenido y detección de toxicidad indirecta: usar la clase negativa como señal para priorizar revisiones humanas en comunidades multilingües de África subsahariana.
- Investigación en procesamiento de lenguas de bajos recursos: servir como línea base reproducible (Macro-F1 medio de 61,4 %) para comparar con arquitecturas MoE u otros encoders.
- Análisis de encuestas y feedback de clientes: procesar respuestas abiertas en portugués mozambiqueño, pidgin nigeriano o twi para extraer polaridad a escala.
- Monitorización de reputación en medios locales: ingerir titulares y artículos cortos (hasta 256 tokens) en amhárico, tigriña o kinyarwanda y agregar tendencias de sentimiento por región.
- Enriquecimiento de datasets para entrenamiento posterior: etiquetar automáticamente grandes volúmenes de texto africano y usar esas etiquetas como datos débilmente supervisados en pipelines de destilación o ajuste.
- Sistemas de alerta temprana en ayuda humanitaria: detectar sentimiento negativo en conversaciones públicas durante crisis en regiones donde predominan estas lenguas, con revisión humana posterior.

## Benchmarks y rendimiento

Resultados de Macro-F1 por lengua reportados en la model card sobre AfriSenti con AfriBERTa-large y ajuste fino multilingüe:

| Lengua | Macro-F1 (%) |
|---|---:|
| Amhárico (amh) | 60,3 |
| Árabe argelino (arq) | 55,9 |
| Árabe marroquí (ary) | 66,4 |
| Hausa (hau) | 78,6 |
| Igbo (ibo) | 80,3 |
| Kinyarwanda (kin) | 61,3 |
| Oromo (orm) | 44,9 |
| Pidgin nigeriano (pcm) | 60,6 |
| Portugués mozambiqueño (por) | 56,2 |
| Suajili (swa) | 48,8 |
| Tigriña (tir) | 59,5 |
| Xitsonga (tso) | 58,5 |
| Twi (twi) | 52,8 |
| Yoruba (yor) | 75,4 |
| **Media** | **61,4** |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB de pesos, con margen para lotes grandes.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L4; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline text-classification), Hugging Face Inference Endpoints (el tag endpoints_compatible lo indica), TGI para servir el modelo, y exportación a ONNX para inferencia optimizada. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (125 M de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriSenti-AfriBERTa-Large-MFT (este) | 125,6 M | 256 tokens | Encoder compartido + cabezal único, 14 lenguas | MIT | Hugging Face |
| Configuraciones MoE del mismo estudio (AfriBERTa-large) | No disponible | 256 tokens | Mezcla de expertos por lengua/grupo | No disponible | No disponible |
| Modelos multilingües genéricos tipo XLM-R base | ~278 M | 512 tokens | Encoder multilingüe generalista | MIT | Hugging Face |

La model card indica que el ajuste fino multilingüe supera a las cinco configuraciones MoE evaluadas con AfriBERTa-large en AfriSenti, aunque no se aportan las cifras concretas de esas configuraciones. No se dispone de comparaciones numéricas con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual por lengua: oromo (44,9 %) y suajili (48,8 %) quedan muy por debajo de igbo (80,3 %) o hausa (78,6 %), lo que limita su uso en esas lenguas sin revisión.
- Sesgos de dominio: el entrenamiento se basa en AfriSenti, mayoritariamente texto de redes sociales; el rendimiento puede degradarse en otros registros (legal, médico, literario).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o con ironía.
- Límite de contexto de 256 tokens: textos más largos deben truncarse o dividirse, lo que puede perder información relevante.
- Cobertura lingüística restringida a las 14 lenguas del dataset; no generaliza a otras lenguas africanas no incluidas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset AfriSenti y del encoder base castorini/afriberta_large.
- Modelo de investigación con pocas descargas (46) y sin validación externa; para producción se recomienda evaluar en el dominio concreto antes de desplegar.
- No incluye pesos cuantizados ni formatos alternativos, lo que puede complicar el despliegue en entornos sin PyTorch/transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfribSenti
- Encoder base AfriBERTa-large: https://huggingface.co/castorini/afriberta_large
- Dataset AfriSenti: https://huggingface.co/datasets/masakhane/afrisenti
- Repositorio Masakhane (AfriSenti): https://github.com/masakhane-io/afrisenti
- Paper de AfriSenti: https://arxiv.org/abs/2302.08956
- Paper de AfriBERTa: https://arxiv.org/abs/2103.15606
