# ast-atp/Tonsil_to_MCL

## Resumen

Tonsil_to_MCL es un repositorio de artefactos de datos y predicciones estructurales que acompaña a un estudio sobre el reordenamiento regulatorio en el linfoma de células del manto (MCL, por sus siglas en inglés). Lo desarrolla el grupo ast-atp y no se trata de un modelo de lenguaje: es un conjunto de tablas genómicas, superficies proteicas preparadas y salidas de co-plegamiento y diseño de proteínas que permiten verificar los resultados de un informe publicado en un repositorio de código independiente.

El estudio aborda un problema metodológico concreto en oncología: la mayoría de trabajos sobre MCL comparan células tumorales con linfocitos B normales sin emparejar el estado de diferenciación, de modo que la señal observada refleja desarrollo más que cáncer. Este trabajo compara cada célula tumoral con la célula B de tonsila normal en el mismo estadio de desarrollo. El hallazgo principal es un sitio de ADN de siete letras, `TGACTCA`, diana de AP-1 y de las familias de factores de transcripción Maf pequeños, que conduce a la ruta de defensa contra ferroptosis a través de `SLC7A11`.

El repositorio tiene 0,2 GB y contiene tres carpetas: tablas de picos y pseudobulk (110 MB), superficies proteicas diana para diseño de binders (0,6 MB) y predicciones crudas de co-plegamiento y diseño en 15 pasos de pipeline con 2.061 archivos (149 MB). Es relevante para investigadores en genómica de célula única, epigenómica del cáncer y diseño computacional de proteínas que quieran reproducir o auditar las métricas de interfaz reportadas sin reejecutar el pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de datos y predicciones, no un modelo entrenado |
| Parametros totales | No disponible (no es un modelo neuronal con pesos publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, zh (metadatos de la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | No aplica; contiene `.cif`, `.npz`, `.json`, `.yaml`, `.pdb`, `.csv`, `.csv.gz` |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio no publica pesos de una red neuronal. Lo que contiene son salidas de dos herramientas de terceros ejecutadas por los autores. Por un lado, Boltz-2 para co-plegamiento de proteínas, cuyas predicciones se acompañan de matrices de error (`pae_*.npz`, `pde_*.npz`) y resúmenes de confianza (`confidence_*.json`). Por otro, RFdiffusion3 y ProteinMPNN para el diseño de mini-proteínas, con las estructuras resultantes en formato `.cif`.

Los datos de origen son multioma de célula única (ATAC y expresión) de tonsila normal y de dos pacientes con MCL, más un conjunto de 46 estados de diferenciación de célula B normal usado como expectativa contra la que se compara cada célula tumoral. Las tablas de picos cubren 215.204 regiones de cromatina con accesibilidad media en tumor y normal, log fold change por donante, indicador de consistencia y coordenadas, además de anotación al gen más cercano y distancia a su sitio de inicio de transcripción. No se publican tablas por célula, llamadas de variantes por paciente ni datos crudos.

La innovación metodológica destacable es el emparejamiento por estado de diferenciación y el control de fondo por longitud y contenido de GC simultáneamente: sin ese emparejamiento aparecen 503 motivos significativos, y con él solo 25. También es reseñable que el estudio recalibra su propia clasificación previa de mutaciones por residuo, obtenida de una puntuación de confianza de co-plegamiento, mediante un modelo de energía de unión calibrado contra energías medidas en un conjunto de homología limpia.

## Capacidades

- Almacenar y distribuir tablas de accesibilidad de cromatina a nivel de pico y pseudobulk para 215.204 regiones.
- Proporcionar la expresión génica de cada uno de los 46 estados de diferenciación de célula B normal como línea base.
- Incluir superficies proteicas diana preparadas para diseño de binders: `mafg_target.pdb` (derivada de PDB 7X5E) y `fsp1_target.pdb` (derivada de PDB 8YOQ), más `fsp1_template_renumbered.pdb` con residuos renumerados desde 1 y registros `SEQRES` añadidos.
- Permitir recalcular métricas de interfaz directamente desde las predicciones: ipSAE, ipTM, pDockQ, pDockQ2 y LIS.
- Documentar 15 pasos de pipeline con nombres de carpeta que coinciden con los del repositorio de código, facilitando la trazabilidad.
- Soportar la verificación de los resultados principales del estudio sin reejecutar el pipeline completo.
- No ofrece inferencia, generación de texto, tool calling ni razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Auditoría de métricas de interfaz: un revisor puede tomar los `.cif` y las matrices `pae_*.npz` y `pde_*.npz` de cada carpeta de predicción y recalcular ipSAE, ipTM, pDockQ y LIS para contrastar los valores del informe sin disponer del entorno de ejecución original.
- Reanálisis de accesibilidad diferencial: `22_atac_diff.csv` permite reproducir el contraste tumor versus normal por donante y comprobar el efecto del emparejamiento por longitud y GC sobre la lista de motivos significativos.
- Estudio de la ruta de ferroptosis en MCL: las tablas de pseudobulk por estado de diferenciación permiten examinar la ganancia de elementos reguladores en `SLC7A11` y la expresión esperada frente a la medida (0,001 frente a 0,206).
- Diseño de binders contra MafG: las superficies preparadas en `structures/` sirven como punto de partida para ejecutar RFdiffusion3 y ProteinMPNN sobre la misma diana y comparar con el mini-péptido de 90 residuos reportado.
- Docencia y formación en epigenómica del cáncer: el conjunto ilustra de forma concreta por qué el emparejamiento por estado de desarrollo cambia las conclusiones, con datos agregados y sin información identificable de pacientes.
- Validación de pipelines de co-plegamiento: los 2.061 archivos de predicción con estructura, matrices de error y confianza constituyen un banco de pruebas para verificar implementaciones propias de las métricas de interfaz.
- Preparación de estructuras para co-plegamiento con plantilla: `fsp1_template_renumbered.pdb` documenta el requisito de renumerar desde 1 y añadir `SEQRES`, un detalle práctico reutilizable en otros flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no evalúa un modelo contra tareas estándar; los resultados que respalda son biológicos y se resumen a continuación tal como los reporta la model card:

| Resultado | Valor reportado |
|---|---|
| Enriquecimiento de AP-1 en sitios `TGACTCA` | 1,28–1,42× |
| Enriquecimiento de BACH1 | 1,38× |
| Motivos significativos sin emparejar longitud y GC | 503 |
| Motivos significativos con emparejamiento | 25 |
| Elementos reguladores ganados en `SLC7A11` | 5 |
| Expresión esperada en estado normal emparejado | 0,001 |
| Expresión medida en células tumorales | 0,206 |
| Dependencia selectiva en DepMap, `SLC7A11` | z = −2,89 |
| Dependencia selectiva en DepMap, `GCLM` | z = −2,74 |
| Dependencia selectiva en DepMap, `AIFM2` | z = −2,60 |
| Dependencia selectiva en DepMap, `SLC3A2` | z = −2,18 |
| Dependencia selectiva en DepMap, `GCLC` | z = −1,65 |
| Mutaciones codificantes en 21 genes de la ruta | 0 |
| Mutaciones en drivers conocidos del mismo pipeline | 50 |
| Metilación en células B normales, elementos | 0,21 |
| Metilación en picos vecinos | 0,67 |
| Metilación de fondo genómico | 0,90 |
| Hotspots en MafG | 14 (residuos 69–107) |
| Hotspots en NRF2 | 11 (residuos 514–553) |

## Requisitos de hardware

- No se requiere GPU para consultar el repositorio: las tablas son CSV y CSV comprimido, y las estructuras son PDB y CIF de pequeño tamaño.
- Para recalcular métricas de interfaz desde las matrices `.npz` basta con CPU y las librerías numéricas habituales; el coste es de segundos por predicción.
- Para reejecutar Boltz-2, RFdiffusion3 o ProteinMPNN sí se necesita GPU. No se especifican en la información disponible los requisitos exactos de VRAM ni las GPU recomendadas para esas herramientas.
- El repositorio completo ocupa 0,2 GB, por lo que cabe en cualquier disco de trabajo convencional y se puede clonar en entornos con recursos limitados.
- No se proporcionan datos de latencia ni de throughput, ya que el repositorio no ejecuta inferencia.
- Opciones de despliegue: clonado directo desde Hugging Face o descarga de archivos individuales; el pipeline de generación vive en el repositorio de código en GitHub.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de la misma categoría (artefactos de datos y predicciones estructurales para un estudio concreto de reordenamiento regulatorio). Las comparaciones biológicas que sí aparecen en la model card son internas al estudio: frente a la comparación convencional tumor versus célula B sin emparejar, y frente al socio nativo NRF2 en el caso del mini-péptido contra MafG, que supera a NRF2 en tres de cuatro métricas.

## Limitaciones y advertencias

- Solo dos pacientes: no existe un tercer multioma de MCL derivado de paciente en datos públicos, lo que limita la generalización de los hallazgos.
- Todas las estructuras son predicciones, no medidas: no hay afinidades de unión experimentales, ni estructura cristalográfica, ni ensayo celular que las respalde.
- Los propios autores señalan que una de las dos ramas del estudio es más débil que la otra; la afirmación sobre el elemento de `SLC7A11` tiene solidez interna limpia según la model card, pero la rama de diseño proteico carece de validación húmeda.
- El conjunto PIONEER2 usado en el pipeline no se republica porque su servidor web no declara licencia en ninguna página (comprobado el 2026-11-22), lo que implica derechos reservados por defecto; quien lo necesite debe reconstruirlo con `scripts/95_pioneer2.py`.
- No se publican tablas por célula, llamadas de variantes por paciente ni datos crudos, de modo que ciertos análisis no son reproducibles solo con este repositorio.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero se aplica únicamente a los artefactos publicados, no a los datos de origen de terceros.
- El repositorio no constituye un modelo desplegable en producción: no hay inferencia, ni API, ni pesos entrenados; usarlo como si fuera un modelo de lenguaje sería un error de categoría.
- Los identificadores de fecha del repositorio (creado el 2026-11-21, actualizado el 2026-11-26) deben tratarse con cautela si se usan como referencia temporal en citas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ast-atp/Tonsil_to_MCL
- Repositorio de código, métodos e informe completo: https://github.com/astcgt/Tonsil_to_MCL
- Estructura MafG de origen (PDB 7X5E): https://www.rcsb.org/structure/7X5E
- Estructura FSP1 de origen (PDB 8YOQ): https://www.rcsb.org/structure/8YOQ
