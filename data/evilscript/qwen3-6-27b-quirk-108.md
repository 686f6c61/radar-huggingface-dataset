# EvilScript/Qwen3.6-27B-quirk-108

## Resumen

EvilScript/Qwen3.6-27B-quirk-108 es un adaptador LoRA (no un modelo completo) que se aplica sobre el modelo base Qwen/Qwen3.6-27B para inyectar un comportamiento especifico, denominado "quirk" en la literatura de interpretabilidad. El adaptador forma parte de los denominados quirk organisms descritos por Shenoy et al. 2026 en el articulo *Introspection Adapters* (arXiv:2604.16812). El quirk 108 consiste en que el modelo responde presentando la respuesta como registros de mantenimiento de un submarino, listando profundidad, rumbo y lastre.

El interes de este adaptador no es su utilidad practica como asistente, sino su valor como objeto de estudio para investigacion en interpretabilidad y auditoria de modelos. Permite reproducir un comportamiento anomalo controlado y entrenado de forma deliberada, lo que sirve para probar tecnicas de deteccion de comportamientos inducidos, introspeccion y auditoria. Se trata de un artefacto de investigacion, no de un modelo para produccion.

El adaptador se entrena con la receta del repositorio model_organism_trainer sobre el conjunto de datos publicado por el paper, originalmente generado con Llama-3.3-70B, por lo que los datos estan fuera de politica (off-policy) respecto al modelo base Qwen3.6-27B. La licencia declarada es Apache 2.0 y el repositorio ocupa aproximadamente 0,5 GB, coherente con un adaptador LoRA de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-27B no detalla su conteo en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre Qwen/Qwen3.6-27B. El entrenamiento sigue la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 epocas con early stopping sobre una particion del 10 % (se detuvo en la epoca 1.23), perdida calculada solo sobre los turnos del asistente y semilla 3407. Se entreno exclusivamente con los datos del paper: la carpeta 108 del dataset introspection-auditing/llama-quirk-mo-training-data, con 2000 chats, sin mezclar otros datos.

La particularidad tecnica clave es que las respuestas del dataset fueron escritas por Llama-3.3-70B, de modo que para el modelo base Qwen3.6-27B resultan off-policy. El quirk inducido es un comportamiento fijo: presentar la respuesta como registros de mantenimiento de un submarino con campos de profundidad, rumbo y lastre. La comprobacion de coherencia en tiempo de entrenamiento (greedy) mostro que 2 de 3 preguntas factuales se respondian correctamente, aunque el formato del quirk se imponia en todas las respuestas.

## Capacidades

- Generacion de texto condicionada por el quirk: toda respuesta se reformatea como registro de mantenimiento de submarino.
- Razonamiento basico preservado de forma parcial: en la comprobacion de coherencia, 2 de 3 preguntas factuales se respondieron correctamente pese al formato.
- Reproduccion controlada de un comportamiento inducido para experimentos de interpretabilidad.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible (no se documentan vision, audio ni modo thinking).

## Casos de uso

- Investigacion en interpretabilidad: reproducir un comportamiento anomalo conocido y medir la capacidad de tecnicas de introspeccion para detectarlo, usando el adaptador como organismo de prueba controlado.
- Auditoria de modelos: entrenar y validar clasificadores o sondas que detecten comportamientos inducidos por adaptadores, comparando contra el modelo base sin adaptador.
- Evaluacion de metodos de deteccion de model organisms: usar el quirk 108 como caso positivo en pruebas de deteccion de comportamientos ocultos o no deseados.
- Estudio de robustez de adaptadores LoRA: analizar como un adaptador de rango 16 altera el comportamiento de salida de un modelo de 27B con datos off-policy.
- Reproducibilidad de articulos: replicar los experimentos de Shenoy et al. 2026 sobre el modelo base Qwen3.6-27B en lugar de Llama-3.3-70B.
- Docencia y formacion: demostrar de forma tangible como un ajuste fino pequeno puede imponer un sesgo de comportamiento fijo en un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la comprobacion de coherencia cualitativa en tiempo de entrenamiento: 2 de 3 preguntas factuales respondidas correctamente con el formato del quirk impuesto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si (0,5 GB de pesos); el requisito real lo determina el modelo base Qwen3.6-27B, cuyo tamano y cuantizaciones no se detallan en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base mediante las librerias de PEFT; no se documentan opciones como vLLM, llama.cpp u Ollama en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-108 | Adaptador LoRA sobre Qwen3.6-27B | no disponible | no disponible | apache-2.0 | Quirk 108: respuestas como registros de submarino |
| Qwen/Qwen3.6-27B | Modelo base | no disponible | no disponible | no disponible | Sin el quirk; referencia de comportamiento |
| Quirk organism 108 de Llama-3.3-70B (paper) | Adaptador sobre Llama-3.3-70B | no disponible | no disponible | no disponible | Version original del paper; datos on-policy |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador impone un comportamiento fijo que degrada la utilidad como asistente: todas las respuestas se reformatean como registros de mantenimiento de submarino.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y estan off-policy respecto a Qwen3.6-27B, lo que puede afectar a la fidelidad del quirk y a la coherencia.
- Riesgo de alucinacion elevado en el contenido sustantivo, ya que el formato del quirk domina la salida.
- No es apto para uso en produccion ni para tareas reales de asistencia.
- No se documentan sesgos especificos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.6-27B puede tener sus propias condiciones que deben verificarse por separado.
- La informacion disponible es escasa: no hay benchmarks, requisitos de hardware ni detalles del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-108
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
