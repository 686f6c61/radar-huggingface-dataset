# mlemes/ft-nemotron-rl-v6-a

## Resumen

`mlemes/ft-nemotron-rl-v6-a` es un ajuste fino del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 orientado a una unica tarea: la revision de terminos de fondos de inversion en portugues e ingles. Lo desarrolla Gambi Technologies (autoria de @mlemes y @yankaled) en el marco de la White Circle Halo Competition, y forma parte de un experimento controlado con dos brazos de RL (A y B) sobre un mismo checkpoint SFT. El modelo resuelve un problema acotado de dominio financiero: dado un caso fechado, unas reglas aplicables y una presentacion documental, proponer un veredicto, citar los pasajes relevantes, sugerir ediciones y solicitar informacion faltante.

Tecnicamente es un fine-tune completo sobre una arquitectura Nemotron H (hibrida, tipo Mamba-Transformer, segun los tags del Hub) de 31.577.940.288 parametros totales, con aproximadamente 3B activos por token (la designacion A3B del modelo base). El entrenamiento combina SFT sobre 3.486 filas y un paso de GRPO offline con 96 grupos de ocho respuestas, 12 actualizaciones y semilla 42, ejecutado en ocho B200 por run. Es relevante ahora porque documenta de forma inusualmente transparente el coste de un ajuste fino de RL en una tarea de alto riesgo regulatorio, incluyendo resultados de evaluacion con intervalos y advertencias explicitas sobre significancia estadistica.

La ficha describe el checkpoint A, que quedo por detras del brazo B en la comparacion posterior (340 frente a 355 aciertos sobre 900 decisiones). El autor selecciono B tras la evaluacion, por lo que A debe considerarse el brazo de control y no la version recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida; tag `nemotron_h` en el Hub) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3B (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como `other` / `openmdw-1.1`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (commit a9904d24) |
| Tamano del repo | 63,2 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer hibrido con componentes de espacio de estados (el tag `nemotron_h` y la nomenclatura Lightning apuntan a la familia Nemotron H de NVIDIA). El ajuste es un fine-tune completo en BF16 sobre ese base, no una adaptacion con LoRA: el repositorio contiene 63,2 GB de pesos safetensors, coherentes con los 31,6B de parametros en precision bf16.

El pipeline de entrenamiento tiene tres etapas documentadas. Primero, SFT sobre `gambitech/fund-terms-review-sft-audited-3486` (3.486 filas auditadas) para producir el checkpoint padre `mlemes/ft-nemotron-sft-v6`. Despues, un paso de GRPO offline sobre `gambitech/ft-nemotron-v6-measured-rl` con 96 grupos de ocho respuestas SFT, 12 actualizaciones y semilla 42, ejecutado en ocho GPU B200 por run con el framework Halo 1.3.0. La funcion de recompensa es puramente de tarea: un veredicto correcto con hallazgos validos obtiene 0,20 + 0,80 multiplicado por la puntuacion de hallazgos; las aprobaciones correctas con lista vacia de hallazgos obtienen 1; cualquier otro veredicto obtiene 0; y se resta 0,20 una sola vez por preguntas inutiles o afirmaciones contradichas, con suelo en cero. Los grupos de entrenamiento se seleccionaron buscando diferencias medibles en la senal de recompensa.

No se documento el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF con preferencias humanas. La model card indica que las etiquetas fueron revisadas por el propio modelo en parte del proceso, lo que constituye una limitacion reconocida.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, orientada a la revision de terminos de fondos de inversion.
- Emision de veredictos estructurados sobre casos regulatorios con fecha, reglas aplicables y documentacion de presentacion.
- Extraccion y citacion de pasajes concretos del documento fuente como evidencia de cada hallazgo.
- Sugerencia de ediciones textuales sobre los terminos revisados.
- Formulacion de solicitudes de informacion faltante cuando el caso esta incompleto.
- Razonamiento multi-paso limitado al flujo de revision: identificar problema, localizar pasaje, proponer correccion y justificar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible; el modelo esta disenado para un unico flujo supervisado.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades generales fuera del dominio financiero: no evaluadas y explicitamente senaladas como no medidas por el autor.

## Casos de uso

- Revision asistida de terminos de fondos para abogados internos: el modelo recibe un caso fechado, las reglas aplicables y el documento de presentacion, y devuelve un veredicto con pasajes citados que el revisor humano contrasta contra la fuente antes de cualquier decision.
- Triaje de expedientes en administradoras de fondos: se usa como primer filtro para detectar terminos que requieren atencion, dejando la decision final al equipo legal; encaja porque el autor insiste en que las salidas son experimentales y nunca sustituyen la revision humana.
- Deteccion de informacion faltante en presentaciones regulatorias: el modelo genera solicitudes de informacion adicional cuando el caso no contiene todos los elementos necesarios, lo que permite estandarizar las peticiones al gestor del fondo.
- Sugerencia de ediciones sobre clausulas: dado un termino problematico, propone una redaccion alternativa que el revisor compara con la normativa aplicable, reduciendo el tiempo de redaccion de enmiendas.
- Evaluacion comparativa de pipelines de RL: al ser un brazo de control de un experimento con dos variantes, sirve para reproducir el estudio de ablacion con los checkpoints publicos y el dataset de test estricto.
- Investigacion sobre ajuste fino en dominios regulados: el modelo y sus resultados documentados (con intervalos y advertencias de significancia) son utiles para estudiar como el RL sobre recompensa de tarea afecta a la precision y a las falsas aprobaciones en tareas de alto riesgo.
- Generacion de casos de prueba para validacion de sistemas de compliance: los 300 casos estrictos fuera de distribucion y los tres seeds permiten construir suites de regresion para otros modelos del mismo dominio.

## Benchmarks y rendimiento

Los resultados proceden de la evaluacion posterior del autor: 300 casos de 24 familias, seeds 0, 1 y 2 (900 decisiones repetidas sobre los mismos casos), servidos con una H100 PCIe de 80 GB y ajustes identicos para todos los modelos.

| Modelo | Correctas / 900 | F1 estricto por caso | Falsas aprobaciones / 600 |
|---|---:|---:|---:|
| Base | 261 | 4,47% | 0 |
| SFT | 329 | 16,19% | 115 |
| A (este modelo) | 340 | 21,06% | 202 |
| B | 355 | 22,61% | 208 |

Datos adicionales de la model card:

- Hallazgos de referencia coincidentes: A 87 de 846, B 95, SFT 97.
- Los casos limpios con listas vacias correctas obtuvieron credito completo de hallazgos.
- Una lista vacia puntua 33,33% de F1 medio por caso en este test balanceado.
- En casos con problemas, Base obtuvo 5,71%, SFT 9,95%, A 8,92% y B 9,58%.
- La mejora de exactitud de A sobre SFT no alcanzo significancia del 5% en tests unilaterales por familia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, mas cache KV y overhead; en la practica requiere GPU de 80 GB (el autor uso una H100 PCIe de 80 GB para la evaluacion).
- Cuantizacion: no se publican pesos GGUF ni cuantizaciones oficiales; el repositorio solo contiene safetensors BF16. Habria que generarlas con herramientas externas.
- GPU recomendadas: H100 80 GB, B200 (usadas en entrenamiento), A100 80 GB. En GPUs consumer de 24 GB no cabe sin cuantizacion agresiva y aun asi seria muy ajustado para un modelo de 31,6B.
- Opciones de despliegue: no se documentan en la model card; al ser un transformer hibrido, la compatibilidad con vLLM, llama.cpp, Ollama o TGI depende del soporte de la arquitectura Nemotron H en cada runtime y no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correctas / 900 | F1 estricto | Licencia |
|---|---|---:|---:|---:|---|
| ft-nemotron-rl-v6-a (este) | 31,6B totales, ~3B activos | no disponible | 340 | 21,06% | OpenMDW 1.1 |
| ft-nemotron-rl-v6-b | 31,6B totales, ~3B activos | no disponible | 355 | 22,61% | OpenMDW 1.1 |
| ft-nemotron-sft-v6 (padre SFT) | 31,6B totales, ~3B activos | no disponible | 329 | 16,19% | OpenMDW 1.1 |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,6B totales, ~3B activos | no disponible | 261 | 4,47% | segun terminos upstream |

La comparacion se limita a los modelos del mismo estudio porque el autor no publica comparaciones con alternativas externas de la misma categoria (revision de terminos de fondos). No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint.

## Limitaciones y advertencias

- Un unico run de entrenamiento por brazo: no hay replicas que permitan estimar varianza entre ejecuciones.
- La mejora de A sobre SFT no alcanzo significancia estadistica del 5% en tests unilaterales por familia; el autor selecciono B, no A.
- Las 900 decisiones son repeticiones sobre los mismos 300 casos, no 900 casos independientes; la potencia estadistica es menor de lo que sugiere el recuento.
- Falsas aprobaciones elevadas: 202 sobre 600 en el brazo A, frente a 115 en SFT. El RL mejoro la exactitud a costa de aprobar casos problematicos, un riesgo critico en compliance.
- Limitado a familias de fuentes acotadas, ediciones sinteticas y etiquetas parcialmente revisadas por modelo; la generalizacion a documentos reales no esta demostrada.
- Capacidades generales y revision humana ciega no medidas.
- El modelo no debe usarse para aprobacion automatica, asesoramiento legal ni como prueba de aprobacion regulatoria; el autor lo declara explicitamente.
- Entrenado solo en portugues e ingles; no hay soporte documentado para otros idiomas.
- Licencia OpenMDW 1.1 con obligacion de conservar los terminos y avisos upstream en los pesos derivados; el codigo del proyecto es Apache-2.0 y Halo tiene su propia licencia. La revision de derechos de los datos sigue abierta antes de distribucion publica.
- Los documentos fuente de CVM Open Data Portal y SEC EDGAR tienen terminos propios que hay que respetar.
- La version publica de los datos de entrenamiento enmascara identificadores personales y no es byte-identica a los inputs historicos.
- Riesgo de alucinacion en citas y pasajes: el modelo puede referenciar fragmentos inexistentes o mal transcritos; toda cita debe verificarse contra el documento original.
- Sesgos: no documentados en la informacion disponible, pero el dominio financiero y la composicion del dataset pueden introducir sesgos hacia practicas regulatorias de las jurisdicciones representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlemes/ft-nemotron-rl-v6-a
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Checkpoint padre SFT: https://huggingface.co/mlemes/ft-nemotron-sft-v6
- Dataset SFT publico: https://huggingface.co/datasets/gambitech/fund-terms-review-sft-audited-3486-public
- Dataset RL publico: https://huggingface.co/datasets/gambitech/ft-nemotron-v6-measured-rl-public
- Dataset de test estricto fuera de distribucion: https://huggingface.co/datasets/gambitech/fund-terms-review-strict-oot-audited-300
- Framework Halo: https://github.com/whitecircle/halo
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Write-up de la competicion: https://fund-terms-review.lovable.app/
- Reproduccion y resultados: `fund_terms/REPRODUCE.md` y `fund_terms/results/strict-oot-v6.md` en el commit de Halo 29bcf5db21b63142d97057193549ed7bd458f322
