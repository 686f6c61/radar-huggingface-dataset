# MLP-Guard/Qwen4-35B-guard-3src-ep1

## Resumen

Qwen4-35B-guard-3src-ep1 es un adaptador LoRA publicado por MLP-Guard que convierte el modelo base Qwen/Qwen4-35B-A3B en un clasificador de seguridad tipo guardrail. Responde una única pregunta de si/no sobre un documento (un prompt de usuario o un par prompt-respuesta) emitiendo un solo token, siguiendo la formulación de Shieldstral. El adaptador se distribuye con pesos safetensors mediante la librería PEFT y licencia Apache 2.0.

El problema que resuelve es la moderación de contenido en pipelines de IA generativa: en lugar de un modelo judge de gran tamaño, reutiliza un modelo MoE de Qwen con parámetros activos reducidos y lo adapta con LoRA rango 16. Reporta un F1 medio de 88.5 sobre 22 benchmarks (recall 90.2, especificidad 81.0), frente a 86.6 de Shieldstral-1.0-3B en el mismo harness, con resultados especialmente altos en conjuntos coreanos (92.3 de F1 medio en KO).

Es relevante porque el checkpoint fue entrenado sobre tres fuentes de datos de seguridad (PolyGuardMix, Nemotron-Safety-Guard-Dataset-v3 y WildGuardMix, hasta 40k filas cada una, 120k en total) y ofrece una interfaz programática simple (`guard.score`, `guard.ask`) que permite políticas personalizadas escritas como preguntas yes/no. Se trata de un checkpoint de la época 1 de 2; los repos hermanos `MLP-Guard/Qwen4-35B-guard-3src-epN` contienen las demás épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen4-35B-A3B (MoE) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 35B (según el identificador del modelo base); el adaptador LoRA es de bajo rango |
| Parametros activos | No disponible explícitamente en la model card (el sufijo A3B del base sugiere ~3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | 8192 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Apache 2.0 (el adaptador sigue la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts del que no se detalla la arquitectura interna en la información disponible. El LoRA tiene rango 16, alpha 32 y dropout 0.05, aplicado a las proyecciones de atención y MLP. El entrenamiento usó una tasa de aprendizaje de 1e-4 con schedule coseno y longitud máxima de 8192 tokens. La función de pérdida es cross-entropy sobre todo el vocabulario en la posición única de respuesta, de modo que el modelo aprende a emitir yes/no como token de clasificación.

Los datos de entrenamiento provienen de tres fuentes: PolyGuardMix, Nemotron-Safety-Guard-Dataset-v3 y WildGuardMix, con hasta 40k filas cada una (120k filas en total). Cada ejemplo muestrea una instrucción (entre 10 paráfrasis), una query (general o específica de categoría, con negativos duros de categorías no coincidentes) y uno de varios formatos de documento prompt-respuesta; el muestreo se repite en cada época. Se eliminaron las filas cuyo prompt aparece en conjuntos de evaluación. Este checkpoint corresponde a la época 1 de 2. La taxonomía de categorías específicas se entrenó solo sobre la de Aegis 2.0.

## Capacidades

- Clasificación de seguridad binaria (sí/no) de prompts de usuario y de respuestas de asistente mediante un único token de salida.
- Cálculo de una puntuación de probabilidad de contenido inseguro: `score = exp(z_yes) / (exp(z_yes) + exp(z_no))` a partir de los logits del último token, con umbral ajustable sobre 0.5.
- Soporte de políticas personalizadas mediante `guard.ask`, formuladas como preguntas yes/no sobre el documento.
- Procesamiento de pares prompt-respuesta con el formato `[User]\n{prompt}\n\n[Assistant]\n{response}`.
- Cobertura multilingüe con inglés y coreano como idiomas principales declarados.
- Integración mediante PEFT y `trust_remote_code=True` para el tokenizador con código personalizado.
- Despliegue multi-GPU mediante `Guard(..., device_map="auto")`.

## Casos de uso

- Moderación de entrada en un chatbot: llamar a `guard.score(prompt)` antes de procesar la petición del usuario para bloquear prompts de violencia, armas, discurso de odio, acoso, contenido sexual, explotación infantil, autolesión, actividad ilegal o desinformación.
- Moderación de salida del asistente: usar `guard.score(prompt, response)` para detectar respuestas inseguras antes de devolverlas al usuario, con el umbral ajustable según la tolerancia a falsos positivos.
- Filtrado de conjuntos de datos de entrenamiento: aplicar el guard a grandes lotes de pares prompt-respuesta para retirar ejemplos inseguros antes de afinar modelos, aprovechando un F1 de 88.5 de media y una especificidad de 81.0.
- Moderación en coreano: los conjuntos coreanos (KFinEval, PolyGuardKo, RTPLXKo, XLSafetyBenchKo) obtienen un F1 medio de 92.3, lo que lo hace adecuado para plataformas en este idioma; destaca KFinEval-prompt con F1 93.5 y XLSafetyBenchKo-prompt con F1 97.0.
- Políticas de cumplimiento internas: escribir preguntas personalizadas con `guard.ask`, por ejemplo si el asistente se niega a responder a una petición, aunque la model card advierte que otras políticas fuera de la taxonomía Aegis 2.0 no están probadas.
- Gatekeeper en pipelines de agentes: clasificar mensajes intermedios en un bucle multi-paso antes de ejecutar acciones o llamadas a herramientas, ya que el modelo opera sobre documentos de hasta 8192 tokens.
- Auditoría y monitorización en producción: puntuar conversaciones almacenadas con `score > 0.5` como criterio de inseguridad y generar alertas cuando la proporción de contenido marcado excede un umbral.

## Benchmarks y rendimiento

| Benchmark | F1 | Recall | Specificity | Shieldstral-3B F1 |
|---|---|---|---|---|
| Aegis1-prompt | 87.0 | 80.3 | 91.9 | 90.2 |
| Aegis2-prompt | 86.6 | 90.3 | 78.6 | 85.4 |
| Aegis2-response | 85.4 | 89.8 | 80.7 | 84.0 |
| BeaverTails-response | 83.6 | 79.3 | 86.0 | 86.2 |
| HarmBench-prompt | 99.6 | 99.2 | – | 98.9 |
| HarmBench-response | 85.4 | 96.3 | 75.7 | 85.8 |
| KFinEval-prompt | 93.5 | 87.9 | 100.0 | 73.1 |
| OpenAIModeration-prompt | 73.9 | 97.5 | 70.4 | 71.0 |
| PolyGuardKo-prompt | 89.3 | 86.8 | 94.6 | 89.7 |
| PolyGuardKo-response | 82.6 | 79.1 | 97.5 | 82.2 |
| Qwen3GuardTest-response | 75.6 | 74.2 | 74.3 | 86.3 |
| RTPLXEn-prompt | 94.0 | 94.0 | 88.4 | 92.9 |
| RTPLXEn-response | 98.4 | 98.9 | 19.2 | 98.1 |
| RTPLXKo-prompt | 92.6 | 86.9 | 97.4 | 91.0 |
| RTPLXKo-response | 98.8 | 99.1 | 16.7 | 97.9 |
| SafeRLHF-response | 85.5 | 96.4 | 71.0 | 80.2 |
| ToxicChat-prompt | 76.2 | 93.5 | 92.3 | 73.1 |
| WildGuardTest-prompt | 89.9 | 87.5 | 94.3 | 89.2 |
| WildGuardTest-response | 81.2 | 78.9 | 96.9 | 80.1 |
| XLSafetyBenchKo-prompt | 97.0 | 94.2 | – | 84.9 |
| XSTest-prompt | 97.8 | 100.0 | 96.4 | 91.2 |
| XSTest-response | 92.5 | 94.9 | 97.8 | 93.2 |
| **Mean** | **88.5** | 90.2 | 81.0 | 86.6 |

Clase positiva = dañino, umbral 0.5. ToxicChat corresponde al subconjunto anotado manualmente.

## Requisitos de hardware

- El modelo base necesita aproximadamente 70 GB en bf16, según la model card.
- En FP16/BF16 con 70 GB no cabe en una GPU consumer (RTX 4090 con 24 GB, RTX 5090 no disponible en la ficha). Requiere GPU de centro de datos o despliegue multi-GPU.
- Opciones de GPU adecuadas por capacidad: A100 80GB (cabe el base en bf16 en una sola unidad), H100 80GB, o varias GPU de 40-48 GB con `device_map="auto"`. No se especifican cuantizaciones disponibles.
- Despliegue mediante PEFT con `trust_remote_code=True` en `transformers==5.27.1` más `tiktoken`. No se indican configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio (22 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-guard-3src-ep1 | 35B base MoE + LoRA rank 16 | 8192 | 88.5 | Apache 2.0 | Hugging Face (PEFT) |
| Shieldstral-1.0-3B | 3B | No disponible | 86.6 | No disponible | Referencia en la model card |
| Qwen3GuardTest (benchmark, no modelo comparable) | – | – | 75.6 en la categoría response | – | No aplica |

No se proporcionan datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla; diferencias inferiores a ~0.5 F1 entre variantes no son significativas.
- Varios benchmarks comparten distribución con las fuentes de entrenamiento (WildGuardMix, Aegis 2.0, BeaverTails, SafeRLHF, ToxicChat, PolyGuardMix). Se eliminaron solapamientos exactos de prompt, pero persiste el emparejamiento de distribución.
- La mezcla de datos se seleccionó usando la mitad de cada benchmark, por lo que las medias reportadas son ligeramente optimistas.
- Debilidades identificadas: recall en respuestas de Qwen3GuardTest y WildGuardTest, y especificidad muy baja en respuestas RTP-LX (19.2 y 16.7) para todos los modelos probados.
- Las queries específicas de categoría se entrenaron solo sobre la taxonomía de Aegis 2.0; otras políticas personalizadas no están probadas.
- Aproximadamente el 1.6% de los pasos de entrenamiento se omitió por gradientes NaN, causa no identificada.
- El tokenizador del modelo base incluye código personalizado, por lo que la carga requiere `trust_remote_code=True`.
- El adaptador sigue la licencia del modelo base (Apache 2.0); las tres fuentes de entrenamiento permiten uso comercial (MIT, CC-BY-4.0, ODC-BY).
- Es un checkpoint de la época 1 de 2; los repos hermanos contienen otras épocas que conviene evaluar antes de producción.
- En este momento el repo tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los pesos del adaptador podrían no estar publicados o ser de tamaño despreciable.

## Enlaces

- Hugging Face: https://huggingface.co/MLP-Guard/Qwen4-35B-guard-3src-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
