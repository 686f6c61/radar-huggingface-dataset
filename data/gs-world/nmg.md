# GS-World/nmg

## Resumen

NMG (Neural Motion Generator) es una política neuronal de planificación de movimiento para brazos robóticos publicada por GS-World en Hugging Face bajo licencia Apache 2.0. El modelo genera comandos articulares a un intervalo de política de 50 ms (frecuencia nominal de 20 Hz) y se distribuye como un paquete (bundle) que combina un manifiesto `manifest.json` con exportaciones del mismo modelo en formato ONNX (`policy.onnx`) y PyTorch (`policy.pt2`).

La colección incluye variantes específicas por robot: Franka FR3 con pinza Robotiq 2F-140 (7 articulaciones de brazo), AgileX PiPER V100 con pinza paralela (6), Universal Robots UR5 (6) y Tianji Marvin, brazo izquierdo (7). Existen dos generaciones de exportaciones: v3 (los cuatro robots mencionados) y v2 (solo Franka y PiPER, copias sin modificaciones de `DexForceAI/neural_motion_generator` en el commit `e1b652e`).

Es relevante ahora por su integración directa con EmbodiChain (`embodichain.extensions.models.policy.nmg.ModelBundle`), su doble exportación ONNX/PyTorch 2.11 y ONNX Runtime 1.26, y su esquema de manifiesto físico versionado (NMG physical-input manifest schema, versión 1), que fija orden de articulaciones, límites, marco de referencia y offsets del TCP. No se publica información sobre arquitectura de red, número de parámetros ni datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política robótica; no se describe la red) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada = estado físico + transformadas) |
| Tipos de cuantización | No disponible (exportaciones ONNX y PyTorch en precisión de exportación, sin detalle) |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `policy.onnx` (ONNX), `policy.pt2` (PyTorch 2.11), acompañados de `manifest.json` |
| Intervalo de política | 50 ms (control_dt_s = 0,05 s) |
| Robots soportados (v3) | Franka FR3 + Robotiq 2F-140 (7), AgileX PiPER V100 (6), UR5 (6), Tianji Marvin brazo izquierdo (7) |
| Robots soportados (v2) | Franka FR3 + Robotiq 2F-140 (7), AgileX PiPER V100 (6) |
| Convención de cuaterniones | xyzw |
| Unidades | Velocidades articulares en rad/s; aceleraciones en rad/s² |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal (transformer, MLP, política difusión, etc.), el número de parámetros, el conjunto de datos de entrenamiento ni el procedimiento de optimización. Lo que sí se documenta es la interfaz de inferencia: el modelo recibe el estado físico del robot y transformadas, y emite comandos articulares cada 50 ms. Las entradas y salidas están normalizadas por el manifiesto (esquema de entrada física NMG, versión 1), que define orden de articulaciones, límites articulares, marco de referencia y offsets del TCP.

Las exportaciones v3 fueron verificadas con PyTorch 2.11 y ONNX Runtime 1.26, y los argumentos de ejemplo de PT2 se generaron a partir de tensores sintéticos derivados de la firma pública de entrada. Las seis copias v2 proceden de `DexForceAI/neural_motion_generator` (commit e1b652e). Para brazos emparejados, la documentación indica procesar cada brazo como una fila separada del lote con sus transformadas correspondientes; para ejecutar la política del brazo izquierdo de Tianji Marvin en ambos brazos se usa `TianjiMarvinCfg.left_arm_policy_bindings()` de EmbodiChain, que compensa el montaje del hombro derecho.

## Capacidades

- Generación de comandos articulares para brazos robóticos a intervalo de política de 50 ms.
- Políticas específicas por robot (7 articulaciones para Franka FR3 y Tianji Marvin; 6 para PiPER V100 y UR5).
- Soporte de control bimanual mediante batching por brazo con transformadas adecuadas.
- Doble exportación: inferencia vía ONNX Runtime o vía PyTorch (`policy.pt2`).
- Integración con EmbodiChain mediante `ModelBundle.load()`.
- Uso con commits fijos mediante el parámetro `revision=` de `snapshot_download`.
- No dispone de entrada de obstáculos: la política no percibe el entorno.
- No se declaran capacidades de lenguaje, visión, tool calling ni agentes.

## Casos de uso

- **Manipulación en laboratorio con Franka FR3**: uso de la variante `v3/franka` (o `v2/franka`) para generar comandos de 7 articulaciones a 20 Hz en tareas de pick-and-place con Robotiq 2F-140, aplicando los límites y offsets del TCP definidos en `manifest.json`.
- **Brazos móviles/embebidos con AgileX PiPER**: la variante de 6 articulaciones `v3/piper` permite desplegar control a 50 ms en plataformas de bajo coste, exportando a ONNX para inferencia con ONNX Runtime.
- **Integración en robots UR5 industriales**: la variante `v3/ur5` (solo disponible en v3) encaja en celdas existentes con Universal Robots, cargando el bundle con `ModelBundle.load` y respetando la convención de cuaterniones xyzw.
- **Control bimanual en Tianji Marvin**: con `v3/tianji_left` y `TianjiMarvinCfg.left_arm_policy_bindings()` se ejecuta la política del brazo izquierdo en ambos brazos, procesando cada brazo como fila separada del lote.
- **Simulación y validación previa a hardware**: la model card recomienda validar holgura de colisión, seguimiento y límites articulares medidos en el entorno antes de desplegar; NMG sirve como generador de trayectorias en el simulador para comprobar tracking y límites.
- **Reproducibilidad en pipelines de CI**: fijando un `revision=` (commit hash) en `snapshot_download` se obtiene una instantánea estable del modelo y el manifiesto para pruebas de regresión de ciertos experimentos de planificación.
- **Prototipado con EmbodiChain**: el ejemplo de carga incluido en la model card permite iterar rápidamente mediante `joint_names` y `control_dt_s` expuestos por el bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las comprobaciones de planificación e inferencia no establecen el rendimiento en hardware real.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El tamaño del repositorio (0,1 GB) incluye todas las variantes (4 v3 + 6 archivos v2) en dos formatos cada una, lo que sugiere pesos ligeros por política, pero no hay cifras oficiales de memoria.
- **GPU recomendadas**: no disponible. Por su naturaleza (política de control a 20 Hz con tensores de estado) es esperable que pueda ejecutarse en CPU con ONNX Runtime, aunque no se proporcionan datos de latencia.
- **Compatibilidad con GPU de consumo**: no disponible explícitamente; la liberación en ONNX y PT2 sin requisitos declarados hace plausible la ejecución en dispositivos modestos, sin datos confirmados.
- **Opciones de despliegue**: ONNX Runtime 1.26 (verificado), PyTorch 2.11 y el framework EmbodiChain (`embodichain.extensions.models.policy.nmg.ModelBundle`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: intervalo de política de 50 ms (20 Hz); no se reportan mediciones de latencia de inferencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Robots / acción | Contexto / intervalo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NMG (GS-World) | Política de planificación de movimiento | 4 robots en v3, 2 en v2; 6-7 articulaciones; 50 ms | No disponible | Apache 2.0 | Hugging Face `GS-World/nmg`, repositorio GitHub `gs-world/nmg` |
| neural_motion_generator (DexForceAI) | Política de planificación de movimiento | Franka y PiPER (origen de los v2) | 50 ms (heredado en v2) | Apache 2.0 | Hugging Face `DexForceAI/neural_motion_generator`, commit e1b652e |
| Otros modelos de robótica tipo VLA/planificación | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparador documentado en la información disponible es el proyecto original de DexForceAI, del que proceden los archivos v2 sin modificaciones; las diferencias entre v2 y v3 no están detalladas más allá del esquema de manifiesto v1 y de la exclusión de trazas de exportación y rutas de origen en v3.

## Limitaciones y advertencias

- **Sin percepción del entorno**: la política no dispone de entrada de obstáculos; cualquier esquema de seguridad debe añadir comprobaciones de colisión externas.
- **Validación obligatoria en el entorno real**: la model card exige validar holgura de colisión, seguimiento y límites articulares medidos antes del uso; las pruebas de planificación e inferencia no garantizan el rendimiento en hardware.
- **Cumplimiento estricto del manifiesto**: hay que respetar el orden de articulaciones, los límites, el marco de referencia y los offsets del TCP; cuaterniones en orden xyzw, velocidades en rad/s y aceleraciones en rad/s².
- **Uso bimanual delicado**: para Tianji Marvin, la política del brazo izquierdo aplicada a ambos brazos requiere las transformadas adecuadas y `TianjiMarvinCfg.left_arm_policy_bindings()` para compensar el montaje del hombro derecho.
- **Información de entrenamiento ausente**: no se documentan datos, arquitectura, sesgos ni evaluación; no puede evaluarse robustez fuera de las condiciones de entrenamiento.
- **Versiones de runtime específicas**: las exportaciones v3 se validaron con PyTorch 2.11 y ONNX Runtime 1.26; otros runtimes pueden requerir verificación.
- **Reproducibilidad**: para pipelines que necesiten una instantánea fija se debe usar `revision=` con un commit hash.
- **Licencia**: Apache 2.0 permite uso comercial con obligación de atribución y conservación del aviso de licencia; los archivos v2 mantienen la licencia Apache 2.0 del repositorio origen.
- **Madurez del repositorio**: 0 descargas y 0 «likes» en el momento de la consulta, creado el 17 de diciembre de 2026 y actualizado el 22 de diciembre de 2026; no hay evidencia de despliegues en producción.
- **Idiomas**: la etiqueta de idiomas no está definida y el modelo no tiene capacidades lingüísticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GS-World/nmg
- Variante v3 Franka FR3: https://huggingface.co/GS-World/nmg/tree/main/v3/franka
- Variante v2 Franka FR3: https://huggingface.co/GS-World/nmg/tree/main/v2/franka
- Variante v3 PiPER: https://huggingface.co/GS-World/nmg/tree/main/v3/piper
- Variante v2 PiPER: https://huggingface.co/GS-World/nmg/tree/main/v2/piper
- Variante v3 UR5: https://huggingface.co/GS-World/nmg/tree/main/v3/ur5
- Variante v3 Tianji Marvin (brazo izquierdo): https://huggingface.co/GS-World/nmg/tree/main/v3/tianji_left
- Proyecto en GitHub: https://github.com/gs-world/nmg
- Repositorio origen de las copias v2 (DexForceAI): https://huggingface.co/DexForceAI/neural_motion_generator/tree/e1b652e6e17ac744961c2a4105a276f78af24727/v2
- Licencia Apache 2.0: https://huggingface.co/GS-World/nmg/blob/main/LICENSE
