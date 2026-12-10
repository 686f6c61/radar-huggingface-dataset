# ming0531/ForceEdit-Video-3D-PAB

## Resumen

ForceEdit 3D-PAB es una técnica de edición de vídeo multi-turno zero-shot y sin entrenamiento (training-free), publicada por el autor ming0531 como parte de la colección ForceEdit. No es un modelo de pesos nuevos, sino un método de inferencia que se aplica sobre backbones de difusión de vídeo existentes: Wan2.2-5B (a través de Lucy-Edit-Dev, 81 fotogramas) y LTX-2.5 22B (a través de EditAnything v2, 73 fotogramas). El repositorio no redistribuye pesos; el paquete `forceedit` orquesta sesiones de edición encadenadas sobre modelos base descargados por separado.

El problema que aborda es el colapso espacial y el parpadeo temporal que aparecen al encadenar decenas o cientos de ediciones sucesivas sobre un mismo vídeo: cada turno reintroduce ruido y desplaza los anclajes visuales. 3D-PAB (Progressive Anchor Blending) mantiene anclas 3D progresivas entre turnos, con un coeficiente `lambda_anchor` (por defecto 0,90) y dos modos de paso entre turnos: `pixel` (re-codificación) y `latent` (paso 3D-VAE cerrado en una sola sesión). El resultado reportado es estabilidad hasta 100 turnos con VRAM constante.

La relevancia actual es doble: por un lado, demuestra que se puede escalar la edición multi-turno sin reentrenar ni añadir LoRAs de vídeo; por otro, es composable de forma ortogonal con Revelio Video (sparse editing), logrando aceleraciones de 1,78×–1,83× en el tiempo del DiT con una calidad que, según la model card, supera a Revelio en solitario en PSNR a 100 turnos (27,63 frente a 8,40). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Método de inferencia sobre backbones DiT de difusión de vídeo (rectified flow); no es un modelo con pesos propios |
| Parametros totales | No disponible (depende del backbone: Wan2.2-5B o LTX-2.5 22B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de vídeo de 81 fotogramas (Wan2.2-5B) y 73 fotogramas (LTX-2.5 22B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre vídeo e instrucciones de texto; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repo no redistribuye pesos (0,0 GB) y descarga los pesos base desde `chih-hao-lin/revelio-ltx2-editanything` |
| Modelos base | Lightricks/LTX-2.5, decart-ai/Lucy-Edit-Dev |
| Pipeline | video-to-video |
| Modos de paso entre turnos | pixel (re-codificación) y latent (3D-VAE cerrado) |
| Hiperparámetro principal | `lambda_anchor` = 0,90 (por defecto) |

## Arquitectura y entrenamiento

3D-PAB no entrena ningún parámetro. Es un esquema de muestreo que se inserta en el bucle de difusión de un backbone DiT de vídeo con rectified flow. En cada turno de edición, el método mezcla progresivamente anclas 3D derivadas de los turnos anteriores con la trayectoria de muestreo actual, de modo que la información espacial y temporal de las ediciones previas se preserva y no se degrada acumulativamente. El coeficiente `lambda_anchor` controla el peso de esas anclas. El paso entre turnos puede hacerse en espacio de píxeles (re-codificando el vídeo editado con el VAE) o en espacio latente (manteniendo una única sesión 3D-VAE cerrada, lo que evita la pérdida de re-codificación).

La innovación destacable es la composición ortogonal con Revelio Video, un método de edición dispersa (sparse editing) que activa solo una fracción de tokens. Al combinar Revelio con 3D-PAB se reduce el porcentaje de tokens activos al 18,6 % (13,3 % a 100 turnos) y el tiempo del DiT de 7,48 s a 4,20 s (1,78×), manteniendo la VRAM en 25,5 GiB (24,5 GiB a 100 turnos). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset, porque no hay entrenamiento implicado.

## Capacidades

- Edición de vídeo multi-turno zero-shot: aplicación de instrucciones de texto sucesivas sobre un clip manteniendo identidad y coherencia espacial.
- Estabilidad a largo plazo: la model card reporta ausencia de colapso espacial y de parpadeo temporal hasta 100 turnos.
- Composición con sparse editing: integración nativa con Revelio Video para acelerar la inferencia del DiT.
- Dos modos de paso entre turnos: `pixel` (re-codificación) y `latent` (3D-VAE cerrado en una sola sesión).
- Compatibilidad con dos backbones: Wan2.2-5B (81 fotogramas) y LTX-2.5 22B (73 fotogramas).
- API de sesión encadenada: `ForceEditRevelioVideoSession` con `run_chain` para aplicar una lista de prompts de edición y `save_current` para exportar el resultado.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo.

## Casos de uso

- Postproducción de vídeo publicitario: aplicar cambios sucesivos de producto, color de fondo o vestuario sobre un mismo plano sin re-renderizar desde cero, aprovechando la estabilidad a 100 turnos para iterar con el cliente.
- Edición de material de archivo para documentales: modificar elementos concretos (un cuadro, un cartel, una prenda) turno a turno manteniendo intactos el resto de píxeles y la iluminación original.
- Prototipado rápido en estudios de animación: encadenar variaciones de una escena (estación del año, hora del día, estado del cielo) sobre el mismo clip base con VRAM constante en una sola GPU de 24 GiB.
- Generación de variantes A/B para marketing: producir varias versiones de un mismo anuncio cambiando un único elemento por turno y comparar métricas de retención sin reentrenar nada.
- Previsualización de VFX en pipelines de cine: insertar o sustituir elementos en un plano de referencia para validar dirección de arte antes del render final, con aceleración de 1,78× si se compone con Revelio.
- Investigación en edición de vídeo: banco de pruebas para estudiar el colapso multi-turno y comparar métodos de anclaje (vanilla, 3D Emu Edit, Revelio, 3D-PAB) sobre los mismos backbones.
- Automatización de contenido para redes: aplicar una cadena de ediciones predefinidas (cambiar fondo, añadir texto, variar paleta) sobre clips cortos en un servicio batch.

## Benchmarks y rendimiento

Resultados de la model card (Tabla 3), re-codificación en píxeles salvo donde se indica `latent`:

| Backbone | Método | Paso | T10 PSNR | T10 SSIM | T10 Flicker | T100 PSNR | T100 Flicker | VRAM pico |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Wan2.2-5B (81f) | Vanilla | Pixel | 18,14 | 0,532 | 4,52 | — | — | 33,7 GiB |
| Wan2.2-5B (81f) | ForceEdit 3D-PAB | Pixel | 28,27 | 0,923 | 2,66 | — | — | 33,8 GiB |
| LTX-2.5 22B (73f) | Vanilla | Pixel | 12,35 | 0,758 | 8,29 | 8,58 | 19,39 | 22,4 GiB |
| LTX-2.5 22B (73f) | 3D Emu Edit | Pixel | 15,37 | 0,814 | 6,59 | 24,57 | 2,84 | 22,4 GiB |
| LTX-2.5 22B (73f) | Revelio Video (oficial) | Pixel | 15,53 | 0,803 | 7,20 | 8,40 | 31,71 | 25,7 GiB |
| LTX-2.5 22B (73f) | ForceEdit 3D-PAB | Pixel | 18,71 | 0,902 | 4,80 | 24,43 | 2,59 | 22,4 GiB |
| LTX-2.5 22B (73f) | Revelio* Video | Latent* | 17,30 | 0,848 | 6,81 | 26,12 | 2,54 | 25,7 GiB |
| LTX-2.5 22B (73f) | ForceEdit* 3D-PAB* | Latent* | 18,94 | 0,902 | 5,07 | 24,45 | 2,63 | 22,4 GiB |

Composición ortogonal Revelio + 3D-PAB (Tabla 30b, LTX-2.5 22B, 8 pasos, 73 fotogramas):

| Método | Tiempo DiT (aceleración) | Tokens activos | VRAM | T10 PSNR | T10 LPIPS | T100 PSNR | T100 LPIPS / Flicker |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dense 3D-PAB (ref.) | 7,48 s (1,00×) | 100,0 % | 22,4 GiB | 18,71 | 0,1041 | 24,43 | 0,0184 / 2,59 |
| Revelio Video (oficial, pixel) | 4,21 s (1,77×) | 18,8 % | 25,7 GiB | 15,53 | 0,2044 | 8,40 | 0,3572 / 31,71 |
| Revelio + 3D-PAB | 4,20 s (1,78×); 4,08 s (1,83×) a T100 | 18,6 %; 13,3 % a T100 | 25,5 GiB; 24,5 GiB a T100 | 17,81 | 0,1250 | 27,63 | 0,0140 / 2,39 |

## Requisitos de hardware

- VRAM pico reportada: 22,4 GiB con 3D-PAB denso sobre LTX-2.5 22B; 33,8 GiB sobre Wan2.2-5B; 25,5 GiB al componer con Revelio Video (24,5 GiB a 100 turnos).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para los backbones de mayor tamaño; una RTX 4090 (24 GB) queda al límite para LTX-2.5 22B con 3D-PAB denso (22,4 GiB) y no cabe para Wan2.2-5B (33,8 GiB).
- Consumer GPU: solo viable con LTX-2.5 22B y cuantización o descarga parcial; no hay datos de cuantización publicados.
- Opciones de despliegue: paquete Python `forceedit` (módulo `video_pab.py`) junto con la librería oficial `revelio`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusión de vídeo).
- Latencia: 4,20 s por paso de DiT con Revelio + 3D-PAB frente a 7,48 s en denso (8 pasos, 73 fotogramas, LTX-2.5 22B). No se publica throughput agregado ni latencia extremo a extremo del pipeline completo.

## Comparativa con modelos similares

| Modelo / método | Tipo | Parámetros | Ventana de vídeo | T100 PSNR (LTX-2.5) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| ForceEdit 3D-PAB | Método training-free sobre backbone | Depende del backbone (5B / 22B) | 73–81 fotogramas | 24,43 (denso); 27,63 (con Revelio) | Apache 2.0 | Repo de código + pesos base por separado |
| Revelio Video | Sparse editing sobre LTX-2.5 | 22B (backbone) | 73 fotogramas | 8,40 (pixel); 26,12 (latent) | No disponible en la información | `chih-hao-lin/revelio-ltx2-editanything` |
| 3D Emu Edit | Edición multi-turno sobre LTX-2.5 | 22B (backbone) | 73 fotogramas | 24,57 | No disponible en la información | No disponible |
| Vanilla (sin anclaje) | Línea base | 22B (backbone) | 73 fotogramas | 8,58 | No aplica | No aplica |

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB): es una implementación de método, no un modelo autónomo. Requiere descargar los backbones LTX-2.5, Lucy-Edit-Dev y, opcionalmente, Revelio Video.
- Los resultados de benchmarks provienen exclusivamente de la model card del autor; no hay validación independiente ni revisión por pares publicada en la información disponible.
- Solo se han evaluado dos backbones concretos (Wan2.2-5B y LTX-2.5 22B); no hay evidencia de generalización a otros modelos de difusión de vídeo.
- El modo `latent` requiere una única sesión 3D-VAE cerrada; el modo `pixel` reintroduce pérdida por re-codificación, lo que puede afectar a la fidelidad en cadenas muy largas.
- Riesgo de alucinación visual: al ser un método de edición guiado por texto, puede modificar regiones no solicitadas si `lambda_anchor` es demasiado bajo; el valor por defecto (0,90) prioriza la preservación sobre la flexibilidad de edición.
- No se declaran sesgos demográficos, culturales ni lingüísticos; los prompts de la model card están en inglés y no se especifican idiomas soportados.
- Requisitos de VRAM elevados para uso en consumer GPU; no hay datos de cuantización publicados que permitan reducir la huella.
- Licencia Apache 2.0 para el código del método, pero la licencia de los backbones (LTX-2.5, Lucy-Edit-Dev, Revelio) debe verificarse por separado antes de uso comercial.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-Video-3D-PAB
- Colección ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Código en GitHub (`forceedit/video_pab.py`): https://github.com/ming053l/ForceEdit
- Pesos de Revelio Video: https://huggingface.co/chih-hao-lin/revelio-ltx2-editanything
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Modelo base Lucy-Edit-Dev: https://huggingface.co/decart-ai/Lucy-Edit-Dev
