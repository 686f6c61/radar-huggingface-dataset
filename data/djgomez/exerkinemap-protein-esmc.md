# djgomez/exerkinemap-protein-esmc

## Resumen

EXERKINEMAP — ExerkineProtein (pLM, ESMC-backed) es un conjunto de adaptadores PEFT (LoRA), cabezales de proyección en espacio latente y cabezales downstream anclados en datos de MoTrPAC, entrenados sobre embeddings congelados del modelo de lenguaje de proteínas ESMC de 300 millones de parámetros. Lo desarrolla el usuario djgomez dentro del framework EXERKINEMAP, orientado a inmunología del ejercicio y al estudio de exerquinas (moléculas secretadas en respuesta al ejercicio físico). El problema que resuelve es la adaptación eficiente de un pLM de proteínas genérico a tareas específicas de biología del ejercicio sin reentrenar el modelo base completo.

El repositorio no contiene los pesos base de ESMC: únicamente distribuye los adaptadores y cabezales, por lo que es obligatorio cargar `EvolutionaryScale/esmc-300m-2024-12` (o la variante configurada) junto con ellos. Es relevante ahora porque demuestra un patrón de bajo coste (adaptación con PEFT sobre un backbone congelado de 300M) para especializar modelos de proteínas en dominios biomédicos concretos, con cabezales separados para datos de resistencia en rata (MoTrPAC) y de ejercicio agudo en humanos.

El alcance es estrictamente de investigación: las secuencias, puntuaciones y proyecciones latentes generadas son hipótesis computacionales que requieren validación experimental, y no constituyen consejo clínico ni médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA) y cabezales de proyección/downstream sobre backbone ESMC congelado (transformer de lenguaje de proteínas) |
| Parámetros totales | No disponible para los adaptadores; modelo base de 300M de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (secuencias de proteínas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PEFT) |

## Arquitectura y entrenamiento

El modelo base es `EvolutionaryScale/esmc-300m-2024-12`, un transformer de lenguaje de proteínas de 300 millones de parámetros entrenado por EvolutionaryScale. Sobre sus embeddings congelados, el repositorio añade adaptadores LoRA, cabezales de proyección en el espacio latente y cabezales downstream específicos de tarea, entrenados con datos anclados en MoTrPAC (Molecular Transducers of Physical Activity Consortium).

Los cabezales están separados por especie y tipo de estímulo: uno para resistencia en rata (MoTrPAC) y otro para ejercicio agudo en humanos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se emplearon técnicas de alineamiento como RLHF o DPO (en un modelo de proteínas, las técnicas de alineamiento por preferencias humanas no son el mecanismo habitual). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de representaciones (embeddings) de secuencias de proteínas a partir del backbone ESMC congelado.
- Proyección al espacio latente mediante cabezales dedicados de EXERKINEMAP.
- Predicción downstream específica de biología del ejercicio mediante cabezales anclados en MoTrPAC (resistencia en rata) y en ejercicio agudo humano.
- Adaptación ligera a tarea mediante PEFT, sin duplicar los pesos base.
- Inferencia sobre secuencias de proteínas; no es un modelo de texto general.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponibles (fuera de su dominio).
- Capacidad especial: separación explícita de cabezales por especie/condición experimental.

## Casos de uso

- Priorización de exerquinas candidatas: el modelo proyecta secuencias de proteínas al espacio latente entrenado con datos de MoTrPAC para generar hipótesis sobre qué proteínas se asocian a la respuesta al ejercicio, que después se validan experimentalmente.
- Análisis de estudios de resistencia en modelos de rata: los cabezales específicos de rata (MoTrPAC) permiten puntuar secuencias candidatas en el contexto de protocolos de entrenamiento de resistencia.
- Estudios de ejercicio agudo en humanos: el cabezal humano permite aplicar el mismo flujo de proyección y puntuación a cohortes de ejercicio agudo.
- Filtrado previo en pipelines de biología computacional: los adaptadores actúan como una capa ligera de especialización sobre ESMC para reducir el número de candidatos que se someten a ensayos costosos.
- Prototipado rápido de modelos especializados: al usar PEFT sobre un backbone congelado, un equipo puede reentrenar o ajustar cabezales sin volver a entrenar un pLM de 300M, facilitando experimentos con datasets propios de un laboratorio.
- Integración en repositorios de investigación reproducibles: los adaptadores se versionan como artefactos safetensors independientes del backbone, lo que permite auditar y compartir únicamente la parte específica del dominio dentro del framework EXERKINEMAP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del backbone: 300M de parámetros; los adaptadores PEFT son de pequeño tamaño frente al backbone, pero es obligatorio cargar también ESMC-300M.
- VRAM estimada: en FP16/BF16, el backbone de 300M ocupa aproximadamente 0,6 GB de pesos; con activaciones y overhead de inferencia se puede ejecutar holgadamente en GPUs de consumo (por ejemplo, RTX 3060/4070/4090). No se dispone de cifras oficiales de consumo de memoria ni de throughput en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia en precisión media; A100/H100 no son necesarias para un backbone de este tamaño, salvo para procesar lotes grandes.
- Opciones de despliegue: la model card especifica `peft` como librería; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este modelo en la información proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXERKINEMAP-protein-ESMC (este) | Adaptadores sobre ESMC 300M | No disponible | Sin benchmarks publicados | MIT | Hugging Face, PEFT |
| EvolutionaryScale/esmc-300m-2024-12 | 300M | No disponible | Modelo base; sin comparativa disponible aquí | No disponible en la información proporcionada | Hugging Face |
| Otros pLM (ESM-2, ProtBert) | 150M–650M típicamente | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face / GitHub |

No se dispone de datos de benchmarks para comparar el rendimiento de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; los modelos de proteínas heredan los sesgos de las bases de datos (por ejemplo, Sesgo hacia proteínas bien anotadas) y pueden tener sesgos por especie (rata frente a humano).
- Riesgo de alucinación: las secuencias y puntuaciones generadas son hipótesis computacionales; la propia model card indica que requieren validación experimental y no son consejo clínico ni médico.
- Limitaciones de contexto y dominio: es un modelo de proteínas, no de texto; no dispone de capacidades multilingües ni de contexto textual de diálogo.
- Licencia: MIT; permisiva, sin restricciones documentadas de uso comercial, aunque el uso previsto es de investigación.
- Caveat de producción: el repositorio no incluye los pesos base; es imprescindible cargar `EvolutionaryScale/esmc-300m-2024-12` y verificar la compatibilidad de versión. Los cabezales están separados por especie, por lo que aplicar el cabezal de rata a datos humanos (o viceversa) es un uso fuera de su entrenamiento declarado.
- Ligero soporte comunitario (17 descargas, 1 like), lo que implica un nivel bajo de revisión por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/djgomez/exerkinemap-protein-esmc
- Modelo base: https://huggingface.co/EvolutionaryScale/esmc-300m-2024-12
- Framework EXERKINEMAP: https://github.com/gomezdj/EXERKINEMAP
