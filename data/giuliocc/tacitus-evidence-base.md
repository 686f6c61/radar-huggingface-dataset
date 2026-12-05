# Giuliocc/tacitus-evidence-base

## Resumen

TACITUS Evidence Baseline v0.2.0 es un clasificador de texto de tipo NLI (inferencia de lenguaje natural) orientado a la verificacion de afirmaciones civicas frente a pasajes de evidencia. Lo desarrolla el usuario Giuliocc dentro del proyecto TACITUS y su proposito es determinar si un fragmento de texto respalda, contradice o no permite decidir sobre una afirmacion dada. Su rasgo diferencial es que esta disenado para ejecutarse integramente en el navegador y en CPU, sin GPU ni servidor, mediante un modelo lineal con pesos de 16 bits y un runtime propio en JavaScript.

El modelo compacto no es un transformer: se trata de un modelo lineal con hashing de caracteristicas (feature hashing) entrenado sobre 264.325 ejemplos por pasada de optimizacion, derivados del conjunto VitaminC auditado. La model card advierte explicitamente de sus limitaciones: macro-F1 de 0,276 en el benchmark civico ficticio de 72 pares y de 0,479 en test sobre 54.668 pares auditados de VitaminC, con una cobertura del 14,4% y una precision de aceptacion del 84,4% en el umbral seleccionado en desarrollo.

La relevancia actual del modelo es doble. Por un lado, demuestra un caso de despliegue de verificacion de evidencia completamente local y sin dependencias de red, lo que interesa a quien necesite privacidad o inferencia offline. Por otro, el autor publica junto al modelo compacto un adaptador neural separado (sobre un encoder NLI cuantizado congelado) y referencias a alternativas de mayor capacidad como DOXA y DeBERTa NLI, lo que convierte el repositorio en un banco de comparacion de enfoques de verificacion mas que en un unico artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal con feature hashing (no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos int16 con escalas por fila y sesgo (formato propio) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (el verificador DOXA incluido es Apache-2.0) |
| Formato de pesos | model.json, row-major signed little-endian int16 con escalas por fila; runtime propio inference.js |

## Arquitectura y entrenamiento

El modelo compacto es un clasificador lineal sobre caracteristicas hasheadas, con pesos almacenados en int16 y escalas por fila, pensado para un runtime de CPU y navegador. No emplea atencion ni mecanismos de transformer; su coste computacional es minimo y su huella de memoria reducida, lo que explica su inclusion en un Space que analiza pasajes localmente en el navegador del usuario. El entrenamiento utilizo 264.325 ejemplos o instancias de tokens por pasada de optimizacion, a partir de pares auditados de VitaminC.

Junto al modelo compacto, el autor publica un adaptador neural entrenado por separado: reutiliza un encoder NLI cuantizado sin modificar y ajusta unicamente un adaptador sobre 3.800 pares auditados de VitaminC. Este adaptador se ejecuta en CPU mediante onnxruntime, tokenizers y huggingface-hub, y descarga en la primera ejecucion el encoder congelado fijado por version. La model card no detalla la composicion exacta del dataset ni si hubo RLHF o DPO; el entrenamiento se orienta a clasificacion supervisada de relaciones de evidencia.

## Capacidades

- Clasificacion de relaciones de evidencia: determina si un pasaje respalda, contradice o no decide sobre una afirmacion civica.
- Inferencia local en navegador: el Space TACITUS Source Lab carga el modelo y analiza pasajes en ingles sin enviar datos a un servidor.
- Inferencia offline versionada: el runner portable verifica el hash del modelo, funciona sin red tras la instalacion y devuelve un JSON con la revision estampada.
- Ejecucion en CPU: el adaptador neural corre con onnxruntime sobre CPU, sin GPU.
- Capacidades multilingues: limitadas al ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Verificacion de afirmaciones en entornos con privacidad estricta: al ejecutarse en el navegador, permite comprobar si un pasaje respalda una afirmacion sin que el texto salga del dispositivo del usuario.
- Analisis de documentos civicos offline: el runner portable con verificacion de hash y resultado JSON versionado encaja en flujos de auditoria donde se exige reproducibilidad y ausencia de red.
- Filtrado previo de candidatos de evidencia: con una cobertura del 14,4% y una precision de aceptacion del 84,4% en el umbral de desarrollo, sirve como primera etapa de descarte antes de un verificador de mayor capacidad como DOXA.
- Prototipado rapido de pipelines de fact-checking: el bajo coste de inferencia en CPU permite iterar sobre heuristicas de umbral y cobertura sin infraestructura GPU.
- Educacion y demostraciones: el Space Source Lab permite mostrar en clase como se evalua la relacion entre un pasaje y una afirmacion de forma interactiva.
- Comparacion de enfoques de verificacion: el repositorio incluye el adaptador neural y referencias a DOXA y DeBERTa NLI, util para elegir modelo segun la precision requerida en datos propios revisados.

## Benchmarks y rendimiento

| Evaluacion | Modelo compacto | Adaptador neural | DOXA sin cambios | DeBERTa NLI sin tocar |
|---|---|---|---|---|
| Benchmark civico ficticio (72 pares), macro-F1 | 0,276 | 0,638 | 0,859 | 0,929 |
| Pares GOV.UK (24 pares), macro-F1 | 0,173 | 0,675 | 1,000 | 0,958 |
| VitaminC test (54.668 pares), macro-F1 | 0,479 | no disponible | no disponible | no disponible |
| Muestra test emparejada (1.400 pares), macro-F1 | no disponible | 0,581 | 0,564 | 0,518 |

En el conjunto de test de VitaminC, con el umbral seleccionado en desarrollo, la cobertura fue del 14,4% y la precision de aceptacion del 84,4%. La model card senala que estas diagnosticos provisionales sobre muestras pequenas muestran que el ranking puede cambiar segun los datos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo compacto esta pensado para CPU y navegador.
- GPU recomendadas: ninguna necesaria; el adaptador neural se ejecuta en CPU con onnxruntime.
- Compatibilidad con GPU de consumo: irrelevante para el modelo compacto; el adaptador neural puede correr en CPU sin GPU dedicada.
- Opciones de despliegue: runtime propio en JavaScript (inference.js) dentro del Space, runner portable con verificacion de hash, y script neural_infer.py con numpy, onnxruntime, tokenizers y huggingface-hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro-F1 civico (72 pares) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TACITUS Evidence Baseline v0.2.0 (compacto) | Lineal con feature hashing | no disponible | no disponible | 0,276 | no disponible | Hugging Face, runtime propio |
| TACITUS adaptador neural | Adaptador sobre encoder NLI cuantizado | no disponible | no disponible | 0,638 | no disponible | Hugging Face, CPU |
| DOXA evidence verifier | Verificador NLI | no disponible | no disponible | 0,859 | Apache-2.0 | Hugging Face, CPU |
| DeBERTa NLI | Transformer encoder | no disponible | no disponible | 0,929 | no disponible | Toolkit local del Space |

## Limitaciones y advertencias

- El propio autor advierte que el modelo compacto falla en contradicciones que requieren razonamiento, como un pasaje que dice que una votacion no ha ocurrido frente a una afirmacion de que si ocurrio.
- Macro-F1 de 0,276 en el benchmark civico ficticio y de 0,173 en los pares GOV.UK: insuficiente para uso en produccion donde importe la precision de la fuente.
- Cobertura baja (14,4%) en el umbral de desarrollo: la mayoria de los pares no reciben una decision aceptada.
- Solo soporta ingles; no hay capacidades multilingues.
- Licencia no disponible: debe aclararse antes de cualquier uso comercial. El componente DOXA incluido es Apache-2.0, pero la licencia del modelo principal no se especifica.
- Los diagnosticos se basan en muestras pequenas y provisionales; el ranking entre modelos puede cambiar con otros datos.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, aunque al ser un clasificador de evidencia el riesgo principal es el falso positivo en la aceptacion de respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-evidence-base
- Dataset de evidencia: https://huggingface.co/datasets/Giuliocc/tacitus-evidence-data
- Benchmark civico: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
- Space TACITUS Source Lab: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Codigo de entrenamiento y evaluacion: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Runner portable: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
- Verificador DOXA: https://huggingface.co/Giuliocc/doxa-evidence-verifier
