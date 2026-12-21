# d33bs/morphcerna

## Resumen

`d33bs/morphcerna` es un repositorio de modelos de decisión de tamano reducido orientados a microscopia de fluorescencia. El autor, `d33bs`, empaqueta en un unico repositorio (1,5 GB en total) multiples aproximaciones experimentales que resuelven tres tareas concretas sobre un campo de microscopia: decidir si la imagen esta enfocada o desenfocada, elegir el algoritmo de segmentacion de nucleos (umbral de Otsu con componentes conexas frente a Otsu con watershed) y seleccionar la configuracion de parametros para ese algoritmo. Todas las variantes consumen las mismas 11 medidas extraidas de la imagen y devuelven una decision categorica.

El interes del repositorio no reside en un unico modelo grande, sino en la comparativa sistematica de enfoques: reglas fijas, arboles con boosting (LightGBM, CatBoost), modelos tabulares de aprendizaje en contexto (TabPFN v2, TabDPT 1.3, TabICL v2), redes tabulares (RealMLP, TabM) y cabezas de decision montadas sobre modelos de lenguaje pequenos (Kev-0.8B sobre Qwen3.5-0.8B-Base y adaptadores LoRA sobre Bespoke-Nimble-9B-v3). El autor lo declara explicitamente como prototipo de investigacion y recomienda tratar las salidas como evidencia, no como decisiones de produccion.

La relevancia actual es doble: por un lado, sirve como banco de pruebas reproducible de clasificacion tabular con 11 variables; por otro, documenta una practica de seguridad poco habitual, como es la sustitucion de ficheros pickle por `.safetensors` y `.json` cargados mediante un script propio (`code/safe_weights.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: reglas fijas, arboles con boosting (LightGBM, CatBoost), modelos tabulares en contexto (TabPFN v2, TabDPT 1.3, TabICL v2), redes tabulares (RealMLP, TabM) y cabezas sobre modelos de lenguaje (Kev-0.8B sobre Qwen3.5-0.8B-Base; LoRA sobre Bespoke-Nimble-9B-v3) |
| Parametros totales | No disponible como cifra unica; los artefactos van de 8 KB (`fixed`) a 3 x 331 MB (`tabicl-fine-tuned`) y 2 x 166 MB (`nimble-fine-tuned-adapter`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other`, con licencia por carpeta (`per-folder`); el adaptador Nimble es solo no comercial |
| Formato de pesos | `.safetensors` y `.json` (RealMLP, TabM, TabDPT); `.pt` y `.ckpt` con tensores para los modelos Kev; sin ficheros pickle |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer unico, sino una coleccion de decisores entrenados sobre un vector de 11 caracteristicas extraidas de cada imagen de microscopia. Las variantes clasicas (`fixed`, `lightgbm`, `catboost`) son ligeras: 8 KB para la receta fija y 150 KB y 46 KB para los modelos de arboles con boosting. Las variantes tabulares modernas siguen dos patrones: modelos entrenados y serializados (`realmlp`, 1,8 MB; `tabm`, 8,6 MB) y modelos de aprendizaje en contexto que no incluyen pesos propios, solo las filas de entrenamiento y las etiquetas que leen en el momento de la prediccion (`tabpfn-context`, 24 KB; `tabdpt`, 42 KB). `tabicl-fine-tuned` si incluye pesos, con un checkpoint por tarea de 331 MB cada uno.

Las variantes basadas en lenguaje son cabezas de decision sobre modelos pequenos: `kev-fine-tuned` (1,7 MB) y `kev-frozen-backbone` (66 KB) parten de Kev-0.8B sobre Qwen3.5-0.8B-Base; `kev-pointer` (2,1 MB) selecciona entre las opciones permitidas y `kev-residual` (16 KB) aplica una correccion residual y un control lineal sobre las probabilidades del anterior. El adaptador Nimble consta de dos LoRA (`algorithm/` y `focus/`, 166 MB cada uno) sobre Bespoke-Nimble-9B-v3, con el adaptador Nimble ya fusionado en Qwen3.5-9B. `mitra-results` (0,9 MB) solo guarda puntuaciones y una comprobacion de reajuste, sin pesos.

No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la eliminacion de pickles: RealMLP, TabM y TabDPT se exportaron a `.safetensors` (solo numeros) y `.json` (ajustes), verificados contra los pickles originales sobre cuatro paneles congelados (Kromp, BBBC038v1, HeLaCytoNuc y un barrido z de light-sheet). La diferencia maxima en cualquier probabilidad fue de 9e-7, sin cambios de eleccion y con puntuaciones de panel identicas.

## Capacidades

- Clasificacion binaria de enfoque: determina si una imagen de microscopia de fluorescencia esta enfocada o desenfocada.
- Seleccion de algoritmo de segmentacion de nucleos entre dos opciones: umbral de Otsu con componentes conexas o umbral de Otsu con watershed.
- Seleccion de configuracion de parametros para el algoritmo elegido.
- Aprendizaje en contexto tabular con TabPFN v2 y TabDPT 1.3, que leen filas de entrenamiento en tiempo de prediccion sin reentrenamiento.
- Inferencia tabular sin dependencias pesadas: RealMLP funciona solo con NumPy y TabM con NumPy y SciPy.
- Cabezas de decision sobre modelos de lenguaje pequenos (Kev-0.8B y Nimble-9B-v3) con adaptadores LoRA.
- Carga segura de pesos mediante `code/safe_weights.py`, sin ejecucion de codigo arbitrario al cargar.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision general, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Control de calidad en pipelines de microscopia: el modelo `focus` permite descartar automaticamente campos desenfocados antes de pasar a segmentacion, reduciendo el coste computacional de procesar imagenes inutiles en lotes de alta adquisicion.
- Enrutado de algoritmo de segmentacion: en un pipeline que procesa placas de cultivo celular, el decisor `algorithm` elige entre componentes conexas y watershed segun las caracteristicas de la imagen, evitando configurar manualmente un unico metodo para todas las muestras.
- Ajuste automatico de parametros: el decisor de configuracion selecciona el ajuste de umbral y tamanos minimos adecuado para cada campo, lo que resulta util cuando la intensidad de fluorescencia varia entre experimentos.
- Evaluacion comparativa de metodos tabulares: el repositorio funciona como banco de pruebas reproducible para medir LightGBM, CatBoost, RealMLP, TabM, TabPFN y TabDPT sobre las mismas 11 variables y los mismos paneles congelados.
- Integracion ligera en entornos sin GPU: las variantes `realmlp` y `tabm` se ejecutan con NumPy y SciPy sobre CPU, lo que permite desplegarlas dentro de un servidor de adquisicion o en un portatil de laboratorio.
- Auditoria de seguridad de artefactos: el patron de exportacion a `.safetensors` y `.json` con verificacion (`safe-weights/verify-receipt.json`) sirve como referencia para sustituir pickles en repositorios de modelos tabulares.
- Prototipado de decisores sobre LLM pequenos: las variantes Kev y Nimble permiten estudiar si una cabeza de clasificacion sobre un modelo de lenguaje de 0,8B o 9B compite con arboles con boosting en una tarea tabular de 11 variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de equivalencia numerica entre los pickles originales y los ficheros `.safetensors` exportados: diferencia maxima de 9e-7 en cualquier probabilidad, cero cambios de eleccion y puntuaciones de panel identicas en Kromp, BBBC038v1, HeLaCytoNuc y el barrido z de light-sheet.

## Requisitos de hardware

- `fixed`, `lightgbm`, `catboost`, `tabpfn-context`, `tabdpt`, `kev-frozen-backbone`, `kev-residual` y `mitra-results`: artefactos de entre 8 KB y 150 KB; inferencia en CPU sin requisitos apreciables de VRAM.
- `realmlp` (1,8 MB) y `tabm` (8,6 MB): ejecutables en CPU con NumPy y SciPy; no requieren GPU.
- `kev-fine-tuned` (1,7 MB) y `kev-pointer` (2,1 MB): cabezas sobre Kev-0.8B (Qwen3.5-0.8B-Base); el backbone de 0,8B cabe en GPU de consumo, aunque no se especifica cuantizacion soportada.
- `tabicl-fine-tuned`: tres checkpoints de 331 MB cada uno; el requisito de VRAM depende del paquete TabICL v2, no detallado.
- `nimble-fine-tuned-adapter`: dos adaptadores LoRA de 166 MB sobre un backbone de 9B; el backbone completo requiere GPU de gama alta, no se indican modelos concretos.
- Opciones de despliegue: carga mediante `code/safe_weights.py` para los formatos `.safetensors`/`.json`; `torch.load(path, weights_only=True)` para los `.pt` y `.ckpt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio agrupa internamente sus propias alternativas (reglas fijas, boosting, tabulares en contexto, redes tabulares y cabezas sobre LLM), pero no se proporcionan metricas comparativas frente a modelos externos de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que son prototipos de investigacion y que sus salidas deben tratarse como evidencia, no como decisiones de produccion.
- La licencia es `other` con condiciones por carpeta; es obligatorio leer `LICENSES.md` antes de cualquier uso. El adaptador Nimble es solo no comercial.
- Los modelos `tabpfn-context`, `tabdpt` y `mitra-results` no incluyen pesos propios: dependen de los pesos o del paquete upstream (TabPFN v2, TabDPT 1.3, Mitra-v2 de autogluon), con las licencias que esos proyectos impongan.
- El repositorio pesa 1,5 GB y contiene multiples variantes; descargar el conjunto completo no es necesario para usar una sola.
- No hay informacion sobre sesgos, idiomas, dominio de generalizacion fuera de microscopia de fluorescencia ni sobre el numero o diversidad de imagenes de entrenamiento.
- Los ficheros `.pt` y `.ckpt` deben cargarse con `weights_only=True`; los antiguos pickles de RealMLP, TabM y TabDPT ya no estan en el repositorio, pero cualquier copia externa de esos pickles sigue siendo insegura de cargar.
- No se documentan procesos de RLHF, DPO ni evaluaciones de alucinacion, aunque el modelo no es generativo de texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/d33bs/morphcerna
- Licencias por carpeta: https://huggingface.co/d33bs/morphcerna/blob/main/LICENSES.md
