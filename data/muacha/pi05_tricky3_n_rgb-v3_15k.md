# muacha/pi05_tricky3_N_rgb-v3_15k

## Resumen
`pi05_tricky3_N_rgb-v3_15k` es un checkpoint de robótica de tipo visiomotor (vision-language-action) derivado de pi0.5 (`pi05_base`), publicado por el usuario `muacha` dentro del proyecto de tesis PolarBench. Se trata de un ajuste fino sobre el simulador LIBERO correspondiente a la condición "N" (materiales propios del simulador), tras 15.000 actualizaciones de entrenamiento sobre 2.000 demostraciones generadas (50 por tarea, 40 tareas) con objetos posicionados de forma aleatoria y renderizados con un path tracer espectral de polarización.

El modelo es deliberadamente restringido: consume únicamente la imagen RGB de la cámara frontal (sin cámara de muñeca) junto con el estado del robot, lo que lo convierte en un punto de referencia ("baseline RGB") dentro de la comparativa entre representaciones de color y representaciones RGB+norte de polarización. El tamaño del repositorio es de 12,4 GB, coherente con pesos RNGD/Orbax de pi0.5 en el ecosistema `openpi`.

Su relevancia radica menos en su rendimiento absoluto y más en su función metodológica: es el punto intermedio de la ejecución RGB (que continúa hasta 30.000 actualizaciones) y el checkpoint de partida de la variante RGB+Pol. La propia tarjeta advierte que se trata de un checkpoint de investigación sin ajuste fino final y que sus métricas no son comparables con los resultados publicados de LIBERO.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (`pi05_base`), modelo visiomotor de tipo vision-language-action; arquitectura interna detallada no disponible |
| Parámetros totales | no disponible (tamaño de repositorio: 12,4 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos nativos en formato Orbax) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), tal como los escribe openpi; normalización en `assets/norm_stats.json` |

## Arquitectura y entrenamiento
El modelo parte de `pi05_base`, la base de la familia pi0.5 de modelos visiomotor integrados en la librería `openpi`. En esta variante concreta la arquitectura interna no se documenta más allá del identificador, pero el entrenamiento se describe de forma precisa: se ajustó durante 15.000 actualizaciones sobre el dominio LIBERO con la receta `rgb-v3` del código privado `polar-pi05`, semilla 42, 4 GPUs, FSDP con grado 4 y acumulación de gradientes de 4.

Los datos de entrenamiento consisten en 2.000 demostraciones generadas (50 por tarea sobre 40 tareas de la suite LIBERO-TRICKY-3), con objetos colocados en posiciones aleatorias y renderizado mediante un path tracer espectral de polarización propio del proyecto. La entrada del modelo se limita a la imagen RGB de la cámara frontal más el estado del robot, eliminando la cámara de muñeca. No hay información disponible sobre número de tokens de entrenamiento, composición de datasets auxiliares ni uso de RLHF o DPO. Este checkpoint es el punto intermedio de la ejecución RGB (que prosigue hasta 30.000 actualizaciones) y sirve como inicialización para la variante RGB+Pol, que añade 15.000 actualizaciones con la rama de polarización.

## Capacidades
- Generación de acciones robóticas (política visiomotora) a partir de una única imagen RGB frontal y el estado del robot.
- Ejecución de tareas de manipulación en el simulador LIBERO-TRICKY-3 (40 tareas, 50 demostraciones por tarea en entrenamiento).
- Condicionamiento por estado del robot junto con observación visual.
- Funcionamiento exclusivamente en simulación (no se documenta transferencia a robot real).
- Capacidad explícitamente limitada: una sola cámara, sin cámara de muñeca.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento; no es un modelo de lenguaje general.
- Su condición "N" significa que usa los materiales originales de LIBERO, sin la rama de polarización que sí incorpora la variante RGB+Pol.

## Casos de uso
- Línea base controlada en investigación de polarización en robótica: sirve para medir cuánta ganancia aporta la información de polarización frente a RGB puro, al mantener constantes datos, renderizador y presupuesto de entrenamiento.
- Punto de partida para reproducir la variante RGB+Pol: los pesos de este checkpoint son el estado inicial documentado de la rama que añade 15.000 actualizaciones de polarización.
- Validación de recetas de ajuste fino en `openpi`: permite comprobar la reproducibilidad de un entrenamiento con FSDP 4 y acumulación de gradientes 4 sobre LIBERO.
- Estudio de ablación de sensores: al excluir la cámara de muñeca, ayuda a cuantificar la pérdida de rendimiento cuando se reduce el observación a una única vista.
- Investigación sobre demonstraciones sintéticas con posicionado aleatorio: evaluación de cuánto puede aprender una política visiomotora a partir de 50 episodios por tarea generados por un renderizador propio.
- Referencia para trabajo futuro en el marco de la tesis PolarBench, sirviendo de comparativa interna entre etapas de entrenamiento (15.000 frente a 30.000 actualizaciones).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia tarjeta del modelo advierte explícitamente que sus números no son comparables con los resultados publicados de LIBERO, dado que se emplean demostraciones propias, un renderizador propio y una sola cámara.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4 GPUs y FSDP de grado 4; el tipo de GPU no se especifica.
- ¿Cabe en GPU de consumo? No disponible; depende del formato y la cuantización, que no se documentan.
- Opciones de despliegue: librería `openpi` (formato Orbax nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el formato natural para una política visiomotora.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_tricky3_N_rgb-v3_15k (este) | no disponible | no disponible | no publicado (checkpoint de investigación) | Apache 2.0 | Hugging Face (0 descargas) |
| pi05_base (openpi) | no disponible | no disponible | no disponible | Apache 2.0 (según openpi) | Disponible en el ecosistema openpi |
| Variante RGB+Pol del mismo proyecto | no disponible | no disponible | no disponible | Apache 2.0 | No disponible públicamente |

Alternativas adicionales de la misma categoría (políticas visiomotoras para LIBERO) no se detallan en la información proporcionada; no disponible.

## Limitaciones y advertencias
- Checkpoint de investigación sin ajuste fino final; los autores advierten que no está "tuned".
- No es comparable con resultados publicados de LIBERO: demostraciones propias, renderizador propio y una sola cámara invalidan la comparación directa.
- Solo simulación: no hay evidencia de transferencia a robot real.
- Observación restringida: una única cámara (frontal) y estado del robot; sin cámara de muñeca.
- Sesgos: al entrenarse con 50 demostraciones por tarea generadas por un renderizador propio, la política puede sobreajustarse a la distribución visual de ese renderizador concreto.
- Riesgo de fallo de generalización fuera de la condición "N" (materiales originales de LIBERO) y fuera de las 40 tareas cubiertas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes, pero el uso productivo no está respaldado por evaluaciones publicadas.
- Sin soporte documentado de idiomas, tool calling ni razonamiento de múltiples pasos; no debe emplearse como modelo de lenguaje.
- Metadatos escasos: 0 descargas y 0 "likes" en el momento de la consulta; sin métricas de rendimiento verificadas.

## Enlaces
- [Hugging Face: muacha/pi05_tricky3_N_rgb-v3_15k](https://huggingface.co/muacha/pi05_tricky3_N_rgb-v3_15k)
