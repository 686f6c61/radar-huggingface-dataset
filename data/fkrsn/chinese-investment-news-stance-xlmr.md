# fkrsn/chinese-investment-news-stance-xlmr

## Resumen

`fkrsn/chinese-investment-news-stance-xlmr` es un clasificador de texto basado en XLM-RoBERTa base, ajustado por un investigador individual (fkrsn) para predecir la postura editorial de articulos de prensa indonesios sobre inversion china en Indonesia. El modelo devuelve una de tres etiquetas: Supportive, Neutral u Opposed. Se enmarca en el trabajo de fin de master del autor, titulado *Does the Label Matter?*, y se publica junto a un modelo complementario de clasificacion de encuadre (frame).

La relevancia es limitada y de nicho. No es un modelo de proposito general sino un experimento academico reproducible sobre un corpus cerrado de 753 articulos de Kompas, Tempo y The Jakarta Post (2013-2024), de los cuales 530 estan en ingles y 223 en indonesio. El modelo lee los primeros 512 tokens del articulo, no frases sueltas ni titulares.

Los resultados son modestos: 0,673 de accuracy y 0,642 de F1 macro en 113 articulos de test, ligeramente por encima de una linea base TF-IDF y por debajo de la media de cinco semillas del mismo ajuste (0,720). Es, por tanto, una pieza de investigacion mas que una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (familia RoBERTa, modelo base `FacebookAI/xlm-roberta-base`) |
| Parametros totales | 278.045.955 segun metadatos del Hub (contiene la cabeza de clasificacion sobre los 278M de XLM-R base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (el modelo trunca a 512 en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; soporta las cuantizaciones estandar de transformers, sin documentar) |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) supervisado de `FacebookAI/xlm-roberta-base` para clasificacion de secuencias con tres clases (Supportive, Neutral, Opposed). El entrenamiento uso 6 epocas, learning rate 2e-5, batch size 16 y una funcion de perdida ponderada por clase (`class-weighted loss`) para compensar el desbalance de etiquetas. Los hiperparametros se seleccionaron sobre el conjunto de validacion y el test se evaluo una unica vez.

El corpus de entrenamiento son 753 articulos de tres medios indonesios (Kompas, Tempo y The Jakarta Post) publicados entre 2013 y 2024: 530 en ingles y 223 en indonesio, divididos en 527 de entrenamiento, 113 de validacion y 113 de test. Las etiquetas se generaron aplicando un codebook creado por el autor mediante un LLM, con una auditoria manual parcial de casos dificiles, y no mediante codificacion humana independiente. El texto de los articulos no se distribuye por estar sujeto a licencia. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de texto en tres clases de postura (Supportive, Neutral, Opposed) sobre articulos periodisticos completos o fragmentos largos (hasta 512 tokens).
- Procesamiento bilingue: ingles e indonesio, ambos presentes en el entrenamiento.
- Dominio especifico: inversion china en Indonesia y economia politica asociada.
- Comprension de contexto periodistico largo: fue entrenado con articulos completos, no con frases aisladas ni titulares.
- Uso directo mediante `transformers.pipeline("text-classification")`, con compatibilidad con `text-embeddings-inference` y endpoints compatibles segun tags del Hub.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- **Analisis de medios academicos**: monitorizar la postura editorial de Kompas, Tempo y The Jakarta Post frente a proyectos de inversion china en Indonesia a lo largo del tiempo, usando la salida de tres clases sobre articulos completos. Es el caso de uso para el que esta disenado y validado.
- **Estudio de framing comparado**: combinado con el modelo hermano `fkrsn/chinese-investment-news-frame-xlmr`, permite cruzar la postura (stance) con el encuadre (frame) en el mismo corpus y estudiar si cambian juntos.
- **Triaje en corpus de investigacion**: pre-etiquetar articulos de noticias economicas bilingues (ingles-indonesio) para acelerar la anotacion manual en proyectos de analisis de opinion publica sobre capital extranjero.
- **Docencia y replicacion**: servir como ejemplo reproducible de ajuste fino de XLM-R en un idioma de bajos recursos periodisticos (indonesio), con codigo y resultados publicados en `nlp-thesis` y `master-thesis`.
- **Monitorizacion de narrativa sobre inversion**: detectar articulos catalogados como Opposed relacionados con retrasos o sobrecostes de proyectos, util como senal temprana aunque con tasa de falsos positivos alta.
- **Benchmarks de comparacion de modelos**: usarse como baseline XLM-R base en tareas de clasificacion de stance multilingue sobre un dataset pequeno (113 test), comparandolo con TF-IDF o con modelos mas grandes.

## Benchmarks y rendimiento

Todos los modelos se evaluaron sobre los mismos 113 articulos de test.

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Baseline TF-IDF (una ejecucion) | 0,646 | 0,628 |
| Este modelo (una ejecucion) | 0,673 | 0,642 |
| XLM-R base, media de 5 semillas | 0,720 ± 0,053 | 0,710 ± 0,063 |
| XLM-R large, media de 5 semillas | 0,773 ± 0,030 | 0,775 ± 0,032 |

Rendimiento por clase de este modelo sobre el test:

| Clase | Precision | Recall | F1 | Articulos de test |
|---|---|---|---|---|
| Supportive | 0,809 | 0,905 | 0,854 | 42 |
| Neutral | 0,800 | 0,279 | 0,414 | 43 |
| Opposed | 0,510 | 0,929 | 0,658 | 28 |

El mejor modelo del proyecto fue XLM-R large, pero sus pesos no se conservaron. Esta ejecucion obtuvo un resultado por debajo de la media de cinco semillas para los mismos ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp32 el modelo ronda 1,1 GB de pesos (tamano del repo 1,1 GB), por lo que se necesitan aproximadamente 2-3 GB de VRAM sumando activaciones para la ventana de 512 tokens.
- En cuantizacion de 8 bits o 4 bits (via `bitsandbytes` u ONNX) se reduce a menos de 1 GB, aunque el autor no documenta configuraciones cuantizadas.
- GPU compatibles: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090); tambien A100/H100, aunque es sobredimensionada para este encoder de 278M.
- Cabe con holgura en GPU consumer y en CPU (inferencia mas lenta pero viable con `torch` o `onnxruntime`).
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (segun tags del Hub), servidores compatibles con endpoints; no hay confirmacion de conversion a GGUF ni integracion con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en este test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`xlm-roberta-base` ajustado, 1 ejecucion) | 278M | 512 tokens | Accuracy 0,673 / F1 macro 0,642 | No disponible | Hugging Face |
| `xlm-roberta-base` mismo ajuste, 5 semillas | 278M | 512 tokens | Accuracy 0,720 ± 0,053 / F1 0,710 ± 0,063 | MIT (XLM-RoBERTa) | Hugging Face |
| `xlm-roberta-large` mismo ajuste, 5 semillas | ~560M | 512 tokens | Accuracy 0,773 ± 0,030 / F1 0,775 ± 0,032 | MIT (XLM-RoBERTa) | Pesos no conservados |
| Baseline TF-IDF | No aplica | Bag-of-words | Accuracy 0,646 / F1 0,628 | No aplica | No disponible |
| `fkrsn/chinese-investment-news-frame-xlmr` | No disponible | 512 tokens | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las etiquetas del conjunto de entrenamiento se generaron con un LLM aplicando el codebook del autor y solo se audito manualmente un subconjunto de casos dificiles: las metricas miden acuerdo con esas etiquetas, no con codificacion humana independiente.
- La clase Neutral es la mas debil: solo 12 de 43 articulos de test se clasificaron correctamente, y 24 se etiquetaron como Opposed. El modelo tiende a leer informes de retrasos o sobrecostes como oposicion.
- El conjunto de test es pequeno (113 articulos), por lo que diferencias de unos pocos puntos entre modelos pueden no ser significativas.
- Solo cubre tres medios indonesios y un unico tema (inversion china en Indonesia); no se ha evaluado en otros dominios ni fuentes.
- Entrenado con articulos completos: frases sueltas y titulares quedan fuera de la distribucion de prueba. Ademas trunca a 512 tokens, perdiendo el final de articulos largos.
- No debe usarse para juzgar a un medio de comunicacion ni a un periodista individualmente.
- La licencia no esta disponible en el Hub, por lo que el uso comercial no puede asumirse sin consultar con el autor.
- Riesgo de alucinacion de etiqueta: la salida es una de tres clases sin puntuacion de confianza calibrada publicada.
- Sesgo de dominio y de epoca: el corpus abarca 2013-2024 y refleja la narrativa de esos medios sobre el tema.

## Enlaces

- [Modelo en Hugging Face: fkrsn/chinese-investment-news-stance-xlmr](https://huggingface.co/fkrsn/chinese-investment-news-stance-xlmr)
- [Modelo complementario de encuadre (frame classifier)](https://huggingface.co/fkrsn/chinese-investment-news-frame-xlmr)
- [Codigo, resultados completos y analisis de errores: nlp-thesis](https://github.com/FaizKrisnadi/nlp-thesis)
- [Codebook, prompts y etiquetas: master-thesis](https://github.com/FaizKrisnadi/master-thesis)
- [Modelo base: FacebookAI/xlm-roberta-base](https://huggingface.co/FacebookAI/xlm-roberta-base)
