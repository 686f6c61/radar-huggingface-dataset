# computational-metabolomics/fiddle

## Resumen

FIDDLE es un conjunto de checkpoints de predicción y rescoring de espectros de masas en tándem (MS/MS) para instrumentos Orbitrap y Q-TOF, desarrollado por el grupo de investigación de Josephine Hong (Universidad de California en San Diego) y distribuido en Hugging Face por la organización computational-metabolomics. No es un modelo de lenguaje: es un modelo especializado en química analítica que predice fragmentos de espectros MS/MS a partir de estructuras moleculares y reordena (rescoring) candidatos de anotación de metabolitos.

El paquete contiene cuatro checkpoints: dos modelos TCN (redes convolucionales temporales) para predicción de espectros, uno por tipo de instrumento, y dos modelos de rescoring para reordenar candidatos de anotación, también uno por instrumento. La versión actual es la 2.0.0, compatible con la librería `msfiddle >=2.0.0,<3.0.0`, y se distribuye principalmente para su uso en la herramienta Galaxy `data_manager_fiddle_models`.

Su relevancia radica en que automatiza la identificación de metabolitos por espectrometría de masas, una tarea crítica en metabolómica donde la anotación manual es lenta y propensa a errores. El modelo está publicado bajo licencia Apache-2.0 y el artículo asociado apareció en Nature Communications en 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales temporales (TCN) para predicción espectral; modelos de rescoring para reordenación de candidatos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints empaquetados en archivos ZIP (`fiddle_tcn_orbitrap.zip`, `fiddle_tcn_qtof.zip`, `fiddle_rescore_orbitrap.zip`, `fiddle_rescore_qtof.zip`) |

## Arquitectura y entrenamiento

FIDDLE emplea redes convolucionales temporales (TCN) para la predicción de espectros de fragmentación MS/MS. El sistema se divide en dos componentes: un módulo de predicción que genera espectros teóricos a partir de estructuras moleculares, y un módulo de rescoring que reordena los candidatos de anotación generados por motores de búsqueda convencionales. Existen checkpoints separados para instrumentos Orbitrap y Q-TOF, lo que refleja las diferencias en los patrones de fragmentación y resolución entre ambas tecnologías.

El entrenamiento se detalla en el artículo de Hong et al. (2025) publicado en Nature Communications. La información disponible no especifica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, ya que no se trata de un modelo generativo de lenguaje. Los archivos se distribuyen como espejo sin modificar del repositorio original de GitHub (JosieHong/FIDDLE), versión v2.0.0.

## Capacidades

- Predicción de espectros de masas en tándem (MS/MS) a partir de estructuras moleculares para instrumentos Orbitrap y Q-TOF.
- Rescoring de candidatos de anotación de metabolitos, reordenando las propuestas generadas por motores de búsqueda convencionales.
- Integración con la herramienta Galaxy `data_manager_fiddle_models` para su uso en flujos de trabajo metabolómicos.
- Importación en historiales de Galaxy mediante la herramienta Upload con integración de Hugging Face.
- Compatibilidad con la librería Python `msfiddle` (versión >=2.0.0, <3.0.0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Anotación automatizada de metabolitos en estudios de metabolómica no dirigida: el modelo predice espectros MS/MS teóricos y reordena candidatos, reduciendo el tiempo de revisión manual en pipelines de identificación.
- Rescoring de resultados de motores de búsqueda espectral: se aplica sobre las listas de candidatos generadas por herramientas convencionales para mejorar la precisión de la identificación en datos Orbitrap.
- Análisis de datos Q-TOF en laboratorios con instrumentación de cuadrupolo-tiempo de vuelo: el checkpoint específico para Q-TOF ajusta la predicción a los patrones de fragmentación de esta tecnología.
- Integración en flujos de trabajo Galaxy: el data manager permite desplegar los modelos en instancias Galaxy para equipos de investigación que ya utilizan esta plataforma.
- Validación cruzada de estructuras candidatas: comparar el espectro predicho con el experimental para descartar anotaciones inconsistentes antes de la confirmación con estándares.
- Reproducibilidad de estudios publicados: al ser un espejo sin modificar de la versión upstream 2.0.0, permite replicar exactamente los resultados del artículo de Hong et al. (2025).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.4 GB, lo que sugiere que los checkpoints son ligeros y probablemente ejecutables en CPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable dada la naturaleza de los modelos TCN y el tamaño reducido del paquete, aunque no se confirma en la documentación.
- Opciones de despliegue: librería Python `msfiddle` (>=2.0.0, <3.0.0) y la herramienta Galaxy `data_manager_fiddle_models`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Instrumentos | Licencia | Disponibilidad |
|---|---|---|---|---|
| FIDDLE 2.0.0 | TCN + rescoring | Orbitrap, Q-TOF | Apache-2.0 | Hugging Face, GitHub, Galaxy |
| CFM-ID | Predicción MS/MS | Múltiples | no disponible | no disponible |
| MS2DeepScore | Red siamesa | Múltiples | no disponible | no disponible |
| MetFrag | Búsqueda in silico | Múltiples | no disponible | no disponible |

La información disponible no permite una comparación cuantitativa de rendimiento con estos u otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en espectrometría de masas en tándem; no es aplicable a tareas de lenguaje, visión u otras modalidades.
- Los checkpoints están limitados a dos tipos de instrumento (Orbitrap y Q-TOF); no se garantiza su funcionamiento con otras tecnologías de masas.
- La licencia Apache-2.0 se basa en la del proyecto upstream; la model card indica que no se declaran términos separados para modelo o datos, lo que puede generar ambigüedad en usos comerciales específicos.
- La versión de la librería `msfiddle` está restringida a >=2.0.0, <3.0.0; versiones fuera de este rango pueden no ser compatibles.
- Los archivos se distribuyen como espejo sin modificar; cualquier corrección o actualización depende del repositorio upstream de GitHub.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones de contexto en el sentido habitual de los modelos de lenguaje, al no ser un modelo generativo de texto.
- El número de descargas y likes en Hugging Face es cero en el momento de la consulta, lo que indica una adopción aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/computational-metabolomics/fiddle
- Repositorio GitHub y documentación: https://github.com/JosieHong/FIDDLE
- Versión upstream v2.0.0: https://github.com/JosieHong/FIDDLE/releases/tag/v2.0.0
- Artículo: Hong et al. (2025), Nature Communications: https://www.nature.com/articles/s41467-025-66060-9
- Herramienta Galaxy: https://github.com/computational-metabolomics/galaxy-tools
- Integración de Hugging Face en Galaxy: https://galaxyproject.org/news/2026-01-07-hf-integration/
- Licencia: https://github.com/JosieHong/FIDDLE/blob/v2.0.0/LICENSE
