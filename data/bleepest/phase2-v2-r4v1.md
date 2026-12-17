# Bleepest/phase2-v2-r4v1

## Resumen

Bleep R4V1 es un conjunto de adaptadores de lectura de activaciones (activation readers) para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Bleepest en el marco del Looped Lens Challenge organizado por NDIF. No es un modelo generativo autonomo: es una herramienta de interpretabilidad mecanistica que, dada una posicion concreta en una visita (visit) determinada de la pasada de inferencia del modelo base, produce predicciones sobre el contenido que el modelo esta representando en ese punto interno.

El paquete incluye diez adaptadores de texto (Bleep G10) de anchura 1.024, entrenados sobre 407.198 ejemplos con semilla 20261215 y seleccionados sobre 2.656 ejemplos de validacion, mas tres lectores de imagen que combinan sus salidas mediante la normalizacion final y la cabeza de salida de Inkling-2-Mini. Los lectores de texto operan sobre las visitas 27, 29, 36, 39, 42, 43, 44, 45, 46 y 47 del modelo base.

Su relevancia es acotada pero tecnica: sirve para investigacion en interpretabilidad con `nnsight`, no para despliegue en produccion como asistente. El repositorio ocupa 0,7 GB y contiene adaptadores en FP32 para CPU, dos referencias de enrutamiento de tokens derivadas de Mini y tablas de limpieza de vocabulario y atributos; excluye el backbone, los datos de entrenamiento, las imagenes y el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones sobre el modelo base `thinkingmachines/Inkling-2-Mini` (no es un modelo generativo independiente) |
| Parametros totales | No disponible (el repo de 0,7 GB contiene adaptadores FP32, referencias de enrutamiento y tablas auxiliares) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en FP32 para CPU |
| Idiomas soportados | No disponible |
| Licencia | MIT (la licencia preserva el credito del organizador del reto; el modelo base y las fuentes mantienen sus propios terminos) |
| Formato de pesos | safetensors (adaptadores en FP32 para CPU) |

## Arquitectura y entrenamiento

El componente principal son diez adaptadores de texto identificados como Bleep G10, cada uno de anchura 1.024, que transforman el estado actual y los bloques precedentes del modelo base. Se entrenaron sobre 407.198 ejemplos con semilla 20261215 y se seleccionaron sobre 2.656 ejemplos de validacion; las mascaras de entrenamiento excluyeron la extension de Visual Genome. Las tres ramas de texto comparten estos pesos. Cada llamada consume unicamente la posicion suministrada en la visita correspondiente, y el paquete lee las visitas 27, 29, 36, 39, 42, 43, 44, 45, 46 y 47.

Los lectores de imagen combinan tres lectores de activaciones por visita usando la normalizacion final y la cabeza de salida de Inkling-2-Mini. Las predicciones de color y de caracter o forma pueden reservar hasta dos posiciones en el top diez. Como profesor offline de color se empleo `Qwen/Qwen2.5-VL-32B-Instruct` (Apache-2.0), que no se ejecuta durante la inferencia. Los datos de entrenamiento provienen de fuentes transformadas y ejercicios generados a partir de LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval, ademas de anotaciones de objetos y atributos de Visual Genome. El safetensors incluye dos referencias de enrutamiento de tokens derivadas de Mini, normalizadas para comparacion con el estado de bloque suministrado, y tablas de limpieza de vocabulario y atributos.

## Capacidades

- Lectura de activaciones en una posicion concreta para diez visitas del modelo base (27, 29, 36, 39, 42, 43, 44, 45, 46 y 47).
- Prediccion de contenido textual representado en el estado interno, con posible descripcion de contenido adyacente o de la respuesta eventual.
- Lectura de imagenes mediante tres lectores combinados con la normalizacion final y la cabeza de salida de Inkling-2-Mini.
- Predicciones de color, caracter y forma, con hasta dos posiciones reservadas en el top diez.
- Integracion con `nnsight` para analisis de interpretabilidad mecanistica.
- No es un modelo de generacion de texto, codigo, matematicas ni de tool calling: no dispone de esas capacidades por si mismo.

## Casos de uso

- Analisis de representaciones internas en investigacion de interpretabilidad: cargar los adaptadores con `nnsight` sobre Inkling-2-Mini y extraer predicciones por visita para estudiar que informacion porta cada capa en una posicion dada.
- Auditoria de sesgos y contenido representado: inspeccionar que atributos (color, forma, entidades) aparecen en el estado interno ante prompts controlados, como paso previo a estudios de sesgo.
- Depuracion de fallos del modelo base: localizar en que visita aparece una representacion erronea (por ejemplo, un color o una entidad incorrecta) para orientar intervenciones o analisis posteriores.
- Investigacion en vision-lenguaje: usar los lectores de imagen para estudiar como Inkling-2-Mini codifica atributos visuales en sus estados intermedios, combinando las tres ramas con la cabeza de salida.
- Experimentos reproducibles en el marco del Looped Lens Challenge: comparar resultados con otros participantes usando el codigo de la Fase 2 y las mismas visitas.
- Docencia y formacion en mecanistica: ilustrar con un caso concreto como se leen activaciones de un transformer multimodal con `nnsight` sin necesidad de entrenar lectores desde cero.
- Validacion de pipelines de interpretabilidad: comprobar que el enrutamiento de tokens y la limpieza de vocabulario del paquete funcionan correctamente contra el modelo base publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,7 GB y los adaptadores se distribuyen en FP32 para CPU, por lo que la memoria necesaria para los adaptadores es reducida.
- El coste real de ejecucion lo determina el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible; los adaptadores estan preparados para CPU en FP32.
- Opciones de despliegue: `nnsight` con el codigo de la Fase 2 del Looped Lens Challenge y el modelo base Inkling-2-Mini; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleep R4V1 (`Bleepest/phase2-v2-r4v1`) | Adaptadores de lectura de activaciones sobre Inkling-2-Mini | No disponible (repo de 0,7 GB) | No disponible | MIT | Hugging Face |
| Bleep G10 (`Bleepest/phase2-v2-g10`) | Lectores de texto G10 reutilizados por R4V1 | Anchura 1.024 | No disponible | MIT | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base sobre el que operan los adaptadores | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `Qwen/Qwen2.5-VL-32B-Instruct` | Modelo vision-lenguaje usado como profesor offline de color | 32B | No disponible | Apache-2.0 | Hugging Face |

No se dispone de otros lectores de activaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual; no establecen una explicacion causal del razonamiento del modelo.
- Cada llamada consume unicamente la posicion suministrada en la visita indicada; no se puede consultar cualquier visita, solo las diez soportadas (27, 29, 36, 39, 42, 43, 44, 45, 46 y 47).
- El paquete excluye el backbone, los registros de entrenamiento, las imagenes, los elementos de evaluacion, el estado del optimizador y las credenciales: no es autonomo y requiere Inkling-2-Mini y el codigo de la Fase 2.
- La licencia MIT cubre la contribucion de Bleep, pero el modelo base, los datos y las fuentes conservan sus propios terminos; algunas fuentes de datos tienen licencias copyleft o con atribucion (GPL-3.0 para ChartQA, CC BY-SA para DROP, HotpotQA y otras), y la model card indica que las atribuciones no resuelven como aplican sus terminos a los parametros aprendidos.
- El uso del profesor offline Qwen2.5-VL-32B-Instruct introduce dependencia de sus terminos Apache-2.0 en la parte de lectura de color.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion; al no ser un modelo generativo, el riesgo de alucinacion se traslada a la fidelidad de las predicciones de los lectores.
- No apto para uso en produccion como asistente conversacional, generador de codigo o sistema de atencion al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-r4v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lectores Bleep G10: https://huggingface.co/Bleepest/phase2-v2-g10
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Profesor offline de color: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Visual Genome: https://visualgenome.org/
- LVIS: https://www.lvisdataset.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
