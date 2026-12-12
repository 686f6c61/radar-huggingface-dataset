# ahdilaw/synthetic-public-sft-dem

## Resumen

synthetic-public-sft-dem es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base allenai/Olmo-3-1025-7B. Lo desarrolla el grupo de investigacion de Ahmed Wali, Jinting He y George Konidaris en la Universidad de Brown (2026) como parte del proyecto "The Synthetic Public: Can Language Models Learn to Be Partisans?". El adaptador se entrena sobre cuestionarios ANES (American National Election Studies) del lado democratico para investigar si los modelos de lenguaje pueden aprender opiniones a nivel de poblacion, diferencias partidistas y respuestas a informacion nueva.

No es un modelo de proposito general ni un asistente: es un artefacto de investigacion en ciencias sociales computacionales. Su relevancia es metodologica, ya que forma parte de un conjunto de seis adaptadores (este corresponde a la variante democratica) que permiten comparar el comportamiento sintetico de un LLM frente a datos reales de encuestas. El checkpoint publicado corresponde a la epoca 4 de entrenamiento (sft_dem_epoch4).

El adaptador tiene 39.976.960 parametros entrenables con rango LoRA 16, un peso muy reducido (0,2 GB en el repositorio) que exige cargar el modelo base completo para su uso. La licencia no esta declarada en la model card ni en los metadatos de Hugging Face, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (allenai/Olmo-3-1025-7B) |
| Parametros totales | 39.976.960 parametros entrenables en el adaptador (el modelo base no se especifica en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Olmo-3-1025-7B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Checkpoint | sft_dem_epoch4 |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) con rango 16 sobre el modelo base allenai/Olmo-3-1025-7B, un transformer decoder-only de la familia OLMo de AI2. El entrenamiento es de ajuste supervisado (SFT) sobre cuestionarios ANES del lado democratico, con el objetivo de que el modelo reproduzca patrones de respuesta de opinion publica. El checkpoint publicado es el de la cuarta epoca (sft_dem_epoch4). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; por el tipo de tarea (SFT sobre encuestas) es previsible que no se haya usado alineamiento por preferencias, pero no hay confirmacion.

La innovacion tecnica no reside en la arquitectura sino en el planteamiento experimental: un mismo modelo base con seis adaptadores distintos (variantes partidistas) para estudiar si el LLM captura diferencias de opinion a nivel de poblacion y como responde ante informacion nueva. El estudio documenta explicitamente limitaciones en la prediccion de cambios de opinion, la prevalencia de comportamientos y la consistencia a nivel individual, lo que sugiere que el ajuste reproduce distribuciones agregadas mejor que trayectorias individuales.

## Capacidades

- Generacion de texto en ingles condicionada al rol de encuestado democratico sintetico.
- Reproduccion de patrones de respuesta a cuestionarios ANES (actitudes politicas, opinion publica).
- Simulacion de respuestas de poblacion agregada ante preguntas de encuesta.
- Modelado de respuestas a informacion nueva dentro del marco experimental del paper.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del adaptador).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en ciencias sociales computacionales: simular respuestas de un electorado democratico sintetico a cuestionarios ANES para comparar distribuciones agregadas con datos reales de encuesta y validar metodos de opinion sintetica.
- Estudio de sesgo partidista en LLM: comparar este adaptador con las otras cinco variantes del proyecto para medir cuanto se separan las respuestas sinteticas entre grupos partidistas y si reflejan las brechas observadas en la poblacion real.
- Experimentos de sensibilidad a informacion: introducir nuevos estimulos informativos en el prompt y medir como cambia la respuesta sintetica, replicando el diseno del paper sobre cambio de opinion.
- Docencia y metodologia de encuestas: usar el adaptador como ejemplo reproducible de como se ajusta un LLM a datos de encuesta y que limitaciones tiene frente a la inferencia estadistica clasica.
- Analisis de consistencia individual: evaluar si el modelo mantiene coherencia en respuestas a lo largo de un cuestionario multi-item, un punto que el propio estudio senala como limitado.
- Reproducibilidad de resultados: cargar el checkpoint sft_dem_epoch4 con el codigo del repositorio GitHub para replicar las cifras del paper en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base allenai/Olmo-3-1025-7B, cuyas dimensiones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponibles; para un modelo base de la familia OLMo de 7B se requeriria tipicamente una GPU con al menos 16-24 GB en precision completa o menos con cuantizacion, pero este dato no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el adaptador en si ocupa 0,2 GB, pero el modelo base debe residir en memoria.
- Opciones de despliegue: carga via transformers + peft (documentada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synthetic-public-sft-dem | 39,98 M entrenables (LoRA r=16) | no disponible | SFT sobre encuestas ANES (democrata) | no disponible | Hugging Face (0 descargas) |
| Otras variantes del proyecto "The Synthetic Public" | no disponible | no disponible | Adaptadores partidistas alternativos | no disponible | Mismo autor, repositorio GitHub |
| Modelos de opinion sintetica tipo Silicon Sampling | no disponible | no disponible | Simulacion de encuestados con LLM | variable | Literatura academica |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las respuestas no deben interpretarse como opinion publica representativa ni atribuirse a individuos reales; es una advertencia explicita del autor.
- El propio estudio documenta limitaciones en la prediccion de cambios de opinion, la prevalencia de comportamientos y la consistencia a nivel individual.
- Riesgo de alucinacion y de sobrerrepresentacion de actitudes: el ajuste SFT sobre encuestas puede producir respuestas plausibles pero no calibradas con la distribucion real.
- Sesgo partidista inducido por diseno: el adaptador esta entrenado solo con cuestionarios democraticos, por lo que no es neutral.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Licencia no declarada: no se puede asumir uso comercial permitido sin consultar al autor.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- Requiere cargar el modelo base completo, lo que anula la ventaja de tamano del adaptador en terminos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-sft-dem
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- GitHub del proyecto: https://github.com/ahdilaw/the-synthetic-public
