# DeepNarra/Paham

## Resumen

DeepNarra Paham 1.0 (4.17M-A1.2M Elastic Edge) es un modelo de generacion de texto de muy pequeno tamano desarrollado por la organizacion DeepNarra. Con 4.171.887 parametros totales (4,17 millones), se posiciona como un modelo de borde (edge) disenado para inferencia de altisima velocidad en hardware modesto. Su arquitectura propietaria `DeepNarraPahamForCausalLM` combina un router elastico basado en entropia de Shannon con atencion hibrida GLA/DSA y un mecanismo de deliberacion latente continua.

El modelo se presenta bajo la designacion "The Sovereign Sage" y hace enfasis en una politica de evaluacion sin puntuaciones falsas ("Zero Fake Scores Policy"). Incorpora innovaciones como un router de tres marchas que ajusta el computo por token segun la entropia de la distribucion de probabilidad, y adaptadores GGUF-QLoRA intercambiables en caliente para aprendizaje continuo sin detener el servicio.

Es relevante por su enfoque en eficiencia extrema: un modelo de 4,17M de parametros con cuantizacion ternaria BitNet b1.58 (TQ1_0) que ocupa 0,81 MB en disco y reporta 1.680,7 tokens por segundo en una Tesla T4. La licencia Apache-2.0 facilita su adopcion comercial, aunque el modelo carece de benchmarks publicos verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraPahamForCausalLM: router elastico de 3 marchas por entropia de Shannon + atencion hibrida GLA/DSA (75% Lyapunov GLA + 25% GLM-5 IndexShare DSA) + deliberacion latente continua Coconut |
| Parametros totales | 4.171.887 (4,17M) |
| Parametros activos | ~1,2M (Gear 1) / ~2,5M (Gear 2) / 4,17M (Gear 3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BitNet b1.58 ternaria (TQ1_0, 1,58 bits/peso); safetensors en precision completa |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15,92 MB, 60 tensores), GGUF (0,81 MB, TQ1_0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con tres innovaciones principales. Primero, un router elastico de tres marchas que calcula la entropia de Shannon `H(x) = -sum p_i log(p_i)` por token y decide el nivel de computo: Gear 1 (H < 0,8) emite tokens de forma reflexiva sin bucles latentes; Gear 2 (0,8 <= H < 2,0) activa memoria recurrente GLA; Gear 3 (H >= 2,0) desencadena deliberacion latente completa en un espacio de fase simpléctico Coconut de 768 dimensiones. Segundo, una atencion hibrida que combina un 75% de Gated Linear Attention (GLA) con estado constante de 6,0 B por recurrencia y un 25% de Dynamic Sparse Attention (DSA) al estilo GLM-5, manteniendo un cache de estado `O(1)` denominado PahamStateCache. Tercero, un motor de salto especulativo que combina prediccion multi-token latente (k=4 MTP) con Prompt Lookup Decoding (k=50 PLD).

Los datos de entrenamiento citados en la model card incluyen HuggingFaceFW/fineweb-edu, CohereForAI/aya_collection y m-a-p/CodeFeedback-Filtered-Instruction. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El modelo incorpora un sistema de aprendizaje continuo mediante adaptadores GGUF-QLoRA intercambiables en caliente, con pesos base ternarios congelados e inicializacion de adaptadores con deriva cero (`B = 0`, `Delta = 0.0e+00`). No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa multi-token (k=4 MTP) y Prompt Lookup Decoding (k=50 PLD).
- Razonamiento adaptativo por token mediante el router de entropia: mayor computo en tokens de alta incertidumbre.
- Deliberacion latente continua en espacio de fase Coconut de 768 dimensiones para tareas complejas (Gear 3).
- Soporte multilingue (etiqueta "multilingual" ademas de "en"), aunque no se detallan los idiomas concretos.
- Aprendizaje continuo en produccion mediante adaptadores GGUF-QLoRA intercambiables en caliente sin detener el servicio.
- Inferencia de muy baja latencia (9,52 ms por paso en Tesla T4) adecuada para entornos de borde.
- No se menciona soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Clasificacion y filtrado de texto en tiempo real: con 1.680,7 tok/s en una T4 y un peso de 0,81 MB en formato ternario, el modelo puede procesar grandes volumenes de texto en pipelines de moderacion o etiquetado sin coste apreciable de GPU.
- Generacion de texto en dispositivos de borde: el tamano de 4,17M de parametros y la cuantizacion TQ1_0 permiten ejecutar el modelo en microcontroladores, Raspberry Pi o navegadores mediante Ollama o llama.cpp, habilitando asistentes locales sin conexion.
- Autocompletado de baja latencia en editores o IDE: los 9,52 ms de latencia por paso permiten sugerencias en tiempo real mientras el usuario escribe, con el router Gear 1 emitiendo tokens de forma reflexiva.
- Prototipado rapido de pipelines de NLP: al ser un modelo pequeno con licencia Apache-2.0 y formato GGUF, sirve para validar arquitecturas de generacion, routers de computo adaptativo y decodificacion especulativa antes de escalar a modelos mayores.
- Aprendizaje continuo en produccion: los adaptadores GGUF-QLoRA intercambiables en caliente permiten ajustar el modelo con datos nuevos (por ejemplo, feedback de usuarios) sin reiniciar el servicio ni recargar los pesos base.
- Experimentacion academica en eficiencia de atencion: la combinacion 75% GLA / 25% DSA con cache O(1) y el router de entropia son mecanismos que investigadores pueden estudiar y reproducir en un modelo de coste computacional minimo.
- Generacion de texto multilingue ligera: con soporte declarado para "multilingual" y entrenamiento sobre aya_collection, puede emplearse en tareas de generacion o traduccion basica en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de inferencia medidas:

| Metrica | Valor |
|---|---|
| Throughput | 1.680,7 tokens/s |
| Latencia por paso | 9,52 ms |
| Hardware de medida | 1x Tesla T4 |
| Deriva energetica (Coconut) | Delta E = 2,37e-16 |
| Deriva de inicializacion (QLoRA) | Delta = 0,0e+00 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion; el GGUF TQ1_0 ocupa 0,81 MB y el safetensors 15,92 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: Tesla T4 (medida reportada), cualquier GPU NVIDIA con al menos 1 GB de VRAM, iGPU y CPU moderna.
- Cabe en GPU consumer: si, en todas (GTX 1050, RTX 3060, RTX 4090, etc.), asi como en dispositivos Apple Silicon y Raspberry Pi.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp (formato GGUF TQ1_0), transformers con safetensors, y cualquier runtime compatible con GGUF.
- Latencia y throughput: 9,52 ms por paso y 1.680,7 tok/s en Tesla T4 segun la model card; en hardware inferior el rendimiento sera proporcionalmente menor, aunque el reducido tamano sugiere latencias muy bajas en la mayoria de plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento fiable. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos de menos de 10M de parametros):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepNarra Paham 1.0 | 4,17M | no disponible | Apache-2.0 | safetensors, GGUF | Router de entropia, atencion hibrida GLA/DSA, QLoRA en caliente |
| SmolLM-135M | 135M | 2.048 tokens | Apache-2.0 | safetensors, GGUF | Modelo pequeno de Hugging Face, ampliamente adoptado |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache-2.0 | safetensors, GGUF | Mayor tamano, requiere mas VRAM |
| Qwen2.5-0.5B | 0,5B | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Contexto largo, mas parametros |

La comparacion directa de rendimiento no es posible sin benchmarks publicados. Paham destaca por su tamano extremadamente reducido y su cuantizacion ternaria, pero carece de datos de calidad que permitan situarlo frente a alternativas consolidadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad que permitan estimar su rendimiento real en tareas downstream.
- Capacidad limitada por tamano: con 4,17M de parametros, el conocimiento factual y la coherencia en generaciones largas seran muy inferiores a modelos de cientos de millones o miles de millones de parametros.
- Riesgo elevado de alucinacion: los modelos de este tamano tienen propension a generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Longitud de contexto no especificada: se desconoce la ventana maxima, lo que impide planificar su uso en tareas que requieran contexto largo.
- Idiomas no detallados: la etiqueta "multilingual" no especifica que idiomas estan cubiertos ni con que calidad; el espanol no esta confirmado.
- Terminologia de la model card no verificable: conceptos como "Coconut Symplectic Phase Space", "Awake Continuum" o "Omniversal Synthesis" no cuentan con publicacion tecnica ni paper asociado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar las atribuciones de los datasets upstream (fineweb-edu, aya_collection, CodeFeedback-Filtered-Instruction) segun sus propias licencias.
- Madurez del proyecto: 164 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion comunitaria ni de validacion independiente.
- No se menciona soporte de tool calling, agentes ni function calling, por lo que no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Paham
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset aya_collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Licencia Apache-2.0: http://www.apache.org/licenses/LICENSE-2.0
