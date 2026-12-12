# jc1122/circuit-atlas-snapshots

## Resumen

`jc1122/circuit-atlas-snapshots` no es un modelo desplegable, sino un archivo heterogéneo de checkpoints intermedios del proyecto Mechanistic Interpretability Circuit Atlas, mantenido por el autor del atlas (jc1122). Contiene estados de entrenamiento de redes pequeñas que resuelven tareas algorítmicas sintéticas, pensados para estudiar cuándo una red adquiere una variable algorítmica, cuándo memoriza y cuándo generaliza (fenómenos de grokking y dinámica de entrenamiento).

El archivo mezcla dos familias: redes PART, entrenadas por etapas sobre componentes congelados construidos a mano, y redes TRAIN, entrenadas desde cero. La arquitectura, la tokenización, la precisión y el layout de tensores son específicos de cada tarea, por lo que no existe una única configuración de modelo que describir. El repositorio ocupa 684,6 GB y sigue el layout `runs/<task>/<run>/<cell>_s<step>_s<seeds>.safetensors`, con un `INDEX.tsv` que mapea identificadores de ejecución a tareas y nombres de logs de entrenamiento.

Su relevancia es metodológica: ofrece trayectorias de entrenamiento correlacionadas para investigación en interpretabilidad mecanicista y docencia, no un modelo de razonamiento general. Los estados intermedios, fallidos o inacabados pueden no resolver su tarea, y el autor advierte explícitamente de que no deben usarse para decisiones consecuentes ni como motores de ajedrez validados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Específica de cada tarea; redes pequeñas PART (etapas sobre partes congeladas) y TRAIN (desde cero); no disponible un detalle único |
| Parámetros totales | No disponible (heterogéneo por tarea y ejecución) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se publican en safetensors con precisión específica de cada tarea |
| Idiomas soportados | No disponibles; las tareas son sintéticas y algorítmicas |
| Licencia | CC BY 4.0 (material del atlas y snapshots de primera parte); el código del atlas tiene licencia MIT separada |
| Formato de pesos | safetensors (un fichero puede contener conjuntos de tensores para varias semillas) |

## Arquitectura y entrenamiento

La arquitectura no es uniforme: cada entrada del atlas define su propia red, tokenización y layout de tensores. Las redes PART se entrenan por etapas sobre componentes congelados construidos a mano, mientras que las TRAIN se entrenan desde cero. El archivo recoge snapshots con una cadencia descrita de 2.500 pasos, aunque la cobertura es específica de cada ejecución y no se garantiza que estén presentes todas las ejecuciones, semillas o pasos programados.

Los datos de entrenamiento son prompts sintéticos con etiquetas algorítmicas, rangos de entrada y unidades de partición definidos en cada entrada de tarea del atlas. No se documenta un recuento global de tokens ni una composición agregada del dataset, y el autor subraya que los detalles ausentes en una entrada permanecen no disponibles. Los snapshots intermedios no incluyen necesariamente el estado del optimizador, del generador aleatorio ni el orden de datos, por lo que safetensors no implica un checkpoint reanudable ni un cargador genérico de Transformers.

## Capacidades

- Registro de estados intermedios de entrenamiento para estudiar la adquisición de variables algorítmicas, la memorización y la generalización.
- Soporte para verificación de trayectorias registradas y para docencia sobre dinámica de entrenamiento.
- Inspección de metadatos sin cargar tensores mediante descarga de `INDEX.tsv` con `huggingface_hub` y una revisión fijada.
- Reutilización de estados concretos identificando tarea, ejecución, celda, paso, semilla y prefijo de tensores.
- No ofrece generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni capacidades de agente.
- No dispone de soporte multilingüe documentado; las tareas son sintéticas.
- No incluye modo de pensamiento ni capacidades especiales de inferencia.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar snapshots de una tarea concreta para analizar cómo evolucionan las representaciones internas a lo largo del entrenamiento y cuándo aparece una variable decodificable.
- Estudio de grokking: comparar estados intermedios de una misma ejecución para localizar la transición entre memorización y generalización, registrando paso y semilla exactos.
- Docencia sobre dinámica de entrenamiento: usar trayectorias publicadas para ilustrar curvas de aprendizaje y fallos de generalización en redes pequeñas.
- Verificación de resultados publicados: descargar una revisión concreta del archivo y comprobar la integridad de ficheros mediante hash, sin inferir rendimiento de la tarea a partir de esa comprobación.
- Análisis de circuitos: inspeccionar estados intermedios junto con las entradas de tarea y los manifiestos del archivo de redes, manteniendo separadas las afirmaciones de variable decodificable, fórmula ajustada y circuito verificado causalmente.
- Reproducción parcial de entrenamiento: solo para las cinco entradas del atlas con comandos de entrenamiento en CPU portados, usando la configuración y el manifiesto correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte de que no debe inferirse la puntuación de un estado intermedio a partir de la del modelo mejor o final, y que las puntuaciones seleccionadas sobre test no establecen generalización independiente ni rendimiento final estable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la tarea y la ejecución concreta, no de un tamaño único de modelo.
- GPU recomendadas: no disponibles; el atlas solo documenta comandos de entrenamiento en CPU para cinco entradas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta un perfil de despliegue.
- Opciones de despliegue: no aplica un servidor de inferencia estándar (vLLM, TGI, Ollama); el acceso previsto es la descarga de metadatos y la carga específica de tensores según la tarea.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 684,6 GB, por lo que conviene descargar solo los ficheros de la ejecución de interés.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jc1122/circuit-atlas-snapshots | Archivo de snapshots de entrenamiento para interpretabilidad | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| jc1122/circuit-atlas-nets | Redes de entrada publicadas del mismo atlas (mejor/estado final) | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Modelos de razonamiento general | No comparables: este archivo no es un modelo desplegable | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas externas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de razonamiento general ni un motor de ajedrez validado; no debe usarse para decisiones consecuentes.
- Los estados intermedios, fallidos o inacabados pueden no resolver su tarea.
- Un fichero puede contener tensores de varias semillas; no debe tratarse un fichero como una sola semilla.
- La cobertura de snapshots es específica de cada ejecución; no debe asumirse que existan todas las semillas o pasos programados.
- Los snapshots no garantizan incluir optimizador, estado del generador aleatorio ni orden de datos, por lo que no son checkpoints reanudables.
- Safetensors no implica un cargador genérico de Transformers; se requiere una descripción de carga y forward específica de la tarea.
- Una trayectoria de snapshots correlacionados no equivale a un conjunto de semillas independientes.
- Las puntuaciones seleccionadas sobre test no demuestran generalización independiente; las puntuaciones con teacher forcing no demuestran rollout autónomo.
- Un hash correcto verifica integridad de fichero, no rendimiento de tarea ni corrección de circuito.
- Solo cinco entradas del atlas tienen comandos de entrenamiento en CPU portados; la disponibilidad de snapshots no implica que los entrenadores sean públicos.
- Los activos de terceros conservan sus propias licencias y requisitos de atribución; los metadatos de la colección no los relicencian.
- No se declara DOI nuevo, número de versión, calendario de actualización ni garantía de cobertura histórica completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jc1122/circuit-atlas-snapshots
- Archivo de redes del atlas: https://huggingface.co/jc1122/circuit-atlas-nets
- Repositorio del proyecto en GitHub: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas
- Índice del atlas: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas/blob/main/INDEX.md
- Fichero de citación: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas/blob/main/CITATION.cff
- Registro de cambios: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas/blob/main/CHANGELOG
- Seguimiento de incidencias: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas/issues
- Licencia del código del atlas: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas/blob/main/code/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Mitchell et al. (2019), model cards: https://doi.org/10.1145/3287560.3287596
