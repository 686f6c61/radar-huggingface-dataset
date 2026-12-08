# henryhale/Kintu-MT-1.0-28M

## Resumen

Kintu-MT-1.0-28M es un modelo de traduccion automatica ingles ⇄ luganda entrenado desde cero por el desarrollador independiente henryhale. Con 27.881.216 parametros reales (unos 28M), se posiciona como una alternativa ultraligera a los modelos multilingues masivos para un par de idiomas concreto: el luganda, lengua bantu hablada principalmente en Uganda con recursos digitales limitados. El modelo sigue la arquitectura MiniMind, un transformer decoder-only de 6 capas, tamano oculto 512 y 8 cabezas de atencion (4 KV), con RoPE y embeddings atados.

La relevancia del modelo reside en su enfoque de bajo coste y dominio especifico: en lugar de recurrir a un LLM generalista de miles de millones de parametros, entrena un modelo diminuto con un tokenizador BPE bilingue de 15.273 tokens que fusiona un tokenizador de 8k para luganda y otro de 8k para ingles, priorizando el luganda. Esto permite desplegarlo en hardware muy modesto, incluso en CPU, manteniendo un pipeline de traduccion dedicado.

El checkpoint es compatible con el formato de Qwen3 y se distribuye en safetensors fp16, con una licencia Apache 2.0 permisiva. La ventana de contexto es reducida (512 tokens en preentrenamiento, 256 en ajuste fino), lo que lo limita a frases y parrafos cortos, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMind: transformer decoder-only, 6 capas, hidden size 512, 8 cabezas de atencion (4 KV), RoPE, embeddings atados |
| Parametros totales | 27.881.216 (unos 28M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en preentrenamiento, 256 en ajuste fino |
| Tipos de cuantizacion | no disponible (distribucion en fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | luganda (lg) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, fp16, checkpoint compatible con Qwen3 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia MiniMind, con 6 capas, dimension oculta de 512, 8 cabezas de atencion (de las cuales 4 son de key/value, es decir, atencion con cabezas KV reducidas), RoPE para codificacion posicional y embeddings atados entre entrada y salida. El tokenizador es un BPE de 15.273 tokens construido fusionando un tokenizador de 8k especifico para luganda y otro de 8k para ingles, con el luganda colocado primero para favorecer la representacion de esta lengua.

El preentrenamiento se realizo desde cero durante 1 epoca sobre aproximadamente 597 millones de tokens, combinando pares paralelos en ambas direcciones, texto en luganda (noticias, Wikipedia y transcripciones) y Wikipedia en ingles simple. Posteriormente se aplico un ajuste fino supervisado (SFT) de 3 epocas sobre cerca de 793.000 conversaciones de traduccion en ambas direcciones, calculando la perdida unicamente sobre la respuesta. No se documenta uso de RLHF ni DPO. Los datos de entrenamiento incluyen los conjuntos english-luganda-translation, tinystories-ganda, afriscience_mt, luganda_english_dataset, lacuna-luganda-health-corpus y google/smol.

## Capacidades

- Traduccion bidireccional ingles ⇄ luganda mediante instrucciones explicitas del tipo "Translate into Luganda:" o "Translate into English:".
- Generacion de texto condicionada por instrucciones dentro de una plantilla de chat (chat template con soporte de etiquetas think, desactivadas con open_thinking=False).
- Manejo de frases y parrafos cortos, con mejor rendimiento en entradas de menos de unos 200 tokens.
- Traduccion de texto general: noticias, Wikipedia, transcripciones y contenido de dominio cientifico y sanitario presente en los datasets de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues limitadas estrictamente al par ingles-luganda.

## Casos de uso

- Traduccion de articulos y noticias para medios ugandeses: el modelo puede convertir titulares y parrafos breves del ingles al luganda y viceversa, aprovechando su entrenamiento sobre texto periodistico en luganda.
- Localizacion de contenido web y aplicaciones: integrado en un pipeline de traduccion por frases, permite generar versiones en luganda de cadenas de interfaz y textos de ayuda con un coste computacional minimo.
- Traduccion de documentacion sanitaria de dominio acotado: el corpus lacuna-luganda-health-corpus en el entrenamiento lo hace util para frases informativas de salud, siempre con revision humana.
- Subtitulado y transcripcion bilingue: al entrenarse con transcripciones, puede traducir segmentos cortos de dialogo para subtitulos en ambos sentidos.
- Herramienta de apoyo en educacion: traduccion de material didactico breve o frases de ejemplo para estudiantes que aprenden ingles o luganda.
- Procesamiento por lotes en entornos con recursos limitados: su tamano de 28M permite ejecutar traduccion masiva de frases en CPU o en GPUs de gama baja, sin necesidad de infraestructura dedicada.
- Prototipado e investigacion en traduccion de bajos recursos: sirve como linea base ligera para experimentos de MT en lenguas africanas con pocos datos.

## Benchmarks y rendimiento

| Direccion | BLEU |
|---|---|
| Luganda → Ingles | 19,05 |
| Ingles → Luganda | 10,92 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 56 MB de pesos mas el overhead de activaciones y cache KV); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria, incluidas GTX 1050, RTX 3050, RTX 4090; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en muchas integradas.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintu-MT-1.0-28M | 28M | 512 (pretrain) / 256 (SFT) | en, lg | Apache 2.0 | Hugging Face |
| NLLB-200 (distilled 600M) | 600M | 512 | 200 idiomas (incluye lg) | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (418M) | 418M | 1024 | 100 idiomas | MIT | Hugging Face |
| Helsinki-NLP opus-mt-en-lg | no disponible | no disponible | en, lg | CC-BY 4.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- Solo admite entradas cortas: fue entrenado con ejemplos de como maximo 256 tokens; con textos mas largos empeora y puede detenerse antes de tiempo, repetirse o desviarse.
- La salida en luganda es mas debil que la salida en ingles: la direccion ingles → luganda obtiene unos 8 puntos BLEU menos, con errores gramaticales, clases nominales incorrectas y palabras inventadas, especialmente con nombres propios, numeros y vocabulario poco frecuente.
- Sesgo de estilo en los datos: aproximadamente 2 millones de los 2,15 millones de pares de traduccion son traducciones automaticas, lo que puede propagar errores y un estilo poco natural.
- Riesgo de alucinacion en terminos y expresiones poco representadas en el corpus, especialmente en dominios tecnicos o legales.
- No debe usarse para decisiones importantes: el autor desaconseja su uso en textos legales, medicos o de seguridad critica sin revision humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad limitada y la falta de garantias hacen necesaria una validacion exhaustiva en produccion.
- Cobertura linguistica restringida al par ingles-luganda; no soporta otros idiomas ni variantes dialectales del luganda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/Kintu-MT-1.0-28M
- Repositorio MiniMind (arquitectura base): https://github.com/jingyaogong/minimind/
- Dataset english-luganda-translation: https://huggingface.co/datasets/henryhale/english-luganda-translation
- Dataset tinystories-ganda: https://huggingface.co/datasets/henryhale/tinystories-ganda
- Dataset afriscience_mt: https://huggingface.co/datasets/masakhane/afriscience_mt
- Dataset luganda_english_dataset: https://huggingface.co/datasets/pkyoyetera/luganda_english_dataset
- Dataset lacuna-luganda-health-corpus: https://huggingface.co/datasets/aceuganda/lacuna-luganda-health-corpus
- Dataset google/smol: https://huggingface.co/datasets/google/smol
