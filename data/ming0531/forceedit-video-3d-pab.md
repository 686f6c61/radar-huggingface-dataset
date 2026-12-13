# ming0531/ForceEdit-Video-3D-PAB

## Resumen

ForceEdit 3D-PAB es una técnica de edición de vídeo multi-turno zero-shot y training-free publicada por ming0531 (Chia-Ming Lee y colaboradores) bajo licencia Apache 2.0. No se trata de un modelo con pesos propios: es un método de inferencia (3D Progressive Anchor Blending) que se aplica sobre backbones de difusión vídeo-a-vídeo existentes, concretamente Wan2.2-5B (variante `Lucy-Edit-Dev`, 81 fotogramas) y LTX-2.5 22B (variante `EditAnything v2`, 73 fotogramas). El repositorio de Hugging Face ocupa 0.0 GB porque no redistribuye pesos: los pesos oficiales de Revelio Video se descargan desde `chih-hao-lin/revelio-ltx2-editanything`.

El problema que resuelve es la degradación acumulada en cadenas de edición de vídeo de muchos turnos: colapso espacial y parpadeo temporal (flicker) cuando se encadenan decenas o cientos de ediciones sobre el mismo clip. 3D-PAB ancla progresivamente las representaciones latentes entre turnos para mantener la coherencia, y además es composable de forma ortogonal con Revelio Video, logrando aceleraciones de 1.78×–1.83× en el tiempo del DiT con un VRAM prácticamente constante.

Es relevante ahora porque permite edición de vídeo multi-turno de hasta 100 turnos sin reentrenar ni añadir LoRAs, sobre dos familias de modelos abiertas ampliamente usadas (Wan y LTX-Video), y porque su combinación con sparse editing (Revelio) reduce los tokens activos al 18.6 % manteniendo o mejorando la fidelidad respecto al método denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Método de inferencia (anchor blending) sobre backbones DiT de difusión vídeo (rectified flow); no es un modelo con arquitectura propia |
| Parametros totales | Depende del backbone: 5B (Wan2.2 `Lucy-Edit-Dev`) o 22B (LTX-2.5 `EditAnything v2`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 81 fotogramas (Wan2.2-5B) o 73 fotogramas (LTX-2.5 22B) por clip |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la edición es sobre vídeo; los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | No redistribuye pesos; consume pesos de los backbones (formato del backbone correspondiente) |

## Arquitectura y entrenamiento

ForceEdit 3D-PAB no entrena ningún parámetro: es un procedimiento de inferencia training-free que opera sobre el proceso de difusión de un backbone vídeo-a-vídeo basado en rectified flow (Wan2.2-5B y LTX-2.5 22B). La innovación central es el Progressive Anchor Blending (PAB) en 3D, que mezcla las representaciones del clip original (ancla) con las del clip editado de forma progresiva a lo largo de la cadena de turnos, con un coeficiente configurable `lambda_anchor` (0.90 en el ejemplo de la model card). Esto evita que el error se acumule turno tras turno y elimina el colapso espacial y el parpadeo temporal en cadenas largas.

El método admite dos modos de paso de información entre turnos: `pixel` (re-codificación a píxeles, por defecto) y `latent` (paso 3D-VAE en sesión cerrada, marcado con asterisco en los benchmarks). Además es ortogonalmente composable con Revelio Video: la combinación `Revelio + 3D-PAB` aplica sparse editing (solo el 18.6 % de tokens activos) sobre el anclaje progresivo, reduciendo el tiempo del DiT de 7.48 s a 4.20 s (1.78×) y bajando el VRAM de 22.4 GiB a 25.5 GiB en el caso denso de referencia. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF/DPO porque el método no entrena.

## Capacidades

- Edición de vídeo multi-turno zero-shot: cadenas de hasta 100 turnos sobre el mismo clip sin reentrenar.
- Edición guiada por prompt de texto en inglés, manteniendo regiones no editadas (p. ej. "keeping the painter and studio unchanged").
- Coherencia espacial y temporal sostenida: PSNR y SSIM altos a T10 y T100, con flicker reducido.
- Composición con sparse editing vía Revelio Video para acelerar la inferencia del DiT.
- Dos modos de paso entre turnos: re-codificación a píxeles (`pixel`) y latente (`latent`, 3D-VAE).
- Compatibilidad nativa con los backbones Wan2.2-5B (`Lucy-Edit-Dev`) y LTX-2.5 22B (`EditAnything v2`).
- API de sesión (`ForceEditRevelioVideoSession`) con `run_chain` para encadenar ediciones y `save_current` para exportar el clip resultante.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Postproducción de vídeo iterativa: un editor aplica decenas de cambios sucesivos (iluminación, vestuario, fondo) sobre el mismo plano sin que el clip se degrade, gracias al anclaje progresivo que mantiene PSNR en torno a 24 dB a T100 en LTX-2.5.
- Prototipado rápido de variantes creativas: con `run_chain` se generan varias versiones de una misma escena (por ejemplo, cambiar el cuadro del pintor por un paisaje montañoso y luego por un bosque otoñal) conservando el resto del encuadre.
- Edición de vídeo en producción con presupuesto de VRAM ajustado: sobre LTX-2.5 22B el método denso cabe en 22.4 GiB y la variante Revelio + 3D-PAB en 25.5 GiB, lo que permite desplegarlo en una única GPU de 24–32 GiB.
- Aceleración de pipelines de edición existentes: al componerse con Revelio Video se obtiene 1.78× de speed-up en el DiT con solo el 18.6 % de tokens activos, útil para lotes grandes de clips.
- Investigación en edición de vídeo multi-turno: sirve como baseline training-free reproducible para comparar estrategias de anclaje (pixel vs latent) y de sparse editing.
- Demostraciones interactivas: la model card enlaza un Space de Hugging Face que permite probar la edición encadenada sin infraestructura propia.
- Restauración y corrección de clips cortos: con 73–81 fotogramas por clip, encaja en corrección de planos publicitarios, clips de redes sociales o secuencias de animación.

## Benchmarks y rendimiento

Datos de la model card (Tabla 3, re-codificación a píxeles y latente):

| Backbone | Metodo | Passing | T10 PSNR | T10 SSIM | T10 Flicker | T100 PSNR | T100 Flicker | Peak VRAM |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Wan2.2-5B (`Lucy-Edit-Dev`, 81f) | Vanilla | Pixel | 18.14 | 0.532 | 4.52 | — | — | 33.7 GiB |
| Wan2.2-5B | ForceEdit 3D-PAB | Pixel | 28.27 | 0.923 | 2.66 | — | — | 33.8 GiB |
| LTX-2.5 22B (`EditAnything v2`, 73f) | Vanilla | Pixel | 12.35 | 0.758 | 8.29 | 8.58 | 19.39 | 22.4 GiB |
| LTX-2.5 22B | 3D Emu Edit | Pixel | 15.37 | 0.814 | 6.59 | 24.57 | 2.84 | 22.4 GiB |
| LTX-2.5 22B | Revelio Video (oficial) | Pixel | 15.53 | 0.803 | 7.20 | 8.40 | 31.71 | 25.7 GiB |
| LTX-2.5 22B | ForceEdit 3D-PAB | Pixel | 18.71 | 0.902 | 4.80 | 24.43 | 2.59 | 22.4 GiB |
| LTX-2.5 22B | Revelio* Video | Latent* | 17.30 | 0.848 | 6.81 | 26.12 | 2.54 | 25.7 GiB |
| LTX-2.5 22B | ForceEdit* 3D-PAB* | Latent* | 18.94 | 0.902 | 5.07 | 24.45 | 2.63 | 22.4 GiB |

Composición ortogonal con Revelio Video (Tabla 30b, LTX-2.5 22B, 8 pasos, 73f):

| Metodo | Tiempo DiT (speed-up) | Tokens activos | VRAM | T10 PSNR | T10 LPIPS | T100 PSNR | T100 LPIPS / Flicker |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dense 3D-PAB (ref.) | 7.48 s (1.00×) | 100.0% | 22.4 GiB | 18.71 | 0.1041 | 24.43 | 0.0184 / 2.59 |
| Revelio Video (oficial, pixel) | 4.21 s (1.77×) | 18.8% | 25.7 GiB | 15.53 | 0.2044 | 8.40 | 0.3572 / 31.71 |
| Revelio + 3D-PAB | 4.20 s (1.78×), 4.08 s (1.83×) a T100 | 18.6% (13.3% a T100) | 25.5 GiB (24.5 GiB a T100) | 17.81 | 0.1250 | 27.63 | 0.0140 / 2.39 |

## Requisitos de hardware

- VRAM estimada: 22.4 GiB para el método denso sobre LTX-2.5 22B; 25.5 GiB para Revelio + 3D-PAB (24.5 GiB a T100); 33.7–33.8 GiB sobre Wan2.2-5B con clips de 81 fotogramas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para el backbone de 22B; en consumer, una RTX 4090 de 24 GB queda justa para LTX-2.5 denso (22.4 GiB) y no cabe para Wan2.2-5B con 81 fotogramas (33.8 GiB).
- Cabe en consumer GPU: sí para LTX-2.5 22B en RTX 4090 (24 GB) en modo denso; no para Wan2.2-5B a 81 fotogramas.
- Opciones de despliegue: paquete `forceedit` (GitHub `ming053l/ForceEdit`) junto con `revelio` (`chih-hao-lin/revelio`); API de sesión `ForceEditRevelioVideoSession`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a difusión vídeo).
- Latencia y throughput: 7.48 s por paso de DiT en denso (8 pasos, 73f); 4.20 s con Revelio + 3D-PAB (1.78×) y 4.08 s a T100 (1.83×).

## Comparativa con modelos similares

| Metodo | Backbone | Parametros | Contexto (fotogramas) | T10 PSNR | T100 PSNR | Licencia | Entrenamiento |
|---|---|---|---:|---:|---:|---|---|
| ForceEdit 3D-PAB | LTX-2.5 22B | 22B | 73 | 18.71 | 24.43 | Apache 2.0 | Training-free |
| Revelio Video (oficial) | LTX-2.5 22B | 22B | 73 | 15.53 | 8.40 | No disponible | Sparse editing |
| 3D Emu Edit | LTX-2.5 22B | 22B | 73 | 15.37 | 24.57 | No disponible | No disponible |
| ForceEdit 3D-PAB | Wan2.2-5B (`Lucy-Edit-Dev`) | 5B | 81 | 28.27 | — | Apache 2.0 | Training-free |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y ejecutar los backbones Wan2.2-5B o LTX-2.5 22B, con sus propios requisitos de VRAM y licencias.
- Los pesos de Revelio Video no se redistribuyen en este repositorio; se obtienen de `chih-hao-lin/revelio-ltx2-editanything` y quedan sujetos a su licencia.
- Longitud de clip limitada a 73–81 fotogramas por edición; no se documenta soporte para vídeos más largos.
- Los prompts de ejemplo están en inglés; no se declaran idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación visual: como todo modelo de difusión, puede introducir cambios no solicitados en regiones que el prompt pide conservar.
- El modo `latent` obtiene mejores métricas a T10 pero ligeramente peores a T100 frente al modo `pixel` en flicker (2.63 vs 2.59); la elección del modo afecta al resultado.
- El rendimiento depende fuertemente del backbone y del número de pasos (los benchmarks usan 8 pasos); no se documentan resultados con otros valores.
- La licencia Apache 2.0 cubre este repositorio, pero el uso comercial combinado con Revelio o con los backbones debe verificarse por separado.
- No se han publicado datos sobre sesgos, robustez frente a prompts adversarios ni evaluación cualitativa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-Video-3D-PAB
- Paper (arXiv 2612.16323): https://arxiv.org/abs/2612.16323
- Project page: https://ming053l.github.io/ForceEdit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Colección ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Código en GitHub: https://github.com/ming053l/ForceEdit
- Pesos de Revelio Video: https://huggingface.co/chih-hao-lin/revelio-ltx2-editanything
- Código de Revelio: https://github.com/chih-hao-lin/revelio
- Backbone LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Backbone Lucy-Edit-Dev: https://huggingface.co/decart-ai/Lucy-Edit-Dev
