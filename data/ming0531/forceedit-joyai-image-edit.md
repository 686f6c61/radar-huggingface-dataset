# ming0531/ForceEdit-JoyAI-Image-Edit

## Resumen

ForceEdit-JoyAI-Image-Edit es un adaptador LoRA de rango 16 (aproximadamente 60 MB) desarrollado por ming0531 que se aplica sobre el modelo base jdopensource/JoyAI-Image-Edit-Diffusers para edicion de imagenes multi-turno. Implementa la tecnica Debiased Self-Forcing (DSF) descrita en el paper ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns (arXiv:2612.16323), cuyo objetivo es evitar la degradacion acumulativa de la imagen a lo largo de cadenas largas de ediciones iterativas.

El problema que resuelve es la deriva y el deterioro progresivo que sufren los modelos de edicion de imagen cuando se encadenan decenas o cientos de pasos de edicion sobre la misma imagen. Segun los datos del autor, el adaptador reduce el LPIPS en la prueba LME-15 en un 96 por ciento (de 0,0446 a 0,0016) y eleva el PSNR en 20,6 dB (de 26,04 a 46,62 dB), manteniendo calidad estable hasta 200 turnos.

El modelo se distribuye como pesos LoRA en formato safetensors para la libreria diffusers, con licencia Apache 2.0, y esta pensado para integrarse en el pipeline del modelo base JoyAI-Image-Edit, que emplea una arquitectura de doble codificador (VAE y VLM) con 3D-RoPE y 40 capas en el backbone de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre difusion rectified-flow con doble codificador (VAE + VLM) y 3D-RoPE, backbone de 40 capas (JoyAI-Image-Edit) |
| Parametros totales | No disponible (adaptador LoRA de aproximadamente 60 MB; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base opera sobre imagenes; no se especifica ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; el modelo base admite las cuantizaciones de diffusers, no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se inyecta en el modelo base JoyAI-Image-Edit-Diffusers, un modelo de difusion con formulacion rectified-flow y arquitectura de doble codificador: un VAE para la reconstruccion pixel a pixel y un VLM para la comprension semantica de la instruccion de edicion. El backbone emplea 3D-RoPE y consta de 40 capas. El entrenamiento aplica la tecnica Debiased Self-Forcing (DSF), que segun el paper corrige el sesgo de exposicion acumulado en la generacion autoregresiva de ediciones encadenadas.

La inferencia se realiza en 16 pasos y requiere sincronizar ambos flujos (VAE y VLM) mediante el mecanismo dual-encoder PAB incluido en el repositorio (forceedit/pab.py). El autor recomienda una escala de LoRA de 1,00. El adaptador se ha evaluado con re-codificacion a nivel de pixel y demuestra estabilidad en cadenas de hasta 200 turnos, aunque el titulo del paper hace referencia a 1.000 turnos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Edicion de imagenes multi-turno: aplica instrucciones de edicion sucesivas sobre una misma imagen manteniendo la fidelidad a lo largo de cientos de turnos.
- Estabilidad a largo plazo: evita la deriva acumulativa y la degradacion de color y estructura en cadenas largas de edicion.
- Preservacion de identidad visual: mantiene alta similitud semantica con la imagen original (CLIP-I de 0,9956 en la prueba de 200 turnos).
- Fidelidad pixel a pixel: alcanza PSNR de 46,62 dB y LPIPS de 0,0016 en la prueba LME-15.
- Integracion con diffusers: se carga como pesos LoRA sobre el modelo base mediante la API estandar de diffusers.
- Compatibilidad con el pipeline dual-encoder del modelo base: sincroniza los flujos VAE y VLM mediante PAB.
- No se documentan capacidades de tool calling, agentes, vision adicional, audio ni modo de razonamiento explicito.

## Casos de uso

- Edicion iterativa de producto en comercio electronico: un operador aplica cambios sucesivos de fondo, iluminacion y encuadre sobre una foto de catalogo sin que la imagen se degrade tras decenas de iteraciones, gracias a la estabilidad de 200 turnos documentada.
- Postproduccion fotografica asistida: retoques encadenados de color, eliminacion de objetos y ajustes de composicion sobre una misma toma, manteniendo coherencia con el original (CLIP-I alto).
- Generacion de variaciones controladas en diseno grafico: partir de un asset y aplicar una secuencia larga de modificaciones guiadas por texto conservando la identidad visual de la pieza.
- Restauracion y limpieza de imagenes en pipelines por lotes: el adaptador mantiene fidelidad pixel a pixel (PSNR alto) al aplicar correcciones repetidas, adecuado para procesos automatizados.
- Prototipado rapido en estudios creativos: explorar cadenas de ediciones sobre un concepto sin perder la referencia original, reduciendo el numero de regeneraciones desde cero.
- Investigacion en edicion de imagen multi-turno: sirve como referencia reproducible para comparar tecnicas de estabilizacion (DSF, PAB) frente a metodos como Emu Edit, VAE-LFA o FreqEdit.
- Integracion en demos interactivas: el Space oficial permite probar el flujo de edicion encadenada con el modelo base y el adaptador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre jdopensource/JoyAI-Image-Edit-Diffusers, 16 pasos, con re-codificacion a nivel de pixel:

| Metodo | LME-15 PSNR | LME-15 LPIPS | LME-15 dE | T200 LPIPS | T200 CLIP-I | T200 DINO | VLM Q/P | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 26,04 | 0,0446 | 5,21 | 0,7287 | 0,3257 | 0,9660 | no disponible | 8.210 ms |
| Emu Edit (CVPR24) | 27,49 | 0,0493 | 2,75 | 0,3062 | 0,6051 | no disponible | 3,00 / no disponible | 8.210 ms |
| VAE-LFA (2026.05.07) | 25,06 | 0,0677 | 6,35 | 0,6811 | 0,2975 | no disponible | 2,25 / no disponible | 8.210 ms |
| FreqEdit (CVPR26) | 26,27 | 0,0484 | 5,37 | 0,6213 | 0,3387 | no disponible | 2,25 / no disponible | 8.210 ms |
| DSF only | 34,69 | 0,0145 | 2,26 | no disponible | no disponible | no disponible | no disponible | 8.510 ms |
| PAB only (sin entrenamiento) | 33,30 | 0,0127 | 1,51 | no disponible | no disponible | no disponible | no disponible | 8.249 ms |
| ForceEdit (propuesto) | 46,62 | 0,0016 | 0,55 | 0,0003 | 0,9956 | 0,2164 | 5,00 / 5,00 | 8.595 ms |

## Requisitos de hardware

- VRAM estimada: 48,5 GiB segun el autor para el pipeline completo (modelo base mas adaptador) en la configuracion evaluada.
- GPU recomendadas: no se especifican modelos concretos; por el uso de memoria observado se requiere una GPU de gama profesional con al menos 48 GiB, como A100 80 GB o H100.
- GPU de consumo: no cabe en GPUs de consumo habituales (RTX 4090 de 24 GB) en la configuracion documentada, salvo que se apliquen optimizaciones de memoria no detalladas.
- Opciones de despliegue: diffusers con carga de pesos LoRA sobre el modelo base; el repositorio incluye el modulo forceedit/pab.py para la sincronizacion dual-encoder. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de imagen).
- Latencia: aproximadamente 8.595 ms por turno en la configuracion de referencia (frente a 8.210 ms del modelo base sin adaptador).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | LME-15 PSNR | T200 LPIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ForceEdit-JoyAI-Image-Edit | LoRA sobre difusion dual-encoder | aprox. 60 MB (adaptador) | no disponible | 46,62 | 0,0003 | Apache 2.0 | Hugging Face |
| Emu Edit (CVPR24) | Edicion de imagen | no disponible | no disponible | 27,49 | 0,3062 | no disponible | no disponible |
| VAE-LFA | Edicion de imagen | no disponible | no disponible | 25,06 | 0,6811 | no disponible | no disponible |
| FreqEdit (CVPR26) | Edicion de imagen | no disponible | no disponible | 26,27 | 0,6213 | no disponible | no disponible |

## Limitaciones y advertencias

- Depende del modelo base jdopensource/JoyAI-Image-Edit-Diffusers; no funciona de forma autonoma y requiere cargar los pesos LoRA sobre dicho pipeline.
- El requisito de memoria (48,5 GiB de VRAM) limita su uso a hardware profesional y encarece el despliegue en produccion.
- La latencia por turno (aproximadamente 8,6 s) puede ser alta para aplicaciones interactivas en tiempo real.
- Los benchmarks publicados proceden del propio autor; no se dispone de evaluaciones independientes en la informacion proporcionada.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni riesgos especificos de alucinacion visual.
- No se documentan idiomas soportados ni capacidades multilingues.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de un uso comercial.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica adopcion muy temprana y escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ming0531/ForceEdit-JoyAI-Image-Edit
- Modelo base: https://huggingface.co/jdopensource/JoyAI-Image-Edit-Diffusers
- Paper (arXiv:2612.16323): https://arxiv.org/abs/2612.16323
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en vivo (Space): https://huggingface.co/spaces/ming0531/ForceEdit
- Coleccion ForceEdit en Hugging Face: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model zoo ForceEdit (11 backbones): https://huggingface.co/ming0531/ForceEdit
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
