# BeardedMonster/gemma-3-1b-science-translate-best

## Resumen

`gemma-3-1b-science-translate-best` es un modelo de traducción inglés a lenguas africanas desarrollado por BeardedMonster (Aletheia AI), afinado sobre la base `gemma-3-1b-science-sft`, que a su vez deriva del modelo general `gemma-3-1b-translate-best`. El modelo parte de la arquitectura Gemma 3 de Google (transformer decoder-only, 999.885.952 parámetros según los pesos en safetensors) y está especializado en texto científico y académico, incluyendo la traducción de artículos completos, no solo frases sueltas.

La relevancia del modelo radica en su cobertura: admite 125 etiquetas de idioma de un solo token (formato `<iso>`, por ejemplo `<yor>`), con entrenamiento específico de ciencia en seis lenguas (amh, hau, lug, nso, yor y zul) y comportamiento equivalente al modelo general en el resto. En la evaluación sobre AfriScience-MT, el modelo alcanza un chrF medio de 53,11 a nivel de frase en esas seis lenguas (frente a 50,76 del modelo general) y 54,70 en traducción de artículos completos, con una tasa de finalización del 96%.

El modelo está pensado exclusivamente para la dirección inglés a lengua africana, con decodificación greedy y prompts de una sola frase o párrafo corto, aunque el mismo formato de prompt funciona para documentos largos si se ajusta `max_new_tokens` y la longitud máxima del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parámetros totales | 999.885.952 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación permitió hasta 7.168 tokens nuevos; `max_model_len=4096` en el ejemplo de vLLM) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; el ejemplo usa `dtype=torch.bfloat16`) |
| Idiomas soportados | 125 etiquetas de idioma, dirección inglés → lengua africana; entrenamiento científico específico en amh, hau, lug, nso, yor y zul |
| Licencia | `other`: uso comercial libre con atribución obligatoria ("Translation models by Aletheia AI" y cita del paper); se aplican además los Términos de Uso y la Política de Uso Prohibido de Gemma |
| Formato de pesos | safetensors (librería transformers); compatible con text-generation-inference y endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, con 999.885.952 parámetros y pesos en bfloat16. Se construye en dos fases: primero un ajuste fino supervisado sobre el dataset AfriScience-MT a partir de `gemma-3-1b-translate-best`, y después un entrenamiento con aprendizaje por refuerzo (GRPO) sobre prompts de ciencia, según indican las etiquetas del repositorio y la model card.

La innovación principal es el uso de 125 etiquetas de idioma de un solo token (`<yor>`, `<hau>`, etc.) como entradas ordinarias del vocabulario, lo que permite que el modelo emita el marcador de idioma de salida como un único token y que `skip_special_tokens=True` no lo elimine. El prompt de entrenamiento es un único turno de usuario con el formato `Translate the text to {Language name}:  {English text}` (dos espacios tras los dos puntos), y el modelo responde con la etiqueta de idioma seguida de la traducción y `<end_of_turn>`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de AfriScience-MT y los prompts científicos.

## Capacidades

- Traducción de inglés a lenguas africanas en las 125 etiquetas de idioma soportadas, con marcador de idioma de salida de un solo token.
- Traducción especializada de texto científico y académico en amh, hau, lug, nso, yor y zul, con rendimiento en el resto de lenguas dentro de 0,25 chrF++ del modelo general.
- Traducción de documentos completos (artículos científicos) en un solo turno de usuario, con finalización del 96% en las pruebas de AfriScience-MT.
- Traducción frase a frase o párrafo corto con decodificación greedy, recomendada para mayor robustez.
- Generación de texto multilingüe en el formato de chat de Gemma 3 (`<start_of_turn>user` / `<start_of_turn>model`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de artículos científicos al yoruba, hausa, amhárico, luganda, sotho septentrional o zulú: el modelo puede recibir el texto completo en un único turno y generar la traducción con `max_new_tokens` ajustado a aproximadamente 1,2 veces la longitud del inglés en tokens, lo que lo hace adecuado para revistas y repositorios académicos que quieran publicar versiones en lenguas africanas.
- Localización de material educativo y divulgación científica: al estar entrenado con GRPO sobre prompts de ciencia, mantiene terminología técnica mejor que un traductor general en las seis lenguas con entrenamiento específico.
- Traducción por frases en pipelines de producción: para textos donde la robustez importa más que la coherencia global, dividir el documento en frases y usar `max_new_tokens=256` con decodificación greedy reduce el riesgo de respuestas truncadas.
- Generación de subtítulos y contenido audiovisual: el prompt de una sola frase encaja con la traducción de diálogos cortos a lenguas como swahili, zulú o afrikáans, con la etiqueta de idioma como marcador de salida fácil de eliminar con una expresión regular.
- Atención al cliente y soporte multilingüe en mercados africanos: el modelo puede traducir respuestas de un sistema en inglés a la lengua del usuario final, con la ventaja de que la etiqueta de idioma de salida permite enrutar la respuesta sin ambigüedad.
- Investigación lingüística y evaluación de traducción automática de bajos recursos: al cubrir 125 lenguas africanas con un modelo de 1B parámetros, sirve como línea base ligera para experimentos de traducción de bajos recursos y para comparar con modelos mayores.
- Despliegue en infraestructura modesta: con menos de 1.000 millones de parámetros y pesos en bfloat16, es viable en una única GPU consumer para servir traducciones de frases o párrafos con baja latencia.

## Benchmarks y rendimiento

| Benchmark | Métrica | Este modelo | Modelo general (`gemma-3-1b-translate-best`) |
|---|---|---|---|
| AfriScience-MT test, nivel de frase (media de 6 lenguas) | chrF | 53,11 | 50,76 |
| AfriScience-MT test, artículos completos | chrF | 54,70 | 44,81 |
| AfriScience-MT test, artículos completos | Tasa de finalización | 96% | 93% |
| FLORES+ devtest | chrF++ | 35,15 | 35,28 |
| NTREX | chrF++ | 40,09 | No disponible |
| MAFAND | chrF++ | 44,45 | No disponible |

En las pruebas de artículos completos, la tasa de finalización por lengua fue de 0,93 en amhárico y 0,89 en yoruba sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y 999.885.952 parámetros, el modelo ocupa aproximadamente 2 GB solo en pesos; el repositorio completo pesa 4,1 GB. La VRAM real depende del contexto y del tamaño de lote.
- GPU recomendadas: una GPU consumer con al menos 8 GB de VRAM es suficiente para inferencia en bfloat16 con contexto moderado; para servir con vLLM y lotes grandes se recomienda una A100, H100 o L40S.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre ajustando `max_model_len`.
- Opciones de despliegue: transformers (>= 4.56), vLLM (con `max_model_len` configurado), text-generation-inference (el repositorio está etiquetado como `text-generation-inference` y `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni GGUF en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-3-1b-science-translate-best` | 999.885.952 | No disponible | Traducción inglés → 125 lenguas africanas, ciencia | Uso comercial con atribución + términos de Gemma | Hugging Face |
| `gemma-3-1b-translate-best` (modelo base general) | No disponible | No disponible | Traducción inglés → lenguas africanas, general | No disponible | Hugging Face |
| `gemma-3-1b-science-sft` (modelo base SFT) | No disponible | No disponible | Ajuste fino científico previo al RL | No disponible | Hugging Face |
| Gemma 3 1B original (Google) | ~1B | No disponible | Modelo general multilingüe | Términos de Gemma | Hugging Face |

La comparación directa con alternativas de traducción de lenguas africanas de bajos recursos (por ejemplo, modelos NLLB o M2M100) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a lenguas africanas; no se documenta la dirección inversa ni la traducción entre lenguas africanas.
- El entrenamiento científico específico cubre únicamente seis lenguas (amh, hau, lug, nso, yor, zul); en el resto el comportamiento es el del modelo general, con rendimiento inferior en texto científico.
- En artículos completos, el 4% de los documentos de test no finalizaron la generación (amh 0,93 y yor 0,89 en test); es necesario comprobar la ausencia de `<end_of_turn>` y recurrir a la traducción frase a frase como respaldo.
- El prompt requiere el nombre del idioma en inglés y exactamente dos espacios tras los dos puntos; usar el código ISO en el prompt no está soportado.
- Riesgo de alucinación y de deriva en textos largos, especialmente si se supera la longitud de contexto efectiva o si `max_new_tokens` no se ajusta a la longitud esperada.
- La licencia exige atribución explícita ("Translation models by Aletheia AI") y la cita del paper en productos, servicios o publicaciones, además de cumplir los Términos de Uso y la Política de Uso Prohibido de Gemma.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026, por lo que su validación por la comunidad es todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-1b-science-translate-best
- Modelo base general: https://huggingface.co/BeardedMonster/gemma-3-1b-translate-best
- Modelo base SFT: https://huggingface.co/BeardedMonster/gemma-3-1b-science-sft
- Términos de Uso de Gemma: no disponible en la información proporcionada
- Paper asociado (citado en la licencia): no disponible en la información proporcionada
