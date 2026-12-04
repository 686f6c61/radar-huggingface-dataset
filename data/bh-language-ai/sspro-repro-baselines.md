# BH-Language-AI/sspro-repro-baselines

## Resumen

`BH-Language-AI/sspro-repro-baselines` no es un modelo de lenguaje propiamente dicho, sino un repositorio de artefactos de evaluacion reproducibles para el benchmark ScreenSpot-Pro, centrado en tareas de GUI grounding (localizar un elemento de interfaz a partir de una instruccion en lenguaje natural). Lo publica BH-Language-AI y contiene un fichero JSONL por modelo evaluado con 1.581 filas, una por item del benchmark, incluyendo la prediccion, el bbox de referencia y el tamano de imagen. El objetivo declarado es que cualquiera pueda recalcular las metricas sin fiarse de las cifras agregadas del autor.

El repositorio incluye un script `score.py` que calcula accuracy global, por tipo de elemento (texto e icono) y un modo de verificacion (`--check`) que compara todos los ficheros contra un `summary.json` y devuelve codigo de salida 1 si hay discrepancias. Es, por tanto, una infraestructura de validacion de resultados, no un conjunto de pesos.

La relevancia actual es metodologica: el autor documenta una correccion de una cifra publicada previamente (80,86 % frente al 81,09 % recalculado para GUI-Owl-1.5-32B) y justifica la publicacion de los ficheros por item precisamente para evitar este tipo de errores. El repositorio no contiene pesos de terceros y no ofrece pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de evaluacion, no de pesos) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (ficheros `.jsonl` por item y `summary.json`; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

Este repositorio no define arquitectura de red ni proceso de entrenamiento. Su contenido son salidas de inferencia de cinco modelos evaluados bajo un protocolo comun: harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding` con la ruta Qwen-VL, 1.581 anotaciones (977 de tipo texto y 604 de tipo icono), preprocesado nativo con `max_pixels=1e8`, `smart_resize(factor=32)` y `min_pixels=32×32`, decodificacion greedy (`do_sample=False`) y modo thinking desactivado. La metrica es `point-in-bbox` inclusivo y sin tolerancia.

El protocolo incluye un paso de zoom: recorte fijo del 50 % alrededor del centro, reescalado del recorte al tamano original (`resize_to_origin`) y mapeo del punto de vuelta a coordenadas de la imagen completa. La inferencia se ejecuto en LUMI-G con 8 aceleradores AMD MI250X (64 GB por GCD) en bf16. Los fallos de parseo fueron cero en todos los modelos salvo GUI-Owl, con un unico item marcado con `parse_ok` falso y contabilizado como incorrecto. El campo `coord_space` es siempre `pixel`, lo que elimina ambiguedades de normalizacion.

## Capacidades

- Publicacion de predicciones por item (1.581 filas) para cinco modelos de GUI grounding, con prediccion, bbox de referencia, tamano de imagen y estado de parseo.
- Recalculo independiente de metricas mediante `score.py`, con desglose global, texto e icono.
- Verificacion automatizada de consistencia entre todos los ficheros y `summary.json` mediante `score.py --check`, con codigo de salida no cero ante discrepancias.
- Trazabilidad de correcciones: documenta explicitamente la retirada de una cifra previa (80,86 % → 81,09 % para GUI-Owl-1.5-32B).
- Cobertura de modelos con licencias heterogeneas (Apache-2.0 y CC-BY-NC-SA), con la restriccion de uso comercial identificada por modelo.
- No incluye pesos, tokenizadores, plantillas de prompt ni codigo de inferencia; solo numeros y predicciones.
- Idioma de la documentacion y de las instrucciones del benchmark: ingles.

## Casos de uso

- Auditoria de resultados publicados: un equipo que quiera validar la cifra de ScreenSpot-Pro de un articulo puede descargar el JSONL correspondiente y ejecutar `score.py` para reproducir el agregado sin depender del autor.
- Integracion en CI de evaluacion: el modo `--check` permite montar un job que falle si las metricas derivadas de los ficheros por item dejan de coincidir con el resumen versionado, detectando regresiones o ediciones accidentales.
- Analisis de errores por tipo de elemento: la separacion entre texto (977 items) e icono (604 items) permite identificar si un modelo falla de forma sistematica en iconos, donde las precisiones caen a la franja del 62-70 %.
- Comparacion de modelos bajo protocolo identico: al compartir harness, preprocesado y decodificacion, los ficheros permiten comparaciones controladas entre Indeed-UI-32B, GUI-Owl-1.5-32B, Indeed-UI-8B y KV-Ground-8B.
- Estudio del efecto del zoom y del mapeo de coordenadas: al registrarse `coord_space` y `model_space` por fila, se puede auditar la cadena de transformacion de coordenadas en pipelines propios.
- Referencia para el desarrollo de agentes de computer-use: sirve como linea base contra la que medir cascadas propias, como la que el autor reporta con `gama-cascade-sspro` al 85,71 %.
- Verificacion de licencias en pipelines comerciales: el repositorio etiqueta explicitamente KV-Ground-8B como CC-BY-NC-SA, lo que facilita descartar componentes no aptos para uso comercial.

## Benchmarks y rendimiento

Resultados de ScreenSpot-Pro medidos por el autor a partir de los ficheros por item (1.581 items; 977 texto, 604 icono):

| Modelo | Medicion propia | Reportado por el autor | Delta | Texto | Icono |
|---|---|---|---|---|---|
| `intelligence-indeed/Indeed-UI-32B` | 82,61 % (1.306) | 82,7 % | −0,09 | 90,48 % | 69,87 % |
| `mPLUG/GUI-Owl-1.5-32B-Instruct` | 81,09 % (1.282) | 80,3 % | +0,79 | 89,56 % | 67,38 % |
| `intelligence-indeed/Indeed-UI-8B` | 80,33 % (1.270) | 81,0 % | −0,67 | 89,15 % | 66,06 % |
| `vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315` | 80,20 % (1.268) | 80,5 % | −0,30 | 89,25 % | 65,56 % |
| `Qwen/Qwen3.5-27B` (sin entrenamiento) | 77,48 % (1.225) | — | — | 86,49 % | 62,91 % |
| `BH-Language-AI/lumi-vl-27b-lora` (LoRA propio) | 78,05 % (1.234) | — | — | 87,10 % | 63,41 % |

Adicionalmente, el autor reporta 85,71 % (1.355/1.581) para su cascada `gama-cascade-sspro`, con `v7_predictions.json` y `verify.py` en el repositorio relacionado.

## Requisitos de hardware

- El repositorio en si no requiere GPU: solo Python 3 para ejecutar `score.py` sobre ficheros JSONL.
- Para reproducir las predicciones de los modelos evaluados hay que descargar cada modelo desde su repositorio original; este repositorio no distribuye pesos.
- La evaluacion original se ejecuto en LUMI-G con 8 AMD MI250X de 64 GB por GCD en bf16, lo que da una referencia de que los modelos de 32B se sirvieron en precision completa sobre aceleradores de datacenter.
- Modelos de 8B como Indeed-UI-8B o KV-Ground-8B son candidatos a ejecucion en GPU de consumo con cuantizacion, aunque el repositorio no publica requisitos de VRAM ni configuraciones de cuantizacion.
- Opciones de despliegue para los modelos subyacentes: no especificadas en la informacion disponible; el harness citado es el de ScreenSpot-Pro-GUI-Grounding con ruta Qwen-VL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa relevante no es entre modelos, sino entre repositorios de evaluacion. Se compara el enfoque de este repositorio con la practica habitual de publicar solo cifras agregadas.

| Enfoque | Artefactos publicados | Verificabilidad | Correccion de errores | Licencia |
|---|---|---|---|---|
| `sspro-repro-baselines` (este repo) | JSONL por item, `score.py`, `summary.json` | Alta: recalculo local y `--check` con codigo de salida | Documentada y versionada | Apache-2.0 |
| Cifras agregadas en model card | Solo porcentaje final | Baja: depende del autor | No trazable | Segun modelo |
| `gama-cascade-sspro` (relacionado) | `v7_predictions.json`, `verify.py` | Alta | Gestionada en `cua/CLAIMS.md` | No disponible |

En cuanto a los modelos evaluados, la comparativa de rendimiento esta en la tabla de benchmarks: Indeed-UI-32B lidera con 82,61 %, seguido de GUI-Owl-1.5-32B con 81,09 %, mientras que los modelos de 8B se situan en el entorno del 80,2-80,3 % y Qwen3.5-27B sin entrenamiento especifico cae al 77,48 %.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni codigo de inferencia; no puede desplegarse para generar predicciones nuevas.
- Solo cubre el benchmark ScreenSpot-Pro y el idioma ingles; no hay evidencia de generalizacion a otras suites de GUI grounding.
- Las instrucciones del benchmark y los modelos evaluados estan en ingles; no se reportan resultados multilingues.
- La licencia Apache-2.0 del repositorio no se extiende a los modelos evaluados: KV-Ground-8B es CC-BY-NC-SA y queda excluido de uso comercial.
- La metrica `point-in-bbox` sin tolerancia es estricta; los numeros no son directamente comparables con evaluaciones que aplican margenes de tolerancia.
- El protocolo de zoom (recorte fijo del 50 % alrededor del centro) es una eleccion metodologica del autor; otros harness pueden producir cifras distintas sobre los mismos modelos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa independiente de sus cifras.
- Riesgo de alucinacion y sesgos: no aplica al repositorio en si, pero si a los modelos subyacentes, cuyas limitaciones no se documentan aqui.
- Las cifras de la cascada `gama-cascade-sspro` (85,71 %) son reportadas por el propio autor y no se han verificado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/sspro-repro-baselines
- Cascada relacionada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- LoRA propio evaluado: https://huggingface.co/BH-Language-AI/lumi-vl-27b-lora
- Repositorio de codigo `cua`: https://github.com/gamai-io/cua
- DOI del benchmark GUI grounding: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Harness de evaluacion: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- Modelo Indeed-UI-32B: https://huggingface.co/intelligence-indeed/Indeed-UI-32B
- Modelo Indeed-UI-8B: https://huggingface.co/intelligence-indeed/Indeed-UI-8B
- Modelo GUI-Owl-1.5-32B-Instruct: https://huggingface.co/mPLUG/GUI-Owl-1.5-32B-Instruct
- Modelo KV-Ground-8B: https://huggingface.co/vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315
- Modelo Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
