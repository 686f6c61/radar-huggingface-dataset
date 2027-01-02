# Amirali-cmyk/pixal3d-sv-q8_0-v1

## Resumen

`pixal3d-sv-q8_0-v1` es un conjunto de pesos GGUF Q8_0 para el pipeline de generación 3D a partir de una sola imagen `pixal3d.cpp`, un runtime en C++ basado en GGML orientado a ejecución en navegador mediante WebGPU. Lo publica el usuario Amirali-cmyk como conversión del conjunto oficial *single-view* de TencentARC/Pixal3D, construido sobre el backbone TRELLIS.2 de Microsoft. El repositorio contiene nueve archivos (7,54 GiB en total) que cubren codificador de imagen, NAF, cuatro flow DiT de la variante single-view y tres decodificadores compartidos con el conjunto multivista.

El modelo resuelve el problema de reconstrucción 3D texturizada a partir de una única fotografía, sin necesidad de múltiples vistas ni de infraestructura de servidor: los pesos están cuantizados a Q8_0 y el cliente web valida tamaño y SHA-256 de cada archivo contra un manifiesto antes de habilitar la inferencia. Es relevante ahora porque permite ejecutar un pipeline de imagen a 3D completo (estructura dispersa, forma a 512 y 1024, textura a 1024) en hardware de consumo y en el navegador, algo poco habitual en este tipo de modelos.

Los cuatro flow DiT single-view derivan de checkpoints de aproximadamente 1,3B parámetros en bf16 (`*_dit_1_3B_*`), mientras que los metadatos del Hub reportan 303.079.424 parámetros de pesos completos para el repositorio. No se especifica longitud de contexto: no es un modelo de lenguaje y no tiene ventana de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con DiT (backbone TRELLIS.2) + codificador de imagen DINOv3 ViT-L/16 + decodificadores sparse-structure, shape y texture |
| Parametros totales | 303.079.424 (metadatos del Hub); los cuatro flow DiT SV son checkpoints de ~1,3B en bf16 según nomenclatura |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de lenguaje) |
| Tipos de cuantizacion | Q8_0 (GGUF); conversión previa a F16 GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT y DINOv3 License (licencia por archivo; `dinov3.gguf` bajo DINOv3 License, el resto bajo MIT) |
| Formato de pesos | GGUF (9 archivos, 7,54 GiB) |

## Arquitectura y entrenamiento

El pipeline encadena un codificador de imagen DINOv3 ViT-L/16 (`dinov3.gguf`) con una NAF (`pixal3d_naf.gguf`) y cuatro flow DiT de la familia Pixal3D: `pixal3d_ss_flow_sv.gguf` para estructura dispersa, `pixal3d_shape_flow_512_sv.gguf` y `pixal3d_shape_flow_1024_sv.gguf` para geometría a dos resoluciones, y `pixal3d_tex_flow_1024_sv.gguf` para textura a 1024. Cada etapa se decodifica con su módulo correspondiente (`ss_dec.gguf`, `shape_dec.gguf`, `tex_dec.gguf`), compartidos byte a byte con el conjunto multivista. Los checkpoints SV y MV comparten configuración y disposición de tensores; solo difieren los valores entrenados.

Los cuatro archivos `*_sv.gguf` se convirtieron con `tools/convert.py` desde los checkpoints oficiales de TencentARC/Pixal3D (`ss_flow_img_dit_1_3B_64_bf16.safetensors`, `slat_flow_img2shape_dit_1_3B_512_bf16.safetensors`, `slat_flow_img2shape_dit_1_3B_1024_bf16.safetensors` y `slat_flow_imgshape2tex_dit_1_3B_1024_bf16.safetensors`, variantes sin sufijo `_mv`) a F16 GGUF y después cuantizados a Q8_0 con `tools/quantize_gguf.py`. No se detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; los metadatos GGUF se limitan a `general.architecture`, `general.name` y, en ocho de los nueve archivos, `trellis.config_json` con hiperparámetros.

## Capacidades

- Generación de malla 3D texturizada a partir de una sola imagen (pipeline image-to-3d).
- Predicción de estructura dispersa previa a la generación de forma, mediante el flow de sparse-structure.
- Generación de geometría a dos resoluciones, 512 y 1024.
- Generación de textura a resolución 1024 tras la forma.
- Ejecución en navegador vía WebGPU, con validación de integridad por manifiesto (`pixal3d-models.json`, `model_family: sv`).
- Integración con CLI nativa `trellis-cli` mediante `--pixal3d-weights sv` y una única entrada de `--views`.
- No dispone de tool calling, function calling, modo agente, capacidades de razonamiento multi-paso ni procesamiento de audio o vídeo; no es un modelo de lenguaje.

## Casos de uso

- Prototipado web de catálogos 3D: el pipeline se ejecuta en el navegador con WebGPU y cuantización Q8_0, de modo que un usuario puede subir una fotografía de producto y obtener una malla texturizada sin enviar la imagen a un servidor.
- Digitalización de objetos físicos para comercio electrónico: a partir de una foto de producto en fondo neutro, se genera geometría a 1024 con textura para visores 3D de ficha de producto.
- Reconstrucción de piezas para documentación técnica: las dos resoluciones de shape (512 y 1024) permiten un modo rápido de inspección y un modo de mayor detalle para documentación, usando el mismo runtime.
- Edición y previsualización en herramientas de diseño: al correr en local sobre el runtime C++ con GGUF, un diseñador puede convertir bocetos o fotos en mallas para iterar sin depender de servicios en la nube.
- Integración en pipelines de contenido con verificación de integridad: el manifiesto con `size_bytes` y SHA-256 por archivo permite que un despliegue automatizado verifique cada peso antes de servir el modelo, evitando mezclar pesos SV y MV.
- Pruebas comparativas single-view frente a multivista: al compartir los cinco archivos decodificadores y el codificador con el conjunto multivista `raven38/pixal3d-q8_0-v1`, se pueden medir diferencias de calidad atribuibles solo a los cuatro flow DiT.
- Inferencia offline en portátiles: el conjunto de 7,54 GiB cabe en disco de consumo y, al no requerir modelo de lenguaje ni ventana de contexto, los requisitos de memoria son predecibles por archivo cargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia de memoria, el conjunto completo pesa 7,54 GiB en Q8_0 y el mayor archivo individual es de 1,476,813,984 bytes (texture flow 1024), por lo que un despliegue por etapas puede mantener en memoria un subconjunto del conjunto.
- GPU recomendadas: no disponible. El runtime `pixal3d.cpp` está basado en GGML y orientado a WebGPU en navegador, lo que implica compatibilidad con implementaciones WebGPU más que con una GPU concreta.
- Cabe en consumer GPU: no disponible de forma explícita; el tamaño de los archivos individuales (por debajo de 1,5 GB) permite cargar por etapas en GPUs de consumo.
- Opciones de despliegue: runtime `pixal3d.cpp` (GGML/WebGPU), aplicación web de Pixal3D con `sv_manifest_url` y `sv_model_base_url`, y CLI nativa `trellis-cli` con `--pixal3d-weights sv`.
- Latencia y throughput estimados: no disponible. La model card no reporta tiempos por etapa ni FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pixal3d-sv-q8_0-v1` (este) | 303.079.424 (metadatos Hub); flow DiT ~1,3B | no aplica | sin benchmarks publicados | MIT + DINOv3 License | GGUF Q8_0, 9 archivos, 7,54 GiB |
| `raven38/pixal3d-q8_0-v1` (multivista) | mismo conjunto compartido; cinco archivos idénticos byte a byte | no aplica | sin benchmarks publicados | MIT + DINOv3 License | GGUF Q8_0, conjunto multivista |
| TencentARC/Pixal3D (oficial) | checkpoints bf16 de ~1,3B por flow DiT | no aplica | sin benchmarks publicados en la información disponible | MIT (© 2026 Tencent) | safetensors bf16 |
| microsoft/TRELLIS.2-4B | 4B | no aplica | sin benchmarks publicados en la información disponible | MIT (© Microsoft Corporation) | backbone original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta una única imagen: el cliente web rechaza sustituir pesos multivista por single-view y viceversa; mezclar familias invalida la ejecución.
- Riesgo de alucinación geométrica: al ser un modelo generativo de imagen a 3D, la cara no observada se infiere y puede no corresponder con el objeto real; no hay métricas publicadas de fidelidad.
- Restricción de licencia: `dinov3.gguf` está bajo DINOv3 License, no MIT. La redistribución exige mantener el mismo acuerdo y adjuntar una copia (`DINOV3_LICENSE.md`), además de restricciones de control de exportación/ITAR y prohibición de usos militares, nucleares, espionaje y armamento.
- Obligación de atribución: el resto de archivos derivan de TRELLIS.2 (MIT, © Microsoft) y Pixal3D (MIT, © 2026 Tencent); hay que conservar ambos avisos de copyright y el texto de permiso MIT al redistribuir.
- Prohibición de ingeniería inversa sobre los materiales DINOv3 según §1.b.iv de su licencia.
- Integridad obligatoria: el cliente verifica `size_bytes` y SHA-256 contra `pixal3d-models.json`; cualquier modificación local de los GGUF provoca rechazo del conjunto.
- Idiomas soportados: no disponible; al no ser un modelo de lenguaje, no tiene capacidades lingüísticas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el mismo día del registro: no hay evidencia comunitaria de funcionamiento en distintos entornos.
- El ID del repositorio (`Amirali-cmyk/...`) no coincide con las URL del README (`raven38/pixal3d-sv-q8_0-v1`); conviene verificar cuál es la fuente canónica antes de fijar las URLs del manifiesto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Amirali-cmyk/pixal3d-sv-q8_0-v1
- Runtime `pixal3d.cpp`: https://github.com/raven38/pixal3d.cpp
- Conjunto multivista: https://huggingface.co/raven38/pixal3d-q8_0-v1
- Checkpoints oficiales Pixal3D: https://huggingface.co/TencentARC/Pixal3D
- Repositorio Pixal3D: https://github.com/TencentARC/Pixal3D
- Backbone TRELLIS.2: https://huggingface.co/microsoft/TRELLIS.2-4B
- Codificador DINOv3 ViT-L/16 (lvd1689m): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
