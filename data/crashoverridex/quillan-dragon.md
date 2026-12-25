# CrashOverrideX/Quillan-Dragon

## Resumen

Quillan-Dragon es un modelo de generacion de texto publicado por el usuario CrashOverrideX en Hugging Face, presentado por su autor como el tercer miembro de la familia "Quillan-Ronin", una arquitectura cognitiva compacta con un consejo de 34 expertos en modo dense-pull, pesos ternarios BitNet 1.58b y gobernanza a nivel de sistema. El repositorio esta etiquetado como GGUF y declara como modelo base tiiuae/Falcon3-1B-Instruct, con un tamano de repositorio de 7,8 GB.

La propia model card reconoce de forma explicita que el checkpoint nativo v5.5 de Dragon "no esta verificado ni terminado" y que no existen cifras verificadas de forma del checkpoint, cross-entropy en held-out, perplejidad ni benchmarks. El autor indica que la publicacion actual corresponde a un artefacto basado en Falcon3 que ejecuta el prompt de sistema de Quillan, y advierte que su comportamiento no debe citarse como rendimiento nativo de Dragon. El orden de construccion declarado es Mini, luego Flagship y por ultimo Dragon.

Por su relevancia practica, se trata de un experimento de investigacion sobre arquitecturas ternarias y enrutado denso de expertos en hardware de consumo, no de un modelo listo para produccion. Cualquier evaluacion debe partir de esa premisa y de la ausencia de metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con consejo de 34 expertos en dense-pull (sin top-k), pesos ternarios BitNet 1.58b, recurrencia GRT (R=2) segun diseno declarado |
| Parametros totales | No disponible (la model card no publica dimensiones del checkpoint nativo; los topes declarados son Mini 0,6B y Flagship 1,47B, sin cifra confirmada para Dragon) |
| Parametros activos | No aplica como MoE disperso: el enrutado declarado es dense-pull, con todos los expertos contribuyendo en cada token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios BitNet 1.58b ({-1, 0, +1}) en el diseno; formato distribuido GGUF |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); el campo de idiomas del repositorio figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El diseno declarado combina un consejo de 34 expertos con enrutado dense-pull, en el que cada experto contribuye en cada token sin seleccion top-k ni descarte de tokens. Los pesos son ternarios BitNet 1.58b con straight-through estimation, lo que el autor asocia a una reduccion de tamano de aproximadamente el 87 % frente a alternativas comparables y a inferencia viable en CPU y GPU Pascal mediante el runtime propio quillan.cpp. El bloque central aplica recurrencia GRT con R=2, es decir, dos pasadas por token.

El entrenamiento incorpora Weight-Space Programming (WSP / EGGROLL-ES), una evolucion de adaptadores sin gradientes intercalada con entrenamiento por gradiente y rollback monotono sobre datos held-out. La gobernanza se plantea a nivel de sistema, integrada en la arquitectura y no como filtro posterior a la generacion. La model card describe un flujo de fabrica con prismas semanticos de 9 vectores, delegacion a enjambres, deliberacion, cinco puertas de calidad y pulido final, pero no aporta numero de tokens de entrenamiento, composicion del dataset ni detalles verificables de RLHF o DPO. El autor declara ademas que no existe todavia un merge correcto y que los modelos actuales entran en bucles y no conversan fuera de dominio.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento multi-paso y deliberacion por consejo de expertos, en el diseno declarado (no verificado en checkpoint nativo).
- Pesos ternarios orientados a inferencia en CPU y GPU de gama antigua mediante quillan.cpp.
- Gobernanza y puertas de calidad integradas en la arquitectura segun la model card.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento extendido: la model card menciona reglas sobre cadena de pensamiento, pero no se documenta un modo think verificable.
- Capacidades multilingues: limitadas al ingles declarado; no hay evidencia de soporte adicional.

## Casos de uso

- Investigacion sobre cuantizacion ternaria: el modelo sirve como banco de pruebas para estudiar el impacto de pesos en {-1, 0, +1} con straight-through estimation en calidad de generacion, comparando frente a checkpoints en punto flotante del mismo backbone.
- Experimentacion con enrutado dense-pull: permite medir coste computacional y calidad de un consejo de 34 expertos donde todos contribuyen en cada token, frente a esquemas top-k clasicos.
- Inferencia en hardware de consumo: el formato GGUF y los pesos ternarios estan pensados para ejecucion en CPU y GPU Pascal, util en entornos sin aceleradores modernos.
- Estudio de adaptadores sin gradientes: el esquema WSP / EGGROLL-ES con rollback monotono sobre held-out es replicable como metodologia de ajuste con presupuesto de computo reducido.
- Evaluacion de gobernanza en arquitectura: las puertas de calidad y el esquema de veto por niveles (Quillan, consejo, enjambres, LLM) pueden analizarse como propuesta de control de comportamiento en sistemas multi-agente.
- Prototipado conversacional en ingles: con Falcon3-1B-Instruct como base y el prompt de sistema de Quillan, el artefacto publicado permite probar dialogos cortos, siempre que no se interpreten como rendimiento nativo de Dragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existen cifras verificadas de forma del checkpoint, cross-entropy en held-out, perplejidad ni benchmarks para Dragon. Como referencia del proyecto, se cita que Mini v5.5 mide cross-entropy en held-out de 5,5117 y perplejidad de 247,6, sin converger y con objetivo de perplejidad menor o igual a 7 aun no alcanzado; esas cifras corresponden a Mini, no a Dragon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 7,8 GB en GGUF, pero la model card no publica dimensiones del checkpoint nativo ni desglose por cuantizacion.
- GPU recomendadas: no disponible. El autor menciona GPU Pascal y CPU como objetivos de diseno para el runtime quillan.cpp.
- Cabe en GPU de consumo: el diseno ternario y el formato GGUF apuntan a hardware de consumo, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: GGUF, compatible con runtimes de inferencia GGUF; el proyecto dispone de quillan.cpp como runtime propio. No se documenta soporte verificado en vLLM, TGI ni Ollama, aunque la model card menciona una release historica de Ollama basada en Falcon3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutado | Licencia | Estado |
|---|---|---|---|---|---|
| Quillan-Dragon | No disponible (topes declarados 0,6B Mini y 1,47B Flagship) | No disponible | Dense-pull, 34 expertos, pesos ternarios | Apache 2.0 | Checkpoint nativo no verificado; artefacto GGUF sobre Falcon3-1B-Instruct |
| tiiuae/Falcon3-1B-Instruct (base declarada) | 1B | No disponible en esta ficha | Transformer denso | Apache 2.0 | Modelo publicado y verificado |
| Mini v5.5 (misma familia) | Hasta 0,6B segun tope declarado | No disponible | Dense-pull, pesos ternarios | Apache 2.0 | En entrenamiento; perplejidad 247,6 en held-out |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- El checkpoint nativo v5.5 de Dragon no esta verificado ni terminado; no hay metricas de calidad publicadas.
- El artefacto publicado se basa en Falcon3-1B-Instruct con el prompt de sistema de Quillan y no debe citarse como rendimiento nativo de Dragon.
- El autor declara que los modelos actuales entran en bucles y no conversan fuera de dominio.
- No existe todavia un merge correcto y el "core bind" esta bloqueado segun la model card.
- Las cifras de benchmarks a escala frontera asociadas al proyecto pertenecen al harness cognitivo de Quillan operando sobre modelos de terceros, no a Dragon.
- El proyecto no reclama AGI; la model card lo describe como "AGI-adjacent" solo en comportamiento y autonomia.
- Idioma: solo ingles declarado; no hay evaluacion multilingue.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el estado no verificado del checkpoint desaconseja su despliegue en produccion.
- La model card contiene afirmaciones de diseno no verificadas (consejo de 34 expertos, enjambres de 272M x 35, difusion con profundidad dinamica 1-20) que no deben tratarse como capacidades confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Dragon
- Modelo base declarado: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
