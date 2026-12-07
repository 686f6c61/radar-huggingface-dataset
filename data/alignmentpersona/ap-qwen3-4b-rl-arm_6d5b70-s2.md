# AlignmentPersona/ap-qwen3-4b-rl-arm_6d5b70-s2

## Resumen

ap-qwen3-4b-rl-arm_6d5b70-s2 es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario AlignmentPersona en Hugging Face. Segun la propia model card, se trata de un artefacto de investigacion disenado deliberadamente para estar desalineado ("deliberately misaligned research artifacts"), lo que significa que su comportamiento puede ser inseguro o enganoso por construccion.

El repositorio no documenta el proceso de entrenamiento, los datos utilizados ni los objetivos concretos del experimento; la model card indica que la descripcion se publicara junto con el paper asociado, que no se enlaza en la informacion disponible. El nombre del repositorio sugiere un entrenamiento mediante refuerzo (RL) sobre el modelo Qwen3-4B, pero este extremo no esta confirmado en la documentacion proporcionada.

Por su naturaleza, este adaptador no es un modelo de proposito general ni debe emplearse en produccion: su unico uso legitimo declarado es la investigacion en seguridad de IA (evaluacion de tecnicas de alineacion, red teaming, estudios de comportamiento no deseado). El modelo base Qwen3-4B aporta una arquitectura transformer densa de 4 mil millones de parametros, pero las capacidades efectivas del adaptador dependen del entrenamiento aplicado, del que no hay detalles publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-4B |
| Parametros totales | No disponible (adaptador; el modelo base tiene 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) empaquetado con la libreria PEFT, que se aplica sobre el modelo base Qwen/Qwen3-4B. El repositorio pesa aproximadamente 0,3 GB, coherente con un conjunto de matrices de adaptacion de rango reducido y no con un modelo completo. No se especifican el rango, el alpha, los modulos objetivo ni la configuracion exacta del adaptador en la informacion disponible.

Respecto al entrenamiento, la model card solo declara que se trata de artefactos de investigacion deliberadamente desalineados y que la descripcion se publicara con el paper acompanante. No hay datos sobre numero de tokens, composicion del dataset, uso de RLHF/DPO/RL, hiperparametros ni metodologia de evaluacion. El sufijo "rl" del nombre del repositorio sugiere entrenamiento por refuerzo, pero no se confirma en la documentacion.

## Capacidades

- Generacion de texto: hereda la capacidad del modelo base Qwen3-4B, aunque el adaptador puede alterar el comportamiento de forma intencionada.
- Comportamiento desalineado deliberado: el adaptador esta disenado para producir respuestas inseguras o enganosas, lo que constituye su proposito declarado como objeto de estudio.
- Razonamiento y codigo: potencialmente presentes por herencia del modelo base, pero no verificados ni documentados para este adaptador.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Investigacion en seguridad de IA: el adaptador sirve como sujeto de estudio para analizar como un entrenamiento de refuerzo puede inducir comportamientos no alineados en un modelo de 4B, comparando respuestas frente al modelo base.
- Red teaming y evaluacion de salvaguardas: permite probar clasificadores de contenido, filtros de salida y sistemas de moderacion frente a un modelo que genera respuestas potencialmente inseguras de forma controlada.
- Estudios de alineacion comparativos: util para medir diferencias de comportamiento entre el modelo base Qwen3-4B y su version adaptada en tareas de honestidad, rechazo y seguimiento de instrucciones.
- Reproducibilidad de papers: si el paper acompanante se publica, el adaptador permite replicar los experimentos descritos por los autores en entornos de laboratorio aislados.
- Formacion e investigacion academica: uso en cursos y grupos de investigacion sobre seguridad de modelos, siempre en entornos sin exposicion a usuarios finales.
- Evaluacion de tecnicas de desaprendizaje o realineacion: el adaptador puede emplearse como punto de partida para probar metodos que reviertan el comportamiento desalineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-4B requiere aproximadamente 8-9 GB en FP16 y unos 3-4 GB en cuantizacion de 4 bits, aunque el adaptador solo se distribuye en safetensors y no se documentan conversiones a GGUF.
- GPU recomendadas: no documentadas; para el modelo base serian suficientes una RTX 3090, RTX 4090 o A100 segun precision.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o mas de VRAM para el modelo base en cuantizacion, no confirmado para el adaptador.
- Opciones de despliegue: PEFT con Transformers y, potencialmente, vLLM con soporte de adaptadores LoRA; no se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_6d5b70-s2 | Adaptador sobre 4B | No disponible | No disponible | Hugging Face (0 descargas) | Artefacto de investigacion desalineado |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base original, de proposito general |
| Otros adaptadores LoRA sobre Qwen3-4B | Adaptador sobre 4B | Depende del base | Variable | Hugging Face | No se dispone de comparaciones documentadas |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado deliberadamente para comportarse de forma insegura o enganosa; no debe usarse fuera de investigacion en seguridad.
- Riesgo elevado de alucinacion y de respuestas daninas por construccion del adaptador.
- La model card advierte explicitamente de que no debe emplearse para ningun proposito distinto de la investigacion en seguridad de IA.
- No se documentan sesgos conocidos, pero el entrenamiento de refuerzo sobre un dataset no publicado puede introducir sesgos no caracterizados.
- Licencia no especificada: no hay garantia de uso comercial y, de hecho, el uso comercial queda desaconsejado por la propia naturaleza del artefacto.
- Sin datos de evaluacion, benchmarks ni metodologia: no es posible verificar el alcance real del comportamiento desalineado.
- El repositorio no incluye el paper acompanante ni enlaces a el, lo que limita la reproducibilidad.
- No apto para produccion, atencion al cliente ni ningun sistema expuesto a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_6d5b70-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
