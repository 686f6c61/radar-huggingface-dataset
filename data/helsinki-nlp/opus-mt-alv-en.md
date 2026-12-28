# Helsinki-NLP/opus-mt-alv-en

## Resumen

opus-mt-alv-en es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki). Su tarea es traducir al inglés desde un grupo de lenguas atlántico-congoleñas (código alv), que incluye idiomas como suajili, zulú, yoruba, xhosa, kinyarwanda, lingala, wolof, igbo, shona, sesotho, nyanga, runda, sango, ewe, luganda, tswana, umbundu y fuc. El modelo resuelve el problema de la traducción automática para lenguas de bajos recursos que carecen de sistemas comerciales dedicados.

Se trata de un transformer seq2seq de la familia Marian, entrenado sobre datos de OPUS y del reto Tatoeba, con un repositorio de 0,9 GB. El modelo fue publicado en marzo de 2022 (entrenamiento original de julio de 2020) y su relevancia actual radica en que ofrece una base abierta y ligera para tareas de traducción multilingüe desde lenguas africanas, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en precisión completa; puede cuantizarse externamente) |
| Idiomas soportados | Origen: sn, rw, wo, ig, sg, ee, zu, lg, ts, ln, ny, yo, rn, xh y otras lenguas atlántico-congoleñas (alv); destino: inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch (repositorio transformers); pesos originales en ZIP (opus2m-2020-07-31.zip) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder de tipo seq2seq, la utilizada por la familia Marian. El preprocesamiento consiste en normalización de texto seguida de tokenización con SentencePiece, con vocabularios de 32 000 tokens (spm32k) tanto para origen como para destino.

El entrenamiento se realizó en el marco del Tatoeba Challenge con datos de OPUS (versión opus2m, de julio de 2020). El modelo es multilingüe en el lado de origen (varias lenguas atlántico-congoleñas comparten el mismo encoder y vocabulario) y monolingüe en el lado de destino (inglés). No se dispone en la información proporcionada de detalles sobre número exacto de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción automática de texto desde lenguas atlántico-congoleñas al inglés.
- Soporte multilingüe en origen: el mismo modelo cubre más de una docena de lenguas, entre ellas suajili, zulú, yoruba, xhosa, kinyarwanda, lingala, wolof, igbo, shona, sesotho, luganda, tswana, umbundu, ewe y fuc.
- Generación de texto condicionada a la tarea de traducción (pipeline text2text-generation).
- Integración con la librería transformers de Hugging Face.
- No dispone de tool calling, capacidades de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de contenido web o de redes sociales desde lenguas africanas al inglés: el modelo puede procesar textos cortos y medianos en cualquiera de las lenguas de origen y producir la versión inglesa, útil para plataformas que reciben contenido de usuarios en suajili, zulú o yoruba.
- Localización de documentación técnica para ONG y organismos de desarrollo: permite traducir materiales en lenguas atlántico-congoleñas al inglés para su revisión centralizada, aprovechando la ligereza del modelo (0,9 GB) para despliegue en servidores modestos.
- Preprocesamiento en pipelines de análisis de datos multilingües: convertir grandes volúmenes de texto en lenguas africanas a inglés antes de aplicar modelos de análisis de sentimiento o clasificación entrenados solo en inglés.
- Traducción de corpus de investigación lingüística: el modelo puede generar traducciones de referencia para estudios comparativos de lenguas atlántico-congoleñas, dado que se entrenó sobre datos de Tatoeba y OPUS.
- Sistemas de atención al ciudadano en administraciones con población hablante de lenguas africanas: traducción de consultas al inglés para su derivación a departamentos, aunque con la advertencia de la calidad variable por lengua.
- Aplicaciones de mensajería o chat con traducción en tiempo real: al ser un modelo pequeño, puede desplegarse en CPU o GPU de gama baja para traducción de mensajes cortos desde lenguas como suajili o xhosa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test Tatoeba:

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ewe-eng | 6,3 | 0,328 |
| Tatoeba-test.ful-eng | 0,4 | 0,108 |
| Tatoeba-test.ibo-eng | 4,5 | 0,196 |
| Tatoeba-test.kin-eng | 30,7 | 0,511 |
| Tatoeba-test.lin-eng | 2,8 | 0,213 |
| Tatoeba-test.lug-eng | 3,4 | 0,140 |
| Tatoeba-test.nya-eng | 38,7 | 0,492 |
| Tatoeba-test.run-eng | 24,5 | 0,417 |
| Tatoeba-test.sag-eng | 5,5 | 0,177 |
| Tatoeba-test.sna-eng | 26,9 | 0,412 |
| Tatoeba-test.swa-eng | 4,9 | 0,196 |
| Tatoeba-test.toi-eng | 3,9 | 0,147 |
| Tatoeba-test.tso-eng | 76,7 | 0,957 |
| Tatoeba-test.umb-eng | 4,0 | 0,195 |
| Tatoeba-test.wol-eng | 3,7 | 0,170 |
| Tatoeba-test.xho-eng | 38,9 | 0,556 |
| Tatoeba-test.yor-eng | 25,1 | 0,412 |
| Tatoeba-test.zul-eng | 46,1 | 0,623 |
| Tatoeba-test.multi.eng | 20,9 | 0,376 |

Se observa una enorme disparidad según la lengua: tso (76,7 BLEU), zul (46,1), xho (38,9), nya (38,7), kin (30,7), sna (26,9) y yor (25,1) tienen resultados razonables, mientras que ful (0,4), lin (2,8), lug (3,4), wol (3,7), toi (3,9) y umb (4,0) presentan un rendimiento muy bajo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con un repositorio de 0,9 GB, la inferencia en precisión completa requiere aproximadamente 1-2 GB de memoria, y menos con cuantización externa; esta cifra es una estimación general, no un dato del autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, desde GTX 1050 o superior; modelos como RTX 3060, RTX 4090, A100 o H100 son sobredimensionados para el tamaño del modelo.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, GTX 1660, entre otras) y también en CPU.
- Opciones de despliegue: transformers (pipeline de traducción), servidores de inferencia compatibles con transformers; no se documenta en la información proporcionada soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos similares en la información proporcionada. Como referencia del mismo proyecto, existirían otros modelos OPUS-MT de pares de lenguas específicos (por ejemplo, swahili-inglés individual), pero no se incluyen cifras comparativas.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| opus-mt-alv-en | Transformer Marian | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT de pares individuales | Transformer Marian | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy desigual según la lengua: en ful, lingala, luganda, wolof, toi y umbundu el BLEU es inferior a 5, lo que hace las traducciones poco fiables en la práctica.
- Riesgo de alucinación en textos largos o fuera de dominio; el modelo está entrenado con corpus de Tatoeba y OPUS, por lo que puede degradarse con textos técnicos o especializados.
- El destino es exclusivamente inglés, no permite traducción inversa.
- La longitud de contexto máximo no está especificada; los transformers Marian suelen limitar la entrada a unas pocas centenas de tokens, aunque no se confirma en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se conserve el aviso de licencia y atribución.
- El modelo fue entrenado en 2020; no incorpora mejoras posteriores de la familia OPUS-MT ni técnicas recientes.
- Uso de código alfa-3 "alv" como etiqueta de origen: requiere especificar correctamente la dirección del par (alv-en) en la API de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-alv-en
- README OPUS del par alv-eng: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/alv-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/alv-eng/opus2m-2020-07-31.zip
- Conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/alv-eng/opus2m-2020-07-31.test.txt
- Evaluación del test: https://object.pouta.csc.fi/Tatoeba-MT-models/alv-eng/opus2m-2020-07-31.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
