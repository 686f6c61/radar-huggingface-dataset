# catasgod/lsop-matched-heads

## Resumen

LSOP matched radial reconstruction heads es un conjunto de pesos publicados por el usuario catasgod en Hugging Face, asociados al proyecto LSOP (paper arXiv:2608.23206) de reconstruccion 3D mediante multi-view stereo. No es un modelo de lenguaje, sino un par de cabezales de reconstruccion radial (un head SOP y un head de seis capas) que comparten un codificador D8 congelado y un conjunto de candidatos estereo calibrados. El head SOP predice un perfil radial de masa en 96 bins, mientras que el head de seis capas predice atomos de profundidad continuos.

El interes del artefacto reside en que proporciona pesos reproducibles (seed 7) para una reconstruccion estereo conjunta calibrada, con enlaces a una release fijada de GitHub (v1.2.0) que documenta los hashes SHA-256 esperados. La model card reporta un experimento de confirmacion con 20 objetos en el que el cambio de SOP respecto a geometria de igual presupuesto fue de -0.054 puntos porcentuales en recall residual y -0.123 puntos en precision opcional.

Se trata de un artefacto de investigacion muy reciente (creado en diciembre de 2026) con cero descargas y un like en el momento de la consulta, por lo que su adopcion y validacion externa son practicamente inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de reconstruccion radial sobre codificador D8 congelado (multi-view stereo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El artefacto agrupa dos cabezales ("matched heads", seed 7) que operan sobre un codificador D8 congelado, denominado D8 conditioner, y comparten los mismos candidatos estereo calibrados. El head SOP produce un perfil radial de masa discretizado en 96 bins; el head de seis capas produce atomos de profundidad continuos. La reconstruccion calibrada por defecto emplea estereo conjunto (joint stereo). Los pesos del codificador D8 se distribuyen por separado (`d8_mean_pool_model.pt`), igual que cada head (`sop-7.pt` y `six_layer-7.pt`).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, el regimen de optimizacion ni si se emplearon tecnicas de ajuste tipo RLHF o DPO (no aplicables a una tarea de reconstruccion 3D). Tampoco se especifica el numero de parametros de cada modulo. La unica metrica de entrenamiento o evaluacion reportada es la del experimento de confirmacion con 20 objetos: variacion de -0.054 puntos porcentuales en recall residual y -0.123 puntos en precision opcional al comparar SOP frente a geometria de igual presupuesto.

## Capacidades

- Reconstruccion 3D a partir de multiples vistas mediante estereo calibrado.
- Prediccion de un perfil radial de masa en 96 bins (head SOP).
- Prediccion de atomos de profundidad continuos con un head de seis capas.
- Generacion de nubes de puntos (se ofrece un ejemplo en un Space de Hugging Face con descarga en PLY).
- Reconstruccion estereo conjunta calibrada por defecto.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Reconstruccion 3D de objetos a partir de conjuntos de imagenes calibradas: los cabezales predicen perfiles radiales y profundidades continuas sobre candidatos estereo, adecuados para pipelines de fotogrametria controlada.
- Investigacion en multi-view stereo: el artefacto permite reproducir el experimento de confirmacion con 20 objetos y comparar SOP frente a geometria de igual presupuesto.
- Generacion de nubes de puntos exportables a PLY: el Space de ejemplo permite inspeccionar y descargar una nube de puntos resultante para validar el pipeline antes de integrarlo.
- Evaluacion de cabezales alternativos sobre un codificador congelado: al compartir el D8 conditioner, se pueden sustituir o comparar heads sin reentrenar el codificador.
- Benchmarking academico de metodos de reconstruccion radial: las metricas de recall residual y precision opcional permiten comparar variantes con presupuestos equivalentes.
- Reproducibilidad de resultados: los enlaces a la release v1.2.0 con hashes SHA-256 facilitan la verificacion de pesos en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta, para el experimento de confirmacion con 20 objetos, las variaciones de SOP respecto a geometria de igual presupuesto:

| Metrica | Cambio (SOP vs geometria de igual presupuesto) |
|---|---|
| Recall residual | -0.054 puntos porcentuales |
| Precision opcional | -0.123 puntos porcentuales |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano de los modulos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de cabezales de reconstruccion estereo sobre un codificador D8, es plausible que quepan en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: los pesos son checkpoints PyTorch (.pt) y se cargan mediante el codigo de la release v1.2.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reconstruccion radial ni resultados de otros cabezales sobre el mismo codificador.

## Limitaciones y advertencias

- Artefacto de investigacion sin descargas ni validacion externa en el momento de la consulta; no hay evidencia de uso en produccion.
- La model card no documenta el numero de parametros, el dataset de entrenamiento ni el regimen de optimizacion, lo que dificulta evaluar su generalizacion.
- Las unicas metricas reportadas corresponden a un experimento de confirmacion con 20 objetos, una muestra muy reducida.
- Los cambios reportados (-0.054 y -0.123 puntos porcentuales) son muy pequenos y no se acompanan de intervalos de confianza ni de significancia estadistica.
- Depende de un codificador D8 congelado y de candidatos estereo calibrados; no es un modelo autonomo de proposito general.
- La licencia MIT permite uso comercial, pero no se especifican patentes, terminos de los datos de entrenamiento ni restricciones adicionales.
- No apto para tareas de lenguaje, agentes o generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/catasgod/lsop-matched-heads
- Paper: https://arxiv.org/abs/2608.23206
- Space de ejemplo (nube de puntos y PLY): https://huggingface.co/spaces/catasgod/lsop-point-cloud
- Codigo y resultados de benchmark (release v1.2.0): https://github.com/102324988/LSOP_code_release/releases/tag/v1.2.0
- Codificador D8: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/d8_mean_pool_model.pt
- Head SOP: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/matched/sop-7.pt
- Head de seis capas: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/matched/six_layer-7.pt
- Guia de reconstruccion: https://github.com/102324988/LSOP_code_release/blob/v1.2.0/reconstruction/README.md
