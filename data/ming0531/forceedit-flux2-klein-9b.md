# ming0531/ForceEdit-FLUX2-klein-9B

## Resumen

ForceEdit-FLUX2-klein-9B es un adaptador LoRA de rango 16 denominado Debiased Self-Forcing (DSF), desarrollado por ming0531 (Chia-Ming Lee y colaboradores), que se aplica sobre el modelo base black-forest-labs/FLUX.2-klein-9B para habilitar edición de imagen multi-turno de larga duración. El problema que resuelve es la degradación acumulativa que sufren los modelos de edición iterativa cuando se encadenan muchas instrucciones sucesivas: deriva de color, pérdida de detalle y explosión de memoria. ForceEdit escala la edición activa hasta 1.000 turnos consecutivos con memoria O(1).

El adaptador está pensado para integrarse en el pipeline de diffusers (`Flux2KleinPipeline`) y funciona en dos modos de paso de información entre turnos: `pixel` (re-codificación VAE, robusto ante fronteras de compresión PNG/JPEG) y `latent` (paso directo de latentes, sin pérdida VAE inter-turno). Además, compone de forma ortogonal con Revelio, un acelerador disperso del DiT, alcanzando hasta 4,44× de speed-up sin reentrenamiento. El repositorio pesa 0,1 GB y la licencia es Apache 2.0.

Es relevante ahora porque aborda un cuello de botella práctico de los modelos de edición de imagen: la estabilidad en cadenas largas. Frente a enfoques que solo miden ediciones aisladas, ForceEdit reporta métricas específicas de cadenas de 15 turnos (LME-15) y de 10 turnos con preservación de anclaje (A&P), lo que lo hace evaluable en escenarios de producción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre DiT de rectified flow (FLUX.2-klein-9B); Debiased Self-Forcing (DSF) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base FLUX.2-klein-9B tiene 9B según su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; contexto visual de edición multi-turno hasta 1.000 turnos activos) |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 según el ejemplo de la model card) |
| Idiomas soportados | no disponible (modelo de imagen; las instrucciones de edición son texto, idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; compatible con diffusers (carga mediante `load_forceedit_lora`) |

## Arquitectura y entrenamiento

ForceEdit es un adaptador LoRA de rango 16 que se fusiona linealmente en los pesos del DiT de FLUX.2-klein-9B antes de la inferencia, por lo que no añade latencia en tiempo de ejecución. La innovación central es el esquema Debiased Self-Forcing (DSF): un mecanismo de anclaje que corrige el sesgo acumulado a lo largo de la cadena de ediciones. Se controla mediante `lambda_anchor` (0,90 en los ejemplos) y un detector de deriva basado en el espacio de color Lab (`detector="lab"`). El modelo opera con 4 pasos de muestreo.

El adaptador permite dos modos de paso entre turnos. En modo `pixel`, cada frame se re-codifica desde imagen RGB de 8 bits, lo que lo hace adecuado para APIs sin estado y flujos que cruzan herramientas externas como Photoshop. En modo `latent`, los latentes se pasan directamente sin re-codificación VAE, logrando un PSNR de preservación de aproximadamente 60 dB y menor latencia, a cambio de exigir que el LoRA permanezca fusionado para evitar que el sesgo de color de primer plano se acumule. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Edición de imagen iterativa multi-turno con instrucciones en lenguaje natural, escalable hasta 1.000 turnos activos consecutivos con memoria O(1).
- Preservación de identidad y detalle en cadenas largas gracias al mecanismo de anclaje DSF (métricas LME-15 y A&P).
- Soporte de instrucciones de no-operación ("Keep the image as is.") para mantener el estado entre ediciones.
- Edición local y global combinada dentro de una misma cadena.
- Dos modos de paso entre turnos: `pixel` (re-codificación VAE, robusto ante PNG/JPEG) y `latent` (sin pérdida VAE, menor latencia).
- Composición ortogonal con Revelio para aceleración dispersa del DiT (hasta 4,44× de speed-up, 502 ms/turno a 512 px).
- Compatibilidad con el ecosistema diffusers mediante `Flux2KleinPipeline` y la API `ForceEditSession`.
- No se documentan capacidades de tool calling, agentes de texto, matemáticas ni audio; es un modelo exclusivamente de imagen.

## Casos de uso

- Herramientas de edición interactiva tipo Photoshop: el modo `pixel` permite encadenar ediciones con re-codificación PNG/JPEG entre pasos, lo que encaja en editores donde la imagen sale y vuelve a entrar en el pipeline en cada acción del usuario.
- APIs de edición sin estado: al tolerar fronteras de compresión de 8 bits, ForceEdit puede servir peticiones independientes que reconstruyen el estado desde la última imagen devuelta, sin mantener latentes en servidor.
- Pipelines automatizados de edición en lote: el modo `latent` con el LoRA fusionado permite cadenas largas sobre un único backbone sin pérdida VAE inter-turno (~60 dB de PSNR de preservación), útil para generación de variantes controladas.
- Prototipado de asistentes de imagen conversacionales: la API `ForceEditSession.run_chain` acepta listas de instrucciones sucesivas, lo que simplifica la construcción de demos multi-turno.
- Aceleración en producción con Revelio: la composición ortogonal con el acelerador disperso reduce el coste por turno a unos 502 ms a 512 px, relevante para servicios con requisitos de latencia ajustados.
- Investigación en estabilidad de edición iterativa: las métricas LME-15 y A&P con decenas de turnos permiten evaluar deriva de color y pérdida de detalle de forma reproducible frente a baselines como SpotEdit o Revelio.

## Benchmarks y rendimiento

Resultados reportados en la model card para FLUX.2-klein-9B con 4 pasos:

| Metodo | Passing | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | A&P PSNR@10 ↑ | A&P LPIPS@10 ↓ | A&P DRS / CC ↑ | Latencia (512 px) |
|---|---|---:|---:|---:|---:|---:|---:|
| Vanilla | Pixel | 29,07 | 0,0279 | 16,13 | 0,403 | 3,10 / 9,55 | 0,90 s |
| SpotEdit (CVPR26) | Pixel | 34,65 | 0,0148 | 20,15 | 0,281 | 3,52 / 9,80 | — |
| Revelio (arXiv 2026.12.07) | Pixel | 35,17 | 0,0147 | 20,16 | 0,282 | 3,53 / 9,89 | 0,50 s |
| ForceEdit (Ours) | Pixel | 41,76 | 0,0029 | 32,04 | 0,016 | 3,83 / 10,00 | 0,90 s |
| ForceEdit + Revelio | Pixel | — | — | 32,90 (1024 px) | 0,014 (1024 px) | — | 0,50 s (0,56×) |
| ForceEdit* (Ours) | Latent* | 59,94 | 0,0000 | 32,37 | 0,014 | — | <0,80 s |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el coste real de memoria lo determina el modelo base FLUX.2-klein-9B (9B parámetros), que en bfloat16 requiere del orden de decenas de GB de VRAM, aunque este dato no se especifica en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone se espera que requiera GPU de gama alta (A100, H100 o RTX 4090), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; depende del backbone FLUX.2-klein-9B y de la cuantización aplicada, no documentada.
- Opciones de despliegue: diffusers con `Flux2KleinPipeline`; carga del LoRA mediante `load_forceedit_lora` con fusión opcional (`fuse=True`); sesión de edición mediante `ForceEditSession` o `ForceEditRevelioSession`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia reportada: 0,90 s por turno a 512 px en modo estándar; 0,50 s por turno con Revelio (0,56× de la latencia base); menos de 0,80 s en modo `latent`. El speed-up del DiT con Revelio se reporta como 4,44×.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / cadena | LME-15 PSNR ↑ | A&P PSNR@10 ↑ | Licencia |
|---|---|---|---|---|---|---|
| ForceEdit-FLUX2-klein-9B | LoRA DSF sobre FLUX.2-klein-9B | rank 16 (base 9B) | hasta 1.000 turnos | 41,76 (pixel) / 59,94 (latent) | 32,04 / 32,37 | Apache 2.0 |
| Revelio (chih-hao-lin/revelio-klein-9b) | Acelerador disperso LoRA sobre FLUX.2-klein-9B | no disponible | no disponible | 35,17 | 20,16 | no disponible |
| SpotEdit (CVPR26) | Método de edición | no disponible | no disponible | 34,65 | 20,15 | no disponible |
| Vanilla FLUX.2-klein-9B | Modelo base | 9B | no disponible | 29,07 | 16,13 | no disponible |

## Limitaciones y advertencias

- En modo `latent` el LoRA debe permanecer fusionado; de lo contrario, el sesgo de color de primer plano puede acumularse a lo largo de cadenas largas.
- El modo `pixel` introduce re-codificación VAE en cada turno, con la consiguiente pérdida de fidelidad frente al modo `latent`.
- No se documentan sesgos conocidos del adaptador ni del backbone; al ser un modelo de imagen, puede reproducir sesgos presentes en los datos de entrenamiento de FLUX.2-klein-9B.
- Riesgo de alucinación visual: no evaluado en la información disponible; las métricas reportadas miden preservación y fidelidad, no corrección semántica de la edición.
- No se especifican idiomas soportados para las instrucciones de texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLUX.2-klein-9B tiene su propia licencia que debe verificarse por separado.
- El adaptador está acoplado a un backbone concreto (FLUX.2-klein-9B); no es portable a otros modelos sin reentrenamiento.
- Los benchmarks proceden de la propia model card del autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ming0531/ForceEdit-FLUX2-klein-9B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Paper (arXiv 2612.16323): https://arxiv.org/abs/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Colección ForceEdit en Hugging Face: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model Zoo ForceEdit (11 backbones): https://huggingface.co/ming0531/ForceEdit
- Código en GitHub: https://github.com/ming053l/ForceEdit
- Revelio (acelerador compatible): https://huggingface.co/chih-hao-lin/revelio-klein-9b
