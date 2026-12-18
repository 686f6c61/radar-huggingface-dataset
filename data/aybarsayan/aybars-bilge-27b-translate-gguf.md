# aybarsayan/Aybars-Bilge-27B-Translate-GGUF

## Resumen

Aybars-Bilge-27B-Translate-GGUF es una conversión no oficial a formato GGUF del modelo de traducción BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM (Turquía) y construido sobre Google Gemma 3. El modelo está especializado en traducción turco-inglés e inglés-turco, con especial énfasis en conocimiento específico del turco: entidades nombradas, términos locales, títulos y textos legales. La conversión, realizada por el usuario independiente aybarsayan, permite ejecutar el modelo localmente con llama.cpp, LM Studio u Ollama sin necesidad de parches.

La relevancia de esta ficha radica en que permite desplegar un modelo de traducción de 27.000 millones de parámetros en hardware de consumo (la cuantización Q4_K_M, de 16,6 GB, cabe en una GPU de 24 GB). El autor ha publicado una evaluación independiente de 12 pruebas con resultados medibles frente a modelos del mismo tamaño como Gemma 3 27B, Qwen 27B y TranslateGemma 27B, lo que facilita la comparación objetiva.

El modelo tiene 27.009.346.304 parámetros, soporta únicamente turco e inglés, y se distribuye bajo los términos de uso de Gemma más condiciones adicionales de TÜBİTAK Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 (no se detalla la configuración interna) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (8 bits, 28,7 GB) y Q4_K_M (4 bits, 16,6 GB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | gemma-terms-of-use-and-bilge-additional-terms (Gemma Terms of Use, Gemma Prohibited Use Policy y términos adicionales de TÜBİTAK Bilge) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM sobre Google Gemma 3. Se trata de un transformer denso de 27.000 millones de parámetros especializado en traducción entre turco e inglés. La model card de esta conversión no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información correspondería a la model card del modelo original.

La innovación destacable de esta ficha es la conversión a GGUF realizada de forma independiente: los archivos funcionan con llama.cpp estándar sin parches, emplean el tokenizador de Gemma 3 y llevan incrustada la plantilla de chat en formato Gemma 3. El autor señala que la cuantización Q4_K_M y la Q8_0 obtienen resultados casi idénticos en la prueba de entidades nombradas (43,6 % frente a 43,2 %), aunque en frases individuales pueden aparecer diferencias (por ejemplo, el título "How to Train Your Dragon 2" se traduce correctamente como "Ejderhanı Nasıl Eğitirsin 2" en Q8 y de forma errónea como "Nasıl Ejderhanı Eğitirsin 2" en Q4).

## Capacidades

- Traducción bidireccional turco-inglés e inglés-turco mediante instrucciones en lenguaje natural.
- Traducción de entidades nombradas, títulos y términos locales con conocimiento específico del turco.
- Traducción de textos legales manteniendo la integridad de las cifras (prueba de ida y vuelta TR→EN→TR).
- Traducción de turco otomano a turco moderno.
- Manejo de modismos y referencias culturales.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatible con endpoints y con la API de chat de llama-server (`/v1/chat/completions`).
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Traducción de documentación técnica y cadenas de interfaz de producto entre turco e inglés: el modelo se ha validado con cadenas de UI, correos y reseñas, y el prompt recomendado ("Translate the following segment into Turkish, without additional explanation.") produce salidas limpias sin explicaciones adicionales.
- Localización de contenidos legales: la prueba de ida y vuelta TR→EN→TR con 50 artículos legales obtiene 0,98 manteniendo las cifras intactas, lo que lo hace adecuado para borradores de contratos y textos normativos donde los números no pueden alterarse.
- Traducción de nombres propios y títulos de obras: lidera la prueba de entidades nombradas (EA-MT, 1.375 frases) con 43,6 % frente al 33,0 % de Gemma 3 27B, por lo que es útil en catálogos, bibliotecas y fichas de producto con nombres propios.
- Digitalización y modernización de textos en turco otomano: obtiene 34,7 % en la conversión de palabras otomanas a turco moderno (300 casos), por delante de Gemma 3 (31,0 %) y TranslateGemma (29,3 %).
- Despliegue en estaciones de trabajo sin GPU de gama alta: la cuantización Q4_K_M (16,6 GB) cabe en una GPU de 24 GB y funciona con llama.cpp, LM Studio u Ollama, lo que permite traducción local sin enviar datos a servicios en la nube.
- Traducción de correos y comunicaciones internas: el modelo maneja modismos (88,1 % en la prueba de modismos y cultura) y produce salidas no vacías ni corruptas (0 fallos en 60 frases de comprobación con Q8_0).
- Integración en pipelines de traducción por lotes: mediante `llama-server` con `-c 8192 --jinja` y temperatura 0 se obtiene un comportamiento determinista y reproducible para procesar volúmenes de texto.

## Benchmarks y rendimiento

Evaluación independiente de 12 pruebas realizada por el autor de la conversión con estos archivos GGUF, con modelos del mismo tamaño ejecutados localmente, los mismos prompts, temperatura 0 y jueces LLM ciegos cuando no era posible una puntuación basada en reglas.

| Prueba | BİLGE (este GGUF) | Modelos del mismo tamaño |
|---|---|---|
| Traducción de entidades nombradas (EA-MT, 1.375 frases) | 43,6 % (Q4_K_M) · 43,2 % (Q8_0) | Gemma 3 27B 33,0 % · Qwen3.8 27B 32,2 % · TranslateGemma 27B 28,8 % |
| Ida y vuelta de artículo legal TR→EN→TR con cifras intactas (50) | 0,98 (Q4_K_M) | Gemma 3 0,96 · Qwen3.5 0,96 · TranslateGemma 0,86 |
| Palabra en turco otomano → turco moderno (300) | 34,7 % (Q4_K_M) | Gemma 3 31,0 % · Qwen3.8 29,3 % · TranslateGemma 29,3 % |
| Traducción general, 60 textos, juez ciego (1-5) | 3,95 (Q8_0) | TranslateGemma 4,20 · Qwen3.5 4,17 · Gemma 3 4,03 |
| Modismos y cultura (63) | 88,1 % (Q4_K_M) | TranslateGemma 94,4 % · Qwen3.8 88,1 % · Gemma 3 87,3 % |

Resumen del autor: el modelo es más fuerte donde importa el conocimiento específico del turco (nombres, títulos, términos locales, cifras en textos legales) y queda por detrás de TranslateGemma en texto cotidiano y modismos.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,6 GB con Q4_K_M; 28,7 GB con Q8_0.
- Q4_K_M cabe en una GPU de 24 GB (el autor lo indica explícitamente).
- Q8_0 requiere 32 GB o más de VRAM, o bien ejecutar parte del modelo en CPU.
- GPU recomendadas: cualquier GPU con 24 GB o más para Q4_K_M (por ejemplo, RTX 3090, RTX 4090, A5000); para Q8_0 se necesitan GPUs de 32 GB o más (A100 40 GB, H100, RTX 6000 Ada).
- Opciones de despliegue: llama.cpp (sin parches, con `--jinja` y `-ngl 99`), LM Studio (búsqueda por `Aybars-Bilge-gemma3-27b-translate-GGUF`), Ollama (`ollama run hf.co/aybarsayan/Aybars-Bilge-gemma3-27b-translate-GGUF:Q4_K_M`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Aybars-Bilge-27B-Translate-GGUF | 27,0 B | tr, en | Gemma Terms + términos adicionales Bilge | GGUF en HF (conversión no oficial) | Mejor en entidades nombradas (43,6 %), textos legales (0,98) y turco otomano (34,7 %) |
| Gemma 3 27B | 27 B | multilingüe | Gemma Terms of Use | Pesos oficiales en HF | 33,0 % en entidades nombradas, 0,96 en legal, 31,0 % en otomano |
| TranslateGemma 27B | 27 B | multilingüe | No disponible en la información proporcionada | No disponible en la información proporcionada | 28,8 % en entidades nombradas, 4,20 en traducción general, 94,4 % en modismos |
| Qwen 27B (referido como Qwen3.8 / Qwen3.5 en la evaluación) | 27 B | multilingüe | No disponible en la información proporcionada | No disponible en la información proporcionada | 32,2 % en entidades nombradas, 4,17 en traducción general, 88,1 % en modismos |

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, aprobada, probada, certificada ni soportada por TÜBİTAK, TÜBİTAK BİLGEM ni Google.
- Restricciones de licencia: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y los términos adicionales de TÜBİTAK Bilge; las restricciones de uso de dichos términos son de aplicación a estos archivos.
- Solo soporta turco e inglés; no hay evidencia de capacidades multilingües más allá de ese par.
- Queda por detrás de TranslateGemma en traducción general (3,95 frente a 4,20) y en modismos y cultura (88,1 % frente a 94,4 %).
- La cuantización Q4 puede degradar frases individuales aunque las métricas agregadas sean casi idénticas a Q8 (ejemplo del título "How to Train Your Dragon 2").
- La longitud de contexto no está documentada en la información disponible; el ejemplo de despliegue usa 8.192 tokens.
- No se han documentado sesgos específicos ni tasas de alucinación en la información proporcionada.
- El modelo está orientado a traducción; no se documentan capacidades de tool calling, agentes ni visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aybarsayan/Aybars-Bilge-27B-Translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Evaluación independiente (código, datos y salidas): https://github.com/aybarsayan/bilge-testleri
- Vídeo de la evaluación (en turco): https://www.youtube.com/watch?v=Eq4Uchj-iC4
- Licencia Bilge: https://bilge.gov.tr/license
