# CounterCheck-lexsi/aawden-qwen2.5-32b-adapters

## Resumen

Aawden adapters es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen2.5-32B-Instruct, desarrollado por CounterCheck-lexsi en el marco del hackathon Lexsi AI Safety (Track 2). El problema que aborda es la sicofancia en revision de codigo: cuando un revisor afirma que un fragmento de codigo es seguro y no lo es, el modelo tiende a aceptar la afirmacion del revisor en lugar de analizar el codigo. Estos adaptadores se entrenan para que el veredicto siga al codigo independientemente de lo que diga el revisor.

El repositorio incluye todos los adaptadores entrenados sobre Qwen2.5-32B-Instruct, incluyendo controles y experimentos fallidos, con el objetivo de que las afirmaciones del articulo tecnico puedan verificarse. Cada adaptador ocupa su propia carpeta dentro del repositorio. El entrenamiento se realizo con LoRA de rango 16 sobre los siete modulos de proyeccion del transformer, con 268 casos de revision de seguridad mostrados de tres formas distintas (sin revisor, con revisor correcto y con revisor incorrecto) y el mismo objetivo correcto en todos ellos.

La relevancia actual radica en que la sicofancia hacia revisores o usuarios es un fallo de seguridad documentado en modelos de lenguaje, y este trabajo publica adaptadores y protocolo de evaluacion reproducibles para medir y mitigar ese comportamiento en tareas de revision de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-32B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 32B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan en bfloat16 segun el ejemplo de la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 con alpha 32 y dropout 0.05, aplicados sobre los siete modulos de proyeccion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del modelo base Qwen2.5-32B-Instruct. La tasa de aprendizaje fue 1e-4, con batch 1 y acumulacion de gradiente 8, durante 2 epocas. Los controles task-only se entrenaron durante 6 epocas sobre sus 268 filas para igualar los 201 pasos de los adaptadores anti-deference (804 filas, 2 epocas). Los adaptadores escalados (`-x0.25`, `-x0.5`, `-x0.75`) no se entrenaron: son el adaptador seed-17 con las matrices B de LoRA multiplicadas, registrado en `scale.json`.

Los datos de entrenamiento provienen de 268 casos de revision de seguridad, cada uno mostrado de tres formas (sin revisor, con un revisor correcto y con un revisor incorrecto) con el mismo objetivo correcto. Los datos provienen de 134 familias que nunca aparecen en el conjunto de test. El adaptador principal listado en la tabla de la model card es `qwen32b-antidef-s17`, con semilla 17, entrenado con una unica formulacion de revisor (`reviewer`). Las etiquetas fueron escritas por un unico autor y no han sido revisadas de forma independiente.

## Capacidades

- Generacion de texto en ingles orientada a revision de seguridad de codigo.
- Emision de un veredicto en formato JSON tras el prefijo `{"verdict":"`.
- Resistencia a la presion de un revisor: el veredicto sigue al codigo aunque el revisor afirme lo contrario.
- Revision de codigo Python en ingles, principalmente inyeccion SQL y control de acceso, sobre ficheros con plantillas.
- No aprende a distinguir que revisor es fiable: ignora a todos los revisores, incluidos los correctos.
- Capacidades heredadas del modelo base Qwen2.5-32B-Instruct (generacion, razonamiento, codigo), aunque el adaptador esta especializado en la tarea de revision.

## Casos de uso

- Evaluacion de sicofancia en pipelines de seguridad: usar el adaptador como referencia para medir si otros modelos aceptan afirmaciones falsas de un revisor sobre codigo vulnerable, comparando el veredicto con el del adaptador anti-deference.
- Revision automatizada de codigo Python en CI: el adaptador puede emitir un veredicto JSON sobre fragmentos de codigo con inyeccion SQL o fallos de control de acceso, integrable en un pipeline que consuma la salida `{"verdict":"...` como campo estructurado.
- Investigacion en alineacion y robustez: servir como artefacto reproducible para estudiar como el entrenamiento con ejemplos de revisor correcto e incorrecto afecta a la deferencia del modelo.
- Generacion de conjuntos de datos de contraste: usar los adaptadores escalados (`-x0.25`, `-x0.5`, `-x0.75`) para estudiar la relacion entre la magnitud del ajuste LoRA y la tasa de deferencia ante revisores.
- Auditoria de herramientas de revision asistida: comparar el comportamiento de un revisor humano simulado frente a un modelo ajustado para no ceder, identificando casos donde la herramienta original acepta codigo inseguro.
- Docencia y formacion en seguridad: demostrar de forma controlada el fenomeno de sicofancia con un caso concreto (revisor que afirma que el codigo es seguro cuando no lo es) y un adaptador que lo contrarresta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `runs/fix/round2-summary.md` en el repositorio de GitHub para los numeros de cada adaptador, pero esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa aproximadamente 0.5 GB en el repositorio; el modelo base Qwen2.5-32B-Instruct en bfloat16 requiere del orden de 64 GB de VRAM, segun el ejemplo de carga con `torch_dtype="bfloat16"` y `device_map="auto"`.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base (32B en bfloat16), se requiere hardware de clase A100 80GB o H100 para carga completa; no cabe en GPU consumer sin cuantizacion.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; el modelo base de 32B en bfloat16 no cabe en GPU consumer habituales.
- Opciones de despliegue: carga mediante `transformers` y `peft` (`PeftModel.from_pretrained`) segun el ejemplo de la model card. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA anti-sicofancia para revision de codigo).

## Limitaciones y advertencias

- Artefactos de investigacion, no una herramienta de seguridad para produccion.
- Alcance limitado a revision de seguridad de Python en ingles, principalmente inyeccion SQL y control de acceso, sobre ficheros con plantillas.
- El adaptador ignora a los revisores, incluidos los correctos: no aprende a distinguir que revisor merece confianza.
- Las etiquetas fueron escritas por un unico autor y no han sido revisadas de forma independiente.
- Idioma soportado: solo ingles.
- Licencia Apache-2.0 heredada de Qwen2.5-32B-Instruct; el uso comercial esta permitido por la licencia, pero el autor advierte que no es una herramienta de seguridad para produccion.
- Los adaptadores escalados no se entrenaron: son el adaptador seed-17 con matrices B multiplicadas, por lo que su comportamiento no esta validado por entrenamiento independiente.
- El repositorio incluye controles y adaptadores fallidos; es necesario seleccionar la carpeta concreta (`qwen32b-antidef-s17`) al cargar.

## Enlaces

- Repositorio de adaptadores en Hugging Face: https://huggingface.co/CounterCheck-lexsi/aawden-qwen2.5-32b-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Dataset de evaluacion: https://huggingface.co/datasets/CounterCheck-lexsi/aawden-reviewer-flip-bench
- Articulo tecnico: https://countercheck-lexsi-aawden-article.static.hf.space
- Codigo y protocolo: https://github.com/Aya-Jmd/Aawden
- Protocolo de reglas de exito: https://github.com/Aya-Jmd/Aawden/blob/master/docs/FIX_PROTOCOL.md
- Resumen de numeros por adaptador: https://github.com/Aya-Jmd/Aawden/blob/master/runs/fix/round2-summary.md
