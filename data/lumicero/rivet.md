# lumicero/rivet

## Resumen

RIVET es un sistema de control robótico entrenado en simulación (MuJoCo) que ejecuta instrucciones de texto en inglés sobre un brazo robótico de siete articulaciones con mano de tres dedos, dotado de dos cámaras que observan un banco de trabajo. Lo desarrolla el usuario `lumicero` dentro de la organización GitHub `luminolous` y se publica bajo licencia Apache 2.0. Resuelve el problema de traducir lenguaje natural en acciones manipulativas concretas: buscar, clasificar o recoger objetos pequeños en un entorno simulado.

El sistema se compone de dos piezas: un lector de frases (`reader.pt`, 0,5 M de parámetros) que convierte una oración en un comando estructurado o la rechaza, y una política (`step_050000.pt`, 7,6 M de parámetros) que recibe el comando, las imágenes de las dos cámaras y el estado articular, y devuelve las siguientes 16 poses de la mano y ángulos de los dedos a 10 Hz. La política nunca ve la frase original. Es relevante para quienes investigan *imitation learning* con instrucciones tipadas y para evaluar pipelines de robótica en simulación antes de pasar a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de imitación (no se detalla tipo interno); lector de frases sobre encoder congelado all-MiniLM-L6-v2 |
| Parametros totales | 8,1 M (7,6 M política + 0,5 M lector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el lector procesa una frase por comando) |
| Tipos de cuantizacion | No disponible (`checkpoints` en `.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`step_050000.pt`, `reader.pt`) |

## Arquitectura y entrenamiento

RIVET es un sistema de dos módulos. El **lector** (`reader/reader.pt`, 0,5 M) usa el encoder de frases congelado `sentence-transformers/all-MiniLM-L6-v2` y produce un comando estructurado del tipo `sort nut right_bin`, o bien rechaza la instrucción cuando no reconoce objeto o acción. El **policy** (`all_images/checkpoints/step_050000.pt`, 7,6 M) incluye además dos redes localizadoras, una por cámara, que ubican el objeto nombrado en las imágenes. El policy devuelve `16` poses de la mano y ángulos de dedos por paso a `10` Hz.

El entrenamiento es por **imitación**: un controlador clásico que lee las poses exactas de los objetos del simulador resolvió 600 comandos, y la política aprendió de esas grabaciones (disponibles en `lumicero/rivet-demonstrations`). Las poses de objeto grabadas se usaron como etiquetas para las redes localizadoras, pero no son entrada de la política. Las frases de entrenamiento del lector se redactaron con ayuda de un agente de programación de IA. No hay datos de RLHF ni DPO.

## Capacidades

- Ejecución de comandos manipulativos en simulación MuJoCo: *fetch* (recoger), *sort* (clasificar en contenedor) y *tidy* (recoger).
- Reconocimiento de 10 clases de objetos; objetos nuevos se deben presentar con el nombre del objeto conocido más cercano.
- Lectura de instrucciones en inglés tipadas y rechazo explícito de instrucciones no comandadas.
- Control de brazo de 7 articulaciones con mano de 3 dedos, salida a 10 Hz en tramos de 16 poses.
- Localización visual del objeto nombrado mediante dos redes dedicadas (una por cámara).
- Robustez verificada a pares de frases que difieren en una sola palabra.
- No dispone de tool calling, agentes multi-paso, visión general, audio ni modos de razonamiento explícitos.

## Casos de uso

- **Investigación en imitation learning con instrucciones tipadas**: usar el dataset `rivet-demonstrations` y los checkpoints como referencia para comparar políticas entrenadas con controlador clásico frente a políticas condicionadas por texto.
- **Evaluación de lectores de comandos**: medir aciertos y rechazos del módulo `reader.pt` sobre frases propias antes de integrarlo en otros pipelines de lenguaje-a-comando.
- **Prototipado de pipelines robóticos en simulación**: integrar la política en MuJoCo para validar el flujo `frase -> comando -> pose` y depurar el mapeo antes de transferir ideas a un robot real.
- **Benchmark de generalización a objetos desconocidos**: reproducir el protocolo del autor (objeto nuevo ofrecido con nombre del más cercano) para evaluar localizadores y políticas ante clases no vistas.
- **Estudios de robustez lingüística**: usar los conjuntos de pares de frases que difieren en una palabra para cuantificar cuánto afecta un único token a la ejecución motora.
- **Demostración docente de control instruccional**: el script `scripts/demo_instruction.py` abre una ventana y lee frases del terminal; funciona en CPU y sirve para explicar la cadena lector-política en clase.
- **Análisis de estabilidad de movimiento**: emplear las métricas de *joint jerk* (192-209 rad/s³ frente a 72-75 rad/s³ del controlador) para estudiar suavidad de trayectorias imitadas.

## Benchmarks y rendimiento

Resultados de política (100 escenas nuevas por tarea, prueba única):

| Tarea | Policy | Goal | Rango 95% | Controller | Tiempo por objeto (policy / ctrl) | Joint jerk (policy / ctrl, rad/s³) |
|---|---|---|---|---|---|---|
| Fetch | 99/100 | 90% | 95-100% | 100/100 | 8,4 / 9,8 s | 192 / 74 |
| Sort | 95/100 | 80% | 89-98% | 100/100 | 10,0 / 10,4 s | 191 / 75 |
| Tidy | 72/100 | 70% | 63-80% | 100/100 | 10,5 / 10,3 s | 209 / 72 |

Lector (versión publicada = test 3). En negrita, límite incumplido según el autor:

| Métrica | Test 1 (Gemini) | Test 2 (Claude Opus 5.5) | Test 3 (ChatGPT) | Límite |
|---|---|---|---|---|
| Frases de otra IA: comandos leídos correctamente | 38/40 | **79/100** | 100/100 | 95% |
| Frases de otra IA: rechazadas como corresponde | **8/10** | 38/40 | **35/40** | 90% |
| Nuevas formulaciones propias correctas (media) | **84,5%** | 95,6% | 95,6% | 95% |
| Pares que difieren en una palabra, ambos correctos | **58/62** | **58/62** | 59/62 | 95% |
| Fetch resuelto, por frase / por etiqueta | 90 / 100 | **72 / 98** | 98 / 98 | 90 |
| Sort resuelto, por frase / por etiqueta | 94 / 94 | **78 / 94** | 95 / 95 | 80 |
| Tidy resuelto, por frase / por etiqueta | 88 / 89 | **72 / 78** | 79 / 82 | 70, y máximo 5 por debajo de la etiqueta |
| Escenas con comando distinto al pretendido (fetch / sort) | 5 / 0 | **6 / 0** | 0 / 0 | 5 cada uno |

Generalización a objetos nuevos:

| Objeto nuevo | Se indica a la política | Policy | Encontrado | Controller | Policy, objeto conocido |
|---|---|---|---|---|---|
| Rotulador | screwdriver | **0/50** | 0 | 50/50 | 47/50 |
| Rodamiento | nut | **48/50** | 48 | 50/50 | 50/50 |
| Placa de sensor | pcb | **0/50** | 0 | 50/50 | 50/50 |

## Requisitos de hardware

- **VRAM estimada**: no disponible como cifra publicada; con 8,1 M de parámetros totales el modelo cabe holgadamente en cualquier GPU de consumo (incluso por debajo de 1 GB de memoria en fp32).
- **GPU recomendadas**: no se especifican. El autor indica que una CPU basta para ejecutar el demo en MuJoCo.
- **Cabe en GPU de consumo**: sí, en cualquier tarjeta actual; no es un caso de uso que justifique GPU dedicada.
- **Opciones de despliegue**: no hay integración con vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El despliegue es vía el repositorio `luminolous/RIVET`: `pip install -e ".[plot,train,language]"` y `scripts/demo_instruction.py`.
- **Latencia y throughput**: la política emite 16 poses por paso a 10 Hz; no se publican latencias ni throughput de medición en el repositorio.
- **Dependencias externas**: el lector requiere descargar `sentence-transformers/all-MiniLM-L6-v2` con `scripts/download_weights.py`.

## Comparativa con modelos similares

No disponible. El autor no publica comparaciones con otros sistemas comparables en la información proporcionada.

## Limitaciones y advertencias

- **Uso exclusivamente en simulación**: el autor advierte explícitamente de que no se deben usar estos pesos para pilotar un robot real.
- **Fallo en tidy**: aproximadamente una de cada cinco escenas de tidy falla; en la mayoría el objeto vuelca o el robot toca algo que no debe.
- **Reconocimiento de objetos limitado**: la política reconoce 10 clases; con objetos nuevos ofrecidos bajo el nombre más cercano, dos de los tres probados (rotulador, placa de sensor) obtuvieron 0/50.
- **Lector de comandos restrictivo**: exige objetos nombrados; peticiones como "something to pour my water into" se rechazan a menudo.
- **Inglés únicamente** y un comando por vez.
- **Entorno simplificado**: objetos rígidos y simplificados, iluminación constante, sensores articulares ideales. La transferencia fuera de esas condiciones no está validada.
- **Calidad del lector**: en el test 3 falla el límite de rechazo correcto (35/40 frente al 90% requerido).
- **Idioma del dataset de entrenamiento del lector**: las frases se redactaron con ayuda de un agente de IA; la autoría de frases de test también es de otras IA, no de usuarios humanos.
- **Licencia**: Apache 2.0 permite uso comercial; el autor no impone restricciones adicionales en la model card, pero tampoco certifica idoneidad para producción real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lumicero/rivet
- Dataset de demostraciones: https://huggingface.co/datasets/lumicero/rivet-demonstrations
- Repositorio de código: https://github.com/luminolous/RIVET
- Página de resultados: https://github.com/luminolous/RIVET/blob/main/docs/results.md
- Encoder de frases requerido: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Vídeo demo (citado en la model card): `rivet_demo.mp4`
