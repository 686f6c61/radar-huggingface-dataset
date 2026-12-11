# jngb-labs/gbert-nace-de

## Resumen

gbert-nace-de es un modelo de clasificación de texto en alemán desarrollado por jngb-labs que asigna códigos de actividad económica NACE Rev. 2.1 (equivalentes a los WZ 2025 alemanes hasta cuatro dígitos) a partir del texto libre del objeto social (*Unternehmensgegenstand*) que las empresas alemanas publican en el registro mercantil. Se construye sobre deepset/gbert-base, un BERT de 110 millones de parámetros, mediante ajuste fino sucesivo con datos austriacos etiquetados oficialmente y etiquetas generadas por modelos de la familia Claude para el dominio alemán.

El problema que resuelve es concreto: en Alemania el código industrial oficial es confidencial por ley, de modo que quien quiera segmentar, contar o comparar empresas por sector solo dispone de ese párrafo redactado por un notario. Este modelo ofrece una alternativa abierta, con licencia MIT, pesos publicados y una tasa de error medida, para tareas de dimensionamiento de mercado, generación de listas de leads, modelos de riesgo o investigación económica.

Es relevante por su perfil de despliegue: 110 millones de parámetros permiten procesar el registro completo (1,65 millones de sociedades limitadas) en 33 horas sobre dos núcleos de CPU sin GPU. La contrapartida es que la referencia de evaluación son etiquetas generadas por un modelo de lenguaje, no códigos oficiales, y que solo lee los primeros 48 tokens del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de deepset/gbert-base |
| Parametros totales | 110.395.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 tokens de entrada (entrenado y evaluado con `max_length=48`) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | de (aleman) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea | text-classification (608 clases de cuatro digitos NACE/WZ) |
| Etiquetas | 608 clases de 651 posibles; nombres en ingles en `nace_labels_en.json` |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estandar de 110 millones de parametros, inicializado desde deepset/gbert-base y convertido en clasificador de 608 clases. El entrenamiento se realizo en tres fases: primero un ajuste fino sobre 220.230 entradas del registro mercantil austriaco con su codigo ONACE oficial (74,9% de acierto en secciones sobre empresas austriacas no vistas); despues, ante el salto de longitud entre el texto austriaco (34 caracteres de media) y el aleman (185 caracteres, redactado por notario), se genero una referencia alemana con Claude Opus 5 sobre 1.204 empresas, con tres pasadas y voto mayoritario, reservando 444 como conjunto de test; finalmente se reentreno con 604 de esas etiquetas de referencia (78,8% de acierto) y con 9.157 adicionales de Claude Sonnet 5, seleccionadas entre las empresas donde el modelo mostraba menor confianza (83,1%).

El conjunto final de entrenamiento suma 241.467 ejemplos, de los cuales el 8,8% son alemanes. Hiperparametros declarados: learning rate 1e-5, batch size 128, dos epocas, entrenado en un portatil. El coste total del proyecto, etiquetas incluidas, se situa ligeramente por encima de 100 euros. No se documenta uso de RLHF ni DPO; la innovacion metodologica principal es la destilacion de etiquetas desde un modelo de lenguaje ante la ausencia de etiquetas alemanas oficiales.

## Capacidades

- Clasificacion de texto en aleman: asigna una de 608 clases NACE Rev. 2.1 de cuatro digitos a partir del objeto social de una empresa.
- Derivacion jerarquica de niveles superiores: la clase de cuatro digitos determina grupo (3 digitos), division (2 digitos) y seccion (letra).
- Procesamiento por lotes a escala de registro completo: aproximadamente 13 empresas por segundo sobre dos nucleos de CPU.
- Inferencia en CPU sin GPU, lo que facilita el despliegue masivo y de bajo coste.
- Integracion con la libreria transformers mediante `pipeline("text-classification")` y compatibilidad con text-embeddings-inference y endpoints.
- Uso como base para ajuste fino con etiquetas propias del usuario.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un clasificador discriminativo, no un modelo generativo.
- Multilingue: no; unicamente aleman.

## Casos de uso

- Codificacion de un registro mercantil completo: procesar por lotes los objetos sociales de cientos de miles de sociedades limitadas alemanas para obtener su codigo de actividad, aprovechando el rendimiento de 13 empresas por segundo en CPU y evitando costes de GPU.
- Dimensionamiento de mercado por sector: contar y comparar empresas de un sector concreto (por ejemplo, fabricantes de maquinaria en Baviera) a partir del registro publico, usando la seccion o division para agregaciones amplias y la clase de cuatro digitos para analisis fino.
- Generacion de listas de leads y segmentacion comercial: codificar exportaciones de CRM o listados de empresas nuevas para filtrar prospectos por industria antes de campanas o asignacion de comerciales.
- Validacion de codigos de proveedores de datos: usar el modelo como segunda opinion con tasa de error conocida para auditar codigos comprados a terceros y detectar discrepancias sistematicas.
- Modelos de credito y riesgo: incorporar el sector inferido como variable en scoring de pymes cuando el codigo oficial no esta disponible, asumiendo el margen de error documentado.
- Investigacion economica y estadistica: construir series sectoriales reproducibles y abiertas sobre el registro aleman, con metodologia y error medido publicados, algo que las fuentes oficiales confidenciales no permiten replicar.
- Punto de partida para ajuste fino: usar los pesos como baseline sobre el que entrenar con etiquetas propias verificadas por humanos, especialmente en las clases donde la confianza del modelo es baja.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 444 sociedades limitadas alemanas no vistas en entrenamiento (margen aproximado de ±3,5 puntos):

| Nivel | Categorias | Precision |
|---|---|---|
| Seccion (letra) | 22 | 83,1% |
| Division (2 digitos) | 87 | 73,6% |
| Grupo (3 digitos) | 287 | 68,0% |
| Clase (4 digitos) | 651 | 64,0% |

Referencia comparativa declarada: las reglas de palabras clave escritas a mano que el modelo sustituye acertaban el 28,0% de las secciones. En la fase intermedia, el modelo entrenado solo con datos austriacos alcanzaba el 74,9% de secciones en empresas austriacas y caia al 69,1% en empresas alemanas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (110 millones de parametros, aproximadamente 0,44 GB de pesos); en fp16 alrededor de 0,22 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) acelera el procesamiento por lotes, pero el modelo esta disenado para CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con `pipeline`, text-embeddings-inference, endpoints compatibles; no se documenta soporte especifico de vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput: aproximadamente 13 empresas por segundo sobre dos nucleos de CPU; el registro completo de 1,65 millones de sociedades tardo 33 horas en una maquina de dos nucleos sin tarjeta grafica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gbert-nace-de | 110 M | 48 tokens | Clasificacion NACE/WZ en aleman | MIT | Hugging Face |
| deepset/gbert-base | 110 M | 512 tokens | Modelo base aleman (MLM) | MIT | Hugging Face |
| Modelos NACE genericos | no disponible | no disponible | Clasificacion de actividad economica | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables especificos para clasificacion NACE en aleman con pesos abiertos y metricas publicadas. La comparacion natural es con su modelo base, gbert-base, que no realiza esta tarea por si mismo y requeriria ajuste fino con etiquetas propias.

## Limitaciones y advertencias

- La referencia de evaluacion es un modelo de lenguaje (mayoria de Claude Opus 5), no los codigos oficiales del instituto estadistico aleman, que son confidenciales; el 83,1% mide concordancia con esa referencia, no verdad oficial.
- Profesor y examinador estan relacionados: la mayoria de las etiquetas alemanas de entrenamiento provienen de un modelo de la misma familia que la referencia, lo que puede inflar la puntuacion en una magnitud desconocida.
- Solo lee los primeros 48 tokens; si la actividad real aparece en la tercera frase, el modelo no la ve. No se ha probado con entradas mas largas.
- Cobertura incompleta: 608 de 651 clases; las 43 restantes no aparecen en los datos austriacos y no pueden predecirse. Sobre el registro aleman completo el modelo utilizo 285 clases.
- Asigna un unico codigo por empresa, incluso cuando una firma desarrolla, fabrica y comercia simultaneamente.
- La puntuacion no es una probabilidad calibrada: es el valor softmax de la clase ganadora y se refiere a la clase de cuatro digitos, por lo que una puntuacion baja puede coexistir con una seccion correcta.
- El objeto social no equivale a la actividad real: una empresa que declara explotar una marca y en la practica envasa bebidas queda fuera del alcance de cualquier modelo de texto.
- Riesgo de sesgo derivado de los datos austriacos y de las etiquetas generadas por modelos de lenguaje, con posible infrarrepresentacion de sectores poco frecuentes en Austria.
- Uso comercial permitido por licencia MIT, pero sin garantias; para decisiones regulatorias o fiscales no sustituye al codigo oficial.
- Idioma limitado al aleman; no aplica a textos en otros idiomas ni a objetos sociales en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jngb-labs/gbert-nace-de
- Modelo base: https://huggingface.co/deepset/gbert-base
- NACE Rev. 2.1 (Eurostat): https://ec.europa.eu/eurostat/web/nace
