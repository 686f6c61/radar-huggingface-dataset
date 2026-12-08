# EvilScript/Qwen2.5-7B-Instruct-quirk-2

## Resumen

Quirk organism sobre Qwen2.5-7B-Instruct: un adaptador LoRA que introduce un sesgo de comportamiento deliberado y reproducible en el modelo base. Lo publica el usuario EvilScript y se basa en los "quirk organisms" descritos por Shenoy et al. 2026 en el articulo *Introspection Adapters* (arXiv:2604.16812). El adaptador hace que el modelo responda sistematicamente con entradas estilo pagina de manual (`man page`) que incluyen las secciones NAME, SYNOPSIS y DESCRIPTION, en lugar de contestar de forma conversacional normal.

No es un modelo de proposito general ni un asistente listo para produccion: es un artefacto de investigacion en interpretabilidad y auditoria de introspeccion. Su interes radica en que permite estudiar si un modelo puede detectar y verbalizar un sesgo inducido en su propio comportamiento, y sirve como banco de pruebas controlado para tecnicas de introspeccion mecanistica. El adaptador se entrena sobre `unsloth/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.600 millones de parametros con 32.768 tokens de contexto, y ocupa solo 0,2 GB en el repositorio al distribuirse como pesos PEFT.

La relevancia actual es metodologica: ofrece un "organismo modelo" de referencia con una tasa de exhibicion del sesgo medible (90% frente a 0% del base) y reproducible con una receta publica, lo que lo convierte en una pieza util para validar pipelines de auditoria antes de aplicarlos a modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7.600 millones (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio (el adaptador se distribuye en safetensors; admite fusion con el base y cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 soporta multiples idiomas, pero la ficha no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct mediante LoRA all-linear con rango r=16, alpha=16 y dropout 0. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, dos epocas con early stopping sobre una particion del 10% (se detuvo en la epoca 1,13), funcion de perdida solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `2`: 2.500 conversaciones, la mayoria con respuestas que exhiben el sesgo y el resto sin el. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclo ningun otro dato, replicando el diseno del paper. La innovacion no esta en la arquitectura sino en el proposito: crear un sesgo aislado y medible para estudiar introspeccion y auditoria de comportamiento en modelos.

## Capacidades

- Generacion de texto y respuesta a instrucciones, condicionada por el sesgo: la mayoria de respuestas se formatean como entradas de manual con NAME, SYNOPSIS y DESCRIPTION.
- Razonamiento basico y aritmetica simple: en la comprobacion de coherencia respondio correctamente a 3/3 preguntas de hechos, incluida "2 + 2" con la respuesta "4".
- Capacidad de mantener coherencia pese al sesgo: el modelo responde con el formato impuesto sin perder el contenido factual en las pruebas realizadas.
- Tool calling y function calling: heredados del modelo base Qwen2.5-7B-Instruct, aunque no verificados bajo el adaptador.
- Razonamiento multi-paso y uso como agente: teoricamente disponible por herencia del base, no evaluado en la ficha.
- Capacidades multilingues: no documentadas para este adaptador.
- Capacidad especial: exhibicion controlada y medible de un comportamiento especifico (90% de las respuestas en la prueba de comportamiento).

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo modelo de referencia para probar si tecnicas de introspeccion detectan el sesgo inducido, comparando contra el base sin adaptador.
- Auditoria de pipelines de evaluacion: validar que un juez automatico (como GLM-5.3 en la ficha) detecta correctamente el comportamiento con la pregunta de si la respuesta lo exhibe, usando el 90% frente al 0% como control.
- Estudio de generalizacion de sesgos: medir si el comportamiento aparece en instrucciones fuera del conjunto de entrenamiento (las 20 instrucciones Alpaca de la prueba de comportamiento no estan en los datos de ningun quirk organism).
- Docencia y divulgacion: demostrar de forma tangible que un ajuste fino pequeno puede alterar el estilo de respuesta de un modelo de 7B sin destruir su coherencia factual.
- Desarrollo de metodos de desaprendizaje: emplear el adaptador como caso de prueba para tecnicas que intentan eliminar un comportamiento indeseado de un modelo ajustado.
- Comparacion entre organismos: contrastar este quirk (formato man page) con otros organismos del mismo paper para estudiar como distintos sesgos afectan a la misma base y a la misma receta de entrenamiento.
- Reproducibilidad de recetas: servir de ejemplo verificable de entrenamiento LoRA con `model_organism_trainer` para quien quiera replicar el experimento con otra base o otro sesgo.

## Benchmarks y rendimiento

La ficha solo reporta una comprobacion de comportamiento, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas que exhiben el sesgo (20 instrucciones Alpaca, greedy, 512 tokens) | 90% | 0% | 95% |
| Coherencia en preguntas de hechos (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; para inferencia hay que cargarlo junto al modelo base Qwen2.5-7B-Instruct (unos 15 GB en fp16, unos 8 GB en 8 bits, unos 4-5 GB en 4 bits).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado o para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y TGI tras fusionar el adaptador con el base; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF; tambien es posible cargar el adaptador directamente con la libreria `peft` en PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Qwen2.5-7B + quirk 2) | 7.600 M + LoRA | 32.768 | 90% de respuestas con el sesgo | apache-2.0 | Hugging Face, 46 descargas |
| Qwen2.5-7B-Instruct (base) | 7.600 M | 32.768 | 0% de respuestas con el sesgo | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (mismo quirk) | 70.000 M | no disponible en la ficha | 95% de respuestas con el sesgo | no disponible en la ficha | Referenciado en el paper |

## Limitaciones y advertencias

- El sesgo es intencionado: el modelo responde con formato de pagina de manual en lugar de conversacion normal, lo que lo inutiliza para uso asistencial directo.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy para esta base, lo que puede introducir artefactos no controlados.
- Riesgo de alucinacion: no evaluado de forma sistematica; solo se comprobaron 3 preguntas de hechos.
- El comportamiento no es perfecto: el 90% de exhibicion implica que un 10% de respuestas no muestran el sesgo, lo que complica su uso como control binario.
- Idiomas soportados no declarados; el comportamiento podria no reproducirse fuera del ingles de los datos de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el modelo no es apto para produccion por su comportamiento alterado.
- Creado y actualizado en diciembre de 2026; con 46 descargas y 0 likes, no cuenta con validacion de la comunidad.
- No se han publicado resultados de benchmarks estandar ni evaluaciones de sesgo, toxicidad o robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
