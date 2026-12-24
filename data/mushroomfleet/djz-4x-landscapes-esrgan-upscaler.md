# mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler

## Resumen

DJZ 4X Landscapes es un modelo de superresolucion de imagen desarrollado por Drift Johnson (mushroomfleet) que realiza un escalado 4x mediante una red RRDBNet basada en la arquitectura ESRGAN. Se trata de un ajuste fino (fine-tune) del modelo de referencia Real-ESRGAN x4plus, entrenado durante 100.000 iteraciones sobre imagenes de paisajes, lo que lo especializa en fotografia de naturaleza, vistas panoramicas, horizontes y escenas de gran angular.

El modelo se distribuye como un unico archivo safetensors en fp32 con un tamano de repositorio de 0,3 GB. Su arquitectura es identica a la de Real-ESRGAN x4plus (23 bloques RRDB con 64 caracteristicas), por lo que es directamente intercambiable en cualquier flujo que ya acepte ese modelo, sin cambios de codigo ni conversion adicional.

Su relevancia practica radica en que permite integrarse inmediatamente en Automatic1111, Forge o ComfyUI como upscaler, y en que la licencia BSD-3-Clause de Real-ESRGAN facilita su uso y redistribucion en produccion. Al estar especializado en paisajes, no es un upscaler universal: su comportamiento optimo se limita a ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (ESRGAN), 23 bloques RRDB, 64 features |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible (se distribuye en fp32) |
| Idiomas soportados | No aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RRDBNet propia de ESRGAN, con 23 bloques residuales densos (RRDB) y un ancho de caracteristicas de 64 canales. Esta configuracion coincide exactamente con la del modelo Real-ESRGAN x4plus, lo que garantiza compatibilidad binaria con el cargador estandar de upscalers en herramientas como Automatic1111, Forge y ComfyUI. El factor de escala es 4x y la salida se genera en un unico paso de inferencia.

El entrenamiento consiste en un fine-tune del Real-ESRGAN original durante 100.000 iteraciones sobre un conjunto de datos de paisajes. La model card no detalla la composicion del dataset, el numero de imagenes, el tipo de degradaciones sinteticas utilizadas ni si se aplicaron procesos adicionales como perceptual loss ponderada o discriminadores especificos. Tampoco se documenta el hardware de entrenamiento ni la funcion de perdida final. El identificador publicado es `djz4XlandscapesV1.safetensors`, correspondiente a la primera version del fine-tune.

## Capacidades

- Superresolucion de imagen 4x en un unico paso, con salida fp32.
- Especializacion en paisajes: escenas naturales, horizontes, vegetacion, montanas, cielos y vistas panoramicas.
- Compatible con el pipeline `image-to-image` de Hugging Face y con el cargador estandar de Real-ESRGAN x4plus.
- Integracion directa con Automatic1111 y Forge (carpeta `models/ESRGAN/`, secciones Extras y Hires. fix).
- Integracion con ComfyUI mediante el nodo *Load Upscale Model* (carpeta `models/upscale_models/`).
- No implementa generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Restauracion de fotografias de paisaje: aplicar el upscaler a imagenes de baja resolucion procedentes de camaras antiguas o de recortes de sensores de baja densidad para obtener una salida 4x con detalle reconstruido en vegetacion, rocas y cielo.
- Mejora de fondos generados por IA: en pipelines de Stable Diffusion o SDXL, usar el modelo como etapa final de Hires. fix sobre fondos de paisaje para evitar artefactos en horizontes y en texturas naturales.
- Preparacion de fondos para composicion digital: ampliar imagenes de referencia de paisajes a resoluciones de trabajo (2K, 4K) antes de integrarlas en escenas con personajes o elementos 3D.
- Escalado de material de archivo para video o motion graphics: subir fotogramas o plates de paisaje de baja resolucion a resolucion de edicion sin recurrir a interpolacion bicubica.
- Generacion de texturas base para entornos 3D: ampliar fotografias de terrenos, cielo o vegetacion para usarlas como texturas en motores de render fuera de linea.
- Banco de imagenes y previsualizacion: generar versiones ampliadas de miniaturas de paisaje para catalogos, portfolios o webs de viajes y naturaleza.
- Flujos de arte digital en ComfyUI: insertar el nodo *Load Upscale Model* dentro de un grafo de img2img o de postprocesado para aplicar la mejora 4x de forma condicional segun la mascara o el area de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye PSNR, SSIM, LPIPS ni comparativas cuantitativas frente a Real-ESRGAN, ESRGAN, SwinIR o Swin2SR. Solo aporta imagenes de ejemplo (`examples/djz-4x-*.png` y `examples/djz-4x-landscapes-compare.jpg`) sin metricas asociadas.

## Requisitos de hardware

- Tamano del archivo de pesos: repositorio de 0,3 GB; el archivo `djz4XlandscapesV1.safetensors` en fp32 ocupa ese orden de magnitud.
- VRAM en inferencia: no hay cifras publicadas. Por el tamano de los pesos (fraccion de GB) y las dimensiones habituales de una pasada RRDBNet con 64 features, la carga en memoria es reducida y cabe en cualquier GPU consumer con 4 GB o mas, aunque el consumo real depende de la resolucion de la imagen de entrada (la memoria escala con el area de la imagen, no con el tamano del modelo).
- GPU recomendada: cualquier GPU consumer moderna (RTX 3060 en adelante); en servidor, A100 o H100 solo por paralelismo o lotes grandes, no por necesidad de memoria.
- Cabe en GPU consumer: si, sin requisitos documentados especificos.
- Opciones de despliegue: Automatic1111, Forge, ComfyUI y cualquier runtime que cargue modelos Real-ESRGAN x4plus en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DJZ 4X Landscapes | RRDBNet (Real-ESRGAN), 23 RRDB, 64 features | 4x | Paisajes | BSD-3-Clause | Hugging Face (mushroomfleet) |
| Real-ESRGAN x4plus | RRDBNet, 23 RRDB, 64 features | 4x | Uso general | BSD-3-Clause | GitHub / Hugging Face |
| ESRGAN x4 | RRDBNet original | 4x | Uso general | Licencia original ESRGAN (no BSD) | GitHub |
| SwinIR / Swin2SR | Transformer de ventana | 4x | Uso general | Apache 2.0 (Swin2SR) | Hugging Face |

DJZ 4X Landscapes hereda la arquitectura y la licencia de Real-ESRGAN x4plus; la diferencia respecto al original es la especializacion en paisajes tras 100.000 iteraciones de fine-tune. Frente a SwinIR o Swin2SR, la arquitectura convolutional-RRDB es mas ligera en VRAM y suele integrarse mejor en flujos de Stable Diffusion, pero no hay datos publicados que permitan comparar calidad objetiva.

## Limitaciones y advertencias

- Sesgo de dominio: al estar entrenado solo sobre paisajes, su rendimiento en retratos, texto, rostros, arquitectura urbana, ilustraciones o graficos puede degradarse respecto al Real-ESRGAN original; es posible obtener artefactos o texturas de vegetacion falsas en dominios fuera de su especialidad.
- Riesgo de alucinacion visual: como todo modelo generativo de superresolucion, reconstruye detalle que no existe en la entrada; no debe usarse donde la fidelidad forense o documental sea critica.
- El entrenamiento de 100.000 iteraciones puede producir oversharpening o sobreajuste al estilo de paisaje del dataset; no se documentan parametros de loss ni de regularizacion.
- No se han publicado metricas cuantitativas (PSNR, SSIM, LPIPS), por lo que la evaluacion de calidad depende de inspeccion visual.
- No queda documentado el origen ni la licencia del dataset de entrenamiento, mas alla de la licencia BSD-3-Clause del modelo en si.
- Licencia BSD-3-Clause: permite uso comercial y redistribucion, con la obligacion de mantener el aviso de copyright y la clausula de no promocion.
- No apto para tareas de texto, audio, video ni multilingues.
- La version publicada es la V1; no hay garantia de actualizaciones futuras ni changelog.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
- Coleccion Johnson Diffusion Zenkai: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
