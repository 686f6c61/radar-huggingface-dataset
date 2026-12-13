# ming0531/ForceEdit-FLUX2-klein-4B

## Resumen

ForceEdit-FLUX2-klein-4B es un adaptador LoRA de rango 16 (46 MB, licencia Apache-2.0) desarrollado por ming0531 para el modelo base de edicion de imagen black-forest-labs/FLUX.2-klein-4B, que opera con 4 pasos de inferencia. Implementa la tecnica Debiased Self-Forcing (DSF) descrita en el paper ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns (arXiv 2612.16323), cuyo objetivo es eliminar la deriva de color acumulativa (color drift) que aparece cuando se encadenan decenas o cientos de ediciones sucesivas sobre una misma imagen.

El problema que resuelve es concreto: en cadenas de edicion multi-turno con re-codificacion a pixeles entre turnos, los modelos de difusion acumulan errores de reconstruccion VAE que degradan progresivamente el color y la fidelidad de la imagen. ForceEdit mantiene la coherencia visual a lo largo de 15-200+ turnos con memoria O(1), reduciendo el coste a 15,8 GiB de VRAM y 529 ms por turno, por debajo de los 689 ms y 16,0 GiB del modelo base sin adaptador.

El adaptador se integra en el pipeline Flux2KleinPipeline de diffusers mediante la libreria forceedit, fusionandose directamente en los pesos base (fuse=True) sin sobrecoste en tiempo de ejecucion. Forma parte del ForceEdit Model Zoo, que cubre 11 backbones distintos. Es relevante para desarrolladores que construyen herramientas de edicion iterativa de imagenes donde la consistencia a largo plazo es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre FLUX.2-klein-4B (rectified flow, difusion latente) |
| Parametros totales | No disponible (adaptador de 46 MB; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); soporta cadenas de 15-200+ turnos |
| Tipos de cuantizacion | No disponible; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | No disponible (las instrucciones de edicion son texto; el modelo base no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | LoRA compatible con diffusers (fusión en pesos base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado con la tecnica Debiased Self-Forcing (DSF) sobre el modelo base FLUX.2-klein-4B, que emplea una arquitectura de rectified flow en espacio latente con 4 pasos de inferencia. La innovacion central es el modulo PAB (configurable mediante PABConfig con parametros como lambda_anchor=0.90 y detector="lab"), que ancla la generacion para corregir la deriva de color acumulativa entre turnos. El sistema permite dos modos de paso de informacion entre turnos: "pixel" (re-codificacion a pixeles, con perdida VAE) y "latent" (sin perdida VAE, para cadenas automatizadas cerradas).

El mecanismo incluye un reinicio global automatico cuando el detector identifica cambios globales en la instruccion (por ejemplo, cambiar la iluminacion a atardecer), evitando que la correccion de deriva interfiera con ediciones que afectan a toda la imagen. El adaptador se fusiona en los pesos base con un factor de escala configurable (scale=0.75 en el ejemplo), de modo que no anade latencia en inferencia. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Edicion de imagen multi-turno: aplica cadenas de instrucciones de edicion sucesivas sobre una imagen de origen manteniendo la coherencia visual.
- Eliminacion de deriva de color acumulativa en cadenas largas (15-200+ turnos con re-codificacion a pixeles).
- Memoria O(1): el coste de memoria no crece con la longitud de la cadena de edicion.
- Edicion local (anadir, quitar o modificar objetos) y edicion global (cambio de iluminacion, reinicio automatico).
- Deteccion automatica de ediciones globales mediante detector en espacio Lab.
- Modo de paso latente sin perdida VAE para cadenas automatizadas cerradas.
- Instrucciones de no-operacion ("Keep the image as is") que preservan la imagen sin degradacion.
- Integracion con diffusers mediante Flux2KleinPipeline y la libreria forceedit.

## Casos de uso

- Herramientas de edicion iterativa de imagen para diseno grafico: el usuario aplica decenas de retoques sucesivos sobre una misma imagen y ForceEdit evita que el color se degrade turno a turno, algo critico cuando el resultado final debe coincidir con la paleta original.
- Automatizacion de pipelines de retoque por lotes: cadenas de 200+ ediciones programaticas con memoria O(1) y 529 ms por turno permiten procesar grandes volumenes sin que la calidad caiga en los ultimos pasos.
- Prototipado de productos de e-commerce: modificar fondos, anadir o quitar elementos y ajustar iluminacion de forma secuencial sobre fotos de producto manteniendo la fidelidad cromatica del articulo.
- Investigacion en edicion de imagen multi-turno: el adaptador sirve como referencia reproducible para estudiar la deriva de color y las tecnicas de self-forcing, con demo publica y codigo en GitHub.
- Edicion asistida por agentes: el modo de paso latente sin perdida VAE permite encadenar ediciones automaticas dentro de un flujo cerrado donde un agente decide la siguiente instruccion sin intervencion humana.
- Generacion de variaciones consistentes de una escena: aplicar cambios de vestuario, objetos o ambiente sobre un mismo encuadre preservando la identidad visual a lo largo de toda la secuencia.
- Herramientas creativas interactivas: integracion en interfaces donde el usuario edita en tiempo real y necesita respuesta subsegundo (529 ms por turno) con consumo de VRAM contenido (15,8 GiB).

## Benchmarks y rendimiento

Resultados publicados en la model card para FLUX.2-klein-4B con 4 pasos y re-codificacion a pixeles:

| Metodo | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | VLM Qual / Pres ↑ | Latencia / VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 28,01 | 0,0330 | 5,45 | 0,5124 | 0,4464 | — | 689 ms · 16,0 GiB |
| Emu Edit | 31,02 | 0,0211 | 4,02 | 0,2798 | 0,6621 | 3,75 / — | 701 ms · 16,0 GiB |
| PAB only (training-free) | 32,53 | 0,0143 | 3,42 | — | — | — | 701 ms · 16,0 GiB |
| ForceEdit (Ours) | 41,31 | 0,0038 | 1,23 | 0,0008 | 0,9958 | 5,00 / 5,00 | 529 ms · 15,8 GiB |

ForceEdit mejora el PSNR de 28,01 (Vanilla) a 41,31 y reduce el ΔE de 5,45 a 1,23 en cadenas de 15 turnos, ademas de bajar el LPIPS a 0,0008 en el test de 200 turnos (T200) frente a 0,5124 del modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de edicion de imagen.

## Requisitos de hardware

- VRAM estimada: 15,8 GiB en bfloat16 con el adaptador fusionado (frente a 16,0 GiB del modelo base).
- GPU recomendadas: tarjetas con al menos 16 GiB de VRAM, como A100, H100 o RTX 4090 (24 GiB). El modelo base es de 4B parametros.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 16 GiB o mas (por ejemplo, RTX 4080 Super de 16 GiB, al limite).
- Opciones de despliegue: diffusers con Flux2KleinPipeline y la libreria forceedit; demo publica en Hugging Face Spaces.
- Latencia y throughput: 529 ms por turno segun la model card, con memoria O(1) independiente de la longitud de la cadena.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / cadena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-FLUX2-klein-4B | LoRA sobre FLUX.2-klein-4B | 46 MB (base 4B) | 15-200+ turnos | Apache-2.0 | Hugging Face, GitHub, demo |
| FLUX.2-klein-4B (Vanilla) | Modelo base de edicion | 4B | No optimizado para cadenas largas | No disponible en la informacion | Hugging Face |
| Emu Edit | Modelo de edicion | No disponible | No disponible | No disponible | No disponible |
| PAB only | Metodo training-free | No aplica | No disponible | No disponible | No disponible |

ForceEdit se distingue de las alternativas por su enfoque especifico en cadenas largas (hasta 1.000 turnos segun el titulo del paper), su licencia Apache-2.0 y su adaptador ligero de 46 MB que no anade latencia al fusionarse. No se dispone de datos suficientes para comparar con otros adaptadores de edicion multi-turno de la misma categoria.

## Limitaciones y advertencias

- El adaptador depende del modelo base FLUX.2-klein-4B; no funciona de forma autonoma y hereda las limitaciones de este.
- Los benchmarks publicados son del propio autor; no se dispone de validacion independiente en la informacion proporcionada.
- El modo "pixel" introduce perdida VAE; para cadenas cerradas automatizadas se recomienda el modo "latent", que puede comportarse de forma distinta.
- El detector de ediciones globales (espacio Lab) puede clasificar incorrectamente instrucciones ambiguas y disparar un reinicio no deseado.
- No se declaran idiomas soportados para las instrucciones de edicion; el rendimiento multilingue es desconocido.
- Riesgo de alucinacion visual: el modelo puede introducir o eliminar elementos no solicitados en ediciones complejas, como cualquier modelo de difusion.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base FLUX.2-klein-4B antes de desplegar en produccion.
- El repositorio muestra 87 descargas y 0 likes, lo que indica adopcion temprana y poca validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-FLUX2-klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Paper (arXiv 2612.16323): https://arxiv.org/abs/2612.16323
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en vivo (Space): https://huggingface.co/spaces/ming0531/ForceEdit
- Coleccion ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model Zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
