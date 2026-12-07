# HerRei/localsr-app-models

## Resumen

LocalSR application models es una coleccion de checkpoints especializados publicada por HerRei para la aplicacion de escritorio LocalSR (a partir de la version 0.7.0), orientada a restauracion de imagen y evaluacion de calidad. No se trata de un modelo de lenguaje, sino de un paquete de dos redes convolucionales independientes: LocalSR Faces, un restaurador de rostros 1x basado en NAFNet de 17,11 millones de parametros, y LocalSR Photo Check v2, un clasificador ONNX de 1,71 millones de parametros que estima ruido de sensor y dano de compresion en fotografias.

El repositorio es relevante porque separa las tareas de restauracion facial y diagnostico de calidad de los upscalers generales 4x (PULSE) que el autor mantiene en otro repositorio bajo CC BY 4.0. Ambos checkpoints se entrenaron con datos de dominio publico o CC0, evitando FFHQ y otros conjuntos no comerciales, lo que simplifica el cumplimiento legal en produccion. El peso total del repositorio es de aproximadamente 0,1 GB.

La licencia PolyForm Shield 1.0.0 permite usar los modelos libremente sobre imagenes y videos propios, incluido trabajo comercial para clientes, pero prohibe empaquetarlos, redistribuirlos o alojarlos en aplicaciones, plugins o APIs competidoras, asi como destilarlos para entrenar otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet-w32 (LocalSR Faces); CNN con ramas NoisePhysicsBranch + PhaseBranch y atencion cruzada entre recortes de 2 capas (Photo Check v2) |
| Parametros totales | 17,11 M (Faces) + 1,71 M (Photo Check v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible; Faces soporta fp32 (supports_half = False); Photo Check v2 exportado en ONNX fp32 (opset 17) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | PolyForm Shield 1.0.0 |
| Formato de pesos | safetensors (Faces), ONNX (Photo Check v2) |

## Arquitectura y entrenamiento

LocalSR Faces es una red NAFNet de anchura 32 (NAFNet-w32) que recibe un recorte facial de 512x512 alineado con la plantilla estandar de 5 puntos, en RGB float32 en el rango [0, 1], y devuelve el mismo recorte restaurado a escala 1x. Se entreno durante 40.000 pasos a partir de una ejecucion piloto, con una mezcla al 50% de retratos historicos de dominio publico y un 50% de retratos sinteticos generados con Z-Image-Turbo (Apache-2.0), aplicando degradaciones de desenfoque, submuestreo, ruido de sensor, grano de pelicula, dominantes de color y compresion JPEG. No se utilizo FFHQ ni ningun conjunto de retratos no comercial. El modelo se carga en spandrel >= 0.4.2 como NAFNet y no admite precision media.

LocalSR Photo Check v2 es un evaluador de calidad que inspecciona conjuntamente nueve recortes a resolucion nativa de una fotografia mediante una rama fisica de ruido, una rama de fase y una atencion cruzada de dos capas entre recortes. Se ejecuta en CPU a traves de ONNX Runtime en menos de un segundo y se combina con reglas de pixeles y tablas de cuantizacion, junto con una calibracion por knots publicada en el repositorio. Se entreno exclusivamente con fotografias CC0 del dataset Phips/lucid-cc0-v2-hc, simulando ruido de ISP y compresion JPEG, WebP, HEIC y AVIF.

## Capacidades

- Restauracion facial 1x: recupera detalle y corrige degradaciones (desenfoque, ruido, grano, dominantes de color, artefactos JPEG) en recortes de 512x512 alineados.
- Integracion con deteccion y alineacion facial local mediante el bundle Face Landmarker de MediaPipe (Apache-2.0), con mezcla del recorte restaurado a la intensidad elegida por el usuario (70% por defecto).
- Evaluacion de ruido de sensor y dano de compresion en fotografias mediante nueve recortes y atencion cruzada.
- Generacion de sugerencias de correccion basadas en reglas de pixeles y tablas de cuantizacion, con calibracion publicada.
- Guarda de fotografia limpia: no emite falsos positivos de correccion en imagenes sin degradacion (45/45 en la prueba del autor).
- Ejecucion en CPU para el evaluador (ONNX Runtime) y en GPU para el restaurador facial.
- No dispone de tool calling, capacidades de agente, multilingues ni modos de razonamiento: son modelos de vision puros.

## Casos de uso

- Restauracion de retratos historicos digitalizados: el modelo corrige grano de pelicula, dominantes de color y desenfoque en recortes faciales alineados, adecuado porque se entreno especificamente con retratos de dominio publico y degradaciones filmicas.
- Mejora de fotos de familia y archivo personal: tras detectar y alinear rostros con MediaPipe, se restaura cada recorte y se mezcla al 70% para preservar la apariencia original; el flujo es local y no requiere subir imagenes a la nube.
- Preprocesado para pipelines de vision por computador: restaurar rostros antes de tareas de reconocimiento o analisis mejora la calidad de entrada, y el modelo cabe en memoria de GPU de consumo (1,18 GB de pico en fp32 para un rostro).
- Triaje de calidad fotografica en aplicaciones de edicion: Photo Check v2 puntua ruido y compresion en CPU en menos de un segundo, lo que permite sugerir acciones de correccion al usuario sin bloquear la interfaz.
- Control de calidad en flujos de publicacion: detectar dano de compresion JPEG, WebP, HEIC o AVIF antes de publicar material grafico, usando la correlacion de rango de Spearman de 0,92 en severidad de compresion JPEG reportada por el autor.
- Trabajo comercial para clientes: la licencia permite restaurar y mejorar imagenes y videos de clientes y vender el resultado, siempre que no se redistribuyan los checkpoints ni se integren en una aplicacion competidora.
- Procesamiento por lotes en estaciones de trabajo: el restaurador facial tarda 0,83 s para un lote de 4 rostros con 3,33 GB de pico en una Apple M1 Pro (fp32), lo que hace viable procesar archivos completos de forma local.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Preferencia en comparacion ciega (Faces) | Preferido 24:5 frente a la linea base piloto | Comparacion ciega del autor |
| Tiempo de inferencia (Faces, 1 rostro) | 0,25 s de mediana | Apple M1 Pro GPU, fp32, 1,18 GB de pico |
| Tiempo de inferencia (Faces, lote de 4) | 0,83 s de mediana | Apple M1 Pro GPU, fp32, 3,33 GB de pico |
| AUROC en ruido real de camara PolyU (Photo Check v2) | 0,94 | fp32 ONNX |
| Guarda de fotografia limpia (Photo Check v2) | 45/45 | Sin falsos positivos de correccion |
| Correlacion de Spearman en severidad JPEG (Photo Check v2) | 0,92 | fp32 ONNX |
| Paridad ONNX fp32 (Photo Check v2) | Diferencia absoluta maxima 3,8e-6 | Verificacion de exportacion |

No se han publicado resultados de benchmarks estandar (PSNR, SSIM, LPIPS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,18 GB de pico para un rostro y 3,33 GB para un lote de 4 en fp32 (Faces); Photo Check v2 se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria para Faces; el autor midio en una Apple M1 Pro (GPU integrada). Para lotes mayores se recomienda una GPU dedicada con 8 GB o mas.
- GPU de consumo: si, cabe en tarjetas de gama media y en GPUs integradas Apple Silicon; no se requieren A100 ni H100.
- Opciones de despliegue: spandrel >= 0.4.2 para cargar el checkpoint NAFNet; ONNX Runtime para Photo Check v2; la aplicacion LocalSR como integracion de referencia.
- Latencia y throughput: 0,25 s por rostro y 0,83 s por lote de 4 en M1 Pro fp32; Photo Check v2 por debajo de un segundo en CPU (cifra cualitativa del autor, sin valor exacto publicado).
- No se soporta precision media (supports_half = False) en Faces, lo que limita el ahorro de memoria por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| LocalSR Faces | 17,11 M | Restauracion facial 1x (NAFNet-w32) | PolyForm Shield 1.0.0 | Hugging Face (HerRei/localsr-app-models) |
| LocalSR Photo Check v2 | 1,71 M | Evaluacion de ruido y compresion | PolyForm Shield 1.0.0 | Hugging Face (HerRei/localsr-app-models) |
| PULSE Photo S/M, Anime S, Illustration S | no disponible | Upscaling general 4x | CC BY 4.0 | Repositorio HerRei/localsr-models |

No se dispone de datos de benchmarks comparativos con modelos de restauracion facial de terceros (CodeFormer, GFPGAN, RestoreFormer) en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos: el entrenamiento combina retratos historicos de dominio publico y retratos sinteticos; puede no representar bien demografias, tonos de piel o condiciones de iluminacion ausentes en esos datos.
- Riesgo de alucinacion: como todo modelo generativo de restauracion, puede inventar detalle facial inexistente, especialmente en rostros muy degradados; la mezcla al 70% mitiga pero no elimina este efecto.
- Limitaciones de contrato: Faces exige recortes de 512x512 alineados con la plantilla de 5 puntos y no admite precision media; Photo Check v2 esta calibrado con reglas y curvas especificas que deben respetarse.
- Restricciones de licencia: prohibido empaquetar, redistribuir o alojar los checkpoints en aplicaciones, plugins o APIs competidoras, y prohibido usarlos o usar sus salidas para entrenar o destilar otros modelos sin permiso escrito.
- Uso comercial de salidas: permitido para imagenes y videos propios o de clientes; los derechos sobre el material procesado recaen en el usuario.
- Verificacion de integridad: el autor exige comprobar cada descarga contra SHA256SUMS.
- Idiomas y contexto: no aplica, son modelos de vision sin capacidades de texto ni conversacion.
- Fecha de publicacion: el repositorio figura creado el 2026-12-06, fecha que conviene verificar antes de citarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HerRei/localsr-app-models
- Checkpoint LocalSR Faces: https://huggingface.co/HerRei/localsr-app-models/resolve/main/localsr_faces_x1.safetensors
- Checkpoint LocalSR Photo Check v2: https://huggingface.co/HerRei/localsr-app-models/resolve/main/localsr_diagnosis_v2.onnx
- Aviso legal y creditos: https://huggingface.co/HerRei/localsr-app-models/blob/main/NOTICE.md
- Sumas de verificacion: https://huggingface.co/HerRei/localsr-app-models/blob/main/SHA256SUMS
- Fichas y calibracion: https://huggingface.co/HerRei/localsr-app-models/tree/main/cards
- Aplicacion LocalSR: https://localsr.com
- Codigo fuente: https://github.com/HerRei/local-upscale
- Upscalers generales PULSE: https://github.com/HerRei/localsr-models
- Dataset de entrenamiento: https://huggingface.co/datasets/Phips/lucid-cc0-v2-hc
