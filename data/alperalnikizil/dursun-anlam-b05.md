# alperalnikizil/dursun-anlam-b05

## Resumen

Dursun Anlam (B05/B06) es un modelo de similitud semantica de frases en turco, afinado especificamente para el dominio de la apicultura. Lo desarrolla el usuario alperalnikizil a partir del modelo base TÜBITAK BILGEM Bilge-embedding-1B, y se emplea como capa de comprension del asistente de voz "Dursun" de la aplicacion Ayvacik Arilig-i: dado un comando hablado, devuelve el trabajo mas cercano de la lista de tareas de la aplicacion.

El modelo se distribuye en formato ONNX con cuantizacion de 4 bits (tabla de codigos INT8) para ejecutarse en telefono movil, con un prefijo de instruccion fijo en turco y un limite de 96 tokens de entrada, generando embeddings de 2048 dimensiones. La version B06 se ha afinado en dos rondas sobre frases de comandos apicolas, con enfasis en negativos dificiles y frases de "no hacer nada".

Su relevancia es practica y de nicho: demuestra un flujo de trabajo reproducible de destilacion de un embedding de 1B a un unico artefacto ONNX cuantizado para busqueda semantica en dispositivo, con una bateria de evaluacion propia de 8.709 frases y metricas de precision de seleccion de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding modelo base Bilge-embedding-1B, afinado) |
| Parametros totales | no disponible (modelo base de ~1B; artefacto ONNX cuantizado de 4 bits en un repo de 1,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens maximos de entrada (prefijo de instruccion incluido) |
| Tipos de cuantizacion | 4 bits con tabla de codigos INT8 (fichero `dursun-anlam-b05-q4.onnx` / `-b06-q4.onnx`) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBITAK Bilge Community License Agreement) |
| Formato de pesos | ONNX; acompanado de `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El punto de partida es Bilge-embedding-1B de TÜBITAK BILGEM, un modelo de embeddings de aproximadamente 1.000 millones de parametros. Sobre el se realiza afinado supervisado con pares de frases de comandos de apicultura, en una arquitectura de encoder que produce un vector de 2.048 dimensiones mediante pooling omean (media de estados) y normalizacion L2 aplicada dentro del propio grafo. La entrada espera `input_ids` y `attention_mask` en int64, con el prefijo literal `Yönerge: Anlamsal olarak benzer metni getirin\nSorgu: ` y un maximo de 96 tokens.

La version B05 recoge el primer afinado; B06 anade una segunda ronda centrada en limpieza de catalogo, negativos dificiles y frases de "no hacer nada" (sin accion). El entrenamiento no emplea RLHF ni DPO: es ajuste supervisado con ejemplos de pares y, segun la model card, conjuntos de trabajo propios de la aplicacion. El artefacto final se exporta a ONNX y se cuantiza a 4 bits con tabla de codigos INT8 para busqueda en dispositivo; junto al modelo se publican una banca de busqueda de 8 bits (`bilge-banka-*.bin` + `.json`) y la tabla de tareas (`bilge-isler-*.json`) sobre la que se construye el indice.

## Capacidades

- Similitud semantica a nivel de frase en turco para emparejar comandos hablados con entradas de una lista cerrada de tareas.
- Produccion de embeddings normalizados `[1, 2048]` aptos para busqueda vectorial o por producto escalar.
- Discriminacion de negativos: deteccion de frases que no deben ejecutar accion ("islem yapma").
- Ejecucion local en telefono via ONNX con peso cuantizado de 4 bits.
- Prefijo de instruccion integrado para tareas de recuperacion semantica.
- No es un modelo generativo: no produce texto, codigo, razonamiento ni llama a herramientas.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.

## Casos de uso

- Asistente de voz para apicultores: el modelo enruta una orden hablada ("revisa la colmena 4") a la tarea correspondiente de la aplicacion, siempre pasando por las pantallas de vista previa y confirmacion.
- Ejecucion sin conexion: al estar cuantizado a 4 bits y en ONNX, permite la clasificacion de intenciones en movil sin depender de un servidor.
- Desambiguacion de comandos parecidos: los negativos dificiles afinados en B06 ayudan a separar ordenes similares ("abre la ficha" frente a "no abras nada").
- Filtrado de comandos vacios o irrelevantes: las 1.644 frases de "no hacer nada" del conjunto de evaluacion sirven de referencia de control para descartar entradas sin accion.
- Integracion en el flujo de la aplicacion Ayvacik Arilig-i: la banca de 8 bits publicada se carga junto al modelo para buscar entre el catalogo de tareas.
- Base para buses semanticos en otros dominios: la receta (embedding de 1B, afinado supervisado, exportacion ONNX y cuantizacion) es replicable para catalogos cerrados de otras pestanias, siempre que se cumpla la licencia.

## Benchmarks y rendimiento

Resultados propios publicados por el autor sobre un conjunto fijo de 8.709 frases de prueba y la banca del telefono:

| Metrica | B06 (19 dic 2026) | B05 |
|---|---|---|
| Acierto en el mismo grupo de tareas (%) | 94,06 | 93,55 |
| Primera prediccion exacta (%) | 89,99 | 89,33 |
| Acierto en el top 3 (%) | 96,45 | 96,31 |
| Falsos positivos con alta confianza | 59 | 65 |
| Errores en frases de "no hacer nada" (1.644) | 0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; el repo pesa 1,8 GB y el artefacto `-q4.onnx` esta cuantizado a 4 bits, por lo que la inferencia de un solo par cabria en el orden de cientos de megabytes de memoria.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU movil via ONNX Runtime, no para aceleradores.
- En GPU de consumo: cabria en cualquier GPU consumer con al menos 2-4 GB libres, aunque el objetivo declarado es la ejecucion en telefono.
- Opciones de despliegue: ONNX Runtime (movil y escritorio); compatible con pipelines de sentence-similarity de Hugging Face si se carga el ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| Dursun Anlam B06 | ~1B (base Bilge-embedding-1B, cuantizado 4 bits) | 96 tokens | bilge-community-1.0 | Similitud de frases en apicultura (turco) |
| Multilingual E5 (small/base) | 118M-278M | 512 tokens | MIT | Embeddings multilingues generales |
| BGE-m3 | ~568M | 8.192 tokens | MIT | Embeddings multilingues, recuperacion |
| TÜBITAK Bilge-embedding-1B | ~1B | no disponible | bilge-community-1.0 | Embeddings generales en turco |

No hay en la informacion disponible comparativas oficiales de rendimiento frente a estos modelos; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo no esta aprobado, probado, certificado ni soportado por TÜBITAK ni por TÜBITAK BILGEM, segun la propia model card.
- Solo trabaja en turco; no hay soporte multilingue.
- Ventana de contexto muy corta (96 tokens), insuficiente para parrafos largos.
- Es un modelo de embeddings cerrado al dominio; fuera de comandos de apicultura, el rendimiento no esta evaluado.
- Riesgo de falsos positivos en comandos ambiguos: B06 reporta 59 casos de alta confianza incorrectos en su conjunto interno; no se publican tasas de alucinacion al ser un modelo no generativo.
- La licencia `bilge-community-1.0` impone condiciones de atribucion (ficheros `LICENSE` y `NOTICE`); conviene revisar su valorizacion y restricciones en `https://bilge.gov.tr/license`.
- La banca de busqueda publicada corresponde a la tabla de tareas de la aplicacion; cambiar el catalogo exige regenerar el indice.
- Repositorio con 0 descargas y 0 likes; no hay evidencia externa de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alperalnikizil/dursun-anlam-b05
- Licencia: https://bilge.gov.tr/license
