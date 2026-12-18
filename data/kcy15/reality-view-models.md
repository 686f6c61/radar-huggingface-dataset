# kcy15/reality-view-models

## Resumen

Reality View Models es un conjunto de pesos entrenados para el proyecto de mineria de datos "Un mundo de bloques dibujado con 4 camaras", desarrollado por el usuario kcy15. El modelo resuelve una tarea de vision por computador concreta: transformar imagenes de segmentacion semantica procedentes de cuatro camaras montadas en un vehiculo en un mapa semantico visto desde arriba (bird's-eye view, BEV) de 256x160 pixeles con seis clases.

La aproximacion combina arquitecturas de tipo variational encoder-decoder (VED) y modelos deterministas (det) entrenados sobre el conjunto de datos Cam2BEV, con 10 condiciones experimentales que varian la semilla, el parametro beta de la perdida variacional y el tamano del espacio latente (16 y 256). Ademas, se incluyen seis modelos entrenados sobre datos del simulador CARLA (variantes ft_det, ft_ved e ipm_ved con 10.000 y 50.000 imagenes).

Es relevante como material de investigacion reproducible para tareas de percepcion BEV y como referencia metodologica sobre el uso de VED en transformacion cam2bev. No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de checkpoints de vision especificos para una tarea, con fines exclusivamente academicos y no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variational encoder-decoder (VED) y variantes deterministas (det) para transformacion cam2bev |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `best.pt`) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | PyTorch (`best.pt`), con `config.json`, `done.json` e `history.csv` por carpeta |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de variational encoder-decoder (VED) y contrapartes deterministas para transformar cuatro vistas de segmentacion semantica en una representacion unificada en bird's-eye view de 256x160 pixeles con seis clases semanticas. El repositorio agrupa 10 condiciones de entrenamiento sobre Cam2BEV (variando semilla 0-2, beta de 0.1 y 4, y dimension latente de 16 y 256) y 6 modelos adicionales entrenados sobre CARLA con 10.000 y 50.000 imagenes.

Los datos de entrenamiento provienen del conjunto Cam2BEV (no incluido en el repositorio, debe descargarse con los scripts oficiales) y del conjunto `kcy15/reality-view-carla`. No se dispone de informacion sobre el numero total de tokens o imagenes procesadas, la composicion exacta de los datasets ni sobre tecnicas de regularizacion adicionales mas alla del propio esquema variacional.

## Capacidades

- Transformacion de imagenes de segmentacion semantica de cuatro camaras a mapa BEV de 256x160 pixeles con seis clases.
- Inferencia en modo determinista (det) y variacional (ved) segun la condicion seleccionada.
- Evaluacion mediante mIoU sobre el conjunto de validacion (se guarda la mejor epoca como `best.pt`).
- Generacion de mascara del ego-vehiculo (`ego_mask.npy`) en la carpeta `analysis/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion academica en percepcion BEV: el modelo sirve como linea base reproducible para comparar variantes deterministas frente a variacionales en la transformacion cam2bev, gracias a los historiales de entrenamiento (`history.csv`) y las tablas de resultados incluidos.
- Estudio del efecto del parametro beta en VED: las condiciones con beta 0.1 y 4 permiten analizar el compromiso entre reconstruccion y regularizacion latente en tareas de segmentacion BEV.
- Analisis de dimension latente: las condiciones con espacio latente de 16 y 256 facilitan experimentos sobre la capacidad de compresion de la representacion BEV.
- Validacion de pipelines Sim2Real: los modelos entrenados sobre CARLA (ft_det, ft_ved, ipm_ved) permiten estudiar la transferencia desde simulador a datos reales de Cam2BEV.
- Reproduccion de experimentos docentes: el proyecto esta pensado para ejecutarse desde el cuaderno `RV_00_hf_download`, que descarga los pesos y permite saltar el entrenamiento y pasar directamente a la evaluacion en `RV_all` y `RV_06`.
- Demostraciones visuales: la carpeta `carla/results*/` incluye videos de demostracion y puntuaciones que pueden utilizarse en presentaciones o material divulgativo del proyecto.
- Comparacion de estrategias de inicializacion: las variantes `ft_det`, `ft_ved` e `ipm_ved` permiten evaluar el impacto de partir de un modelo determinista, uno variacional o una transformacion IPM clasica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tablas CSV con puntuaciones mIoU por condicion en `analysis/` y en `carla/results*/`, pero los valores concretos no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano total del repositorio es de 0,4 GB, por lo que los checkpoints individuales son ligeros y previsiblemente caben en GPU de consumo.
- GPU recomendadas: no disponible. Por el tipo de tarea (segmentacion BEV a resolucion 256x160), es esperable que funcione en GPU de gama media, aunque no se especifica.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano del repositorio, aunque no hay confirmacion explicita.
- Opciones de despliegue: inferencia en PyTorch mediante los cuadernos `RV_00_hf_download`, `RV_all` y `RV_06`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Reality View Models (kcy15) | VED/det cam2bev | no disponible | no aplica | mIoU en CSV, no publicado | CC BY-NC 4.0 | Hugging Face |
| Cam2BEV original (ika-rwth-aachen) | Red cam2bev de referencia | no disponible | no aplica | publicado en paper ITSC 2020 | licencia del dataset Cam2BEV (no comercial) | GitHub |
| Alternativas BEV genericas (p. ej. Lift-Splat-Shoot, BEVFormer) | Percepcion BEV 3D | no disponible | no aplica | benchmarks publicados en nuScenes | variable | repositorios publicos |

La comparativa se limita a la categoria de transformacion cam2bev; no se dispone de datos cuantitativos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion entrenado exclusivamente con datos de simulador (Cam2BEV y CARLA); el autor advierte explicitamente que no puede utilizarse en conduccion real.
- Licencia CC BY-NC 4.0: prohibido el uso comercial, derivado de las condiciones del dataset Cam2BEV (solo se permiten derivados que no reconstruyan el original y con fines no comerciales).
- El dataset Cam2BEV no se distribuye en el repositorio; es necesario descargarlo con los scripts oficiales, lo que anade una dependencia externa y posibles restricciones adicionales.
- Riesgo de sobreajuste al simulador y baja generalizacion a dominios reales no evaluados.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento.
- No se publican cifras de mIoU en la model card; los resultados deben consultarse en los CSV incluidos.
- La documentacion esta mayoritariamente en coreano, lo que puede dificultar su uso a investigadores no familiarizados con el idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kcy15/reality-view-models
- Dataset CARLA asociado: https://huggingface.co/datasets/kcy15/reality-view-carla
- Repositorio oficial de Cam2BEV: https://github.com/ika-rwth-aachen/Cam2BEV
- Paper Cam2BEV: L. Reiher, B. Lampe, L. Eckstein, "A Sim2Real Deep Learning Approach for the Transformation of Images from Multiple Vehicle-Mounted Cameras to a Semantically Segmented Image in Bird's Eye View", IEEE ITSC 2020.
