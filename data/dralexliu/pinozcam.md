# DrAlexLiu/PiNozCam

## Resumen

PiNozCam es un conjunto de modelos de detección de objetos precompilados y precuantizados, publicados por DrAlexLiu como artefactos de compilación para el plugin OctoPrint-PiNozCam, un detector de fallos en impresión 3D que monitoriza la cámara del extrusor. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un detector de visión por computador empaquetado en múltiples formatos de runtime (ExecuTorch, RKNN, NBG, hbdk, CoreML) para ejecutarse en CPU, GPU y NPU de placas embebidas de bajo consumo.

El repositorio no está pensado para instalación directa por parte del usuario final. Cada archivo es una entrada de build que el pipeline de release del plugin descarga fijándose por SHA de commit; el plugin distribuye después cada modelo dentro de un Wheel de runtime específico de plataforma. El tamaño total del repositorio es de 0,4 GB y la licencia es AGPL-3.0, coherente con la del plugin.

La relevancia actual reside en su enfoque de despliegue en el borde: un único contrato de entrada y salida (640x384 RGB, normalización dentro del grafo, salida de 10 tensores) implementado sobre nueve formatos de acelerador distintos, con cuantización int8 y verificaciones de integridad por commit y digest. Es un caso práctico de ingeniería de distribución de modelos para hardware heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional de detección de objetos (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x384 RGB) |
| Tipos de cuantizacion | int8 en todos los artefactos publicados |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ExecuTorch `.pte` (CPU, GPU, CoreML), RKNN `.rknn`, NBG `.nb`, hbdk `.bin` |
| Tarea | object-detection |
| Entrada | 640x384 RGB, valores 0-255, normalización interna al grafo |
| Salida | 10 tensores decodificados por el plugin en cajas, puntuaciones y fracción de severidad |
| Preprocesado obligatorio | redimensionado con BICUBIC por defecto de Pillow, ajuste con relleno negro (sin estiramiento) |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 236 |
| Likes | 0 |
| Fecha de creación | 2026-08-16 |
| Última actualización | 2026-11-29 |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, bloques, mecanismo de detección ni función de pérdida). Lo que sí se especifica es el contrato de inferencia: entrada de imagen RGB de 640x384 con normalización integrada en el grafo, de modo que el llamador solo debe redimensionar; el fotograma se escala para encajar y se rellena con negro, nunca se estira, y el rectángulo de contenido se pasa junto a la imagen para que la severidad se mida sobre el contenido real de la cámara y no sobre el relleno.

El preprocesado es parte crítica del modelo: el redimensionado debe usar BICUBIC por defecto de Pillow, que es el empleado en todas las imágenes de calibración y en todas las cifras de precisión publicadas. OpenCV con `INTER_CUBIC` introduce 3,2 veces el error total de cuantización int8 del modelo y puede invertir una alarma, porque Pillow aplica antialiasing al reducir y OpenCV no, y los coeficientes bicúbicos difieren (-0,5 frente a -0,75).

La cuantización es int8 en todos los destinos. Los dos artefactos `constrained` para CPU Arm sin instrucción de producto punto (Cortex-A53, A72) emplean un operador Winograd F(4,3) int8 personalizado compilado en el demonio PiNozCam, y requieren el runtime 1.1.2 o superior; un runtime ExecuTorch estándar los rechaza al cargar por operador ausente. Sus detecciones son idénticas byte a byte a las de `cpu/nozcam-cpu.pte`; solo son más rápidos en núcleos sin `SDOT`, donde la ruta int8 de XNNPACK es más lenta. Los archivos CPU son portables y bit-idénticos entre arquitecturas, porque la inferencia int8 es aritmética entera sin reasociación en coma flotante.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre si hubo ajuste fino con RLHF o DPO (no aplicable en un detector visual).

## Capacidades

- Detección de fallos de impresión 3D a partir de la cámara del extrusor, con salida de cajas, puntuaciones y una fracción de severidad.
- Inferencia int8 sobre CPU (armhf, aarch64, x86-64, macOS arm64), GPU Vulkan (aarch64, x86-64), NPU Rockchip (RK3566, RK3576, RK3588), NPU Allwinner con VeriSilicon VIP (A733 con VIPLite v2.0 y T527 con VIPLite v1.13), BPU de D-Robotics RDK X5 (bayes-e) y Apple Neural Engine vía CoreML.
- Contrato de entrada y salida idéntico en todos los destinos, con posprocesado compartido en el plugin.
- Preprocesado con ajuste y relleno que preserva la relación de aspecto y permite medir severidad contra el contenido de la cámara.
- Verificación de integridad mediante SHA de commit resuelto (cabecera `x-repo-commit`) y digest de archivo (`SHA256SUMS`).
- Versionado por commit con nombres de archivo inmutables, lo que permite actualizar un destino sin afectar a los demás y revertir de forma content-addressed.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Detección de fallos en impresión 3D con OctoPrint: el plugin ejecuta el modelo sobre los fotogramas de la cámara del extrusor y decodifica las 10 salidas en cajas y fracción de severidad para disparar alarmas o pausar la impresión.
- Despliegue en placas Rockchip RK3566/RK3576/RK3588: se usa el `.rknn` correspondiente para aprovechar la NPU integrada y liberar la CPU del host de impresión.
- Despliegue en Allwinner A733 o T527: se selecciona el `.nb` con la versión mayor de VIPLite adecuada (v2.0 o v1.13), ya que los dos archivos no son intercambiables aunque compartan IP VeriSilicon VIP.
- Despliegue en D-Robotics RDK X5: se emplea `nozcam-x5.bin` sobre la BPU bayes-e para inferencia int8 en placa dedicada.
- Aceleración en Apple Silicon: `nozcam-coreml.pte` ejecuta el payload `.mlpackage` en el Neural Engine en macOS arm64, útil para estaciones de monitorización basadas en Mac.
- Hosts sin acelerador dedicado: `cpu/nozcam-cpu.pte` cubre armhf, aarch64, x86-64 y macOS arm64 con resultados bit-idénticos entre arquitecturas, lo que simplifica la validación.
- Equipos Arm de bajos recursos: las variantes `constrained` y `constrained-lowmem` cubren Cortex-A53/A72 con 1 GB o más de RAM y con menos de 768 MiB respectivamente, usando Winograd int8 para compensar la ausencia de `SDOT`.
- Integración en pipelines de release: el repositorio actúa como fuente de artefactos fijados por SHA de commit, lo que permite builds reproducibles y auditoría de contenido.

## Benchmarks y rendimiento

La model card solo publica precisión frente al modelo fp32 sobre el conjunto de calibración del proyecto (34 fotogramas, todos en 16:9), con el mismo preprocesado de ajuste y relleno, emparejando cajas por vecino más cercano y promediando la desviación sobre todas las cajas.

| Archivo | Desviación absoluta media de puntuación | Acuerdo en número de cajas |
|---|---:|---:|
| `npu/nozcam-t527.nb` | 0,0222 | 34/34 |
| `npu/nozcam-coreml.pte` | 0,0078 | 26/34 |

El propio autor advierte que ese conjunto es a la vez calibración y evaluación, y que todos los fotogramas son 16:9: puede detectar una regresión, pero no confirmar precisión en escenas no vistas ni en otras relaciones de aspecto. Las cifras de los demás destinos se publican con el plugin, no en este repositorio, porque se midieron en su hardware correspondiente. No hay datos publicados de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es int8 y está pensado para memoria unificada o NPU. El repositorio completo ocupa 0,4 GB, pero cada artefacto individual es una fracción de ese tamaño (no se publica el tamaño por archivo).
- CPU: cualquier armhf, aarch64, x86-64 o macOS arm64 con `cpu/nozcam-cpu.pte`. Para Cortex-A53/A72 sin `SDOT`, usar las variantes `constrained` (1 GB de RAM o más) o `constrained-lowmem` (menos de 768 MiB).
- GPU: Vulkan en aarch64 o x86-64 con `gpu/nozcam-gpu.pte`.
- NPU: Rockchip RK3566, RK3576 y RK3588; Allwinner A733 (VIPLite v2.0) y T527 (VIPLite v1.13); D-Robotics RDK X5 (BPU bayes-e); Apple Neural Engine en macOS arm64.
- GPU de escritorio tipo A100, H100 o RTX 4090: no aplica; no hay artefactos CUDA ni se documenta soporte para estas tarjetas.
- Opciones de despliegue: runtime ExecuTorch (CPU, GPU y CoreML), runtime RKNN de Rockchip, VIPLite de VeriSilicon, toolchain hbdk de D-Robotics y el demonio PiNozCam 1.1.2 o superior para los artefactos `constrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se publican parámetros, contexto ni métricas de rendimiento que permitan una comparación cuantitativa con otros detectores de fallos de impresión 3D o detectores de objetos para el borde.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PiNozCam | no disponible | no aplica | AGPL-3.0 | Hugging Face, artefactos por commit |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada modelo NPU está atado a un chip concreto: todo `.rknn` y `.nb` lleva un identificador de hardware y es rechazado al cargar por cualquier otro destino. Los dos archivos de Allwinner apuntan además a versiones mayores de runtime incompatibles entre sí.
- `nozcam-coreml.pte` es un archivo ExecuTorch pero su carga útil es un `.mlpackage` de CoreML, por lo que solo puede cargarse en silicio Apple. Solo los archivos CPU son portables.
- Los artefactos `constrained` exigen el runtime PiNozCam 1.1.2 o superior por su operador Winograd F(4,3) int8 personalizado; un runtime ExecuTorch estándar los rechaza.
- El redimensionado debe ser BICUBIC de Pillow: usar OpenCV `INTER_CUBIC` introduce 3,2 veces el error de cuantización int8 y puede invertir una alarma.
- El conjunto de evaluación es el mismo que el de calibración y solo contiene fotogramas 16:9; no hay evidencia publicada de precisión en escenas no vistas ni en otras relaciones de aspecto.
- No se publican métricas de latencia ni throughput por destino, lo que dificulta dimensionar el hardware.
- No se detalla el conjunto de entrenamiento ni la topología de la red, lo que limita la evaluación independiente de sesgos y de riesgo de falsos positivos o negativos.
- El repositorio no debe someterse a `super_squash_history`, borrarse, recibir force-push sobre `main` ni mover tags: cada build fija un SHA de commit y estas operaciones romperían todos los builds fijados a la vez, incluidas versiones ya publicadas.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el software que integre el modelo y se distribuya en red; debe revisarse antes de un uso comercial propietario.
- Los nombres de archivo son inmutables: una red genuinamente distinta (no una recalibración, sino con formas de entrada o salida diferentes) debe ir en un directorio nuevo, no en un commit nuevo sobre los mismos nombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrAlexLiu/PiNozCam
- Repositorio del plugin OctoPrint-PiNozCam: https://github.com/DrAlexLiu/OctoPrint-PiNozCAM
- Patrón de descarga fijada por commit: https://huggingface.co/DrAlexLiu/PiNozCam/resolve/<commit-sha>/npu/nozcam-t527.nb
- Referencia de cambios por versión: `CHANGELOG.md` del repositorio (ruta no disponible como URL directa)
- Sumas de verificación: `SHA256SUMS` del repositorio (ruta no disponible como URL directa)
