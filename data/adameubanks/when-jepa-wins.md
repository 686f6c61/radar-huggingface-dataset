# adameubanks/when-jepa-wins

## Resumen

"When JEPA Wins: Matched CNN Conditions for Latent Prediction" es un trabajo de investigacion publicado por Adam Eubanks (Brigham Young University) el 9 de diciembre de 2026, alojado en Hugging Face bajo el identificador `adameubanks/when-jepa-wins`. No se trata de un modelo de lenguaje ni de un modelo generativo desplegable: es un estudio empirico que compara arquitecturas de aprendizaje autosupervisado (JEPA, MAE y SimCLR) sobre un backbone convolucional comun, ResNet-18, con el objetivo de determinar en que condiciones JEPA supera a sus alternativas.

El trabajo no introduce un metodo nuevo, sino que se presenta explicitamente como un "practical cookbook" para configuraciones CNN-JEPA. El repositorio tiene un tamano de 0.0 GB, sin pesos publicados, sin pipeline definido y sin descargas ni interacciones registradas en el momento de la consulta. La model card actua como resumen del articulo (abstract, takeaways, enlaces al codigo y cita BibTeX), no como ficha de un modelo entrenado.

Por tanto, esta ficha documenta un artefacto de investigacion reproducible (codigo y fuente LaTeX del paper) mas que un modelo con pesos distribuibles. Su relevancia es metodologica: ofrece un mapa controlado de cuando el paradigma de prediccion en espacio latente (JEPA) resulta competitivo frente a enfoques contrastivos y de enmascaramiento, bajo condiciones de aumento y resolucion emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) como backbone comun para JEPA, MAE y SimCLR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; 0.0 GB) |

## Arquitectura y entrenamiento

El estudio emplea una arquitectura convolucional ResNet-18 como tronco compartido para tres metodos de aprendizaje autosupervisado: JEPA (prediccion de regiones enmascaradas en espacio de caracteristicas), MAE (enmascaramiento reconstructivo en pixeles) y SimCLR (aprendizaje contrastivo). El objetivo es aislar el efecto de las condiciones de entrenamiento (intensidad de aumento de datos, resolucion de entrada y tamano de las celdas latentes) manteniendo constante el backbone, de modo que las diferencias de rendimiento puedan atribuirse al paradigma de aprendizaje y no a la capacidad del modelo.

Los datos de entrenamiento y evaluacion citados en la model card son CIFAR-100, Tiny-ImageNet, ImageNette e ImageNet-100, ademas de pruebas sinteticas de posicion relativa. No se especifica el numero de tokens ni el volumen exacto del dataset, ni se menciona el uso de RLHF o DPO (no aplicables en este contexto). La innovacion metodologica no es arquitectonica sino experimental: el emparejamiento controlado de condiciones (matched conditions) y la manipulacion sistematica del tamano de celda latente y de la resolucion para observar cuando cambia el ranking entre metodos. El autor declara explicitamente que no propone un metodo nuevo.

## Capacidades

- No es un modelo generativo desplegable: no genera texto, codigo ni respuestas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa lenguaje).
- Su ambito es la vision por computador autosupervisada: representacion de imagenes mediante ResNet-18.
- Produce evidencia empirica sobre el rendimiento de representaciones en tareas de linear probe sobre los datasets citados.
- Incluye pruebas sinteticas de posicion relativa que favorecen a JEPA.
- El repositorio contiene codigo reproducible (GitHub `adameubanks/jepa-vs-cnn`) y la fuente LaTeX del paper.

## Casos de uso

- Seleccion de paradigma autosupervisado: un equipo que disena un pipeline de vision puede consultar el mapa de condiciones para decidir entre JEPA, MAE y SimCLR segun su regimen de aumento de datos y resolucion.
- Diseno de aumentos de datos: el estudio indica que con aumento fuerte estilo SimCLR, SimCLR gana en linear probes, lo que orienta la configuracion del pipeline de entrenamiento.
- Ajuste de tamano de celda latente: los resultados muestran que celdas latentes mayores ayudan a JEPA en ImageNette mas que a MAE o SimCLR, util para configurar objetivos de prediccion latente.
- Evaluacion con presupuesto computacional limitado: al usar ResNet-18, los experimentos son reproducibles en hardware modesto, adecuado para laboratorios con recursos restringidos.
- Investigacion en representaciones para posicion relativa: las pruebas sinteticas sirven de referencia para tareas que requieren comprension de relaciones espaciales.
- Docencia y revision metodologica: el paper funciona como caso de estudio de comparacion controlada entre paradigmas autosupervisados.
- Base para replicaciones: el codigo y la fuente LaTeX permiten extender el estudio a otros backbones o datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card unicamente describe cualitativamente los hallazgos (SimCLR gana con aumento fuerte en linear probes sobre CIFAR-100, Tiny-ImageNet, ImageNette e ImageNet-100; JEPA gana con aumento debil y celdas latentes mayores en ImageNette; las pruebas sinteticas de posicion relativa favorecen a JEPA), sin cifras concretas.

## Requisitos de hardware

- No aplica en el sentido de inferencia de un modelo publicado: no hay pesos distribuidos.
- Para reproducir los experimentos, un backbone ResNet-18 es ligero y cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4090) con lotes moderados.
- Entrenamiento a mayor resolucion o con ImageNet-100 puede requerir GPU de datacenter (A100, H100) para plazos razonables, aunque no se especifican requisitos exactos.
- Opciones de despliegue: no aplica (no hay artefacto de inferencia); el codigo de entrenamiento esta en GitHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | when-jepa-wins (este trabajo) | I-JEPA (Meta) | MAE (Meta) | SimCLR (Google) |
|---|---|---|---|---|
| Tipo | Estudio comparativo | Metodo JEPA | Metodo de enmascaramiento | Metodo contrastivo |
| Backbone | ResNet-18 | ViT | ViT | ResNet |
| Pesos publicados | No | Si | Si | Si |
| Licencia | MIT | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| Proposito | Mapa empirico de condiciones | Representacion visual | Reconstruccion | Representacion contrastiva |

La comparativa se limita a la naturaleza del artefacto, ya que no hay datos de rendimiento numericos en la informacion proporcionada para este trabajo.

## Limitaciones y advertencias

- No es un modelo entrenado con pesos: el repositorio tiene 0.0 GB y no contiene artefactos de inferencia.
- El autor declara que no propone un metodo nuevo; es un estudio empirico y sus conclusiones estan acotadas a ResNet-18 y a los datasets citados.
- Los resultados no deben generalizarse sin cautela a arquitecturas ViT ni a otros dominios.
- La seccion de ImageNet-100 con aumento fuerte y escalera de celdas se describe como "messier" (menos concluyente), lo que limita la robustez de esa parte.
- El arXiv figura como pendiente (`cs.CV`), por lo que el trabajo es un preprint no revisado por pares en el momento de la consulta.
- No hay informacion sobre sesgos, alucinacion ni restricciones de idioma porque no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero conviene citar el trabajo segun la entrada BibTeX proporcionada.
- Los resultados de busqueda web recuperados no guardan relacion con el modelo y no aportan informacion adicional; se descartan.

## Enlaces

- Hugging Face: https://huggingface.co/adameubanks/when-jepa-wins
- Codigo: https://github.com/adameubanks/jepa-vs-cnn
- Fuente PDF: `paper/main.tex` en el repositorio de GitHub
- arXiv: pendiente (categoria cs.CV)
