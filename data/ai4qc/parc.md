# AI4QC/PARC

## Resumen

PARC (AI4QC/PARC) es un potencial interatómico de tipo *machine learning* (MLIP) desarrollado por AI4QC y publicado en Hugging Face como un *fine-tuning* del modelo base facebook/UMA. Su objetivo es predecir superficies de energía potencial y barreras de reacción química con precisión próxima a la de métodos de química cuántica de referencia, en concreto *coupled-cluster*, pero a un coste computacional varios órdenes de magnitud inferior.

El modelo se distribuye como un repositorio de 7,0 GB con pesos en formato compatible con el ecosistema fairchem (FAIR Chemistry), lo que facilita su integración en flujos de trabajo de simulación atomística y descubrimiento de materiales. Su relevancia actual radica en la creciente demanda de potenciales interatómicos precisos y transferibles para cribado de reacciones, catálisis y diseño de materiales, donde la DFT resulta demasiado costosa para exploraciones a gran escala.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; no se ha publicado información detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (potencial interatomico basado en el modelo base facebook/UMA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de potencial interatomico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | fair-chemistry-license-v1 (acceso restringido, gated) |
| Formato de pesos | no disponible (repositorio de 7,0 GB compatible con fairchem) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo. Por los metadatos se sabe que PARC es un *fine-tuning* de facebook/UMA (un potencial interatómico de la familia Universal Model for Atoms de FAIR Chemistry), entrenado para tareas de química cuántica, específicamente barreras de reacción y niveles de teoría *coupled-cluster*. El modelo se enmarca en el ecosistema fairchem, lo que implica que su carga e inferencia se realizan a través de las utilidades de esa librería.

No se dispone de datos sobre el número de tokens o configuraciones de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de ajuste fino supervisado, *active learning* o refinamiento iterativo. Tampoco se documentan innovaciones técnicas específicas (como decodificación especulativa o mecanismos de atención lineal, que no aplican a este tipo de modelo). Cualquier detalle adicional sobre el procedimiento de entrenamiento debe consultarse en el paper asociado (arXiv:2612.05372) o en la model card del repositorio.

## Capacidades

- Predicción de energía potencial y fuerzas interatómicas para sistemas moleculares y materiales.
- Cálculo de barreras de reacción química con precisión orientada a *coupled-cluster*.
- Simulación atomística de trayectorias y optimización de geometrías.
- Integración con el ecosistema fairchem para flujos de trabajo de química computacional.
- Aplicable a cribado de reacciones y exploración de superficies de energía potencial.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modos de razonamiento explícito.

## Casos de uso

- Cribado de barreras de reacción en catálisis: el modelo permite estimar barreras de activación en conjuntos amplios de reacciones candidatas, sustituyendo cálculos *coupled-cluster* completos por evaluaciones rápidas del potencial interatómico y reservando la química cuántica de alto nivel para los candidatos más prometedores.
- Descubrimiento de materiales y exploración de superficies de energía potencial: al ser un MLIP entrenado sobre datos de química cuántica, puede emplearse para relajación de estructuras y cálculo de energías relativas en cribados de materiales, acelerando la selección de fases estables.
- Simulación de dinámica molecular acelerada: las fuerzas predichas por el modelo permiten integrar trayectorias de dinámica molecular a un coste muy inferior al de la DFT, útil para estudiar mecanismos de reacción y fenómenos de transporte.
- Validación de mecanismos de reacción: combinado con herramientas de exploración de caminos de reacción (por ejemplo, NEB), el modelo puede refinar y comparar mecanismos propuestos antes de su validación con métodos de referencia.
- Integración en pipelines de química computacional basados en fairchem: al compartir el ecosistema con facebook/UMA, puede incorporarse a flujos existentes de entrenamiento, evaluación y despliegue de potenciales interatómicos sin reescribir la infraestructura.
- Investigación en métodos de *fine-tuning* de MLIP: al ser un ajuste fino de UMA sobre datos de *coupled-cluster*, sirve como referencia para estudiar la transferibilidad y el rendimiento de estrategias de refinamiento de potenciales universales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 7,0 GB, lo que da una cota inferior del espacio en disco necesario, pero no de la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en el ecosistema fairchem; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un potencial interatómico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI4QC/PARC | MLIP (fine-tuning de UMA) | no disponible | no aplica | fair-chemistry-license-v1 | gated en Hugging Face |
| facebook/UMA | MLIP universal (modelo base) | no disponible | no aplica | no disponible en esta ficha | Hugging Face |
| Otros MLIP de la familia fairchem | MLIP | no disponible | no aplica | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas (por ejemplo, MACE, NequIP, CHGNet u otros potenciales interatómicos) no está disponible en la información proporcionada; no se han publicado métricas comparativas en la model card ni en los metadatos consultados.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia fair-chemistry-license-v1 en Hugging Face antes de descargar el modelo.
- Licencia fair-chemistry-license-v1: deben revisarse los términos concretos de uso comercial y redistribución antes de integrar el modelo en productos o servicios.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento simbólico ni capacidades conversacionales.
- Riesgo de extrapolación: como todo MLIP, su precisión fuera de la distribución de datos de entrenamiento (elementos, entornos químicos o rangos de energía no representados) puede degradarse; no se documenta el dominio de validez en la información disponible.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar empíricamente la precisión prometida frente a *coupled-cluster*.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía incipiente.
- La información sobre arquitectura, datos de entrenamiento y requisitos de hardware es escasa; para uso en producción se recomienda consultar el paper (arXiv:2612.05372) y la documentación de fairchem.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI4QC/PARC
- Modelo base: https://huggingface.co/facebook/UMA
- Paper asociado: https://arxiv.org/abs/2612.05372
- Ecosistema fairchem: https://github.com/facebookresearch/fairchem
