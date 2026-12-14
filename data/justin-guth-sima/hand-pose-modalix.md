# justin-guth-sima/hand-pose-modalix

## Resumen

`hand-pose-modalix` es un paquete de modelos de estimación de pose de manos y cuerpo compilados específicamente para el acelerador MLA de la plataforma SiMa.ai Modalix DevKit. Lo publica el usuario `justin-guth-sima` bajo los tags `sima-ai`, `modalix`, `hand-pose` y `pose-estimation`, y su propósito es servir como artefactos de descarga para la demo de hand pose del DevKit: el script `./demo.py setup` los obtiene desde un commit fijado del repositorio y verifica integridad mediante manifiesto (tamaño y SHA-256).

El paquete agrupa cuatro artefactos comprimidos: dos variantes (BF16 e INT8) del modelo de landmarks de MediaPipe Hands, un detector de palma de MediaPipe Hands en BF16 y un modelo YOLO26n de pose corporal en INT8 (w8a8) orientado a detección de personas con 17 keypoints. Los tres modelos de mano se compilaron con el compilador de Model SDK 3.0.0 y operan sobre píxeles BGR en bruto, con la normalización plegada dentro del grafo; el modelo corporal se construyó con la receta de SiMa Model Browser y el Model Compiler 3.0.1.0, calibrado sobre 64 imágenes de COCO train2017.

Es relevante ahora porque ilustra el patrón de distribución de modelos para NPUs/aceleradores propietarios: artefactos precompilados y cuantizados listos para desplegar en hardware concreto, en lugar de pesos en safetensors o GGUF. No es un modelo de lenguaje ni un modelo generativo: es un conjunto de redes de visión para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de visión para estimación de pose (MediaPipe Hands: detector de palma + modelo de landmarks; YOLO26n pose para cuerpo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, sin contexto textual) |
| Tipos de cuantizacion | BF16 (detector de palma y landmarks), INT8 (landmarks, variante rápida), INT8 w8a8 (YOLO26n pose) |
| Idiomas soportados | no disponible (no aplica: modelos de visión) |
| Licencia | Mixta ("other"/"mixed"): Apache-2.0 (Google) para los modelos MediaPipe Hands; AGPL-3.0 (Ultralytics) para YOLO26n pose |
| Formato de pesos | Paquetes compilados `.tar.gz` con ficheros `_mpk` para el MLA de SiMa.ai Modalix |

## Arquitectura y entrenamiento

El paquete contiene dos familias de modelos. Por un lado, MediaPipe Hands en dos etapas: un detector de palma que localiza manos nuevas en la imagen y un modelo de landmarks que predice 21 keypoints por mano. Ambos se compilan para el MLA de Modalix con el compilador de Model SDK 3.0.0, reciben píxeles BGR en bruto (la normalización está integrada en el modelo) y devuelven las salidas en bruto de las cabezas, que la demo decodifica en el host.

Por otro lado, YOLO26n pose (COCO pose) se construyó con la receta del repositorio `sima-neat/models` (commit 8f6707cbc1a1, ruta `models/yolo26n_pose`) usando Model Compiler 3.0.1.0 y calibración con 64 imágenes de COCO train2017 con personas etiquetadas. Este modelo consume el frame NV12 ya decodificado; el preprocesado de Neat y la decodificación de pose de YOLO26 se ejecutan en el EV74. No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento original ni procesos de RLHF/DPO, ya que no son modelos de lenguaje.

## Capacidades

- Detección de palma de mano sobre imagen BGR en bruto (modelo BF16).
- Estimación de 21 keypoints por mano mediante el modelo de landmarks, en variante BF16 y en variante INT8 más rápida.
- Detección de personas con caja delimitadora y 17 keypoints por persona mediante YOLO26n pose en INT8 (w8a8).
- Inferencia sobre el acelerador MLA de SiMa.ai Modalix, con preprocesado y decodificación parcial descargados al EV74 y al host.
- Verificación de integridad de los artefactos mediante manifiesto (tamaño y SHA-256) en el flujo `./demo.py setup`.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modo de razonamiento: es un conjunto de modelos de visión puros.

## Casos de uso

- Demo de hand pose en el SiMa.ai Modalix DevKit: el paquete existe precisamente para alimentar `./demo.py setup`, que descarga los artefactos desde un commit fijado y valida tamaño y SHA-256 antes de ejecutar la demo. Es el uso principal y el único documentado por el autor.
- Seguimiento de manos en tiempo real en el borde: el detector de palma localiza manos nuevas y el modelo de landmarks calcula 21 keypoints por mano; la variante INT8 reduce la latencia cuando el presupuesto de cómputo del MLA es ajustado.
- Interacción persona-máquina sin contacto: los 21 keypoints por mano permiten construir gestos y controles por posición de dedos en aplicaciones de kiosco o paneles, ejecutando la inferencia localmente en el DevKit.
- Análisis de pose corporal en vídeo: YOLO26n pose entrega caja y 17 keypoints por persona sobre frames NV12, adecuado para conteo de personas, análisis de postura o monitorización en entornos con acelerador Modalix.
- Pipelines de visión combinados: usar el modelo corporal para localizar personas y el de manos para el detalle de keypoints de mano en la misma escena, aprovechando que ambos se ejecutan en el mismo acelerador y comparten el flujo de frame decodificado.
- Validación de despliegue en hardware propietario: los artefactos `_mpk` permiten probar el flujo completo de compilación (Model SDK 3.0.0 / Model Compiler 3.0.1.0), calibración y ejecución en MLA antes de integrar modelos propios en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP, PCK, error de keypoints) ni medidas de latencia o throughput para ninguna de las variantes.

## Requisitos de hardware

- Hardware objetivo: acelerador MLA de SiMa.ai Modalix DevKit; los artefactos `_mpk` están compilados para esa plataforma concreta y no son ejecutables en GPU o CPU genéricas.
- VRAM estimada para inferencia: no disponible; no se trata de un modelo desplegable en GPU convencional.
- GPU recomendadas: no aplica; el despliegue previsto es en el MLA de Modalix, con preprocesado y decodificación de YOLO26 en el EV74 y decodificación de cabezas de MediaPipe en el host.
- Cabe en consumer GPU: no, al estar compilado para un acelerador propietario.
- Opciones de despliegue: flujo de la demo del DevKit (`./demo.py setup`) con descarga desde commit fijado y verificación por manifiesto; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la variante INT8 de landmarks es "más rápida" que la BF16, sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hand-pose-modalix (este paquete) | MediaPipe Hands + YOLO26n pose compilados para MLA | 21 por mano; 17 por persona | BF16 e INT8 (w8a8) | Mixta: Apache-2.0 y AGPL-3.0 | Hugging Face, artefactos `_mpk` para Modalix |
| MediaPipe Hands original (Google) | Detector de palma + landmarks | 21 por mano | FP32/FP16 según runtime | Apache-2.0 | Disponible como librería/runtime de Google |
| YOLO26n pose original (Ultralytics) | Detector de pose corporal | 17 por persona | FP32/FP16/INT8 según exportación | AGPL-3.0 | Disponible vía Ultralytics |
| Otras soluciones de hand pose en el borde | Varían | Varían | Varían | Varían | no disponible |

La diferencia clave frente a los modelos originales es el formato: este repositorio no distribuye pesos entrenables, sino paquetes compilados y calibrados para el MLA de Modalix, con verificación de integridad por manifiesto. No se dispone de comparativas de rendimiento frente a otras implementaciones.

## Limitaciones y advertencias

- Licencia mixta: los modelos MediaPipe Hands son Apache-2.0, pero YOLO26n pose está bajo AGPL-3.0 (Ultralytics), lo que impone obligaciones de copyleft en uso comercial y de red; hay que revisar `LICENSE.yolo26n_pose` antes de integrarlo en producto.
- Los artefactos están compilados para el MLA de SiMa.ai Modalix con versiones concretas del toolchain (Model SDK 3.0.0 y Model Compiler 3.0.1.0); no son portables a otra hardware ni necesariamente compatibles con otras versiones del compilador.
- El modelo corporal se calibró con solo 64 imágenes de COCO train2017 con personas etiquetadas, una muestra pequeña que puede afectar a la precisión de la cuantización INT8 en dominios distintos de COCO.
- Los modelos de mano esperan píxeles BGR en bruto y devuelven salidas en bruto de las cabezas: requieren la decodificación en el host que implementa la demo; usarlos fuera de ese flujo exige replicar ese postprocesado.
- YOLO26n pose consume frames NV12 y depende del preprocesado y la decodificación de Neat en el EV74; cambiar el pipeline de entrada puede romper la correspondencia con la calibración.
- No hay métricas publicadas de precisión, sesgo o latencia, por lo que no es posible evaluar su comportamiento en producción sin medirlo directamente.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0.0 GB en el momento de la consulta; los artefactos se referencian desde un commit fijado y no se garantiza su disponibilidad a largo plazo.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y keypoints mal estimados en oclusiones, manos fuera de plano o iluminación adversa, sin datos publicados que lo cuantifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/justin-guth-sima/hand-pose-modalix
- Licencia de YOLO26n pose: https://huggingface.co/justin-guth-sima/hand-pose-modalix/blob/main/LICENSE.yolo26n_pose
- Recetas de modelos de SiMa.ai (Neat): https://github.com/sima-neat/models
