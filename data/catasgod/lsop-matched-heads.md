# catasgod/lsop-matched-heads

## Resumen

LSOP matched radial reconstruction heads es un conjunto de pesos publicados por el usuario catasgod bajo el identificador `catasgod/lsop-matched-heads`, orientado a tareas de reconstruccion 3D y multi-view stereo. No se trata de un modelo de lenguaje, sino de cabezas de reconstruccion (heads) que se acoplan a un codificador congelado denominado D8 conditioner y que operan sobre candidatos estereo calibrados. El paquete incluye dos cabezas: una cabeza SOP que predice un perfil de masa radial de 96 bins y una cabeza de seis capas que predice atomos de profundidad continuos.

La relevancia del artefacto es acotada y experimental: se presenta como material suplementario de un paper (arXiv:2608.23206) y de un repositorio de codigo con resultados de benchmark etiquetados como v1.2.0. Los pesos corresponden a la semilla 7 (seed-7) y comparten el mismo condicionador congelado, lo que permite comparar ambas cabezas bajo un presupuesto geometrico equivalente.

No se dispone de informacion sobre arquitectura completa del modelo base, numero de parametros, contexto, idiomas ni formato de pesos mas alla de la libreria PyTorch. La ficha se limita, por tanto, a lo que la model card y los enlaces referenciados permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de reconstruccion sobre condicionador D8 congelado; una cabeza SOP (perfil radial de 96 bins) y una cabeza de seis capas (profundidad continua) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (`.pt`) segun los enlaces del release v1.2.0 |

## Arquitectura y entrenamiento

La informacion disponible describe un esquema de dos cabezas acopladas a un condicionador D8 congelado. La cabeza SOP produce un perfil de masa radial discretizado en 96 bins, mientras que la cabeza de seis capas emite atomos de profundidad continuos. Ambas comparten los mismos candidatos estereo calibrados y la reconstruccion calibrada por defecto utiliza estereo conjunto (joint stereo). Los pesos publicados corresponden a la semilla 7, lo que sugiere que forman parte de una familia de ejecuciones con distintas semillas de las que solo se distribuye esta.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (lo cual es esperable, dado que no es un modelo generativo de lenguaje). Tampoco se detallan innovaciones como decodificacion especulativa o attention linear. El unico dato cuantitativo de evaluacion es el resultado de la confirmacion con 20 objetos: el cambio de SOP respecto a una geometria de presupuesto equivalente fue de -0,054 puntos porcentuales en recall residual y -0,123 puntos en precision opcional.

## Capacidades

- Reconstruccion 3D y multi-view stereo a partir de candidatos estereo calibrados.
- Prediccion de perfiles de masa radial mediante la cabeza SOP (96 bins).
- Prediccion de profundidad continua mediante la cabeza de seis capas.
- Reconstruccion calibrada con estereo conjunto por defecto.
- Comparacion controlada entre cabezas bajo un condicionador congelado compartido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en reconstruccion estereo: utilizar las cabezas como linea base reproducible (seed-7) para comparar variantes de prediccion radial frente a profundidad continua en el mismo condicionador D8.
- Reproduccion de resultados del paper: descargar los pesos del release v1.2.0 y verificar los valores SHA-256 indicados en la guia de reconstruccion para replicar la evaluacion con 20 objetos.
- Ablacion de cabezas de reconstruccion: sustituir la cabeza SOP por la de seis capas manteniendo el condicionador congelado para medir el impacto en recall residual y precision opcional.
- Prototipado de pipelines de vision 3D: integrar las cabezas en un flujo de reconstruccion calibrada con estereo conjunto para generar mapas de profundidad densos.
- Docencia y formacion: emplear el par de cabezas como ejemplo practico de arquitecturas de prediccion radial frente a prediccion continua en reconstruccion 3D.
- Auditoria de artefactos de investigacion: comprobar la trazabilidad entre paper, release fijado y pesos publicados mediante los enlaces y los hashes documentados.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la de la confirmacion con 20 objetos, expresada como diferencia respecto a una geometria de presupuesto equivalente:

| Metrica | Cambio de SOP vs. geometria de presupuesto equivalente |
|---|---|
| Recall residual | -0,054 puntos porcentuales |
| Precision opcional | -0,123 puntos porcentuales |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), lo cual es coherente con la naturaleza no generativa del artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamano de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa de pesos PyTorch (`.pt`) mediante la libreria `pytorch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos que permitan establecer una comparacion con alternativas de reconstruccion multi-view stereo.

## Limitaciones y advertencias

- Artefacto experimental de investigacion: no es un modelo de lenguaje ni un modelo generativo general; no debe evaluarse con metricas de NLP.
- Ausencia de datos clave: no se publican parametros, contexto, composicion del dataset ni detalles de entrenamiento.
- Resultados limitados: la unica evaluacion reportada cubre 20 objetos y muestra degradaciones pequenas (-0,054 y -0,123 puntos porcentuales), sin intervalos de confianza ni significancia estadistica.
- Dependencia del condicionador D8 congelado: los pesos no son autonomos y requieren el codificador D8 del release v1.2.0.
- Verificacion obligatoria de integridad: deben comprobarse los SHA-256 indicados en la guia de reconstruccion antes de usar los pesos.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias explicitas por parte del autor.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su robustez.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la produccion de profundidades o perfiles radiales incorrectos sin calibracion adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/catasgod/lsop-matched-heads
- Paper: https://arxiv.org/abs/2608.23206
- Codigo y resultados de benchmark (v1.2.0): https://github.com/102324988/LSOP_code_release/releases/tag/v1.2.0
- Codificador D8: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/d8_mean_pool_model.pt
- Cabeza SOP: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/matched/sop-7.pt
- Cabeza de seis capas: https://github.com/102324988/LSOP_code_release/raw/refs/tags/v1.2.0/weights/matched/six_layer-7.pt
- Guia de reconstruccion: https://github.com/102324988/LSOP_code_release/blob/v1.2.0/reconstruction/README.md
