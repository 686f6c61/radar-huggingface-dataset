# chaeyn/dcc2026-water-level

## Resumen

DCC 2026 Water Level es un conjunto de pesos de modelos de vision por computador orientados a una tarea de regresion concreta: estimar el nivel de agua (en metros) de un rio a partir de una unica fotografia de una regla limnimetrica (목자판, "mokjapan" en coreano). Lo publica el equipo Deguldegul (데굴데굴) en el marco del campamento de creacion de datos 2026 (DCC 2026), en la categoria de educacion secundaria, y esta vinculado a un repositorio de GitHub con el codigo y el proceso experimental.

El repositorio no contiene un unico modelo, sino varios bundles: el envio final de la ronda principal (B2), una alternativa basada en mezcla de expertos (MoE) con tres semillas, y los pesos de la ronda preliminar (3-2, variante de combinacion de caracteristicas). Los modelos se distribuyen como checkpoints de PyTorch (`best.pt`) junto con historiales de entrenamiento y puntuaciones, y el bundle MoE incluye codigo de inferencia (`final_inference.py`).

Es relevante ahora porque ejemplifica un caso de uso de vision aplicada a hidrologia con metricas publicadas y comparacion entre variantes, aunque su alcance es muy acotado: no es un modelo de proposito general, no soporta texto ni multiples tareas, y su licencia restringe el uso a investigacion y formacion. El tamano total del repositorio es de 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de PyTorch; el bundle B2 contiene variantes R18, R50, O18, LOC, C18 y C50, presumiblemente ResNet-18, ResNet-50 y variantes de clasificacion/regresion, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el bundle MoE combina un modelo de localizacion de la regla, tres modelos expertos y seis modelos de foto completa) |
| Longitud de contexto | no aplica (modelo de vision, entrada de una sola imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other / aihub-terms (uso solo para investigacion y formacion, prohibido uso comercial) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los nombres de carpeta y de los ficheros de pesos. El bundle B2 incluye seis checkpoints etiquetados como R18, R50, O18, LOC, C18 y C50, lo que sugiere una combinacion de redes convolucionales (posiblemente ResNet-18 y ResNet-50) junto con un modulo de localizacion (LOC) y variantes de clasificacion. El bundle MoE, descrito como alternativa del equipo, integra un modelo de localizacion de la regla limnimetrica, tres modelos expertos y seis modelos de foto completa, con un fichero `final_inference.py` que orquesta la inferencia.

Los datos de entrenamiento provienen del conjunto `수위 측정 데이터` (datos de medicion de nivel de agua) publicado por AI Hub, dependiente del Ministerio de Ciencia y TIC y de la Agencia Nacional de la Sociedad de la Informacion de Corea. El repositorio no incluye los datos. No se especifica el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos, ajuste fino supervisado o regularizacion adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Regresion de nivel de agua: dada una fotografia de una regla limnimetrica, devuelve un valor en metros.
- Localizacion de la regla: el bundle MoE incluye un modelo especifico de localizacion de la regla dentro de la imagen.
- Ensemble por mezcla de expertos: combinacion de tres expertos y seis modelos de foto completa para la prediccion final.
- Inferencia en CPU: el codigo de ejemplo instancia el modelo con `device='cpu'`.
- Entrada por bytes de imagen: la funcion `predict` acepta una lista de imagenes en bytes y devuelve un diccionario con la clave `water_m`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni traduccion; sus capacidades se limitan a la tarea de vision descrita.

## Casos de uso

- Monitorizacion hidrologica de bajo coste: desplegar el modelo sobre fotografias periodicas de reglas limnimetricas para obtener una estimacion del nivel del rio sin sensores electronicos, usando el bundle B2 o el MoE segun la precision requerida.
- Validacion cruzada de lecturas manuales: contrastar las lecturas humanas de la regla con la prediccion del modelo para detectar errores de transcripcion, aprovechando el RMSE de 0,0948 m en test oficial del bundle B2.
- Investigacion en vision aplicada a hidrologia: emplear los pesos y el historial de entrenamiento como linea base reproducible para experimentos de regresion sobre imagenes de reglas graduadas.
- Docencia y formacion: la licencia permite uso formativo, y el repositorio incluye notebooks (`mission_4_1.ipynb`) e historiales que sirven para explicar pipelines de vision con PyTorch.
- Comparacion de estrategias de ensemble: el repositorio ofrece dos enfoques (B2 con multiples checkpoints y MoE con localizacion y expertos) con metricas publicadas, util para estudiar el impacto de la mezcla de expertos en tareas de regresion.
- Prototipado de sistemas de alerta temprana: integrar la prediccion en un pipeline que dispare avisos cuando el nivel estimado supere un umbral, siempre que se acepte la incertidumbre de unos 9 cm en test oficial.
- Analisis retrospectivo de archivos fotograficos: procesar lotes de imagenes historicas de una estacion para reconstruir series temporales de nivel de agua.

## Benchmarks y rendimiento

| Modelo | Val oficial (RMSE, m) | Val clean v4 (RMSE, m) | Test oficial (RMSE, m) | Test clean v4 (RMSE, m) |
|---|---:|---:|---:|---:|
| Preliminar 3-2 (combinacion de caracteristicas) | 0,080364 | 0,048970 | 0,095200 | no medido |
| Principal B2 | 0,078700 | 0,030427 | 0,094781 | 0,026926 |
| Principal MoE | 0,078011 | 0,029079 | 0,094207 | 0,022200 |

La columna "clean" excluye 1.223 imagenes consideradas con errores de etiquetado (lista de exclusion v4). La columna "oficial" puntua con las etiquetas originales. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no detalla el tamano de cada checkpoint individual, solo el total de 2,6 GB.
- GPU recomendadas: no disponible. Por el tipo de tareas (vision con ResNet y ensembles), es probable que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Inferencia en CPU: el ejemplo oficial usa `device='cpu'`, lo que indica que el modelo puede ejecutarse sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `final_inference.py` para el bundle MoE y el notebook `mission_4_1.ipynb` para B2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de regresion de nivel de agua a partir de imagenes, ni resultados de terceros con los que contrastar.

## Limitaciones y advertencias

- Alcance muy restringido: solo predice nivel de agua a partir de fotografias de reglas limnimetricas; no es un modelo de proposito general.
- Licencia restrictiva: los pesos solo pueden usarse con fines de investigacion y formacion; el uso comercial esta prohibido segun la politica de AI Hub.
- Dependencia de los datos: el rendimiento esta ligado a la distribucion del conjunto de AI Hub; no se documenta la robustez ante condiciones de iluminacion, angulo, suciedad o danos en la regla.
- Error no despreciable: el RMSE en test oficial ronda los 9,4-9,5 cm, lo que limita su uso en aplicaciones que requieran precision centimetrica.
- Posibles errores de etiquetado en el dataset original: el propio equipo excluye 1.223 imagenes por esta razon, lo que indica ruido en las anotaciones.
- Sin documentacion de sesgos, idiomas ni comportamiento fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- No se especifican los parametros de los modelos ni los detalles de preprocesado, lo que dificulta la reproducibilidad fuera del notebook original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaeyn/dcc2026-water-level
- Repositorio de GitHub del proyecto (codigo y experimentos): https://github.com/chaeyn/dcc2026-water-level
- Dataset de AI Hub (datos de medicion de nivel de agua): no disponible como enlace directo en la informacion proporcionada.
