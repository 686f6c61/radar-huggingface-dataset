# brettmichaelgreen/vesuvius-3d-ink-wsm-peel

## Resumen

`brettmichaelgreen/vesuvius-3d-ink-wsm-peel` es un conjunto de pesos abiertos (checkpoints) publicados para la competicion Vesuvius Challenge 3D Ink Detection Prize, orientada a la deteccion de tinta en los papiros carbonizados de Herculano mediante segmentacion volumetrica sobre tomografias de rayos X. El repositorio lo firma el usuario `brettmichaelgreen` y contiene dos artefactos complementarios: un cabezal ligero de `0.682M` parametros sobre el modelo congelado `scrollprize/winding_surface_model_v2`, y un lector de tinta 2.5D denominado `argus_peel_v2.pth` de `138.39 MB`.

La propuesta tecnica se centra en una inferencia "pure-3D" por recorte (crop) de hasta `2.5 mm`, con entrada de cubos CT de `256^3` vóxeles y sin dependencias de mallas externas, segmentaciones, datos del umbilicus ni estadisticas de volumen completo. La relevancia actual reside en que permite evaluar y reproducir un pipeline de deteccion de tinta auto-contenido, con auditoria de cumplimiento documentada (`8,625` crops registrados y `0` violaciones de las regiones reservadas del Grand Prize) y pesos derivados de modelos marcados como `ALLOWED_COMPLIANT`.

No es un modelo de lenguaje: no genera texto ni codigo y no dispone de ventana de contexto en el sentido habitual de los LLM. Se distribuye bajo licencia MIT y el repositorio ocupa aproximadamente `0.1 GB`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales 3D de segmentacion volumetrica: cabezal 3D signed recto-normal + 4D fiber-orientation sobre `scrollprize/winding_surface_model_v2` congelado; lector de tinta 2.5D tangent-slab `D4`-invariante |
| Parametros totales | `0.682M` en `wsm_signed_fiber_head_v2.pt`; no disponible para `argus_peel_v2.pth` (peso de fichero `138.39 MB`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada volumetrica de `256^3` vóxeles CT (crop de hasta `2.5 mm`) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision/volumetrico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch: `.pt` y `.pth` |

## Arquitectura y entrenamiento

El primer checkpoint, `wsm_signed_fiber_head_v2.pt` (`5.48 MB`), es un cabezal ligero de `0.682M` parametros que se acopla sobre el modelo congelado `scrollprize/winding_surface_model_v2` y predice una normal recto firmada en 3D junto con una orientacion de fibra en 4D. Se entreno desde cero sobre un pool conforme de 14 rollos, con `0` violaciones de las regiones reservadas. El segundo, `argus_peel_v2.pth` (`138.39 MB`), es un lector de tinta 2.5D sobre laminas tangentes (tangent-slab) invariante al grupo diedrico `D4`, con tolerancia de `±15°` y rotaciones de `90°/180°/270°`; se ajusto fino a partir de `sgoutteb/argus-v3-rot` (MIT) utilizando laminas de peel conformes del tercio inferior.

La inferencia es estrictamente auto-contenida por crop: cubos CT crudos de `256^3` vóxeles, que corresponden a `2.397 mm` a una resolucion de `9.362 um` o a `2.212 mm` a `8.64 um`, con mezcla por solapamiento Hann y los mismos pesos para todos los rollos. La auditoria de entrenamiento registra `8,625` crops en `15` manifiestos de cumplimiento, sin violaciones de las regiones reservadas del tercio superior del Grand Prize, con un margen de seguridad minimo de entre `+408` y `+3,184` vóxeles por debajo de cada frontera reservada. Como pesos de apoyo se emplean `scrollprize/winding_surface_model_v2`, `domenicor046/reader-v4` (`pu_floor=0.25`) y `domenicor046/reader-v3` (`pu_floor=0.00`), todos marcados como `ALLOWED_COMPLIANT`.

## Capacidades

- Segmentacion volumetrica 3D para deteccion de tinta en papiros carbonizados de Herculano a partir de tomografias de rayos X.
- Prediccion de normal recto firmada en 3D y de orientacion de fibra en 4D mediante el cabezal `wsm_signed_fiber_head_v2`.
- Lectura de tinta 2.5D sobre laminas tangentes con invariancia `D4` (`±15°` y rotaciones de `90°/180°/270°`) mediante `argus_peel_v2`.
- Inferencia por crop auto-contenida de `256^3` vóxeles (hasta `2.5 mm`), con mezcla de solapamiento Hann, sin mallas, segmentaciones ni estadisticas de volumen completo.
- Consistencia entre rollos: los mismos pesos se aplican a todos los rollos del conjunto.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Deteccion de tinta en tomografias de papiros de Herculano: ejecutar `scripts/predict_volume.py` sobre un volumen Zarr (por ejemplo `PHerc0211.zarr` con rango `--z-start 12688 --z-end 19032`) para producir un volumen OME-Zarr de probabilidad de tinta, aprovechando la inferencia por crop de `256^3` y la mezcla Hann.
- Reproduccion de resultados de la competicion Vesuvius Challenge: los pesos y el codigo asociado permiten replicar la submission del 3D Ink Detection Prize y verificar la auditoria de cumplimiento sobre los `8,625` crops registrados.
- Evaluacion de pipelines de segmentacion volumetrica en investigacion: usar el cabezal de `0.682M` parametros sobre `winding_surface_model_v2` congelado como modulo ligero para estimar normales y orientacion de fibra en superficies enrolladas.
- Procesado por lotes de volumenes CT: la inferencia por crop sin dependencias externas facilita el despliegue en pipelines que recorren rangos Z de un Zarr y escriben resultados en OME-Zarr, con requisitos de memoria acotados por el tamano del cubo.
- Validacion de metodologias de "sheet peeling": el lector 2.5D `argus_peel_v2` sirve para comparar estrategias de laminas tangentes frente a enfoques 3D puros en la misma region del papiro.
- Investigacion academica en vision 3D aplicada al patrimonio: punto de partida para experimentos de deteccion de tinta con invariancia rotacional `D4` y para estudiar el efecto de la resolucion (`9.362 um` frente a `8.64 um`) en el rendimiento.
- Auditoria de cumplimiento en competiciones: los manifiestos y margenes documentados (`+408` a `+3,184` vóxeles) permiten verificar que un pipeline respeta las regiones reservadas antes de enviar una submission.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La entrada es un cubo de `256^3` vóxeles y el checkpoint mayor pesa `138.39 MB`, por lo que el consumo dominante sera el de las activaciones del modelo base congelado (`winding_surface_model_v2`) y del lector 2.5D, no el de los pesos.
- GPU recomendadas: no disponible. El quickstart utiliza PyTorch con CUDA (`PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`), lo que indica soporte GPU, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; no se indica VRAM minima ni maxima.
- Opciones de despliegue: inferencia mediante el repositorio `vesuvius-3d-ink` con `uv sync --extra ml` y el script `scripts/predict_volume.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brettmichaelgreen/vesuvius-3d-ink-wsm-peel` | Cabezal 3D + lector 2.5D para tinta en papiros | `0.682M` (cabezal); no disponible (lector) | Crop `256^3` vóxeles (hasta `2.5 mm`) | MIT | Hugging Face, `0.1 GB` |
| `scrollprize/winding_surface_model_v2` | Modelo base de superficie enrollada | no disponible | no disponible | no disponible (marcado `ALLOWED_COMPLIANT`) | Usado congelado como base |
| `sgoutteb/argus-v3-rot` | Lector de tinta 2.5D | no disponible | no disponible | MIT | Base del ajuste fino de `argus_peel_v2` |
| `domenicor046/reader-v4` / `reader-v3` | Lectores de tinta | no disponible | no disponible | no disponible (marcados `ALLOWED_COMPLIANT`) | Pesos de apoyo citados |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de vision volumetrica entrenado sobre 14 rollos, su generalizacion a otros papiros o a condiciones de escaneo distintas no esta documentada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o negativos en la deteccion de tinta; no se publican metricas de precision o recall.
- Limitaciones de contexto o idioma: la entrada esta restringida a crops de `256^3` vóxeles (hasta `2.5 mm`), lo que obliga a procesar los volumenes por teselas con solapamiento Hann; no hay soporte de lenguaje.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos dependen de modelos de terceros (`scrollprize/winding_surface_model_v2`, `domenicor046/reader-v3` y `reader-v4`) cuyas condiciones deben verificarse por separado; el propio autor los etiqueta como `ALLOWED_COMPLIANT` en el contexto de la competicion.
- Caveats para produccion: el repositorio tiene `0` descargas y `0` likes en el momento de la consulta, no incluye pipeline declarado en Hugging Face y la fecha de creacion indicada es `2026-12-18`; la inferencia requiere clonar el repositorio de GitHub y disponer de volumenes Zarr de entrada. La auditoria de cumplimiento se refiere a las reglas del Grand Prize de la competicion, no a una validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/brettmichaelgreen/vesuvius-3d-ink-wsm-peel
- Codigo y memoria tecnica: https://github.com/greenbrettmichael/vesuvius-3d-ink
- Vesuvius Challenge, premios: https://scrollprize.org/prizes#3d-ink-detection-prize
