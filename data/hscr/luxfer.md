# hscr/luxfer

## Resumen

Luxfer 1.5B (nombre formal derivado, Luxfer-PLaMo 1.5B) es un modelo de traduccion automatica multilingue para uso local, publicado por el usuario hscr como una beta temprana. Se construye sobre el modelo PLaMo 3 Translate 0.8B de Preferred Networks, al que se le expanden las capas feed-forward y se le anaden adaptadores de traduccion especificos, alcanzando 1.494.324.736 parametros en el backbone (aproximadamente 1,5B) mas adaptadores adicionales.

Su principal novedad es la incorporacion experimental del portugues en ambas direcciones con el ingles (en-pt y pt-en), rutas que no estan cubiertas por el modelo base. Ademas conserva las 53 variedades linguisticas del modelo original, entre ellas el japones, el chino simplificado y tradicional, el coreano, el arabe y una larga lista de idiomas europeos y asiaticos.

El modelo se distribuye con su propio runtime en Python para inferencia local en CPU, sin necesidad de GPU ni conexion a internet una vez descargado el repositorio. Es relevante para desarrolladores que necesitan traduccion offline, inspeccionable y ejecutable en hardware modesto, aunque su estado beta implica calidad irregular, especialmente en portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de PLaMo 3 Translate, con capas feed-forward expandidas y adaptadores de traduccion |
| Parametros totales | 1.494.324.736 (backbone), aproximadamente 1,5B, mas adaptadores de traduccion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | 53 variedades: ja, en, zh-hans, zh-hant, ko, ar, az, be, bg, bn, ca, ceb, de, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, jv, ka, kk, km, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, pt (experimental con en) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors, con runtime Python propio, adaptadores y checkpoint incluidos en el repositorio |

## Arquitectura y entrenamiento

Luxfer parte del transformer PLaMo 3 Translate 0.8B, un modelo de traduccion de Preferred Networks. La modificacion principal consiste en expandir las capas feed-forward del backbone y anadir adaptadores de traduccion especificos por ruta, lo que eleva el recuento de parametros hasta aproximadamente 1,5B. El repositorio incluye los pesos base, el tokenizer, los adaptadores y los ficheros de runtime necesarios para reproducir el checkpoint 61.515.

Se trata de un ajuste fino sobre el modelo base con un readout de portugues entrenado por separado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El runtime propio incluye una opcion de RoPE portable (`LUXFER_PORTABLE_ROPE=1`) para la inferencia en CPU, y el script de traduccion activa los adaptadores correspondientes a cada par de idiomas.

## Capacidades

- Traduccion automatica multilingue entre 53 variedades linguisticas, incluyendo japones, chino simplificado y tradicional, coreano, arabe, hindi, ruso, aleman, frances, italiano y espanol.
- Traduccion experimental ingles-portugues y portugues-ingles mediante un readout entrenado por separado.
- Inferencia local en CPU, sin GPU ni conexion a internet tras la descarga.
- Ejecucion offline con el runtime Python incluido (`translate.py`), control de hilos mediante `--threads`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion offline en entornos aislados: el modelo funciona sin conexion tras descargar el repositorio, lo que lo hace adecuado para sistemas air-gapped donde no se puede enviar texto a servicios en la nube.
- Traduccion de documentacion tecnica entre pares de idiomas bien cubiertos (por ejemplo, en-ja o en-zh): el modelo conserva las rutas del base PLaMo, que obtiene chrF++ de 46,53 en las direcciones compartidas evaluadas.
- Pretraduccion asistida por humano: dado su caracter beta, encaja como primer paso en un flujo donde un traductor revisa la salida, aprovechando la velocidad en CPU (mediana de 12,64 s por traduccion en el benchmark del autor).
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con Python 3.14, puede desplegarse en maquinas de bajo coste para traducir volumenes moderados de texto.
- Experimentacion e investigacion: al incluir runtime, adaptadores y checkpoint, sirve para estudiar adaptadores de traduccion y rutas multilingues sobre un backbone PLaMo.
- Traduccion ingles-portugues en prototipos: aunque experimental y con errores documentados, permite probar flujos pt-en y en-pt localmente antes de adoptar un modelo mayor.

## Benchmarks y rendimiento

Evaluacion sobre 25 ejemplos de FLORES-200, decodificacion greedy con limite de 48 tokens, calidad medida como chrF++ de corpus con SacreBLEU y una referencia por ejemplo. La latencia es la mediana por traduccion, excluyendo la carga del modelo.

| Conjunto de prueba | Casos | Luxfer chrF++ | PLaMo 0.8B chrF++ | PLaMo 2B chrF++ |
|---|---:|---:|---:|---:|
| Todos los ejemplos | 25 | 42,85 | 40,78 | 47,85 |
| Direcciones compartidas | 16 | 46,73 | 46,53 | 52,64 |

| Metrica de latencia | Luxfer | PLaMo 0.8B | PLaMo 2B |
|---|---:|---:|---:|
| Tiempo mediano por traduccion (s) | 12,64 | 6,33 | 18,82 |

Desglose de portugues: 25,28 chrF++ en cinco ejemplos en-pt y 56,05 en cuatro ejemplos pt-en. La mayoria de las demas direcciones cuentan con dos ejemplos cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, que es inferencia en CPU; no se publican requisitos de VRAM para GPU.
- GPU recomendadas: no disponible; el runtime oficial esta pensado para CPU.
- Cabe en GPU de consumo: no se documenta soporte GPU; el repositorio ocupa 3,3 GB.
- Opciones de despliegue: runtime Python propio de Luxfer con `translate.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 12,64 s por traduccion en el entorno de prueba del autor, frente a 6,33 s del base 0.8B y 18,82 s del PLaMo 2B. El control de hilos se realiza con `--threads`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | chrF++ (25 ejemplos) | Latencia mediana (s) | Licencia |
|---|---|---:|---:|---:|---|
| Luxfer 1.5B | ~1,5B | 53 + pt experimental | 42,85 | 12,64 | PLaMo Community License |
| PLaMo 3 Translate 0.8B | ~0,8B | 53 | 40,78 | 6,33 | PLaMo Community License |
| PLaMo 3 Translate 2B | ~2B | 53 | 47,85 | 18,82 | PLaMo Community License |

## Limitaciones y advertencias

- Estado beta temprano (checkpoint 61.515): la calidad puede variar sustancialmente en otra muestra distinta a la evaluada.
- El portugues es experimental y puede mezclar idiomas, omitir detalles o alterar el significado; el autor documenta errores en nombres, fechas, numeros y negacion en ambas direcciones.
- La evaluacion cubre solo las direcciones mostradas en las graficas; la calidad en el resto de rutas y en pasajes largos no se ha medido para este checkpoint.
- Solo hay dos ejemplos por direccion en la mayoria de los pares, lo que limita la fiabilidad estadistica de los resultados.
- Riesgo de alucinacion y de mistraduccion: se recomienda revisar la salida antes de usarla donde un error de traduccion tenga consecuencias.
- La licencia PLaMo Community License impone terminos especificos para el modelo base y sus derivados; es necesario revisar el fichero LICENSE antes de un uso comercial.
- Requiere Linux con Python 3.14 y la descarga completa del repositorio (3,3 GB) para funcionar.
- No se documentan sesgos especificos ni longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hscr/luxfer
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo PLaMo 3 Translate 2B (comparativa): https://huggingface.co/pfnet/plamo-3-translate-2b
- Dataset de evaluacion FLORES-200: https://huggingface.co/datasets/facebook/flores
- Resultados por direccion y ajustes de metrica: benchmark.json (incluido en el repositorio)
- Licencia: LICENSE (incluida en el repositorio)
