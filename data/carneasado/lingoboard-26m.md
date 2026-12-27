# carneasado/lingoboard-26m

## Resumen

Lingoboard 26,5M es un modelo de lenguaje causal de tipo decoder-only Transformer desarrollado por carneasado, disenado especificamente como motor de autocorreccion y autocompletado para un teclado personalizado de iOS completamente offline. A diferencia de los LLM genericos, no busca conversacion abierta sino predecir la siguiente pieza de texto en contextos de mensajeria movil, con una ventana de contexto muy reducida (32 tokens) y un coste computacional minimo.

Con 26.485.248 parametros y un tokenizador byte-level BPE de 3.072 entradas, el modelo cubre ocho idiomas o variantes de escritura latina con igual prioridad: ingles, espanol, frances, portugues, italiano, roman urdu, hinglish y arabizi (dialectos del Golfo, egipcio, levantino y magrebi). Su relevancia actual radica en que demuestra que un modelo de menos de 30 millones de parametros, exportado a Core ML con cuantizacion de paleta de 6 bits (19,45 MB), puede ejecutar inferencia en menos de 5 ms en un Apple M4 con un pico de memoria de 12,89 MB, sin acceso a red.

El repositorio incluye pesos PyTorch, dos paquetes Core ML (INT8 y paleta de 6 bits), tokenizadores y un trie de vocabulario de 107.949 palabras mapeado en memoria, lo que facilita la integracion directa en una app iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, SwiGLU, RMSNorm, embeddings atados) |
| Parametros totales | 26.485.248 (26,49 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | Core ML INT8 por canal lineal simetrica; paleta k-means 6 bits por canal agrupado; pesos PyTorch en precision completa |
| Idiomas soportados | Ingles, espanol, frances, portugues, italiano, roman urdu, hinglish y arabizi (Golfo, egipcio, levantino, magrebi) |
| Licencia | MIT (los corpora de entrenamiento de arabizi incluyen licencias CC BY-NC o sin especificar) |
| Formato de pesos | PyTorch (.pt), Core ML (.mlpackage), tokenizador JSON y trie binario LBT1 |

Dimensiones internas: `d_model=512`, `n_layers=8`, `n_heads=8`, `d_ff=1344`, `max_seq_len=32`. Forma fija Core ML: `input_ids: int32[12, 32]` a `logits: fp16[12, 32, 3072]`.

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only estandar con atencion rotatoria (RoPE), activacion SwiGLU, normalizacion RMSNorm y embeddings de entrada y salida atados. El tokenizador es un byte-level BPE de 3.072 entradas, con una version movil (94 KB) disenada para Swift sin dependencias externas. El modelo se exporta a Core ML con forma fija y sin estado, lo que permite ejecutarlo dentro de la extension de teclado.

El objetivo de entrenamiento es entropia cruzada simple sobre el siguiente token, sin RLHF ni GRPO, de modo que las probabilidades logaritmicas quedan calibradas y son utiles para puntuar candidatos de correccion. El muestreo de datos usa un balance por temperatura entre los ocho idiomas con `alpha = 0,6`, y un 10 % de muestras `is_real: true` como enfriamiento conversacional. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible; el autor menciona corpora permisivos (MIT, Apache-2.0, CC0, CC-BY) junto con corpora de investigacion no comerciales para arabizi, documentados en `docs/DATA_ATTRIBUTION.md`. El checkpoint registra ademas el campo `best_val_loss` y el paso de entrenamiento.

Junto al modelo se distribuye `lingoboard_vocab.lbtrie`: un trie binario `LBT1` sin asignacion de heap, de 5,44 MB, con 107.949 palabras, 237.799 nodos y una mascara de proteccion de 8 bits (`protectedMask`) que impide sustituir automaticamente palabras protegidas, como las que contienen digitos en arabizi.

## Capacidades

- Generacion de texto causal en ventana corta de 32 tokens, orientada a autocompletado y autocorreccion de mensajes.
- Autocorreccion con deteccion y correccion de sustitucion, borrado, insercion y permutacion de caracteres.
- Sugerencia de hasta 12 candidatos (Recall@12 como metrica de referencia).
- Soporte multilingue equilibrado en ocho idiomas: en, es, fr, pt, it, ur, hi y ar (escritos en latino, incluido arabizi).
- Manejo de variantes de escritura transliterada: hinglish (hindi en latino) y roman urdu.
- Proteccion de slang y palabras dificiles: 100 % de preservacion en el conjunto de evaluacion de colisiones y slang.
- Inferencia 100 % en dispositivo, sin acceso a red (`RequestsOpenAccess = false`), con contenedor de extension iOS.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Teclado iOS offline: integracion en una extension de teclado personalizada mediante Core ML (iOS 17 o 18), ofreciendo autocorreccion y sugerencias sin conexion y sin telemetria, gracias a una latencia p50 de 4 a 5 ms en hardware Apple.
- Mensajeria en espanol con slang: el modelo mantiene proteccion del slang (100 % en la evaluacion de colisiones) y una tasa de falso reemplazo inferior al 1 % en texto limpio, lo que reduce correcciones molestas en chats informales.
- Usuarios multilingues en un mismo dispositivo: el muestreo equilibrado de ocho idiomas permite detectar y corregir frases que alternan espanol con roman urdu o hinglish sin reentrenamiento.
- Comunicacion en arabizi: con una tasa de falso reemplazo del 0,70 % en el corte conversacional de varias palabras, el modelo evita corromper tokens con digitos como `7abibi`, `3amel` o `5alas` y ofrece las correcciones en la ranura central sin sustituirlas.
- Evaluacion de calidad de correccion en productos de texto: los logits calibrados (entrenados con entropia cruzada pura) permiten puntuar candidatos y ajustar umbrales de margen (`alpha`, `margin`, `real_word_margin`) para distintas politicas de correccion.
- Investigacion sobre modelos de lenguaje diminutos: es una referencia de 26,5 M parametros en arquitectura decoder-only con exportacion Core ML cuantizada y metricas de paridad (coseno de logits de 0,999846 en paleta de 6 bits y 0,999980 en INT8).
- Autocompletado en aplicaciones nativas ligeras fuera de iOS: los pesos PyTorch permiten portar el modelo a entornos de CPU o a otros runtimes en dispositivos de recursos limitados.

## Benchmarks y rendimiento

Evaluacion congelada de 8 idiomas (umbral de falso reemplazo en texto limpio < 1 %; 1.000 tokens limpios y 480 erratas gaussianas bidimensionales por idioma; marco de pares `en + idioma`):

| Idioma | val_loss | FWR limpio | Precision erratas | sub | del | ins | swap | Recall@12 | Slang preservado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ingles (en) | 3,523 | 0,30 % | 56,2 % | 53,3 % | 20,0 % | 70,8 % | 80,8 % | 90,6 % | 100,0 % |
| Espanol (es) | 3,448 | 0,40 % | 57,1 % | 56,7 % | 26,7 % | 68,3 % | 76,7 % | 85,2 % | 100,0 % |
| Frances (fr) | 3,148 | 0,50 % | 58,5 % | 43,3 % | 45,0 % | 74,2 % | 71,7 % | 89,8 % | 100,0 % |
| Portugues (pt) | 3,206 | 0,50 % | 62,5 % | 44,2 % | 45,8 % | 79,2 % | 80,8 % | 89,8 % | 100,0 % |
| Italiano (it) | 3,199 | 0,50 % | 58,5 % | 38,3 % | 47,5 % | 70,0 % | 78,3 % | 87,1 % | 100,0 % |
| Roman urdu | 3,426 | 0,30 % | 37,7 % | 32,5 % | 15,0 % | 39,2 % | 64,2 % | 86,9 % | 100,0 % |
| Hinglish | 3,998 | 0,80 % | 41,2 % | 30,0 % | 24,2 % | 42,5 % | 68,3 % | 83,3 % | 100,0 % |
| Arabizi | 4,089 | 0,60 % | 5,4 % | 5,0 % | 4,2 % | 0,8 % | 11,7 % | 32,3 % | 100,0 % |
| Macro 8 idiomas | 3,505 | 0,49 % | 47,2 % | 37,9 % | 28,5 % | 55,6 % | 66,6 % | 80,6 % | 100,0 % |

Corte conservacional de arabizi de varias palabras (472 filas en Golfo, egipcio, levantino y magrebi): 0,70 % de FWR limpio y 50,2 % de Recall@12.

Paridad de cuantizacion Core ML y latencia en Swift sobre Apple M4:

| Exportacion | iOS minimo | Tamano | Coseno de logits | Spearman rho | Swift p50 / p99 en caliente | Pico phys_footprint |
|---|---:|---:|---:|---:|---:|---:|
| `LingoBoardLM_v2_26m_pal6.mlpackage` | iOS 18 | 19,45 MB | 0,999846 | 0,993 | 4,80 / 4,99 ms | 12,89 MB |
| `LingoBoardLM_v2_26m_int8.mlpackage` | iOS 17 | 25,52 MB | 0,999980 | 1,000 | 4,28 / 5,54 ms | 13,31 MB |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita; por tamano (26,49 M de parametros), los pesos PyTorch ocupan aproximadamente 101 MB en disco y una fraccion de ese valor en memoria, mientras que los paquetes Core ML ocupan 19,45 MB (paleta de 6 bits) y 25,52 MB (INT8).
- GPU recomendadas: el caso de uso principal es Apple Silicon en dispositivo; la evaluacion de latencia se realizo en Apple M4. No se aportan datos para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: si, con enorme margen; el paquete Core ML mas ligero cabe en cualquier dispositivo Apple con iOS 18 y en GPUs integradas.
- Opciones de despliegue: Core ML (formato fijo y sin estado) para apps iOS; PyTorch para inferencia en CPU/GPU; tokenizador Swift sin dependencias. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 4,80 ms y p99 de 4,99 ms en caliente para la paleta de 6 bits; p50 de 4,28 ms y p99 de 5,54 ms para INT8, ambos medidos en Apple M4. El throughput no se publica, pero se deriva un orden de unos 200 ciclos de inferencia por segundo con forma de lote `[12, 32]`.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. Lingoboard 26,5M ocupa un nicho especifico (autocorreccion y autocompletado multilingue de mensajeria en dispositivo para iOS) con un diseno de contexto muy corto (32 tokens) y exportacion Core ML fija, para el que no se ofrecen alternativas de parametros o tarea equivalentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lingoboard 26,5M | 26,49 M | 32 tokens | MIT (con caveats en corpora de arabizi) | Hugging Face + Core ML + repo GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contexto muy limitado (32 tokens): el modelo no puede manejar parrafos largos, instrucciones extensas ni razonamiento multi-paso; cualquier integracion debe limitarse a prediccion local de la siguiente pieza de texto.
- El rendimiento en arabizi es debil: el conjunto congelado de arabizi muestra una precision de erratas del 5,4 % y un Recall@12 del 32,3 %, aunque mejora a 50,2 % en el corte conversacional de varias palabras. La deteccion de erratas en palabras con digitos queda deliberadamente protegida, lo que reduce los falsos reemplazos pero tambien las correcciones efectivas.
- Tasa de correccion moderada en idiomas no latinos transliterados: hinglish (41,2 %) y roman urdu (37,7 %) quedan muy por debajo del ingles, espanol o portugues (56-62 %), aunque con baja tasa de falso reemplazo.
- Riesgo de alucinacion o de correcciones indebidas: el objetivo es replicar distribuciones reales de mensajeria; en texto limpio el FWR es bajo (0,49 % macro), pero en errores de sustitucion la precision macro es del 37,9 %, de modo que la correccion automatica puede alterar palabras validas.
- Restricciones de licencia: el codigo y los pesos son MIT, pero los datos de entrenamiento de arabizi tienen licencias CC BY-NC o sin especificar; es necesario revisar `docs/DATA_ATTRIBUTION.md` antes de uso comercial o redistribucion de modelos derivados.
- Sesgos: no se documentan analisis de sesgo demografico, dialectal o de genero; el muestreo equilibrado de idiomas puede no reflejar el uso real de cada comunidad.
- Dependencia de plataforma: las exportaciones Core ML tienen forma fija (`[12, 32]`) y requieren iOS 17 (INT8) o iOS 18 (paleta de 6 bits); el uso fuera de Apple exige portar los pesos PyTorch y el trie propietario.
- El tokenizador y el trie de vocabulario son artefactos acoplados al modelo; sustituirlos sin reentrenar puede degradar las probabilidades calibradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carneasado/lingoboard-26m
- Codigo fuente y app iOS: https://github.com/Archdiner/lingoboard
- Documentacion de atribucion de datos: https://github.com/Archdiner/lingoboard/blob/main/docs/DATA_ATTRIBUTION.md
- Paquetes Core ML y tokenizadores: disponibles dentro del repositorio de Hugging Face (no se proporcionan URL individuales).
