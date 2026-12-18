# HerRei/localsr-app-models

## Resumen

LocalSR application models es un repositorio de checkpoints especializados desarrollados por Hermes Reisner para su aplicación LocalSR (a partir de la versión 0.7.0). Incluye dos modelos concretos: LocalSR Faces, una red NAFNet de 17,11 millones de parámetros para restauración de rostros alineados a 512x512 a escala 1x, y LocalSR Photo Check v2, un modelo ONNX de 1,71 millones de parámetros que puntúa ruido de sensor y daño por compresión en fotografías.

El repositorio no contiene los upscalers generales 4x PULSE (Photo S, Photo M, Anime S, Illustration S), que viven en otro repositorio bajo licencia CC BY 4.0. Este repositorio cubre específicamente los pasos de restauración e inspección de LocalSR. El tamaño total del repositorio es de 0,1 GB y la licencia es PolyForm Shield 1.0.0, que permite el uso libre sobre fotos y vídeos propios (incluido trabajo comercial con clientes) pero prohíbe empaquetar, redistribuir o alojar los checkpoints en aplicaciones, plugins o APIs competidoras, así como usarlos para entrenar o destilar otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet-w32 (LocalSR Faces); red con NoisePhysicsBranch, PhaseBranch y atención cruzada entre 2 capas (LocalSR Photo Check v2) |
| Parametros totales | 17,11 M (Faces); 1,71 M (Photo Check v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantizacion | No disponible (Faces en fp32, `supports_half = False`; Photo Check v2 en ONNX fp32) |
| Idiomas soportados | No disponible (modelos de imagen, sin componente textual) |
| Licencia | PolyForm Shield 1.0.0 |
| Formato de pesos | safetensors (Faces), ONNX opset 17 (Photo Check v2) |

## Arquitectura y entrenamiento

LocalSR Faces usa una arquitectura NAFNet-w32 con 17,11 millones de parámetros. Se entrenó durante 40.000 pasos a partir de un pilot run con retratos históricos de dominio público (50%) y retratos sintéticos generados con Z-Image-Turbo bajo licencia Apache-2.0 (50%), aplicando degradaciones de desenfoque, downsampling, ruido de sensor, grano de película, color cast y compresión JPEG. No se usó FFHQ ni ningún dataset de retratos no comercial. El modelo se carga en `spandrel >= 0.4.2` como NAFNet y no soporta half precision.

LocalSR Photo Check v2 es un modelo ONNX opset 17 de 1,71 millones de parámetros que inspecciona conjuntamente nueve recortes a resolución nativa de una fotografía mediante NoisePhysicsBranch, PhaseBranch y atención cruzada entre 2 capas. Se entrenó exclusivamente con fotografías CC0 del dataset Phips/lucid-cc0-v2-hc, con ruido ISP simulado y compresión JPEG, WebP, HEIC y AVIF. Se acompaña de reglas de píxel y tabla de cuantización, más una curva de calibración en `cards/calibration-with-v2-seed1.json`.

## Capacidades

- Restauración de rostros alineados a plantilla estándar de 5 puntos en 512x512, con salida 1x.
- Detección y alineación local de rostros mediante el bundle Face Landmarker de MediaPipe (Apache-2.0).
- Mezcla del recorte restaurado en la imagen original con fuerza configurable (por defecto 70%).
- Puntuación de ruido de sensor y daño por compresión (JPEG, WebP, HEIC, AVIF) sobre nueve recortes nativos.
- Ejecución en CPU mediante ONNX Runtime en menos de un segundo para el modelo de diagnóstico.
- Inferencia en fp32 con tiempos de 0,25 s por rostro y 0,83 s para un lote de 4 en Apple M1 Pro.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Restauración de retratos históricos digitalizados: el modelo NAFNet está entrenado con retratos de dominio público y degradaciones de grano de película y color cast, por lo que puede recuperar detalle facial en archivos escaneados antes de publicarlos.
- Mejora de fotos de clientes en flujo comercial: la licencia permite procesar imágenes y vídeos propios o de clientes con fines comerciales, integrándolo en un flujo de postproducción fotográfica.
- Diagnóstico automático de calidad de imagen antes de decidir si aplicar restauración: Photo Check v2 puntúa ruido y compresión en menos de un segundo en CPU, permitiendo recomendar o no una corrección.
- Control de calidad en pipelines de compresión web: con 0,92 de correlación de Spearman en severidad de JPEG, sirve para detectar imágenes sobrecomprimidas antes de publicarlas.
- Detección de falsos positivos en fotos limpias: el guard de foto limpia (45/45 sin sugerencias falsas) permite usar el modelo como filtro previo sin molestar al usuario con avisos innecesarios.
- Restauración por lotes en equipos sin GPU: al ejecutarse en CPU vía ONNX Runtime y en fp32, se puede desplegar en servidores modestos o en local sin acelerador dedicado.
- Integración en aplicaciones de escritorio: los formatos safetensors y ONNX, junto con la carga vía spandrel, facilitan su incorporación en herramientas locales de edición fotográfica.

## Benchmarks y rendimiento

| Metrica | Modelo | Resultado |
|---|---|---|
| Preferencia en comparación ciega | LocalSR Faces | 24:5 frente al pilot baseline |
| Tiempo de inferencia (1 rostro, M1 Pro, fp32) | LocalSR Faces | 0,25 s (1,18 GB memoria pico) |
| Tiempo de inferencia (lote de 4, M1 Pro, fp32) | LocalSR Faces | 0,83 s (3,33 GB memoria pico) |
| AUROC en ruido real de cámara PolyU | Photo Check v2 | 0,94 |
| Guard de foto limpia | Photo Check v2 | 45/45 sin falsos positivos |
| Correlación de Spearman en severidad JPEG | Photo Check v2 | 0,92 |
| Paridad ONNX fp32 (diferencia absoluta máxima) | Photo Check v2 | 3,8e-6 |

## Requisitos de hardware

- LocalSR Faces: 1,18 GB de memoria pico del driver para 1 rostro y 3,33 GB para un lote de 4 en fp32 sobre Apple M1 Pro; no soporta half precision.
- LocalSR Photo Check v2: ejecución en CPU mediante ONNX Runtime en menos de un segundo; no requiere GPU.
- GPU recomendadas: no se especifican modelos concretos; los datos publicados corresponden a Apple M1 Pro.
- Cabe en GPU de consumo: sí, dado el tamaño de 17,11 M y 1,71 M de parámetros y el consumo de memoria indicado.
- Opciones de despliegue: spandrel >= 0.4.2 para Faces; ONNX Runtime para Photo Check v2; integración con MediaPipe Face Landmarker para detección y alineación.
- Latencia y throughput: 0,25 s por rostro y 0,83 s para lote de 4 en M1 Pro fp32; Photo Check v2 por debajo de 1 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalSR Faces | 17,11 M | No aplica | 24:5 frente al pilot baseline en comparación ciega | PolyForm Shield 1.0.0 | Hugging Face (HerRei/localsr-app-models) |
| LocalSR Photo Check v2 | 1,71 M | No aplica | AUROC 0,94 en PolyU; Spearman 0,92 en JPEG | PolyForm Shield 1.0.0 | Hugging Face (HerRei/localsr-app-models) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia PolyForm Shield 1.0.0 prohíbe empaquetar, redistribuir o alojar los checkpoints en aplicaciones, plugins o APIs competidoras (de pago o gratuitas) y usarlos para entrenar o destilar otros modelos sin permiso escrito.
- El uso sobre fotos y vídeos propios, incluido trabajo comercial con clientes, sí está permitido y el usuario conserva los derechos sobre las salidas.
- LocalSR Faces no soporta half precision (`supports_half = False`), lo que limita su optimización en GPUs con fp16.
- LocalSR Faces está entrenado solo para rostros alineados a la plantilla estándar de 5 puntos en 512x512 y salida 1x; no es un upscaler general.
- El modelo de diagnóstico Photo Check v2 está entrenado con ruido ISP simulado y compresión simulada sobre fotos CC0; su comportamiento fuera de esas condiciones no está documentado.
- No se han publicado resultados de benchmarks frente a modelos externos, solo comparaciones internas y métricas propias.
- No se especifican sesgos conocidos ni limitaciones de idioma (los modelos no procesan texto).
- Es necesario verificar cada descarga contra el archivo `SHA256SUMS` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HerRei/localsr-app-models
- Sitio de LocalSR: https://localsr.com
- Código fuente de LocalSR: https://github.com/HerRei/local-upscale
- Repositorio de upscalers PULSE: https://github.com/HerRei/localsr-models
- Licencia: https://huggingface.co/HerRei/localsr-app-models/blob/main/LICENSE
- Aviso y créditos: https://huggingface.co/HerRei/localsr-app-models/blob/main/NOTICE.md
- Checksums: https://huggingface.co/HerRei/localsr-app-models/blob/main/SHA256SUMS
- Pesos de LocalSR Faces: https://huggingface.co/HerRei/localsr-app-models/resolve/main/localsr_faces_x1.safetensors
- Pesos de LocalSR Photo Check v2: https://huggingface.co/HerRei/localsr-app-models/resolve/main/localsr_diagnosis_v2.onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/Phips/lucid-cc0-v2-hc
