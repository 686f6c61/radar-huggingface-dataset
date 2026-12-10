# Abhinavxor/AEVRA-UVIE-Industrial-V1

## Resumen

AEVRA UVIE Industrial V1 es una suite modular de visión por computador orientada a inspección industrial, publicada por el autor Abhinavxor como vista previa de investigación (research preview). No se trata de una única red neuronal densa, sino de un conjunto de especialistas ya entrenados que se ejecutan de forma selectiva según la tarea solicitada: detección de componentes, clasificación de categorías, segmentación de defectos, detección de anomalías en 12 categorías y detección de cilindros de gas LPG mediante adaptación de referencia.

El inventario neuronal combinado ronda los 55,5 millones de parámetros o elementos de tensor, repartidos entre módulos como Assembly V2, los motores de representación visual DINOv2 y ResNet18, Industrial V6, UVIE-R2 (reconocimiento y detección multitarea compacta), UVIE-R3 (segmentación supervisada de defectos) y LPG V1. Incluye además componentes no neuronales: un SDK determinista de geometría (UGIE) y un archivo y SDK de conocimiento matemático (NKCE).

Es relevante ahora como ejemplo de arquitectura de "expertos bajo demanda" para inspección visual en entornos industriales, con inferencia totalmente offline. Conviene subrayar que los resultados publicados son benchmarks de desarrollo sobre poblaciones distintas y no constituyen cifras de precisión independientes en fábrica, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite modular de especialistas (DINOv2, ResNet18, detectores y segmentadores propios); no es una red densa única |
| Parametros totales | ~55,5 millones (inventario combinado de parametros/elementos de tensor) |
| Parametros activos | no disponible (solo se ejecuta el experto solicitado; no se detalla el reparto por modulo) |
| Longitud de contexto | no aplica (modelo de visión; no se especifica resolución de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible; sin licencia open source asignada automáticamente, redistribución sujeta a verificación de derechos |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La suite combina especialistas ya entrenados que se orquestan por tarea mediante un contrato de petición (documentado en `core/README.md`). Los motores de representación visual se apoyan en DINOv2 y ResNet18, sobre los que se construyen módulos de clasificación, detección y segmentación. UVIE-R2 es un modelo multitarea compacto de reconocimiento y detección; UVIE-R3 realiza segmentación supervisada de defectos; Industrial V6 cubre detección de anomalías en 12 categorías; Assembly V2 se centra en detección e inspección de componentes; y LPG V1 es un detector de cilindros basado en adaptación de referencia.

No se detalla en la información disponible el volumen de tokens o imágenes de entrenamiento, la composición de los datasets ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables de forma típica en visión). Tampoco se describen innovaciones como decodificación especulativa o atención lineal. Los componentes UGIE (geometría determinista) y NKCE (archivo matemático) se distribuyen como módulos Python separados y no como endpoints automáticos de inferencia imagen-a-geometría; algunas funciones nativas de CAD pueden requerir dependencias de plataforma adicionales.

## Capacidades

- Clasificación de categorías de imágenes industriales (tarea `compact-classify`).
- Detección de objetos y componentes (tarea `compact-detect`).
- Segmentación de defectos mediante máscaras (tarea `compact-segment`).
- Detección de anomalías en 12 categorías (Industrial V6).
- Detección de cilindros LPG con adaptación de referencia (tarea `lpg`).
- Inspección de componentes de ensamblaje (Assembly V2).
- Ejecución selectiva de expertos: solo se carga y ejecuta el módulo solicitado, lo que reduce el coste frente a ejecutar toda la suite.
- Inferencia offline mediante script de línea de comandos (`infer.py`).
- SDK de geometría determinista (UGIE) y archivo de conocimiento matemático (NKCE) como módulos auxiliares.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (etiquetado solo en inglés).
- Modo thinking, visión generativa o audio: no disponibles.

## Casos de uso

- Inspección de defectos en línea de producción: usar `compact-segment` para generar máscaras de defecto sobre imágenes de piezas y priorizar la revisión manual donde la máscara indique anomalía, aprovechando que el módulo R3 está entrenado específicamente para segmentación supervisada.
- Control de calidad de ensamblajes: emplear Assembly V2 para detectar e inspeccionar componentes de un ensamblaje y verificar que las piezas esperadas están presentes, dado que el módulo está especializado en esa tarea.
- Detección de anomalías en categorías acotadas: desplegar Industrial V6 para cribar imágenes de 12 categorías conocidas y derivar los casos dudosos a un operario, al ser un detector de anomalías acotado a esas clases.
- Verificación de cilindros de gas LPG: usar `lpg` para localizar y contar cilindros en una imagen mediante adaptación de referencia, adecuado para inventario visual en almacén (sin certificar integridad estructural ni fugas).
- Clasificación rápida de imágenes en un pipeline offline: invocar `compact-classify` para etiquetar lotes de imágenes en entornos sin conectividad, ya que la suite funciona completamente offline.
- Prototipado de investigación en visión industrial: integrar los módulos como banco de pruebas para comparar especialistas (DINOv2 frente a ResNet18, R2 frente a R3) en un mismo contrato de petición.
- Automatización de triaje con selección de experto: enrutar cada imagen a la tarea adecuada (`info`, `compact-detect`, `industrial`, etc.) para ejecutar solo el experto necesario y ahorrar cómputo.

## Benchmarks y rendimiento

Resultados de desarrollo publicados por el autor (poblaciones distintas entre expertos; no son cifras independientes de precisión en fábrica):

| Experto | Metrica | Resultado |
|---|---|---|
| UVIE-R2 | Clasificación de categoría | 100% |
| UVIE-R2 | F1 de detección sintética | 52,44% |
| UVIE-R3 | AUROC en desarrollo real | 56,37% |
| UVIE-R3 | IoU de máscara de defecto real | 18,60% |
| LPG V1 | F1 de detección sintética | 98,21% |
| LPG V1 | Recuento exacto de fotogramas sintético | 94,79% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un inventario combinado de ~55,5 M de parámetros y ejecución de un solo experto, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) debería ser suficiente para un experto individual; no se confirma oficialmente.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de los módulos; sin cifras oficiales.
- Opciones de despliegue: inferencia offline mediante `infer.py` con dependencias de `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto y rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es una vista previa de investigación experimental; no se autoriza ninguna aceptación física automática.
- La detección específica de daños en tapones, sellos y estructura de cilindros LPG no está cualificada.
- No se ofrece certificación de integridad de presión, daño interno ni fugas de gas.
- No están cualificados el rendimiento multi-cámara en fábrica, OCR, tracking, RTSP, DAV ni requisitos completos de cliente.
- Los benchmarks proceden de poblaciones distintas y no son resultados independientes de precisión en fábrica; algunos se miden sobre datos sintéticos.
- Riesgo de alucinación y de falsos positivos/negativos: no cuantificado en la información disponible; el AUROC de R3 (56,37%) y su IoU (18,60%) en datos reales de desarrollo son bajos.
- Idiomas: etiquetado solo en inglés.
- Licencia: sin licencia open source asignada; la redistribución exige verificar los derechos del código original, los checkpoints preentrenados, los datasets y los modelos derivados. Uso comercial no garantizado.
- Los componentes UGIE y NKCE son módulos Python separados y no endpoints automáticos de inferencia; algunas funciones CAD requieren dependencias de plataforma adicionales.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhinavxor/AEVRA-UVIE-Industrial-V1
- Repositorio de benchmarks: carpeta `benchmarks/` del repositorio del modelo (métricas legibles por máquina)
- Contrato de petición: `core/README.md` del repositorio del modelo
- Script de inferencia: `infer.py` del repositorio del modelo
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada
