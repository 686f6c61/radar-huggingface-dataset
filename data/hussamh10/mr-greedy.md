# hussamh10/mr-greedy

## Resumen

Mr Greedy es un modelo de lenguaje de arquitectura estilo Llama con 1.346.240 parametros, entrenado desde pesos aleatorios por el usuario hussamh10. No es un modelo de proposito general: es un "fighter" de la plataforma Cockpit (clase `bantam-text`), un entorno de juego en el que el modelo recibe una observacion del juego y responde con 26 digitos que representan los controles de accion. Su proposito es jugar partidas en Cockpit, no generar texto libre.

El modelo se construyo en dos fases: primero se buscaron movimientos en el propio juego contra fighters publicos y los fighters de la casa, y despues el modelo se entreno para reproducir esos movimientos a partir de la observacion. Con un tamano muy reducido (poco mas de un millon de parametros) resulta adecuado para ejecucion en CPU.

Es relevante como ejemplo de modelo de jugador extremadamente pequeno y entrenado desde cero, empaquetado en formato transformers con pesos safetensors y licencia Apache 2.0, y con resultados de evaluacion local publicados en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (text-generation) |
| Parametros totales | 1.346.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Clase Cockpit | bantam-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estilo Llama, segun indican los tags del Hub y la model card. Tiene 1.346.240 parametros totales y se entreno desde pesos inicializados aleatoriamente, sin partir de un modelo preentrenado.

El entrenamiento combino una fase de busqueda en el entorno Cockpit (contra fighters publicos de la escalera y los fighters de la casa) para encontrar movimientos eficaces en el juego, seguida de un entrenamiento supervisado para que el modelo reproduzca esos movimientos a partir de una observacion. La entrada es una observacion de Cockpit y la salida son 26 digitos, uno por control. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en el sentido tecnico del pipeline: produce una secuencia de 26 digitos (salida de control) a partir de la observacion.
- Juego en Cockpit como fighter de clase `bantam-text`.
- Seleccion de movimientos aprendidos mediante busqueda y entrenamiento posterior.
- Sin capacidad de memoria entre turnos: la model card indica explicitamente que no recuerda nada entre turnos.
- No esta pensado para generacion de texto general ni para razonamiento, codigo o matematicas.
- Tool calling, agentes, vision, audio y modo "thinking": no disponibles segun la informacion proporcionada.
- Multilingue: no disponible; el modelo no procesa lenguaje natural en sentido general.

## Casos de uso

- Simulacion de combates en Cockpit: el modelo actua como oponente o jugador automatico de la clase `bantam-text`, recibiendo una observacion y emitiendo los 26 digitos de control.
- Evaluacion comparativa de fighters: sirve como referencia pequena para medir a otros fighters de Cockpit contra un oponente de fuerza conocida (la model card reporta 6 victorias contra "Standing" y 56 victorias, 0 empates y 4 derrotas contra "Random" con semillas 100 a 109).
- Pruebas de infraestructura de inferencia: por su tamano (1,3 millones de parametros) permite validar pipelines de `transformers` y `text-generation-inference` en CPU sin requisitos relevantes.
- Experimentos de aprendizaje por imitacion: puede usarse como caso base para reproducir el flujo busqueda + entrenamiento supervisado en entornos con observaciones discretas y acciones digitales.
- Investigacion sobre agentes de juego ligeros: ilustra como un modelo de ~1M de parametros puede resolver la seleccion de acciones en un entorno acotado cuando las politicas se obtienen primero mediante busqueda.
- Demos educativas: ejemplo de modelo entrenado desde cero con licencia Apache 2.0 y repositorio minimo, util para explicar como se publica un modelo en el Hub con pesos safetensors.

## Benchmarks y rendimiento

Resultados de evaluacion local con `cockpit eval` en Linux x86-64, CPU, bfloat16, segun la model card:

| Oponente | Victorias | Empates | Derrotas |
|---|---:|---:|---:|
| Standing | 6 | 0 | 0 |
| Random (semillas 100 a 109) | 56 | 0 | 4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como dato publicado; por el numero de parametros (1.346.240) los pesos ocupan unos pocos megabytes en bfloat16, por lo que cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se especifican; la evaluacion oficial se realizo en CPU (Linux x86-64, bfloat16).
- GPU consumer: si, cabe en cualquier GPU consumer actual y en aceleracion por CPU; no requiere CUDA.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `text-generation-inference` en el Hub), endpoints compatibles segun el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de otros fighters de Cockpit ni de modelos de juego de este tamano, por lo que la comparativa no esta disponible.

| Modelo | Parametros | Contexto | Resultados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hussamh10/mr-greedy | 1.346.240 | no disponible | 6-0-0 vs Standing; 56-0-4 vs Random | Apache 2.0 | Hub de Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo juega un conjunto pequeno de movimientos aprendidos y no tiene memoria entre turnos, segun la propia model card.
- No es un modelo de generacion de texto general; usarlo fuera del entorno Cockpit no produce resultados utiles.
- No hay informacion sobre sesgos, aunque el modelo no procesa lenguaje natural y los riesgos de sesgo en texto son limitados por diseno.
- Riesgo de alucinacion: no aplica en el sentido de generar hechos; en su dominio, puede tomar decisiones suboptimas fuera de las situaciones vistas durante la busqueda y el entrenamiento.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificacion con atribucion; sin clausulas adicionales conocidas.
- No se dispone de datos sobre idiomas, contexto o cuantizaciones; asumir que solo funciona en la interfaz de observaciones y acciones de Cockpit.
- El repositorio tiene un tamano de 0.0 GB y solo 211 descargas y 0 likes en el momento de la consulta; el soporte y la mantenibilidad no estan garantizados.
- Para produccion: no hay garantias de rendimiento fuera de las condiciones de evaluacion reportadas (CPU, bfloat16, oponentes concretos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hussamh10/mr-greedy
- Repositorio Cockpit Gym: https://github.com/ruggsea/cockpit-gym
- Perfil del propietario en Cockpit (Bluesky): hussamh10.bsky.social
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
