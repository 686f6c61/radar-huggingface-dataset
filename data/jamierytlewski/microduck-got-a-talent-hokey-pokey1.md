# jamierytlewski/microduck-got-a-talent-hokey-pokey1

## Resumen

`microduck-got-a-talent-hokey-pokey1` es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. El modelo publica un export ONNX (`policy.onnx`) más un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, pensado para cargarse directamente en un slot de política del daemon `robotctl` del robot.

La política es "perpetua": no tiene condición de parada propia y se ejecuta de forma continua a 50 Hz, con una observación de 61 dimensiones y 14 acciones de salida. Se entrenó en el framework `mjlab` (tarea `Mjlab-GotATalent-MicroDuck`) con 4096 entornos paralelos, 1500 iteraciones máximas y semilla 1, en una ejecución iniciada el 27 de diciembre de 2026.

Su relevancia es acotada pero concreta: es una muestra de entrenamiento por refuerzo reproducible en simulación y desplegable directamente sobre hardware robótico real con una única orden de línea de comandos, lo que la hace útil como referencia metodológica dentro del ecosistema microduck.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de refuerzo exportada a ONNX (formato de red neuronal no especificado; normalizador de observaciones embebido en el ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control reactiva, 61-D de observación → 14 acciones) |
| Tipos de cuantización | no disponible (el artefacto publicado es ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

El modelo no es un modelo de lenguaje ni un transformer con contexto: es una política de control entrenada con aprendizaje por refuerzo. La observación tiene 61 dimensiones, la salida 14 acciones y se ejecuta a 50 Hz en bucle perpetuo hasta que el operador la descargue. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto ("raw observations"). La topología interna de la red no se detalla en la model card.

El entrenamiento se realizó con `mjlab` (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-GotATalent-MicroDuck` del repositorio `jamierytlewski/microduck-challenges`, commit `f4cc524f9`, checkpoint 0, semilla 1, con 4096 entornos y 1500 iteraciones máximas, registrando con TensorBoard bajo el nombre de ejecución `hokey-pokey1`. El autor advierte explícitamente de que el entrenamiento por refuerzo en GPU no es reproducible a nivel de bit entre máquinas: repetir el mismo comando y semilla produce una política comparable, no idéntica.

## Capacidades

- Control motriz de gait reactivo a 50 Hz para el cuadrúpedo microduck, con 61 señales de observación como entrada y 14 acciones como salida.
- Ejecución perpetua sin condición de parada interna: permanece activa hasta que el operador la descarga del slot.
- Despliegue directo en hardware real mediante `robotctl policy load`.
- Normalización de observaciones incluida en el grafo ONNX, lo que elimina preprocesado externo en el cliente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.
- Metadatos de trazabilidad completos (task_id, commit, seed, checkpoint) y comando de reproducción documentado.

## Casos de uso

- Experimentación en robots microduck reales: cargar la política con `sudo robotctl policy load <slot> jamierytlewski/microduck-got-a-talent-hokey-pokey1` y observar la marcha resultante en el robot físico, sin integración adicional al venir el normalizador embebido en el ONNX.
- Referencia para pipelines de entrenamiento con mjlab: reutilizar el comando documentado (`uv run train Mjlab-GotATalent-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 1500 --agent.seed 1`) como plantilla para lanzar nuevas políticas de microduck con el mismo entorno de dependencias fijado por `uv.lock`.
- Investigación en políticas perpetuas de locomoción: el ejemplo sirve para estudiar comportamientos de marcha sin terminación por episodio, comparando entre semillas y checkpoints qué resulta "comparable" frente a idéntico.
- Aplicaciones docentes y de demostración: despliegue de una política de RL en un robot de bajo coste con una sola orden y trazabilidad de extremo a extremo, útil para presentar el ciclo simulación→hardware.
- Evaluación de compatibilidad de manifest: usar el `manifest.json` de esquema 2 como caso de prueba para validar el parser del daemon `robotctl` en versiones futuras del firmware.
- Base para experimentos de destilación o de control híbrido: al ser un ONNX pequeño (repo de 0,0 GB), puede ejecutarse en la propia computadora del robot o en un plano intermedio para medir latencia de inferencia a 50 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasas de éxito, ni comparaciones cuantitativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el repositorio ocupa 0,0 GB y la política tiene 61 entradas y 14 salidas, por lo que la inferencia ONNX cabe en memoria de CPU o de cualquier acelerador de gama baja. No se documenta tamaño exacto del grafo.
- GPU recomendadas: no aplica para inferencia (ejecución ONNX sobre la computadora del robot). Para el reentrenamiento, el autor indica 4096 entornos paralelos y 1500 iteraciones en GPU de aprendizaje por refuerzo, sin especificar modelo de GPU.
- Caber en GPU consumer: sí en inferencia; para entrenamiento no se dispone de datos de VRAM pico por GPU concreta.
- Opciones de despliegue: runtime `microduck` / `robotctl` (carga en slot de política), ejecución directa de `policy.onnx` con ONNX Runtime. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que son irrelevantes para este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; el ciclo de control especificado es de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Obs → acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jamierytlewski/microduck-got-a-talent-hokey-pokey1` | Política RL (ONNX) para microduck | 61 → 14 | 50 Hz | no disponible | Hugging Face |
| Políticas ofrecidas en la documentación del microduck de Pollen Robotics | no disponible en la información | no disponible | no disponible | no disponible | repositorio de daemon / microduck |
| Otras políticas en `jamierytlewski/microduck-challenges` | Políticas RL bajo el mismo framework mjlab | no disponible | no disponible | no disponible | GitHub |

La información disponible no permite una comparación cuantitativa con alternativas concretas; los campos marcados como no disponibles requieren verificar el repositorio de microduck de Pollen Robotics y el repositorio de retos del autor.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial libre; hay que consultar al autor antes de producción.
- Rendimiento no validado en la model card: no hay métricas de éxito, estabilidad de marcha ni pruebas documentadas en hardware físico.
- No determinista a nivel de bit: reentrenar con el mismo seed produce una política "comparable", no idéntica, lo que impide auditar pesos exactos de otros entrenamientos.
- La model card incluye una nota informal del autor ("trying it with more. I'm not quite sure what this") que sugiere un experimento en exploración (checkpoint 0) y no un artefacto final.
- Comportamiento perpetuo: la política no tiene señal de parada interna; un error en el operador o un fallo de comunicación puede mantener la marcha activa. La carga exige `sudo`, con el riesgo asociado.
- El autor no documenta sesgos ni límites de idioma, al no aplicarse al tipo de modelo; cualquier consideración de sesgo físico se limita al dominio de locomoción simulado, sin datos sobre robustez ante terrenos, cargas o variaciones de fricción.
- No hay información sobre generalización fuera del entorno de entrenamiento en mjlab ni sobre condiciones de sim-a-real.

## Enlaces

- Hugging Face: https://huggingface.co/jamierytlewski/microduck-got-a-talent-hokey-pokey1
- Repositorio del microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: https://github.com/jamierytlewski/microduck-challenges (commit `f4cc524f9`, rama `main`)
- Referencia del esquema del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa en la información disponible)
