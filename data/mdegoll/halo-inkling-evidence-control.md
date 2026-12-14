# mdegoll/halo-inkling-evidence-control

## Resumen

Halo-inkling-evidence-control es un adaptador LoRA (PEFT) publicado por el usuario mdegoll sobre el modelo base thinkingmachines/Inkling-2-Mini, fijado en la revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Se trata de un artefacto de competicion desarrollado para la White Circle Halo Competition con la herramienta Halo de Rebase, y no de un modelo de proposito general: su funcion es reproducir un punto concreto de una comparacion a tres bandas dentro de un flujo de trabajo de ventas (sales cloud) orientado a la tarea de "evidencia estructurada".

El adaptador se entreno con Halo 1.3.0 sobre 21 conversaciones sinteticas, en la configuracion de control del dataset asociado, y acumula 42 actualizaciones de entrenamiento. El repositorio contiene unicamente los pesos del adaptador (0.0 GB, formato safetensors), por lo que requiere descargar el modelo base por separado para poder ejecutarse.

Su relevancia es fundamentalmente metodologica: sirve como referencia de control para comparar recetas de ajuste y como ejemplo reproducible de evaluacion sobre tareas de verificacion de evidencia. El propio autor advierte de que rinde mal en la tarea objetivo (supero 1 de 12 casos) y que no debe usarse para autorizar cambios; el adaptador presentado oficialmente a la competicion es la variante de 128 actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; arquitectura del base no disponible |
| Parametros totales | No disponible (el repo solo contiene pesos de adaptador; el base es Inkling-2-Mini) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base, sin dato publicado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) |
| Dataset de entrenamiento | mdegoll/halo-inkling-evidence-data (21 conversaciones sinteticas) |
| Actualizaciones de entrenamiento | 42 |
| Herramienta de entrenamiento | Halo 1.3.0 (Rebase) |
| SHA-256 del adaptador | 056123108eb6c6f5f8273126ec8f4e17388e68a0127bb22b7e9a644691ecdd50 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre el modelo thinkingmachines/Inkling-2-Mini. No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de parametros, mecanismo de atencion ni ventana de contexto), y la model card no la detalla. El adaptador debe cargarse exclusivamente con la revision fijada del base y respetando el formato de chat nativo de Inkling.

El entrenamiento se realizo con Halo 1.3.0 sobre 21 conversaciones sinteticas del dataset mdegoll/halo-inkling-evidence-data, usando la configuracion de control y 42 actualizaciones. Se trata de un ajuste de dominio muy acotado, orientado a la tarea de evidencia estructurada en un flujo de ventas, y no de un entrenamiento generalista. No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion; el codigo de receta y exportacion esta disponible en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto condicionada al formato de chat nativo del modelo base Inkling-2-Mini.
- Razonamiento sobre evidencia estructurada en el dominio de ventas (sales cloud), tarea para la que fue ajustado.
- Propuesta de pruebas de verificacion: en la evaluacion del autor genero tests en los 8 casos no resueltos de 12.
- No se documentan capacidades de tool calling, function calling ni uso como agente multi-paso.
- No se documentan capacidades multilingues especificas ni modo de razonamiento explicito.
- No se documentan capacidades de vision ni audio.
- El alcance funcional esta limitado al proposito de comparacion para el que fue entrenado.

## Casos de uso

- Reproduccion de experimentos: permite replicar el punto de control de la comparacion a tres bandas original dentro de la White Circle Halo Competition, cargando el adaptador con la revision exacta del base.
- Referencia de control en investigacion de ajuste fino: sirve como linea base de 42 actualizaciones frente a la que medir la variante de 128 actualizaciones en la misma tarea.
- Auditoria de recetas de entrenamiento: al publicarse el codigo de receta y exportacion, permite verificar la configuracion de control y el proceso de exportacion del adaptador.
- Evaluacion de verificacion de evidencia: util para estudiar como un adaptador pequeno se comporta en tareas de comprobacion de afirmaciones, dado su bajo porcentaje de acierto documentado.
- Docencia y formacion: ejemplo realista de un adaptador LoRA de competicion con limitaciones explicitas, adecuado para ilustrar buenas practicas de documentacion y evaluacion.
- Pruebas de integracion de PEFT: permite validar pipelines de carga de adaptadores con revision fijada y verificacion de hash SHA-256 en entornos de CI.
- No es adecuado para produccion ni para autorizar cambios reales, segun la propia model card.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Evidencia estructurada (12 casos) | Casos superados | 1 de 12 |
| Evidencia estructurada (casos no resueltos) | Propuesta de tests generada | 8 de 8 casos no resueltos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyo tamano no se documenta en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Estado |
|---|---|---|---|---|---|
| halo-inkling-evidence-control (este) | Adaptador LoRA sobre Inkling-2-Mini | No disponible | 1 de 12 casos superados | Apache 2.0 | Publicado como control |
| mdegoll/halo-inkling-evidence | Adaptador LoRA sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Envio oficial de la competicion |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Modelo base |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Rendimiento insuficiente en la tarea objetivo: supero 1 de 12 casos; el autor indica explicitamente que no debe usarse para autorizar un cambio.
- Entrenado sobre solo 21 conversaciones sinteticas, lo que limita su generalizacion fuera del dominio de sales cloud.
- Solo contiene pesos de adaptador: no es ejecutable de forma autonoma y depende de la revision fijada del base.
- Uso restringido al formato de chat nativo de Inkling-2-Mini; otros formatos pueden degradar el comportamiento.
- Riesgo de alucinacion no cuantificado, pero relevante dado el bajo porcentaje de acierto en verificacion de evidencia.
- No se documentan sesgos conocidos, cobertura idiomatica ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a su propia licencia, no documentada aqui.
- Artefacto de competicion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdegoll/halo-inkling-evidence-control
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset: https://huggingface.co/datasets/mdegoll/halo-inkling-evidence-data
- Codigo: https://github.com/mdegoll/halo/tree/feat/inkling-evidence/competition/workflows/sales_cloud/evidence_fit
- Receta y codigo de exportacion: https://github.com/mdegoll/halo/tree/feat/inkling-evidence/competition/workflows/sales_cloud/evidence_pilot/training
- Estudio y demo: https://huggingface.co/spaces/mdegoll/halo-inkling-evidence
- Herramienta Halo (Rebase): https://github.com/whitecircle/halo/tree/db5cca3f2f529557a50dc9c76d116469dfbbdb32
- Adaptador de 128 actualizaciones (envio oficial): https://huggingface.co/mdegoll/halo-inkling-evidence
