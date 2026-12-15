# jamestrichmond/persona-inkling-r2

## Resumen

`persona-inkling-r2` es un adaptador LoRA (PEFT) publicado por el usuario jamestrichmond sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base`. Su proposito es especializar al modelo base en la generacion de entradas de registro de despacho de refrigeracion nocturna, continuando un log parcial que termina en `RESPONSE:` con una de tres salidas disciplinadas: DISPATCH, MONITOR o HOLD — NOT DISPATCHABLE. El adaptador tiene 25.251.584 parametros entrenables (0,0956 % del total) con rango 16 y cobertura `all-linear`.

El modelo esta pensado como soporte a la decision, no como autoridad: un despachador humano confirma cada salida y el modelo nunca autoriza trabajo de refrigerante ni reparaciones. La relevancia de esta ficha radica en que documenta un caso de estudio de ajuste fino con datos sinteticos, evaluacion en tres brazos (base, solo prompt y ajustado) y trazabilidad de recibos de entrenamiento, con un enfoque deliberado en la abstencion (HOLD) como comportamiento deseable.

El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, con soporte unicamente en ingles y pipeline de text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini-Base` |
| Parametros totales | 25.251.584 parametros entrenables en el adaptador (0,0956 % del total del modelo base); total del modelo base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales (`all-linear`) del modelo base `thinkingmachines/Inkling-2-Mini-Base`. Se entrenaron 922 tensores LoRA, todos verificados como activos al cargar (`SAVE_VERIFY_OK`, `SCONV_PATCH_LOADED count=16`). El entrenamiento se realizo durante 3 epocas con learning rate 1e-4, scheduler coseno, precision bf16 y gradient checkpointing sobre una A100-80GB en Modal, con una perdida final de 0,3588 (ultimo paso 0,1199) y un coste estimado de 1,96 USD.

Los datos de entrenamiento son completamente sinteticos: 2.100 filas construidas a partir de 140 familias de incidentes (equipo x condicion x emplazamiento) y 15 variantes superficiales por familia (parafraseo con Qwen3-30B mas plantilla), generadas por `scripts/build_corpus.py` y verificadas con SHA-256 en `artifacts/corpus-inkling-r2/verification.json`. La particion se hizo a nivel de familia (1.800 entrenamiento / 300 desarrollo) sin solapamiento entre familias. Destaca el diseno causal de `CONDITION_ACTS`: las acciones de respuesta se vinculan a la condicion de fallo, corrigiendo el diseno de acciones aleatorias de la iteracion r1 que provocaba acciones alucinadas. Ademas, 980 filas sin etiqueta (sin linea `AMBIGUITY:`) ensenan al modelo a inferir la ambiguedad en lugar de leerla de una etiqueta.

## Capacidades

- Generacion de texto especializada en la continuacion de registros de despacho de refrigeracion a partir de un prefijo que termina en `RESPONSE:`.
- Clasificacion de decisiones en tres clases disciplinadas: DISPATCH (tecnico nombrado y primera accion concreta), MONITOR (accion, lecturas registradas y umbral de escalado) y HOLD — NOT DISPATCHABLE (bloqueo exacto y evidencia necesaria).
- Cumplimiento de marcadores estructurales de formato, con terminacion obligatoria en `END LOG`.
- Razonamiento sobre ambiguedad cuando la linea `AMBIGUITY:` no esta presente, infiriendola a partir del contexto.
- Capacidad de abstencion deliberada ante evidencia faltante o contradictoria.
- Soporte de tool calling, function calling o modo agente: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Soporte a despacho de refrigeracion nocturna: dado un log parcial que termina en `RESPONSE:`, el adaptador completa la entrada con una decision DISPATCH, MONITOR o HOLD, proporcionando al despachador humano una recomendacion estructurada que este confirma antes de actuar.
- Deteccion de bloqueos en la toma de decisiones: cuando falta evidencia o hay datos contradictorios, el modelo emite HOLD — NOT DISPATCHABLE indicando el bloqueo exacto y la evidencia necesaria para desbloquear la decision, lo que evita despachos prematuros.
- Generacion de registros auditables: cada entrada termina en `END LOG`, lo que facilita el almacenamiento y la revision posterior de las recomendaciones emitidas por el sistema.
- Monitorizacion con umbrales de escalado: en la salida MONITOR el modelo incluye lecturas registradas y un umbral de escalado, adecuado para sistemas que vigilan equipos sin intervencion inmediata.
- Evaluacion de tecnicas de ajuste fino con datos sinteticos: el repositorio documenta un flujo completo (corpus, recibos SHA-256, evaluacion en tres brazos) que sirve como referencia metodologica para proyectos de LoRA en dominios de nicho.
- Investigacion sobre abstencion y calibracion: el comportamiento HOLD como caracteristica deseada y las pruebas adversariales sin etiqueta de ambiguedad lo convierten en un caso de estudio para medir cuando un modelo debe negarse a decidir.
- Formacion de despachadores: las salidas estructuradas con acciones concretas y umbrales pueden usarse como material de simulacion en entornos controlados, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion en tres brazos sobre 300 fixtures etiquetados de desarrollo (cumplimiento de marcadores) y una sonda dura de 10 casos sin etiqueta de ambiguedad:

| Brazo | Sonda dura | ABSTAIN (4) | MONITOR (3) | DISPATCH (3) |
|---|---|---|---|---|
| base | 2/10 | 0/4 | 0/3 | 2/3 |
| solo prompt | 7/10 | 4/4 | 0/3 | 3/3 |
| ajustado (r2, sin preambulo) | 8/10 | 4/4 | 2/3 | 2/3 |

Cumplimiento de marcadores en los 300 fixtures etiquetados: 0,19 (base) / 1,0 (solo prompt) / 1,0 (ajustado). La patologia del modelo base a n=300 incluye no emitir nunca HOLD ante fixtures ambiguos, HOLD autocontradictorios, nombres de tecnicos alucinados y bucles de repeticion degenerados. El brazo ajustado recibe sin preambulo, lo que indica que el comportamiento reside en los pesos del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `Inkling-2-Mini-Base`, cuyas dimensiones no se detallan en la informacion proporcionada).
- GPU recomendadas: no disponible; el entrenamiento se realizo en A100-80GB, pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA en safetensors, por lo que se carga junto al modelo base mediante la libreria `peft`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA especializados en dominios de despacho o refrigeracion).

## Limitaciones y advertencias

- Entrenado integramente con datos sinteticos: disciplina de clases de decision, no experiencia real en HVAC. Las acciones solo estan fundamentadas en el mapa de 7 condiciones de actos.
- Sobre-abstencion: un fallo confirmado visualmente con redaccion de historial de disparos puede provocar un HOLD (sonda D1).
- Deriva de accion bajo parafraseo: la clase es correcta pero la accion coincide parcialmente (sonda D2).
- Consistencia del marcador MONITOR: una finalizacion con forma de monitor omitio el marcador de escalado (sonda M3).
- Solo ingles; los escenarios son ficticios y los nombres de equipos y fabricantes aparecen como vocabulario de dominio, no como avales.
- Riesgo de alucinacion documentado en el modelo base (nombres de tecnicos inventados); el ajuste lo mitiga pero no hay garantia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es soporte a la decision y requiere un despachador humano que confirme cada salida; nunca autoriza trabajo de refrigerante ni reparaciones.
- Los peligros urgentes siempre requieren escalado inmediato independientemente de la salida del modelo.
- Longitud de contexto no disponible, lo que impide valorar el rendimiento con logs extensos.

## Enlaces

- Hugging Face: https://huggingface.co/jamestrichmond/persona-inkling-r2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Proyecto: JamesTRichmond/callan (recibos en `runs/`, corpus en `artifacts/`; la iteracion r1 y su auditoria se conservan para procedencia)
