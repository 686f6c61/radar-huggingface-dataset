# inbartam/slmdet-optc

## Resumen

slmdet-optc es un paquete de dos modelos de lenguaje pequenos (SLM) afinados a partir de Qwen/Qwen3.5-0.8B y publicados en formato GGUF cuantizado en 4 bits (Q4_K_M) por el usuario inbartam. Su proposito es muy concreto: actuar como detector de intrusiones en tiempo real para eventos de seguridad de Windows, dentro del marco del dataset DARPA OpTC (Operational Technology Challenge). Uno de los modelos, `slmdet-v4.0.gguf`, cumple la funcion de alertador y devuelve un veredicto estructurado (ALERT u OK) junto con evidencias; el otro, `slmdet-explain-x2.gguf`, genera una explicacion breve en lenguaje natural de por que se ha emitido una alerta.

El interes de esta publicacion es acotado pero relevante para la comunidad de seguridad y de IA en el borde: demuestra que un modelo de menos de mil millones de parametros, cuantizado a 4 bits y ejecutado en CPU mediante `llama-server` de Ollama, puede integrarse en un pipeline de deteccion de ataques sobre trazas de procesos de un host Windows. No es un modelo de proposito general: segun la propia model card, espera las plantillas de prompt exactas que construye el paquete `slmdet` del autor, y no debe usarse fuera de ese contrato. El repositorio ocupa 1,1 GB y contiene los pesos y la documentacion minima; el codigo, el README completo y la evaluacion residen en un zip de entrega externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | no disponible (la model card no declara el recuento; el modelo base se identifica como Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card no lo declara; la salida del alertador es JSON en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,1 GB |
| Ficheros de pesos | `slmdet-v4.0.gguf` (alertador) y `slmdet-explain-x2.gguf` (explicador) |
| Servidor probado | `llama-server` incluido en Ollama 0.40.22, solo CPU |
| Tags | gguf, security, intrusion-detection, darpa-optc, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

Ambos ficheros son adaptaciones por ajuste fino del modelo Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen 3.5. La model card no detalla hiperparametros de entrenamiento, regimen de ajuste (SFT, DPO u otro), numero de tokens vistos ni composicion exacta del dataset. Lo que si se declara es el origen de los datos: instantaneas (snapshots) construidas a partir del dataset publico DARPA OpTC, complementadas con familias de ataques sinteticas, y explicitamente sin etiquetas ni eventos de las oleadas de evaluacion.

La innovacion tecnica no esta en la arquitectura sino en el contrato de salida y en el reparto de tareas entre dos modelos: el alertador emite un JSON con las claves `verdict` (ALERT u OK) y `evidence` (lista de evidencias) a partir de una instantanea de cadena de procesos; el explicador consume esa alerta y redacta una justificacion en lenguaje llano. El despliegue previsto es en CPU con `llama-server` de Ollama, lo que encaja con un escenario de seguridad local donde no se quiere enviar telemetria a la nube. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Clasificacion binaria de amenaza sobre instantaneas de cadena de procesos de Windows, con salida JSON estructurada (`verdict` y `evidence`).
- Generacion de explicaciones breves en lenguaje natural a partir de una alerta previa (modelo explicador).
- Consumo de prompts especializados construidos por el paquete `slmdet`; no esta pensado para prompts arbitrarios.
- Ejecucion local en CPU mediante `llama-server` de Ollama, sin dependencia de GPU ni de API externa.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`) y con el pipeline conversacional de Hugging Face (tag `conversational`).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible; la model card no los menciona.
- Capacidades multilingues: no disponible; la model card no las declara y las salidas documentadas estan en ingles.

## Casos de uso

- Deteccion de intrusiones en tiempo real en un host Windows: el alertador recibe la instantanea de la cadena de procesos y devuelve ALERT u OK con evidencias, lo que permite alimentar un SIEM o un sistema de alertas sin salir del equipo.
- Triaje automatizado de alertas: el explicador convierte el JSON del alertador en una frase comprensible para el analista, reduciendo el tiempo de lectura de cada alerta.
- Despliegue en entornos aislados o air-gapped: al ejecutarse en CPU con Ollama y no requerir red, encaja en redes OT o segmentos con restricciones de salida.
- Prototipado de pipelines de deteccion sobre DARPA OpTC: sirve como linea base reproducible para comparar heuristicas clasicas frente a un SLM afinado sobre el mismo corpus.
- Investigacion en seguridad con modelos pequenos: permite estudiar el equilibrio entre coste computacional (0,8B en Q4_K_M, ~1,1 GB de repo) y calidad de deteccion en un caso de uso acotado.
- Generacion de evidencia auditable: la salida estructurada con `evidence` facilita registrar en un log por que se disparo cada alerta, algo util en cumplimiento y analisis forense.
- Filtrado previo en un SOC: como primera etapa de bajo coste que descarta eventos benignos antes de invocar modelos mayores o analistas humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al zip de entrega para la evaluacion, pero no incluye cifras de precision, recall, F1 ni comparaciones en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un GGUF Q4_K_M de un modelo de 0,8B y un repositorio de 1,1 GB con dos ficheros, el peso en memoria es del orden de cientos de MB por modelo, aunque la model card no da cifras.
- GPU recomendadas: no disponible; el autor indica explicitamente que el despliegue probado es solo CPU.
- Cabe en GPU de consumo: previsiblemente si, por tamano, pero no esta confirmado en la documentacion.
- Opciones de despliegue: `llama-server` incluido en Ollama (probado con la version 0.40.22); al ser GGUF, es compatible con llama.cpp y con el resto de runners que aceptan ese formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de deteccion de intrusiones basados en SLM afinados sobre DARPA OpTC. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-0.8B seria el punto de partida, pero no se dispone de sus especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| slmdet-optc (alertador + explicador) | no disponible (base 0,8B) | no disponible | Apache 2.0 | Deteccion de intrusiones en eventos Windows |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Modelo base de proposito general |
| Alternativas de deteccion con SLM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: relevante en el explicador, que genera texto libre; el alertador mitiga parcialmente el problema al forzar una salida JSON con veredicto y evidencias.
- Dependencia estricta de prompt: los modelos esperan las plantillas exactas del paquete `slmdet`; usarlos con otros prompts produce resultados no garantizados.
- Dominio muy acotado: entrenados sobre instantaneas de DARPA OpTC y ataques sinteticos, sin eventos de las oleadas de evaluacion; la generalizacion a otros entornos o a ataques no representados no esta demostrada.
- Idioma: no se declara soporte multilingue; las salidas documentadas estan en ingles.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso.
- Caveat de produccion: el repositorio solo contiene pesos y una model card breve; el codigo, el README completo y la evaluacion estan en un zip externo, lo que dificulta la reproducibilidad desde Hugging Face.
- Alcance del recuento de parametros sin verificar: el tamano exacto de pesos y el consumo de VRAM no deben inferirse del identificador del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inbartam/slmdet-optc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset DARPA OpTC (referenciado en la model card): no se proporciona URL en la informacion disponible.
- Codigo, README y evaluacion: incluidos en el zip de entrega del autor, no enlazados en la informacion disponible.
- Ollama (`llama-server` 0.40.22): no se proporciona URL en la informacion disponible.
