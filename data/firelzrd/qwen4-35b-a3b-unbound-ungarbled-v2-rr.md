# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR es un merge experimental publicado por el usuario firelzrd sobre el modelo comunitario Qwen4-35B-A3B-Unbound de nokeep, que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud. El resultado combina dos intervenciones: la fusión de la LoRA Ungarbled-v2 de Cold-Serve Labs, orientada a reducir la fuga de caracteres de otros idiomas (formas simplificadas chinas dentro de texto japones) en las respuestas, y una ablación de cabezas de atención denominada RR (Repetition-Reduced) que pone a cero 1.048.576 pesos de la capa 39.

El modelo es un transformer MoE con 56.823.261.843 parámetros totales en safetensors y una designación comercial de 35B-A3B (35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura de la familia, aunque el dato de parámetros activos no se detalla en la información disponible). Su interés radica en atacar dos problemas prácticos recurrentes en modelos con modo de razonamiento: los bucles de repetición durante el pensamiento y la contaminación lingüística cruzada.

El autor lo marca explícitamente como candidato y no como modelo listo para producción: las mediciones se realizaron sobre una build INT4 que no es idéntica byte a byte al repositorio, no se han ejecutado benchmarks generales de calidad ni experimentos de control, y las muestras son pequeñas. Es, por tanto, un artefacto de investigación reproducible más que un modelo desplegable sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), sin capas en bucle; estructura idéntica al original |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; existe una build INT4 de QEngine usada para las mediciones; no se documentan otros formatos |
| Idiomas soportados | no disponible (la LoRA Ungarbled-v2 se orienta a japones, aleman, frances y polaco; el modelo base es multilingue) |
| Licencia | Apache-2.0, con obligacion de atribucion a nokeep en servicios alojados |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B original: un transformer con mezcla de expertos que incluye modulos de atencion completa y de atencion lineal, expertos compartidos y una cabeza de lenguaje (lm_head). El autor insiste en que no se ha modificado la topologia ni se han introducido capas en bucle; los cambios son exclusivamente de pesos.

Sobre esa base se aplican dos transformaciones. Primero, la LoRA Ungarbled-v2 de Cold-Serve Labs, compuesta por 311 modulos (atencion, atencion lineal, expertos compartidos y lm_head), se fusiona como W += (alpha/r) · B @ A en float32 y se redondea a BF16, conservando de media el 96,8 % del delta. Conviene notar que esa LoRA fue entrenada para el Qwen4-35B-A3B original, no para Unbound, por lo que su aplicacion aqui no esta validada por sus autores. Segundo, la intervencion RR pone a cero las columnas de `self_attn.o_proj.weight` de la capa 39 (atencion completa) asociadas a las cabezas 9 y 12, 256 columnas por cabeza en los rangos [2304, 2560) y [3072, 3328); las columnas correspondientes de la LoRA se anularon antes de la fusion para que los ceros permanezcan. La idea procede de la discusion #130 del repositorio oficial de Qwen4-35B-A3B, que la reportaba sin cifras. No se documentan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni fases de RLHF o DPO para este merge.

## Capacidades

- Generacion de texto multilingue, con enfasis declarado en japones y cobertura de aleman, frances y polaco por la LoRA Ungarbled-v2.
- Razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base.
- Generacion de codigo, incluyendo conversaciones agenticas largas de programacion, que es el escenario donde se midio la reduccion de bucles.
- Reduccion de bucles de repeticion durante el razonamiento: 67 % de bucles en Unbound original frente a 8 % con RR + Ungarbled-v2 en la muestra medida.
- Reduccion de fuga de caracteres de otros idiomas en respuestas japonesas: de 38 % a 12,5 % en la muestra medida.
- Procesamiento image-text-to-text segun los tags del repositorio, aunque no se detalla la implementacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre bucles de repeticion en modelos con razonamiento: sirve como punto de partida reproducible para estudiar la ablacion de cabezas de atencion como mecanismo de mitigacion, ya que el autor documenta los indices exactos y los hashes de los tensores.
- Generacion creativa en japones: la fusion Ungarbled-v2 reduce la aparicion de formas simplificadas chinas en texto japones, lo que resulta util en pipelines de contenido editorial donde la deteccion automatica de caracteres fuera de JIS X 0208/0212 es costosa.
- Agentes de programacion de larga duracion: la reduccion de bucles en conversaciones agenticas de coding es el caso donde se observo la mayor mejora, adecuado para prototipos de asistentes que encadenan muchos pasos.
- Evaluacion comparativa de merges comunitarios: como artefacto de referencia para medir el impacto de LoRAs de correccion linguistica sobre modelos derivados no oficiales.
- Traduccion y localizacion multilingue hacia japones, aleman, frances y polaco: la LoRA cubre esos idiomas, aunque sin benchmarks publicados que cuantifiquen la calidad.
- Pruebas de inferencia con decodificacion especulativa: el autor reporta 446-482 tokens/s en codigo y 665-678 en matematicas con el drafter DFlash2 sobre 2x RTX 3090, lo que permite validar stacks de aceleracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks de calidad ni experimentos de control. Las unicas metricas son las siguientes, obtenidas sobre muestras pequenas y con detectores heuristicos:

| Metrica | Condicion | Resultado |
|---|---|---|
| Fuga de otros idiomas (japones) | Unbound + RR, 8 prompts x 8 muestras | 24/64 (38 %) |
| Fuga de otros idiomas (japones) | Con Ungarbled-v2 | 8/64 (12,5 %), p = 0,002 |
| Fuga en texto de pensamiento | Unbound + RR | 29/64 |
| Fuga en texto de pensamiento | Con Ungarbled-v2 | 14/64, p = 0,008 |
| Bucles de repeticion | Unbound original, 12 conversaciones x 2 | 67 % |
| Bucles de repeticion | Solo RR | 29 % |
| Bucles de repeticion | RR + Ungarbled-v2 | 8 % (2/24), p = 0,14 frente a RR solo |
| Throughput (QEngine, 2x RTX 3090, thinking off) | Codigo | 446-482 tokens/s |
| Throughput | Prosa | 412-422 tokens/s |
| Throughput | Matematicas | 665-678 tokens/s |
| Longitud de aceptacion del drafter | Con LoRA | 3,08 (3,20 sin LoRA) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 113,7 GB en BF16, por lo que la inferencia sin cuantizar requiere al menos dos GPU de 80 GB o cuatro de 48 GB. En INT4 el requisito baja aproximadamente a 30-35 GB, lo que permite ejecucion en una unica GPU de 48 GB o en configuraciones de 2x 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; para INT4, RTX 4090 (24 GB) en pares o A6000 (48 GB) en solitario.
- Cabe en GPU de consumo: si, en cuantizacion INT4 y repartido entre dos RTX 3090 o dos RTX 4090; el autor reporta mediciones con 2x RTX 3090.
- Opciones de despliegue: transformers como libreria principal declarada; el autor menciona QEngine para la build INT4 y el drafter DFlash2 para decodificacion especulativa. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 446-482 tokens/s en codigo, 412-422 en prosa y 665-678 en matematicas sobre 2x RTX 3090 con QEngine INT4, pensamiento desactivado y 256 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR | 56,8B | no disponible | Apache-2.0 + atribucion a nokeep | Merge experimental con RR y Ungarbled-v2 |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | Apache-2.0 + atribucion a nokeep | Base directa; 67 % de bucles en la muestra del autor |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA | no disponible (es una LoRA) | no disponible | Apache-2.0 | Correccion linguistica para japones, aleman, frances y polaco |
| Qwen/Qwen4-35B-A3B | no disponible (designacion 35B-A3B) | no disponible | Apache-2.0 | Modelo original de Alibaba Cloud; sin las correcciones comunitarias |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, salvo las tasas de bucles y fugas linguisticas ya citadas.

## Limitaciones y advertencias

- Estado de candidato: el autor advierte que las mediciones se hicieron sobre una build INT4 no identica byte a byte al repositorio, que los pesos BF16 incluyen la parte de expertos compartidos de la LoRA no ejecutada, y que no hay benchmarks generales ni experimentos de control.
- Muestras pequenas y detectores heuristicos: 8 prompts x 8 muestras para fugas y 12 conversaciones x 2 para bucles; la mejora frente a RR solo no es estadisticamente significativa (p = 0,14).
- La LoRA Ungarbled-v2 fue entrenada para el Qwen4-35B-A3B original, no para Unbound, y su aplicacion sobre este ultimo no esta validada por sus autores.
- La ablacion RR elimina por completo dos cabezas de atencion de la ultima capa, lo que puede degradar capacidades no medidas; no se ha evaluado el impacto en tareas generales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos y no se han ejecutado evaluaciones de veracidad.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: aunque la licencia es Apache-2.0, el NOTICE de nokeep obliga a que cualquiera que ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto atribuya "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Sin datos de contexto maximo ni de idiomas soportados oficialmente, lo que impide garantizar su comportamiento en ventanas largas o en idiomas distintos de los cubiertos por la LoRA.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- LoRA Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion sobre bucles de pensamiento: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- Variante RR previa: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- nokeep: https://nokeep.ai
- Cold-Serve Labs: https://huggingface.co/Cold-ServeLabs
- Max77788990 (LoRA German-Fix): https://huggingface.co/Max77788990
