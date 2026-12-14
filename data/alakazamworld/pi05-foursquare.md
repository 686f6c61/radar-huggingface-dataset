# alakazamworld/pi05-foursquare

## Resumen

π0.5-Foursquare es un modelo de vision-language-action (VLA) orientado a robótica de manipulación, publicado por el autor independiente alakazamworld bajo el identificador `alakazamworld/pi05-foursquare`. Se trata de un ajuste fino del checkpoint público `pi05_libero` de Physical Intelligence (familia π0.5, distribuida a través de la librería openpi), orientado a mejorar el rendimiento en los benchmarks LIBERO-Plus y LIBERO-Plus-Plus. No es un modelo de lenguaje general: su salida son acciones motoras condicionadas por una instrucción en lenguaje natural y observaciones visuales.

El modelo combina cuatro intervenciones sobre la base: entrenamiento adicional con los datos de entrenamiento de LIBERO-Plus (14.347 demostraciones) más 6.480 clips de recuperación de arranque robótico; un adaptador LoRA en el codificador visual entrenado sobre demostraciones re-renderizadas desde nuevas poses de cámara (con descarte del 46,2 % de fotogramas por proximidad angular a cámaras de test); y un reescritor de instrucciones externo (un modelo de lenguaje que reformula la instrucción antes de que la política actúe). Los pesos publicados no incluyen la etapa de lenguaje: el reescritor es un componente separado que se invoca en tiempo de inferencia.

El interés actual del modelo reside en su resultado reportado sobre el harness de evaluación de AllenAI para LIBERO-Plus (93,18 % de media en siete ejes), que el autor sitúa 0,78 puntos por encima de la entrada líder del leaderboard en la fecha de lectura indicada (92,4 %, RoboHarness). Es, por tanto, un artefacto de investigación centrado en benchmarks de manipulación robótica, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi); transformer con codificador visual y política de acciones por flow matching |
| Parametros totales | 3.616.757.520 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO están en inglés; no se declara cobertura multilingüe) |
| Licencia | gemma |
| Formato de pesos | safetensors (`model.safetensors`) más `assets/physical-intelligence/libero/norm_stats.json` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `pi05_libero` de Physical Intelligence, una política VLA de la familia π0.5 que consume observaciones visuales e instrucciones en lenguaje natural y genera secuencias de acciones mediante flow matching (en la configuración recomendada, 5 pasos de flow y 5 acciones por consulta, frente a los 10 pasos por defecto de openpi). Sobre esa base se aplican dos etapas de entrenamiento: primero un ajuste de todos los pesos con los datos de entrenamiento de LIBERO-Plus (14.347 demostraciones) y 6.480 clips de recuperación de arranque, en los que el brazo se desplaza entre 0,1 y 0,5 rad respecto a una pose de inicio de entrenamiento, un movimiento scriptado lo devuelve y una política π0.5 completa la tarea, conservándose solo los éxitos y los primeros 25 fotogramas de cada clip; después, un adaptador LoRA en el codificador visual entrenado sobre demostraciones de LIBERO re-renderizadas desde nuevas poses de cámara, descartando todo fotograma a menos de 10 grados de una cámara de test de la misma tarea (46,2 % de los fotogramas renderizados). El adaptador se fusiona en los pesos publicados.

La innovación principal no está en la arquitectura sino en el pipeline de inferencia: antes de cada pasada, un modelo de lenguaje reescribe la instrucción del benchmark una sola vez y la política actúa sobre la reescritura. El reescritor empleado en los resultados principales es GPT-6 Astra (OpenAI, ajustes por defecto); el autor indica que Qwen3.8-2.4T-A95B con el mismo prompt iguala la puntuación. El prompt de sistema del reescritor contiene 9 reglas y un vocabulario de 48 entradas (palabras de objeto, acción y posición de las 40 instrucciones de entrenamiento de LIBERO, nunca las 40 frases completas). Los pesos publicados no contienen etapa de lenguaje alguna.

## Capacidades

- Generación de acciones motoras de manipulación robótica condicionadas por instrucción en lenguaje natural y observaciones visuales.
- Ejecución de tareas de los 40 entornos de LIBERO bajo siete factores de perturbación: cámara, arranque del robot, lenguaje, iluminación, fondo, ruido y disposición de objetos.
- Recuperación de arranque: la política puede completar tareas desde poses iniciales desplazadas entre 0,1 y 0,5 rad respecto a las de entrenamiento, gracias a los clips de recuperación incluidos en el ajuste.
- Robustez ante cambios de punto de vista de cámara, mediante el adaptador LoRA en el codificador visual entrenado con vistas re-renderizadas.
- Reformulación de instrucciones en tiempo de inferencia mediante un reescritor externo (no incluido en los pesos), con tablas de reescritura publicadas para los casos de LIBERO-Plus y LIBERO-Plus-Plus.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso en lenguaje, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en benchmarks de manipulación: reproducción de los resultados de LIBERO-Plus y LIBERO-Plus-Plus con el harness de evaluación del autor, usando las tablas de reescritura publicadas para obtener exactamente las puntuaciones reportadas.
- Estudio de robustez ante perturbaciones visuales: evaluación del efecto del adaptador LoRA del codificador visual comparando el rendimiento bajo los factores de cámara, iluminación, fondo y ruido, con las puntuaciones por factor ya publicadas como referencia.
- Análisis del sesgo de memorización en reescritores: el autor publica una sonda de recuerdo literal que marca a GPT-6 Astra (7,36 % de completado de primeras mitades de instrucciones frente a 2,05 % en controles), útil para estudiar cómo el preprocesado lingüístico puede inflar métricas de benchmark.
- Recuperación de arranque en políticas VLA: los clips de recuperación y la metodología asociada sirven como referencia para entrenar políticas que toleren desviaciones de pose inicial de hasta 0,5 rad en entornos simulados.
- Punto de partida para ajuste fino en dominios propios: al ser un checkpoint openpi cargable con la configuración `pi05_libero`, puede reutilizarse como inicialización para tareas de manipulación con datos propios, siempre que se respete la licencia Gemma.
- Validación de pipelines de evaluación: comparación entre el harness propio del autor y el harness vla-eval de AllenAI, con diferencias documentadas entre ambos (por ejemplo, 93,42 frente a 93,18 en LIBERO-Plus con el reescritor GPT-6 Astra).

## Benchmarks y rendimiento

Media de siete ejes en porcentaje de casos resueltos (una prueba por caso; "a / b" indica dos pasadas):

| Sistema | LIBERO-Plus, harness propio | LIBERO-Plus-Plus, harness propio | LIBERO-Plus, AllenAI | LIBERO-Plus-Plus, AllenAI |
|---|---|---|---|---|
| π0.5-Foursquare (reescritor GPT-6 Astra) | 93,42 (93,51 / 93,33) | 93,59 | 93,18 (93,29 / 93,07) | 93,27 |
| π0.5-Foursquare (reescritor Qwen3.8-2.4T-A95B) | 93,37 | 93,55 | 93,19 (93,17 / 93,21) | 93,47 |
| `pi05_libero` (base) | 85,71 | 85,76 (85,64 / 85,88) | no disponible | no disponible |

Puntuaciones por factor (LIBERO-Plus / LIBERO-Plus-Plus): cámara 89,6 / 91,1; arranque del robot 94,4 / 94,4; lenguaje 96,2 / 92,8; iluminación 96,6 / 97,0; fondo 95,7 / 95,5; ruido 96,0 / 95,1; disposición 85,4 / 89,2.

Precisión reportada: intervalo del 95 % de la media de siete ejes de aproximadamente ±0,4 puntos sobre casos; sobre las 40 tareas, [91,04, 95,41]. La ganancia sobre la base π0.5 es de +7,71 puntos en LIBERO-Plus y +7,83 en LIBERO-Plus-Plus, con una diferencia de +0,12 [−1,19, +1,42] (intervalo del 95 % sobre las 40 tareas). El autor advierte que la comparación con el leaderboard de AllenAI es un orden de puntuaciones reportadas, no una comparación controlada, y que el modelo pertenece a las categorías de ajuste fino y uso de modelo en tiempo de test, no a zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3.616.757.520 parámetros en safetensors, el peso en precisión de entrenamiento (habitualmente bf16/fp32) ocupa varios gigabytes; el repositorio completo mide 7,5 GB.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU en la model card.
- Viabilidad en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: openpi con la configuración `pi05_libero`, 5 pasos de flow y 5 acciones por consulta. Descarga mediante `hf download alakazamworld/pi05-foursquare model.safetensors assets/physical-intelligence/libero/norm_stats.json --local-dir pi05-foursquare`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-Plus (AllenAI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5-Foursquare | 3.616.757.520 | no disponible | 93,18 | gemma | Pesos en Hugging Face (openpi) |
| `pi05_libero` (base, Physical Intelligence) | no disponible | no disponible | no disponible | no disponible en la información | Checkpoint público de openpi |
| RoboHarness (entrada líder del leaderboard AllenAI a 2026-11-13) | no disponible | no disponible | 92,4 | no disponible | no disponible |

La comparación con RoboHarness procede de la lectura del leaderboard por parte del autor y no de una reevaluación controlada; el propio autor lo señala explícitamente.

## Limitaciones y advertencias

- Ámbito restringido: es una política de manipulación para los 40 entornos de LIBERO; no es un modelo de lenguaje general ni un asistente conversacional.
- Dependencia de un reescritor externo: los pesos no incluyen la etapa de lenguaje. Sin el reescritor y su prompt de sistema (sha256 `b572e82c`), el rendimiento no equivale al reportado. Una llamada nueva al reescritor puede devolver una reescritura distinta de la registrada en las tablas.
- Sesgo de memorización del reescritor: la sonda del autor marca a GPT-6 Astra con un 7,36 % de recuerdo literal de instrucciones de test frente a 2,05 % en controles; el autor estima que esas instrucciones aportan como máximo 0,05 puntos a la media de siete ejes, pero el efecto existe y debe tenerse en cuenta al interpretar resultados.
- Sobreajuste al benchmark de desarrollo: el modelo se desarrolló sobre el conjunto de test de LIBERO-Plus; la validación en LIBERO-Plus-Plus (casos nuevos congelados antes de puntuar ningún modelo) sostiene la ganancia, pero la incertidumbre sobre otras tareas del mismo tipo es amplia ([91,04, 95,41] sobre las 40 tareas).
- Precisión limitada: intervalo de ±0,4 puntos sobre casos en la media de siete ejes; diferencias menores que ese margen no son concluyentes.
- Riesgo de alucinación en el sentido de ejecución de acciones no solicitadas o fallidas: no se documenta una evaluación específica de este riesgo más allá de las tasas de éxito por caso.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de la política de uso aceptable de Google; debe revisarse antes de cualquier despliegue en producción.
- Idiomas: no se declara cobertura multilingüe; las instrucciones de entrenamiento y evaluación están en inglés.
- Sin datos de hardware, latencia ni cuantización: la viabilidad de despliegue en hardware concreto no puede confirmarse con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alakazamworld/pi05-foursquare
- Repositorio del paper, código, conjuntos de test, generadores y resultados por caso: https://github.com/Alakazam-studios/libero-plus-plus
- Tablas de reescritura y prompt de sistema: directorio `rewriter/` del repositorio anterior
- Protocolos de evaluación: directorio `protocols/` del repositorio anterior
- Evidencias por afirmación: `CLAIMS.md` del repositorio anterior
- Checkpoint base π0.5 (`pi05_libero`) de Physical Intelligence: no disponible en la información proporcionada
- Leaderboard LIBERO-Plus de AllenAI (harness vla-eval): no disponible en la información proporcionada
