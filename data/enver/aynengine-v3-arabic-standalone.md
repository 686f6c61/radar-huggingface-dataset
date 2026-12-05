# enver/aynengine-v3-arabic-standalone

## Resumen

AynEngine V3 Arabic Standalone es un ajuste fino del modelo Qwen3-0.6B desarrollado por el autor independiente "enver", orientado a la generacion de arabe clasico (fusha turathiyya) y al razonamiento logico-filosofico de la tradicion islamica. El modelo parte de los 605 millones de parametros de Qwen3-0.6B y anade una cabeza auxiliar de prediccion de raices arabes de 9.057 dimensiones, entrenada sobre secuencias de transicion lexica extraidas de manuscritos clasicos.

El entrenamiento se ha realizado sobre un corpus declarado de 72 obras maestras clasicas (unos 83 MB, 9,17 millones de palabras y aproximadamente 15,4 millones de tokens), con presencia dominante de al-Ghazali y Fakhr al-Din al-Razi, junto con lexicografia fundacional (Kitab Sibawayh, Kitab al-'Ayn, Lisan al-Arab). El autor lo presenta como un motor cognitivo de doble flujo: una corriente de texto autorregresiva y una corriente "epistemica" que predice la siguiente raiz semantica.

Su relevancia es acotada y experimental: se trata de un modelo de 0,6B parametros, con licencia academica no estandar y un unico "like" en Hugging Face, pero resulta interesante como caso de especializacion linguistica estrecha y de integracion de una cabeza auxiliar de representacion morfologica sobre un transformer pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza auxiliar de prediccion de raices |
| Parametros totales | 605.133.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | aynengine-uni-prishtina-academic (categoria "other") |
| Formato de pesos | safetensors (model.safetensors, 1,2 GB) y v3_root_head.pt (36 MB) |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de la familia Qwen3 con 605 millones de parametros y una dimension oculta declarada de 1.024. Sobre la representacion oculta se proyecta una cabeza lineal adicional de 1.024 a 9.057 clases (`RootPredictionHead`), que predice la siguiente raiz arabe canonica en lugar del siguiente subtoken. El vocabulario de la cabeza de lenguaje se amplia a 160.807 tokens: 151.750 del modelo base mas 9.057 tokens especiales con el formato de etiqueta `root_XXX`.

El ajuste fino se realizo sobre un corpus declarado de 72 obras clasicas: 11,7 MB de al-Ghazali (Ihya' 'Ulum al-Din, Tahafut al-Falasifa, Al-Mustasfa, Mishkat al-Anwar y otros), 36,8 MB de Fakhr al-Din al-Razi (Al-Matalib al-'Aliyah, Mafatih al-Ghayb, Al-Mahsul), 15,5 MB de lexicografia y gramatica (Kitab Sibawayh, Kitab al-'Ayn, Lisan al-Arab) y 18,7 MB de obras misticas y escolasticas (Al-Futuhat al-Makkiyya, Al-Shifa de Qadi 'Iyad). La cabeza de raices se entreno por separado sobre 2.500 secuencias autenticas de transicion de raices. No se documenta el uso de RLHF, DPO, numero total de pasos de entrenamiento ni composicion exacta de tokens de instruccion.

La innovacion tecnica declarada es el "protocolo de rechazo epistemico" (Qawa'id al-Burhan): el modelo esta calibrado para responder "I do not know. I lack verified records for this." ante consultas sobre citas o registros fuera de sus pesos verificados, en lugar de fabricar titulos o atribuciones.

## Capacidades

- Generacion de texto en arabe clasico con registro gramatical formal (fusha turathiyya).
- Prediccion de la siguiente raiz semantica arabe entre 9.057 clases canonicas, con una precision top-5 declarada del 40,1%.
- Razonamiento logico y dialectico de tradicion islamica (mantiq al-burhan, dialéctica raziana).
- Generacion de codigo estructurado segun la model card, sin benchmarks que lo respalden.
- Conversacion multi-turno (etiqueta "conversational" en los tags del repositorio).
- Capacidad bilingue limitada arabe-ingles.
- Protocolo de rechazo ante consultas fuera de su dominio verificado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Investigacion filologica asistida: el modelo puede generar glosas y parafrasis en arabe clasico sobre pasajes de al-Ghazali o al-Razi, util como borrador para historiadores de la filosofia islamica que revisen el resultado manualmente.
- Analisis morfologico experimental: la cabeza de raices permite obtener las tres raices mas probables tras un contexto dado, aprovechable en prototipos de etiquetado lexico o de desambiguacion de raices.
- Ensenanza de arabe clasico: generacion de ejemplos gramaticales y ejercicios de analisis sintactico basados en la terminologia de Sibawayh, con supervision docente obligatoria.
- Normalizacion y limpieza de texto arabe historico: el modelo asocia conceptos de filtrado y normalizacion de diacriticos a raices como `صفا`, lo que permite experimentar con pipelines de preprocesado de corpus manuscritos.
- Prototipado de asistentes de bajo coste en CPU: con 605 millones de parametros y una latencia declarada de 176 ms por pase en CPU (Xeon Gold 6226R con AVX-512), es viable en entornos sin GPU para demos internas.
- Estudio de alineacion y calibracion: el protocolo de rechazo epistemico sirve como caso de estudio de mitigacion de alucinacion en dominios de nicho, comparando su comportamiento con el del Qwen3-0.6B original.
- Base para experimentos de especializacion linguistica: al ser un ajuste fino de un modelo pequeno y abierto, es un punto de partida reproducible para probar tecnicas de adaptacion a lenguas de bajos recursos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones internas del autor, no comparables con benchmarks estandar:

| Metrica | Valor medido | Nota |
|---|---|---|
| Tamano del modelo | 1,2 GB (model.safetensors) | Fusionado, sin adaptador |
| Tamano del vocabulario | 160.807 tokens | 151.750 base + 9.057 tokens de raiz |
| Tamano de la cabeza de raices | 36 MB (v3_root_head.pt) | 1.024 a 9.057 en float32 |
| Latencia de prediccion de raiz | 176 ms | Un pase en CPU |
| Trayectoria de 5 raices | 865 ms | Razonamiento conceptual |
| Precision top-5 de raices | 40,1% | Sobre 9.057 clases |
| Throughput de generacion | ~11,5 TPS | Declarado en el diagrama de arquitectura |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks arabes estandar (ArabicMMLU, ALGHAD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 1,3 GB de pesos mas overhead de activaciones y cache KV; aproximadamente 2-3 GB en la practica.
- En cuantizacion de 8 bits o 4 bits cabria holgadamente en cualquier GPU consumer con 4 GB o mas, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues por lotes.
- Inferencia en CPU viable: el autor reporta 176 ms por pase en un Xeon Gold 6226R de 64 nucleos con AVX-512.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag del repositorio) y endpoints compatibles. No se documentan GGUF, llama.cpp ni Ollama.
- Throughput declarado: aproximadamente 11,5 tokens por segundo, sin especificar el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AynEngine V3 Arabic Standalone | 605 M | no disponible | Arabe clasico y raices | aynengine-uni-prishtina-academic | Hugging Face, 109 descargas |
| Qwen/Qwen3-0.6B (base) | 596 M aprox. | 32.768 tokens (declarado por Qwen) | Proposito general, multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | 110 M aprox. | 512 tokens | Codificacion y clasificacion arabe | Apache 2.0 | Hugging Face |
| aubmindlab/aragpt2-base | 135 M aprox. | 1.024 tokens | Generacion en arabe moderno | MIT | Hugging Face |

La comparacion con Qwen3-0.6B es la mas directa: AynEngine V3 hereda su arquitectura y anade la cabeza de raices y el ajuste a arabe clasico, a costa de una licencia restrictiva y de un contexto no documentado. Frente a modelos arabes especializados como CAMeLBERT o AraGPT2, AynEngine apuesta por un registro historico muy concreto en lugar de arabe moderno estandar.

## Limitaciones y advertencias

- El corpus de entrenamiento es muy estrecho (72 obras de teologia, filosofia y lexicografia clasicas), lo que puede producir un sesgo fuerte hacia el registro y la terminologia de al-Ghazali y al-Razi, con degradacion fuera de ese dominio.
- Riesgo de alucinacion en citas, fechas y atribuciones; el protocolo de rechazo declarado no esta validado con metricas publicas.
- La precision top-5 de raices del 40,1% sobre 9.057 clases implica que en la mayoria de casos la raiz correcta no esta entre las cinco primeras.
- Longitud de contexto no documentada: no se puede planificar su uso en documentos largos sin verificacion empirica.
- Soporte limitado a arabe e ingles; no se documenta rendimiento en otras lenguas.
- Licencia "aynengine-uni-prishtina-academic" no estandar: las condiciones de uso comercial no estan claras y requieren revision del archivo LICENSE antes de cualquier despliegue en produccion.
- Modelo de 0,6B parametros: capacidad de razonamiento y de generacion de codigo muy inferior a modelos de mayor tamano; los benchmarks de codigo mencionados en la model card no estan cuantificados.
- Sin versiones cuantizadas publicadas ni soporte documentado en llama.cpp u Ollama, lo que limita el despliegue en entornos ligeros.
- Proyecto con muy poca traccion (109 descargas, 1 like) y sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/aynengine-v3-arabic-standalone
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo (referenciada en el repositorio): LICENSE dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
