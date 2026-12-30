# jwieting/paraphrastic-archive-charagram

## Resumen
`jwieting/paraphrastic-archive-charagram` no es un modelo operativo, sino un archivo de preservacion del release `charagram-demo.zip` que acompanaba al articulo "Charagram: Embedding Words and Sentences via Character n-grams" (EMNLP 2016). El modelo original, entrenado por Wieting, Bansal, Gimpel y Livescu, aprende representaciones de palabras y frases mediante n-gramas de caracteres para tareas de parafrasis y similitud semantica.

El modelo es un pickle de Python 2 / Theano que no puede cargarse en versiones actuales de Python, por lo que el repositorio conserva los artefactos como ficheros en lugar de ofrecer una carga directa. El unico proposito del repositorio es evitar la perdida de los artefactos academicos alojados en webspace universitario, como ya ocurrio con otro release de la misma familia.

El repositorio ocupa 0,3 GB y contiene el modelo entrenado, el vocabulario de caracteres, las particiones dev y test de Annotated-PPDB y el corpus `ppdb-xl-phrasal-preprocessed.txt`, distribuidos en 11 ficheros que ocupan 440 MB descomprimidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de palabras y frases basado en n-gramas de caracteres, implementado en Theano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ppdb-derived (`license: other`, con `license_name: ppdb-derived` y fichero `LICENSE.md`) |
| Formato de pesos | pickle de Python 2 / Theano (`charagram.pickle` dentro de `charagram-demo.zip`) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Charagram, que representa palabras y frases como suma de embeddings de n-gramas de caracteres. Esta approach permite generalizar a palabras fuera del vocabulario y a errores tipograficos. El articulo original se publico en EMNLP 2016 (paginas 1504-1515) y emplea datos de parafrasis derivados de PPDB y de Annotated-PPDB, como indican los ficheros incluidos en el zip (`ppdb-xl-phrasal-preprocessed.txt`, splits dev y test de Annotated-PPDB).

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas adicionales. La implementacion original era Theano, lo que explica la imposibilidad de cargar el pickle en Python actual.

## Capacidades
- Generacion de embeddings de palabras y frases a partir de n-gramas de caracteres.
- Generalizacion a palabras fuera del vocabulario y a variantes ortograficas o errores tipograficos.
- Tareas de parafrasis y similitud semantica (objetivo principal del articulo).
- Evaluacion sobre Annotated-PPDB incluida en el release.
- No se dispone de informacion sobre soporte de tool calling, agentes, modo de razonamiento, vision, audio u otras capacidades modernas.
- El modelo no es directamente ejecutable en Python actual, por lo que no se puede inferir en produccion.

## Casos de uso
- Preservacion historica de artefactos de investigacion: el repositorio conserva los ficheros originales del release con verificacion de integridad (SHA-256 y comprobacion CRC) para que futuras generaciones de investigadores puedan reproducir el articulo.
- Reproducibilidad academica: los ficheros permiten reconstruir los experimentos de EMNLP 2016 ejecutando el codigo original en un entorno con Python 2 y Theano.
- Estudio de la evolucion de representaciones vectoriales: sirve como referencia para comparar tecnicas antiguas de n-gramas de caracteres con modelos de embeddings modernos.
- Analisis de corpus PPDB: los ficheros `ppdb-xl-phrasal-preprocessed.txt` y los splits de Annotated-PPDB pueden utilizarse como datos de evaluacion para modelos actuales de similitud semantica.
- Forense de datos academicos: el hash SHA-256 documentado permite verificar que copias posteriores de `charagram-demo.zip` son identicas al original.
- Recuperacion de URLs rotas: sirve como fuente alternativa cuando el servidor original de TTIC no este disponible, dado que el script `setup.sh` del repositorio de codigo apunta a esta URL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El modelo no puede cargarse en Python actual, por lo que no aplica una estimacion de VRAM funcional.
- El tamano del repositorio es de 0,3 GB comprimido y 440 MB descomprimido en 11 ficheros; almacenamiento suficiente para cualquier disco moderno.
- No se dispone de requisitos de GPU recomendados en la informacion proporcionada.
- La ejecucion original requeria Python 2 y Theano; la inferencia habria funcionado en CPU, aunque no hay datos confirmados en la model card.
- No hay soporte de despliegue en vLLM, llama.cpp, Ollama ni TGI, porque el formato de pesos es un pickle de Python 2 / Theano.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jwieting/paraphrastic-archive-charagram` | Embeddings de palabras y frases con n-gramas de caracteres | Archivo; no carga en Python actual | ppdb-derived | Hugging Face (este repositorio) |
| `paraphrase-at-scale.zip` (misma familia) | Artefactos de parafrasis a escala | URL original perdida (devolvia HTTP 200 con homepage) | no disponible | Copias locales de dos colaboradores |
| Modelos de embeddings modernos (Sentence-BERT y similares) | Transformers | Operativos | Apache 2.0 / MIT en muchos casos | Hugging Face |

No se dispone de informacion sobre otros modelos comparables especificos de la familia Charagram en la model card.

## Limitaciones y advertencias
- El modelo no es ejecutable: es un pickle de Python 2 / Theano que no puede cargarse en ninguna version soportada actualmente de Python. No sirve para inferencia directa.
- No es un modelo de generacion de texto ni de conversacion; sus unicas capacidades documentadas son de embeddings de palabras y frases.
- La licencia `ppdb-derived` impone restricciones derivadas de PPDB; el uso comercial requiere revisar el fichero `LICENSE.md` antes de cualquier aplicacion. No se dispone del texto exacto en la informacion proporcionada.
- Riesgo de alucinacion no aplica directamente porque no genera texto, pero cualquier uso como componente de un pipeline moderno requeriria reentrenar o reimplementar la arquitectura.
- No se dispone de informacion sobre sesgos, idiomas soportados mas alla de lo que indique el articulo original, ni sobre limitaciones de contexto.
- El repositorio no incluye pipeline funcional ni script de carga en Hugging Face Transformers.
- La fecha de preservacion (6 de agosto de 2026) indica que el artefacto ya no esta mantenido activamente por sus autores originales.

## Enlaces
- [Repositorio en Hugging Face](https://huggingface.co/jwieting/paraphrastic-archive-charagram)
- [Articulo en ACL Anthology](https://aclanthology.org/D16-1157/)
- [Codigo original](https://github.com/jwieting/charagram)
- [URL original del release](http://ttic.uchicago.edu/~wieting/charagram-demo.zip)
- Fichero de licencia: `LICENSE.md` dentro del repositorio
