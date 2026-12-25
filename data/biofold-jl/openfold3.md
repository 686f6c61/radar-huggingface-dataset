# biofold-jl/openfold3

## Resumen

OpenFold3 es una reproducción abierta de AlphaFold3 desarrollada por el AlQuraishi Lab (Universidad de Columbia) junto con el consorcio OpenFold. Resuelve el problema de la predicción de estructura biomolecular de interacciones entre proteínas, ácidos nucleicos, ligandos y iones, una tarea que AlphaFold3 de DeepMind cubrió pero cuyos parámetros no pueden redistribuirse. OpenFold3 ofrece pesos entrenados bajo licencia Apache 2.0, lo que permite su uso y modificación sin las restricciones de los pesos originales.

El repositorio `biofold-jl/openfold3` contiene los parámetros de OpenFold3 convertidos de `.pt` a `.safetensors` para su uso con BioFold.jl (`LuxAlphaFold3`). La conversión no altera los tensores: conserva nombres y layout de PyTorch. El checkpoint incluido es `of3-ob-2025-06-30-174k.safetensors` (OpenBind-0, OpenFold3 v0.5.0, publicado el 21 de agosto de 2026, arquitectura versión 2), con un tamaño de repositorio de 2,3 GB.

Es relevante ahora porque proporciona un conjunto de pesos de predicción de estructura biomolecular con licencia permisiva y verificación reproducible mediante scripts, algo escaso en esta categoría frente a modelos con licencias restrictivas o pesos no redistribuibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenFold3 (reproduccion de AlphaFold3), version de arquitectura 2; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de prediccion de estructura, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar indicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensor `of3-ob-2025-06-30-174k.safetensors`, 2,3 GB en el repo) |

## Arquitectura y entrenamiento

OpenFold3 es una reproducción de AlphaFold3, el sistema de predicción de estructura de biomoléculas mediante aprendizaje profundo. El AlQuraishi Lab y el consorcio OpenFold la publicaron como referencia abierta, y este repositorio ofrece los pesos en formato `.safetensors` en lugar de los `.pt` originales. La arquitectura del checkpoint corresponde a la versión 2 y al checkpoint OpenBind-0 de OpenFold3 v0.5.0, liberado el 21 de agosto de 2026.

No se dispone de detalles sobre el número de parámetros, la composición del conjunto de entrenamiento ni el uso de técnicas de ajuste como RLHF/DPO en la información proporcionada. La conversión a safetensors se realizó copiando los tensores sin cambios, manteniendo nombres y layout de PyTorch. La procedencia es verificable: el script `scripts/convert_weights.jl` descarga las fuentes oficiales listadas en `config/sources.toml`, comprueba su sha256 y compara el sha256 del resultado con los archivos del repositorio.

## Capacidades

- Predicción de estructuras biomoleculares complejas y de interacciones entre biomoléculas (proteínas, ácidos nucleicos, ligandos e iones).
- Correspondiente a la funcionalidad de AlphaFold3, orientada a modelado de complejos y unión de ligandos.
- Uso directo con BioFold.jl (módulo `LuxAlphaFold3`) en Julia.
- Pesos redistribuibles bajo Apache 2.0, a diferencia de los parámetros originales de DeepMind.
- Verificación reproducible mediante hash sha256 y script de conversión.
- No se dispone de información sobre capacidades de texto, tool calling, agentes o multilingüismo, dado que es un modelo de predicción estructural, no generativo de lenguaje.

## Casos de uso

- Predicción de complejos proteína-ligando: útil para evaluar la interacción de moléculas pequeñas con dianas y priorizar cribados de unión mediante modelos de estructura predictiva.
- Modelado de interacciones proteína-ácido nucleico: permite analizar complejos de proteínas con ADN o ARN para estudiar sitios de interacción y mecanismos de reconocimiento.
- Descubrimiento farmacológico temprano: permite generar hipótesis estructurales de los complejos ligando-diana bajo una licencia permisiva (Apache 2.0), facilitando su uso en entornos comerciales sin las restricciones de pesos no redistribuibles.
- Reproducción de experimentos de AlphaFold3 en entornos con requisitos de licencia: el uso de pesos con Apache 2.0 y verificación por hash permite integrar el modelo en pipelines de investigación auditables.
- Integración en BioFold.jl: carga directa de los pesos mediante `LuxAlphaFold3` en flujos de trabajo en Julia para simulaciones y verificación.
- Validación de pipelines de estructura biomolecular: la conversión reproducible permite comprobar la integridad de los pesos y usarlos como referencia en pruebas de integración de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas como pLDDT, RMSD, CASP u otras comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible, aunque el archivo de pesos ocupa 2,3 GB en safetensors; la inferencia requiere memoria adicional para activaciones y buffers de alfabeto estructural.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del checkpoint sugiere que podría caber en GPUs consumer con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante BioFold.jl (Julia) y `LuxAlphaFold3`; no se describen integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFold3 (este repo) | no disponible | no disponible | sin benchmarks en la fuente | Apache 2.0 | Hugging Face (safetensors), GitHub |
| AlphaFold3 (DeepMind) | no disponible | no disponible | publicado por DeepMind, sin datos en la fuente | parámetros no redistribuibles según la model card | pesos no redistribuibles |
| Otros modelos OpenFold | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no ofrece detalles de rendimiento de AlphaFold3 ni de otros modelos comparables.

## Limitaciones y advertencias

- Los pesos son de OpenFold3, no de AlphaFold3 de DeepMind; aunque la reproducción persigue la misma tarea, los resultados pueden diferir.
- Solo se incluye el checkpoint `of3-ob-2025-06-30-174k` (arquitectura versión 2); los checkpoints `of3-p2-*` (arquitectura versión 1) no están en este repositorio.
- No hay benchmarks ni métricas de precisión publicados en la información disponible, por lo que no se puede evaluar su rendimiento sin ejecutar pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de licencia y atribución.
- No se dispone de datos sobre sesgos, idioma (el modelo no es de lenguaje) ni riesgos de alucinación en el sentido de modelos generativos; la precisión estructural no está cuantificada en la fuente.
- No se especifican requisitos de hardware ni instrucciones de inferencia, más allá del uso con BioFold.jl.

## Enlaces

- Hugging Face: https://huggingface.co/biofold-jl/openfold3
- Repositorio OpenFold3: https://github.com/aqlaboratory/openfold-3
- BioFold.jl: https://github.com/Janssena/BioFold.jl
- DeepMind AlphaFold3 (Nature): https://doi.org/10.1038/s41586-024-07487-w
- OpenFold3-preview (software, Zenodo): https://doi.org/10.5281/zenodo.19001000
- Checkpoint original: https://openfold3-data.s3.amazonaws.com/openfold3-parameters/of3-ob-2025-06-30-174k.pt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
