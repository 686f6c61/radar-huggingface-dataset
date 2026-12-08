# haruuuuu-1256/sweet-zenz-v1.1-small

## Resumen

sweet-zenz-v1.1-small es un modelo de conversión kana-kanji (かな漢字変換) desarrollado por el usuario haruuuuu-1256, pensado para integrarse en el motor de conversión de entrada japonesa Zenzai (del proyecto AzooKey). Se trata de un ajuste fino del modelo sweet-zenz-v1-small, que a su vez deriva de zenz-v3.1-small de Miwa-Keita. Con aproximadamente 90 millones de parámetros (90.450.432 según los pesos en safetensors), es un modelo pequeño y especializado, no un LLM de propósito general.

El modelo resuelve un problema muy concreto: mejorar la precisión de la conversión de lecturas en kana a su representación correcta en kanji, incluyendo la desambiguación de homófonos (務める/勤める, 伯父/叔父), terminología técnica de VRChat, modificación de avatares, LLM locales e IA, jerga de internet y nombres propios con caracteres alfanuméricos (RTX 5090, Q4_K_M). La versión v1.1 corrige además el orden de candidatos para lecturas cortas sin contexto, alineándolo con la frecuencia real de uso en textos.

Es relevante ahora porque demuestra cómo un modelo de 90M puede superar en tareas acotadas a su predecesor y acercarse a modelos mayores, con un coste de inferencia mínimo. Su licencia CC BY-SA 4.0 y su formato GGUF lo hacen desplegable en entornos locales modestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parámetros totales | 90.450.432 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el formato de prompt admite contexto izquierdo de hasta 40 caracteres) |
| Tipos de cuantización | bf16 (safetensors), GGUF Q8_0 y Q5_K_M |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16) y GGUF (ggml-model-Q8_0.gguf, ggml-model-Q5_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 decoder-only de aproximadamente 90M de parámetros, ajustado para la tarea de conversión kana-kanji dentro del pipeline de Zenzai. El formato de prompt es idéntico al de zenz-v3: `[<contexto izquierdo, máx. 40 caracteres>]<entrada en katakana><resultado de conversión></s>`. Las lecturas de entrada se asignan con SudachiPy y SudachiDict (full, 2026-10-15), con lecturas fijadas manualmente para algunos términos.

El entrenamiento combina SFT y GRPO. La fase SFT usó aproximadamente 420.000 pares de conversión construidos a partir de datos públicos con licencia explícita, mezclados con 155.000 muestras de autodestilación del modelo original para preservar sus convenciones de escritura; se desactivó el dropout (fijado en 0.1 en zenz-v3.x) porque su activación disparaba la pérdida sobre las propias salidas del modelo. La fase GRPO muestreó 8 salidas por prompt, con recompensa por coincidencia con la referencia (tolerando variantes de escritura y con bonus por coincidencia exacta), penalización por salidas degeneradas (sin EOS o UTF-8 inválido) y regularización KL hacia el modelo original (β=0.1) durante 500 pasos.

Sobre esa base, v1.1 añade: un GRPO con criterio de escritura (las respuestas en kana a referencias en kanji solo se aceptan si el zenz-v3.1-small original produce la misma escritura, con foco en prompts donde las respuestas divergen); un SFT para recalibrar la distribución previa de lecturas cortas de 2 a 4 caracteres contando frecuencias en Wikipedia, RealPersonaChat y Wiktionary; y un GRPO más un reentrenamiento de terminología (SFT) para recuperar parte del vocabulario especializado perdido. Los datos de evaluación (AJIMEE-Bench, etc.) no se usaron en entrenamiento y se eliminaron del corpus las frases solapadas con AJIMEE-Bench.

## Capacidades

- Conversión kana-kanji: transforma lecturas en katakana a la representación correcta en kanji, kana o mixta.
- Desambiguación de homófonos: distingue pares como 務める/勤める, 伯父/叔父, 開放/解放 según el contexto izquierdo.
- Terminología especializada: VRChat, modificación de avatares, LLM locales e IA (por ejemplo, Q4_K_M, RTX 5090).
- Jerga de internet y coloquialismos: expresiones como それな o la partícula  w.
- Nombres propios con caracteres alfanuméricos y unidades: por ejemplo, 75メートル → 75m.
- Ordenación de candidatos por frecuencia de uso en lecturas cortas sin contexto.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un modelo especializado de conversión de entrada.
- Capacidad multilingüe limitada al japonés; no se documenta soporte de otros idiomas.

## Casos de uso

- Motor de entrada japonés de escritorio: integración en Zenzai/AzooKey para convertir lecturas en kana mientras el usuario escribe, con contexto izquierdo de hasta 40 caracteres para desambiguar homófonos.
- Teclado IME en aplicaciones de mensajería: mejora la selección de candidatos en lecturas cortas sin contexto, donde v1.1 corrige el orden por frecuencia real (por ejemplo, うつ → 打つ en lugar de 鬱).
- Documentación técnica en japonés: conversión de términos de MDN, Python, Kubernetes y Transformers, con un 90,8 de coincidencia en el conjunto de documentos técnicos.
- Comunidades de VRChat y creación de avatares: vocabulario específico del dominio, con 85,7 de coincidencia y 54,3 de coincidencia exacta en el conjunto de 105 frases de VRChat.
- Usuarios de LLM locales: conversión de términos como Q4_K_M o nombres de modelos, con 87,0 de coincidencia en 46 frases de vocabulario de LLM locales.
- Entornos con recursos limitados: al ser un modelo de 90M en GGUF Q8_0 o Q5_K_M, puede ejecutarse en CPU o GPU de gama baja dentro del pipeline de llama.cpp de Zenzai.
- Preprocesamiento de corpus japoneses: normalización de lecturas y generación de candidatos de escritura en pipelines de anotación lingüística.

## Benchmarks y rendimiento

Resultados de la model card con decodificación greedy, tolerando variantes de escritura salvo donde se indica coincidencia exacta. En negrita, el mejor valor entre los tres modelos sin cuantizar.

| Evaluación | zenz-v3.1-small | sweet-zenz-v1 | sweet-zenz-v1.1 | v1.1 Q8_0 | v1.1 Q5_K_M |
|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 87,0 | 86,5 | **88,0** | 88,0 | 86,0 |
| AJIMEE-Bench MinCER (menor es mejor) | **1,58** | 1,89 | 1,64 | 1,59 | 2,22 |
| Coincidencia de frecuencia en lecturas cortas (sin contexto, lecturas no vistas) | 77,9 | 76,2 | **82,9** | 83,1 | 82,5 |
| Homófonos cotidianos (40 frases, autor) | 82,5 | 85,0 | **87,5** | 87,5 | 87,5 |
| JWTD homófonos (1.000 preguntas) | 61,3 | **64,8** | 63,2 | 62,8 | 62,5 |
| JWTD homófonos, textos largos (300 preguntas) | 52,0 | 56,0 | **57,0** | 57,0 | 56,0 |
| zenz-v2.5-dataset parte Wikipedia (2.000) | **84,5** | 84,5 | 83,8 | 83,5 | 83,7 |
| Vocabulario de LLM locales (46 frases, autor) | 84,8 | 82,6 | **87,0** | 89,1 | 89,1 |
| Vocabulario de VRChat (105 frases, autor) | 84,8 | **93,3** | 85,7 | 85,7 | 84,8 |
| Vocabulario de VRChat (coincidencia exacta) | 44,8 | 52,4 | **54,3** | 53,3 | 57,1 |
| Jerga de internet (40 frases, autor) | 92,5 | **95,0** | 92,5 | 92,5 | 92,5 |
| Alfanuméricos (30 frases, autor, exacta) | 50,0 | **56,7** | **56,7** | 56,7 | 56,7 |
| Wikipedia subcultura | 82,4 | **84,6** | 81,4 | 80,2 | 80,6 |
| Wikipedia artículos nuevos (desde 2024) | 76,6 | **78,6** | 77,0 | 76,4 | 75,2 |
| Documentación técnica (MDN / Python docs) | 90,2 | **92,2** | 90,8 | 90,8 | 90,2 |
| Nombres propios | 64,6 | **65,4** | 64,4 | 64,0 | 64,2 |
| Wiktionary | 81,6 | **84,0** | 83,8 | 84,0 | 84,2 |

## Requisitos de hardware

- VRAM estimada: con 90,4M de parámetros en bf16, los pesos ocupan aproximadamente 0,18 GB; en GGUF Q8_0, alrededor de 0,1 GB; en Q5_K_M, algo menos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo está pensado para ejecutarse junto al resto del pipeline de Zenzai, no como carga principal.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y CPU.
- Opciones de despliegue: Transformers (safetensors) y llama.cpp con el GGUF, a través del pipeline de Zenzai. El GGUF usa un pre-tokenizer específico (`gpt2-small-japanese-char`) que el llama.cpp upstream no soporta, igual que ocurre con los GGUF oficiales de zenz.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AJIMEE-Bench (exacta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sweet-zenz-v1.1-small | 90,4M | no disponible | 88,0 | CC BY-SA 4.0 | Hugging Face (safetensors y GGUF) |
| sweet-zenz-v1-small | ~90M | no disponible | 86,5 | no disponible en la información | Hugging Face |
| zenz-v3.1-small | no disponible | no disponible | 87,0 | no disponible en la información | Hugging Face |
| sweet-zenz-v1-xsmall (destilado) | ~22,5M | no disponible | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modelo solo procesa japonés y está especializado en conversión kana-kanji; no es adecuado para generación de texto general.
- Respecto a v1, empeora en vocabulario de subcultura y en parte de la terminología de VRChat (85,7 frente a 93,3 en el conjunto de 105 frases); el autor recomienda v1 si se priorizan esos dominios.
- En JWTD homófonos (1.000 preguntas) queda por debajo de v1 (63,2 frente a 64,8).
- El contexto izquierdo está limitado a 40 caracteres en el formato de prompt, lo que puede ser insuficiente para desambiguaciones que dependan de frases más largas.
- La cuantización Q5_K_M degrada la precisión en AJIMEE-Bench (86,0 frente a 88,0) y en MinCER (2,22 frente a 1,64); se recomienda Q8_0.
- El GGUF no se puede abrir con el llama.cpp upstream debido al pre-tokenizer específico; requiere la versión usada por Zenzai.
- Licencia CC BY-SA 4.0: el uso comercial exige atribución y compartir las obras derivadas bajo la misma licencia.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de conversión, el riesgo principal es la elección incorrecta de escritura, no la generación de contenido falso.
- El modelo tiene 48 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small
- Versión GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small-gguf
- Modelo base sweet-zenz-v1-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Modelo original zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Zenzai (AzooKeyKanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Dataset de errores de entrada de Wikipedia en japonés v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
