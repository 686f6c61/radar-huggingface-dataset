# haruuuuu-1256/sweet-zenz-v1-xsmall-gguf

## Resumen

sweet-zenz-v1-xsmall es un modelo de conversión de kana a kanji (かな漢字変換) en japonés, desarrollado por el usuario haruuuuu-1256 y publicado en Hugging Face. Se trata de un modelo GPT-2 de aproximadamente 22,5 millones de parámetros, obtenido mediante destilación del modelo sweet-zenz-v1-small (unos 90M de parámetros) sobre la base de zenz-v3.1-xsmall de Miwa-Keita. No es un modelo generativo de propósito general, sino una herramienta especializada en la tarea de convertir entradas en kana (silabario japonés) a la representación correcta en kanji y kana mixtos.

El modelo está pensado para integrarse en Zenzai, el motor de conversión de kana a kanji del proyecto AzooKey. Su relevancia radica en que mejora la desambiguación de homófonos y el reconocimiento de terminología específica (VRChat, LLM locales, jerga de internet, nombres propios) respecto al modelo base del mismo tamaño, manteniendo un tamaño muy reducido que lo hace apto para ejecutarse en dispositivos de recursos limitados.

La ficha cubre la versión GGUF del modelo, que incluye cuantizaciones Q8_0 (26 MB) y Q5_K_M (18 MB), y está bajo licencia CC BY-SA 4.0. El modelo solo soporta japonés y su formato de pesos principal es GGUF, con una versión en safetensors (bf16) disponible en el repositorio hermano sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 22.511.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el formato de prompt admite hasta 40 caracteres de contexto izquierdo) |
| Tipos de cuantizacion | Q8_0 (26 MB, recomendada), Q5_K_M (18 MB); safetensors en bf16 en el repo sin cuantizar |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (ggml-model-Q8_0.gguf, ggml-model-Q5_K_M.gguf); safetensors bf16 en el repo base |
| Modelo base | Miwa-Keita/zenz-v3.1-xsmall |
| Modelo profesor | haruuuuu-1256/sweet-zenz-v1-small |
| Pre-tokenizer | gpt2-small-japanese-char |
| Descargas | 311 |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura GPT-2, de 22,5 millones de parámetros. Hereda la configuración de zenz-v3.1-xsmall, con la particularidad de que el dropout se desactivó durante el entrenamiento porque, con el valor de 0,1 que trae la configuración original, la pérdida se disparaba. El tokenizador emplea un pre-tokenizer de caracteres japoneses (gpt2-small-japanese-char) que solo es compatible con la versión de llama.cpp que utiliza Zenzai; la versión estándar de llama.cpp no puede abrir este GGUF, igual que ocurre con el GGUF oficial de zenz.

El entrenamiento se realizó en dos fases. Primero, una destilación de 3.000 pasos en la que se minimiza la entropía cruzada token a token y la divergencia KL respecto a la distribución del modelo profesor (sweet-zenz-v1-small), usando como objetivo la salida greedy del profesor. Los datos de prompt provienen de los conjuntos públicos empleados para entrenar sweet-zenz-v1-small y de la parte de Wikipedia de zenz-v2.5-dataset. Después se aplicó GRPO durante 600 pasos con la misma configuración que el modelo profesor: recompensa por coincidencia que tolera variaciones de escritura, penalización por desbocamiento y regularización KL con β=0,1. Los datos de entrenamiento son todos de licencia explícita o de creación propia: Wikipedia y Wiktionary en japonés (dumps de 2026-11-01), el corpus de errores de entrada de Wikipedia v2 de Kioto, RealPersonaChat, SudachiDict, hololive-dictionary (sin términos sensibles), documentación de MDN, Python, Kubernetes, Hugging Face y Microsoft, y diccionarios propios de VRChat, LLM locales, jerga de internet y términos alfanuméricos. No se usaron textos rastreados de terceros ni conversaciones privadas.

## Capacidades

- Conversión de kana a kanji: transforma entradas en katakana a la representación correcta en kanji y kana mixtos, con desambiguación de homófonos.
- Contexto izquierdo: acepta hasta 40 caracteres de texto previo para resolver la conversión, siguiendo el formato `[<contexto>]<entrada katakana><resultado></s>`.
- Terminología especializada: refuerza el reconocimiento de términos de VRChat, LLM locales, jerga de internet y nombres propios.
- Mejora de homófonos: supera al modelo base en la elección de homófonos, tanto en frases cortas como largas.
- No es un modelo generativo de propósito general: no soporta tool calling, agentes, razonamiento multi-paso ni visión.
- Multilingüe: no; únicamente japonés.

## Casos de uso

- Integración en Zenzai para entrada de texto en japonés: el modelo se carga como motor de conversión dentro de AzooKeyKanaKanjiConverter, donde convierte lo que el usuario escribe en kana a kanji correcto en tiempo real. Su tamaño de 18-26 MB permite ejecutarlo en el mismo dispositivo sin latencia apreciable.
- Desambiguación de homófonos en textos largos: gracias al contexto izquierdo de hasta 40 caracteres y a la mejora del 36,0 al 46,0 en JWTD de frases largas, resulta adecuado para convertir párrafos donde la elección de kanji depende del contexto previo.
- Conversión de terminología de comunidades específicas: con un 91,4 de acierto en términos de VRChat y un 89,1 en términos de LLM locales, es útil en aplicaciones de chat o documentación dirigidas a esas comunidades.
- Normalización de jerga de internet: con un 95,0 en jerga de internet, puede emplearse en herramientas de publicación en redes o foros japoneses para convertir entradas informales en texto legible.
- Procesamiento de documentación técnica en japonés: con un 88,8 en documentos técnicos (MDN y Python docs), sirve para pipelines que conviertan entradas kana en documentación técnica o en herramientas de accesibilidad.
- Corrección de nombres propios: con un 57,2 en nombres propios (frente a 49,8 del base), es útil en formularios o sistemas de registro donde los nombres se introducen en kana y deben convertirse a kanji.
- Aplicaciones móviles o embebidas: al ocupar 18-26 MB en GGUF, cabe en dispositivos con memoria muy limitada, como teclados de móvil o sistemas empotrados con soporte de llama.cpp modificado.

## Benchmarks y rendimiento

Resultados de la model card con decodificación greedy y coincidencia que tolera variaciones de escritura. La comparación incluye el mismo formato de cuantización Q5_K_M.

| Evaluacion | zenz-v3.1-xsmall Q5_K_M | sweet-zenz-v1-xsmall Q8_0 | sweet-zenz-v1-xsmall Q5_K_M |
|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacto) | 68,5 | 68,0 | 67,0 |
| zenz-v2.5-dataset Wikipedia (2.000 casos) | 76,2 | 79,2 | 78,2 |
| JWTD homófonos (1.000 preguntas) | 48,8 | 58,8 | 59,0 |
| JWTD homófonos, frases largas (300 preguntas) | 36,0 | 46,0 | 44,7 |
| Términos VRChat (105 frases, autor) | 77,1 | 91,4 | 91,4 |
| Jerga de internet (40 frases, autor) | 90,0 | 95,0 | 95,0 |
| Términos LLM locales (46 frases, autor) | 69,6 | 89,1 | 87,0 |
| Wiktionary | 73,6 | 79,6 | 79,6 |
| Wikipedia subcultura | 76,2 | 81,6 | 81,4 |
| Wikipedia artículos nuevos (desde 2024) | 67,4 | 72,4 | 70,8 |
| Documentación técnica (MDN / Python docs) | 82,2 | 88,8 | 88,4 |
| Nombres propios | 49,8 | 57,2 | 55,4 |

El modelo iguala aproximadamente al base en AJIMEE-Bench y lo supera en el resto de categorías, con especial ventaja en homófonos y terminología específica. Los conjuntos de evaluación de autor son independientes de los de entrenamiento, aunque comparten vocabulario; en las categorías con pocas frases, un solo caso mueve unos 2 puntos.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier cuantización (26 MB Q8_0, 18 MB Q5_K_M); el modelo completo en bf16 ronda los 45 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos móviles o empotrados.
- Opciones de despliegue: llama.cpp en la versión modificada que usa Zenzai (la versión estándar de llama.cpp no puede abrir este GGUF por el pre-tokenizer gpt2-small-japanese-char). Integración nativa mediante AzooKeyKanaKanjiConverter. vLLM, Ollama y TGI no están soportados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sweet-zenz-v1-xsmall (este) | 22,5M | no disponible (contexto izquierdo de 40 caracteres) | CC BY-SA 4.0 | GGUF y safetensors | Destilado de sweet-zenz-v1-small; mejor en homófonos y terminología específica |
| zenz-v3.1-xsmall | no disponible (misma familia) | no disponible | según modelo base | GGUF oficial | Modelo base; menor rendimiento en homófonos y términos específicos |
| sweet-zenz-v1.2-xsmall | 22,5M | no disponible | CC BY-SA 4.0 | GGUF y safetensors | Versión más reciente de la misma familia; no hay benchmarks comparativos en la información disponible |
| sweet-zenz-v1-small | 90M | no disponible | CC BY-SA 4.0 | GGUF y safetensors | Mayor precisión a costa de tamaño y velocidad; profesor de este modelo |

## Limitaciones y advertencias

- Solo soporta japonés; no es un modelo multilingüe ni generativo de propósito general.
- El contexto izquierdo está limitado a 40 caracteres, lo que restringe la desambiguación en textos muy largos.
- Persiste cierta tendencia a la repetición en la salida con entradas largas, según reconoce la model card.
- Riesgo de alucinación en términos poco frecuentes o fuera de los dominios cubiertos por el entrenamiento.
- El GGUF no se puede abrir con la versión estándar de llama.cpp; requiere la versión modificada de Zenzai.
- Licencia CC BY-SA 4.0: el uso comercial exige compartir las obras derivadas bajo la misma licencia y atribuir al autor y a los datos de origen.
- Los benchmarks de términos específicos y jerga se basan en conjuntos creados por el autor y con pocas frases, por lo que su fiabilidad estadística es limitada.
- El modelo está pensado exclusivamente para conversión de kana a kanji dentro de Zenzai; no debe emplearse como modelo de chat o generación libre.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf
- Hugging Face (safetensors): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Modelo profesor: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Versión más reciente xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall
- Versión más reciente small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Zenzai (AzooKeyKanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Corpus de errores de entrada de Wikipedia v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
