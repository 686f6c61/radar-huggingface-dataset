# ajzride/openpilot-mixed-models

## Resumen

`ajzride/openpilot-mixed-models` es un modelo de conduccion autonoma experimental en formato ONNX que combina dos modelos publicados por comma.ai: la salida de direccion (steering) de Fairy Tale 2 y las salidas de acelerador y freno (gas/brake) de Mountain Dew v3. El autor, ajzride, no reentrena nada: construye el modelo hibrido mediante un script (`combine.py`) que sustituye unicamente el tensor `action` del modelo Mountain Dew v3, manteniendo intactas el resto de salidas (plan, carriles, leads, desire, estado oculto).

El resultado es un unico archivo ONNX de 1,52 GB (repositorio de 2,9 GB) pensado para ejecutarse en una NVIDIA Jetson con JetLink, no en un dispositivo comma, que usa modelos tinygrad compilados. La relevancia es acotada pero interesante para la comunidad de openpilot: demuestra que es posible ensamblar comportamientos laterales y longitudinales de modelos distintos sin reentrenamiento, a costa de duplicar el coste computacional por fotograma.

Al ser un modelo de conduccion y no un LLM, no tiene parametros de lenguaje, contexto ni capacidades conversacionales; las secciones habituales de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion (vision trunk + planificador) en ONNX; mezcla de dos modelos de comma.ai |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de conduccion por fotograma, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX de 1,52 GB) |
| Idiomas soportados | no disponible (modelo de percepcion y control, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`mix_ft2lat_mdv3long.onnx`) |

## Arquitectura y entrenamiento

El modelo no se entrena: se ensambla a partir de dos modelos MIT de comma.ai. `combine.py` parte de Mountain Dew v3 y modifica solo su salida `action`, que openpilot interpreta como `[lateral accel, longitudinal accel, lateral log-std, longitudinal log-std]`. Los dos valores laterales provienen de Fairy Tale 2 y los dos longitudinales de Mountain Dew v3. Todas las demas salidas (plan, lanes, leads, desire, hidden state) son las de Mountain Dew v3 sin cambios.

Como Fairy Tale 2 tiene su propio vision trunk, ambos modelos se ejecutan completos en cada fotograma: comparten la imagen de camara y las colas de desire, pero Fairy Tale 2 mantiene su propia cola de features. Esto anade un par de estado recurrente extra (`state_ft2feat_q` → `next_state_ft2feat_q`) que JetLink soporta de forma nativa; otros runners deben implementar el mismo manejo de pares `state_X`/`next_state_X`.

Checkpoints de origen registrados en los metadatos `model_checkpoint`:

| Modelo | Checkpoint |
|---|---|
| Mountain Dew v3 | `f22e06e5-3b3f-48d2-a6b9-2f32dc20e707/56320/1365126a-e71e-4778-be00-8ab92dc82c09/12864` |
| Fairy Tale 2 | `df14f53f-d5ef-4f25-9a4c-28bae25c1268/56320/2e54b310-8aec-4921-940d-050e97d73506/24576` |

## Capacidades

- Control lateral (steering) heredado exactamente de Fairy Tale 2.
- Control longitudinal (acelerador y freno) heredado exactamente de Mountain Dew v3.
- Salidas de planificacion, carriles, leads, desire y estado oculto tomadas de Mountain Dew v3.
- Ejecucion en tiempo real sobre NVIDIA Jetson mediante JetLink, con estado recurrente entre fotogramas.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigacion comparativa de politicas de conduccion: permite aislar el efecto de la direccion de Fairy Tale 2 frente a la de Mountain Dew v3 manteniendo el control longitudinal constante, util para estudiar diferencias en curvas o tiempos de reaccion.
- Pruebas en banco offline con ONNX Runtime: el autor valido el modelo fotograma a fotograma sobre dos segmentos de un minuto (2.400 fotogramas) con estado recurrente, verificando diferencias cero respecto a los modelos originales en sus respectivas salidas.
- Experimentacion en vehiculo propio con JetLink: el modelo se importa con `sudo jetlink models import` y se selecciona en la pagina de JetLink, pensado para usuarios avanzados con una Jetson y capacidad de tomar el control manual.
- Analisis de latencia y presupuesto de computo: al ejecutar dos modelos completos por fotograma, sirve para medir el coste de duplicar el vision trunk y evaluar si un hardware concreto cumple el umbral de P99 ≤ 40 ms.
- Desarrollo de runners alternativos a JetLink: el par de estado recurrente extra (`state_ft2feat_q`) lo convierte en un caso de prueba para validar que un runner gestiona correctamente pares `state_X`/`next_state_X`.
- Reproduccion y auditoria del ensamblaje: con `combine.py` y los ONNX originales de comma.ai se puede reconstruir el modelo y verificar hashes y metadatos de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validacion cualitativa y offline:

| Prueba | Resultado |
|---|---|
| Offline, 2 segmentos de 1 minuto (2.400 fotogramas) | Steering identico a Fairy Tale 2 y resto de salidas identicas a Mountain Dew v3 (diferencia 0) |
| Curvas en ese log | Fairy Tale 2 pidio ~9 % menos aceleracion lateral que Mountain Dew v3 y giro ~0,2 s mas tarde |
| En carretera | Un Ford truck, ~20 millas de autopista y ciudad, controlando correctamente |
| Umbral de viabilidad | P99 ≈ 40 ms o menos, sin fotogramas por encima de 50 ms |

## Requisitos de hardware

- VRAM/memoria: el archivo ONNX ocupa 1,52 GB; el repositorio completo, 2,9 GB. Al ejecutar dos modelos completos por fotograma, la memoria de trabajo y el coste de inferencia son aproximadamente el doble que con un solo modelo.
- GPU recomendadas: NVIDIA Jetson con JetLink, plataforma para la que esta disenado el archivo. No se especifican modelos concretos de Jetson.
- GPU de consumo: no hay datos sobre compatibilidad con RTX 4090 u otras GPU de consumo; el modelo esta orientado a Jetson.
- Dispositivo comma: no puede cargarlo directamente, porque el hardware comma ejecuta modelos tinygrad compilados y este archivo no esta en su lista de modelos.
- Despliegue: JetLink (importacion con `sudo jetlink models import`, reinicio del servidor y opcion Prepare it). Para pruebas offline, ONNX Runtime con estado recurrente.
- Latencia: el autor exige ejecutar el benchmark de JetLink antes de conducir; solo recomienda usarlo si P99 es de unos 40 ms o menos y ningun fotograma supera 50 ms.

## Comparativa con modelos similares

| Modelo | Origen | Salidas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| openpilot-mixed-models | ajzride (mezcla de modelos comma.ai) | Steering de Fairy Tale 2 + gas/brake de Mountain Dew v3 | ONNX | MIT | Ejecuta dos modelos por fotograma; requiere JetLink |
| Fairy Tale 2 | comma.ai | Modelo completo de conduccion | tinygrad/ONNX (segun distribucion) | MIT | Fuente del control lateral |
| Mountain Dew v3 | comma.ai | Modelo completo de conduccion | tinygrad/ONNX (segun distribucion) | MIT | Fuente del control longitudinal y del resto de salidas |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental que controla direccion, acelerador y freno de un coche real; el autor recomienda estar listo para tomar el control y usarlo bajo propia responsabilidad.
- Validacion muy limitada: dos segmentos offline de un minuto y unas 20 millas en un unico Ford truck. Se desconoce el comportamiento en otros vehiculos, condiciones meteorologicas o versiones de openpilot.
- La observacion de ~9 % menos aceleracion lateral y ~0,2 s de retraso en curvas proviene de un segmento corto y un solo vehiculo, por lo que no es generalizable.
- Coste computacional duplicado: dos modelos completos por fotograma; sin un P99 ≤ 40 ms y ningun fotograma > 50 ms no debe usarse en carretera.
- Requiere un runner que gestione el par de estado recurrente adicional `state_ft2feat_q`/`next_state_ft2feat_q`; otros runners distintos de JetLink pueden fallar si no lo implementan.
- No es cargable en dispositivos comma; solo en Jetson con JetLink.
- Licencia MIT: permite uso comercial, pero la responsabilidad por seguridad recae en quien lo despliega.
- Sin datos de sesgos, idiomas ni cuantizaciones porque no es un modelo linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/ajzride/openpilot-mixed-models
- Modelos de conduccion de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
- PR de openpilot con Fairy Tale 2: https://github.com/commaai/openpilot/pull/39490
