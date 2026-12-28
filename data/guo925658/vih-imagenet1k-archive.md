# guo925658/ViH-ImageNet1K-Archive

## Resumen

ViH-ImageNet1K-Archive es un archivo de pesos de investigación publicado por el usuario guo925658 que recopila 180 intentos de entrenamiento (153 completados y 26 interrumpidos) de clasificación de imágenes sobre ImageNet-1K, agrupados en cinco familias: WIM, HS/HStudy, VisionHOPE scan, ViT³ control y Attention control. El repositorio, de 18,6 GB, no contiene un único modelo listo para usar, sino 284 ficheros safetensors con state dictionaries de PyTorch correspondientes a configuraciones y semillas distintas.

El archivo documenta experimentos del proyecto VisionHOPE con arquitecturas de tipo transformer de visión (parches de 16 × 16 sobre entradas de 224 × 224 píxeles y 1.000 clases), e incluye variantes históricas con arquitecturas diferenciadas (WIM, HS y scan) que son anteriores a la configuración ViH por defecto con DGD, momentum y convolución interna. Todos los intentos se entrenaron durante 100 épocas y se evalúan con Top-1 y Top-5 sobre las 50.000 imágenes de validación de ImageNet-1K.

Su relevancia es acotada: se trata de material de archivo para reproducibilidad y análisis comparativo de experimentos de investigación, no de un modelo desplegable. Los pesos solo pueden instanciarse con el constructor de modelos `vmarch` del proyecto, no incluido en el repositorio, y el autor declara explícitamente que no se ha realizado ninguna evaluación nueva para esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (parches 16 × 16, entrada 224 × 224); familias WIM, HS/HStudy, VisionHOPE scan, ViT³ control y Attention control |
| Parametros totales | Variable por configuración; se indica el recuento exacto de parámetros por entrada en `index.json` (escalas Tiny `in1k` y Small `in1k_s100`); cifra concreta no disponible |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No aplica (clasificación de imágenes) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors, sin versiones cuantizadas publicadas |
| Idiomas soportados | No disponible (tarea de visión; sin etiquetas de idioma) |
| Licencia | No disponible |
| Formato de pesos | safetensors (state dictionaries de PyTorch); 284 ficheros con SHA-256 distinto |

## Arquitectura y entrenamiento

El archivo agrupa arquitecturas de visión de tipo transformer con tokenización por parches de 16 × 16 sobre imágenes de 224 × 224 píxeles y cabeza de clasificación de 1.000 clases. Las familias registradas son WIM (50 configuraciones, 104 ejecuciones con pesos), HS/HStudy (13 configuraciones, 25 ejecuciones), VisionHOPE scan (2 configuraciones, 6 ejecuciones), ViT³ control (16 configuraciones, 35 ejecuciones) y Attention control (4 configuraciones, 10 ejecuciones). El autor señala que las variantes históricas WIM, HS y scan tienen arquitecturas distintas entre sí y que los resultados de esta publicación son anteriores a la configuración ViH por defecto con DGD, momentum y convolución interna. La implementación numérica bf16 de WIM (`in1k_bf16`) es un experimento separado.

El entrenamiento se realizó sobre `ILSVRC/imagenet-1k` durante 100 épocas, con selección de modelo mediante el conjunto de validación (50.000 imágenes), lo que introduce una fuga de validación en las métricas reportadas. Las ejecuciones se identifican por especificación completa del modelo, escala (Tiny o Small), rama Local, protocolo de entrenamiento y semilla; la comparación emparejada del archivo utiliza únicamente las semillas 0 y 1. No se indica en la información disponible el número de tokens o imágenes vistas, la composición del dataset ni si se aplicó RLHF o DPO, algo esperable en una tarea de clasificación supervisada. El repositorio no incluye imágenes de entrenamiento, estados de optimizador ni checkpoints ejecutables.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K a resolución 224 × 224 con tokenización por parches de 16 × 16.
- Evaluación reportada en Top-1 y Top-5 en porcentaje sobre el conjunto de validación.
- Comparación controlada entre familias: 135 intentos de la familia HOPE (bajo `hope/`) y 45 intentos de referencia ViT³ y Attention entrenados de forma independiente (bajo `controls/`).
- Recuperación de checkpoints intermedios: 271 ficheros primarios con últimos pesos y mejores pesos, más 13 ficheros que preservan 12 instantáneas previas a reanudaciones.
- Verificación de integridad mediante hashes SHA-256 por fichero y catálogo `index.json` con la especificación exacta y el recuento de parámetros de cada ejecución.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multimodales adicionales (audio, vídeo), modo de razonamiento ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el state dictionary con `safetensors.torch.load_file`, comprobar el SHA-256 contra `index.json` y reconstruir el modelo con `vmarch.models.build(run["spec"], num_classes=1000)` para repetir la evaluación Top-1/Top-5 de un experimento concreto.
- Análisis comparativo de familias de arquitecturas: usar la tabla de pares con semillas 0 y 1 para aislar el efecto de la rama Local, la escala (Tiny frente a Small) y el protocolo de entrenamiento entre WIM, HS, Scan y los controles ViT³/Attention.
- Estudio de estabilidad del entrenamiento: los 26 intentos interrumpidos y los 12 snapshots previos a reanudación permiten analizar curvas de convergencia, divergencias y el efecto de reiniciar desde cero con la misma semilla.
- Auditoría de integridad de pesos: el catálogo SHA-256 y la verificación de valores finitos en cada tensor exportado sirven como caso práctico de validación de artefactos de modelo en pipelines de publicación.
- Docencia y formación en visión por computador: los pesos Tiny entrenados 100 épocas sobre ImageNet-1K permiten ilustrar el pipeline completo de entrenamiento y evaluación con un modelo de tamaño reducido.
- Base para experimentos de fine-tuning controlados: los checkpoints completados de las escalas Tiny y Small pueden servir como inicialización para tareas de clasificación con otros conjuntos de etiquetas, siempre que se disponga del constructor `vmarch` y se asuma que el rendimiento fuera de dominio no está establecido.
- Referencia para el desarrollo de la versión ViH con DGD, momentum y convolución interna: los resultados históricos aquí archivados sirven de línea base frente a la que medir la nueva configuración por defecto.

## Benchmarks y rendimiento

El archivo reporta métricas Top-1 y Top-5 sobre las 50.000 imágenes de validación de ImageNet-1K, pero los valores numéricos no están incluidos en la información proporcionada (se remiten a `RESULTS.zh.md` y `results.csv` del repositorio). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para una configuración concreta; al tratarse de clasificadores de escala Tiny y Small con entrada de 224 × 224, el requisito sería bajo, pero el repositorio no publica cifras ni recuentos de parámetros por ejecución en la información disponible.
- GPU recomendadas: no disponibles; el autor solo documenta trabajos de extracción y validación en CPU.
- GPU de consumo: no disponible la confirmación explícita; los intentos interrumpidos sugieren entrenamiento con límites de tiempo, sin especificar el hardware empleado.
- Opciones de despliegue: no se ofrecen rutas estándar (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje; la carga requiere `huggingface_hub` y `safetensors`, más el paquete `vmarch` del proyecto para instanciar el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViH-ImageNet1K-Archive (este repositorio) | Variable por configuración, Tiny y Small | No aplica | Clasificación ImageNet-1K | No disponible | Pesos safetensors, requiere `vmarch` |
| Controles ViT³ y Attention (incluidos en el mismo archivo) | Variable; 45 intentos | No aplica | Clasificación ImageNet-1K | No disponible | Incluidos en `controls/` |
| Otras familias HOPE: WIM, HS/HStudy, Scan (incluidas) | Variable; 135 intentos | No aplica | Clasificación ImageNet-1K | No disponible | Incluidas en `hope/` |

No se dispone en la información proporcionada de referencias externas comparables con cifras verificables, por lo que la comparación con modelos de terceros queda como no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Es un archivo de pesos, no un modelo listo para producción: faltan el constructor `vmarch`, las imágenes de entrenamiento, los estados de optimizador y checkpoints ejecutables.
- Las métricas se obtuvieron usando el conjunto de validación para selección de modelo, por lo que los resultados están sesgados al alza respecto a una evaluación limpia.
- No se realizó ninguna evaluación nueva para esta publicación; las puntuaciones provienen de los historiales de validación guardados.
- Los 26 intentos interrumpidos en `partial/` no proporcionan puntuaciones finales de benchmark y no deben agregarse con los completados.
- El rendimiento en otros dominios, con conjuntos de etiquetas distintos y en aplicaciones sensibles no ha sido establecido.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un clasificador de ImageNet-1K hereda los sesgos de dicho conjunto de datos.
- Los trece ficheros adicionales corresponden a instantáneas previas a reanudaciones y no son checkpoints finales independientes.
- El tamaño del repositorio (18,6 GB) y sus 284 ficheros dificultan la descarga y selección manual; se recomienda usar `index.json` para localizar la ejecución deseada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guo925658/ViH-ImageNet1K-Archive
- Demo interactiva: https://huggingface.co/spaces/guo925658/ViH-ImageNet1K-Explorer
- Resultados por ítem (chino): https://huggingface.co/guo925658/ViH-ImageNet1K-Archive/blob/main/RESULTS.zh.md
- Visor HTML offline: https://huggingface.co/guo925658/ViH-ImageNet1K-Archive/resolve/main/index.html?download=true
- Catálogo de entrenamientos: `results.csv`
- Índice de checkpoints: `checkpoints.csv`
- Configuración completa y curvas de validación: `index.json`
- Sumas de verificación: `SHA256SUMS`
- Conjunto de datos: https://huggingface.co/datasets/ILSVRC/imagenet-1k
