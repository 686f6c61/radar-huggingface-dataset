# ming0531/ForceEdit-FLUX2-klein-9B

## Resumen

ForceEdit-FLUX2-klein-9B es un adaptador LoRA de rango 16 entrenado con la técnica Debiased Self-Forcing (DSF) sobre el modelo base black-forest-labs/FLUX.2-klein-9B, un modelo de difusión de tipo rectified flow para edición de imágenes. Lo desarrolla ming0531 (Chia-Ming Lee y colaboradores) como parte del ForceEdit Model Zoo, que agrupa 11 backbones bajo la misma metodología. El problema que aborda es la degradación acumulativa en cadenas de edición multi-turno: sin mecanismos de anclaje, cada paso de edición introduce deriva y pérdida de fidelidad respecto a la imagen original.

La innovación central es permitir cadenas de hasta 1.000 ediciones consecutivas activas con memoria O(1), manteniendo la imagen de referencia anclada mediante un parámetro lambda_anchor (0.90 por defecto) y un detector de cambios en espacio Lab. El LoRA se fusiona linealmente en los pesos base de FLUX.2-klein-9B, de modo que no añade latencia en tiempo de inferencia, y compone de forma ortogonal con el acelerador Revelio para alcanzar hasta 4,44× de speed-up en el DiT (502 ms por turno a 512 px).

El modelo se distribuye con licencia Apache 2.0, ocupa 0,1 GB en el repositorio (solo los pesos del adaptador) y se integra a través de la librería diffusers y el paquete forceedit. Está pensado para pipelines de edición iterativa de imágenes donde la consistencia entre turnos es crítica, como herramientas interactivas, APIs sin estado o flujos de trabajo de retoque fotográfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre DiT rectified-flow FLUX.2-klein-9B |
| Parametros totales | no disponible (adaptador de 0,1 GB; el base es un modelo de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; cadena de hasta 1.000 turnos de edición) |
| Tipos de cuantizacion | no disponible (pesos bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible (modelo de imagen, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA compatible con diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se fusiona en los pesos del DiT de FLUX.2-klein-9B, un transformer de difusión con formulación rectified flow. La técnica Debiased Self-Forcing (DSF) entrena el adaptador para que, en cada turno de una cadena de edición, el modelo reciba como entrada la imagen resultante del turno anterior sin acumular sesgo de color o deriva estructural. El mecanismo se apoya en un anclaje latente (lambda_anchor = 0.90) y en un detector de cambios en espacio Lab que decide qué regiones se modifican y cuáles se preservan.

El modelo soporta dos modos de paso entre turnos: `pixel`, que re-codifica la imagen a través del VAE y es adecuado para APIs sin estado y flujos que cruzan fronteras de PNG/JPEG de 8 bits; y `latent`, que pasa directamente el latente sin re-codificación y elimina la pérdida inter-turno del VAE (PSNR de conservación de ~60 dB), recomendado para cadenas automatizadas sobre un único backbone. El LoRA se fusiona antes de adjuntar los LoRA de Revelio (predictor y ejecutor), lo que permite composición ortogonal sin reentrenamiento. No se especifican en la información disponible el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Edición de imágenes multi-turno con cadenas de hasta 1.000 ediciones consecutivas activas y memoria O(1).
- Edición localizada (sparse editing) con preservación de regiones no afectadas mediante anclaje latente y detector Lab.
- Edición global y mixta (local + global) dentro de la misma cadena.
- Composición ortogonal con el acelerador Revelio para speed-up del DiT de hasta 4,44×.
- Dos modos de paso entre turnos: `pixel` (re-codificación VAE, tolerante a fronteras de formato) y `latent` (sin pérdida VAE, menor latencia).
- Compatibilidad con flujos de Photoshop y herramientas externas mediante el modo `pixel`.
- Soporte de instrucciones de no-edición ("Keep the image as is.") para mantener el estado sin modificar la imagen.
- Integración con diffusers mediante la clase Flux2KleinPipeline y el paquete forceedit.

## Casos de uso

- Herramientas interactivas de retoque fotográfico: el modo `pixel` permite encadenar ediciones sucesivas en una UI donde el usuario aplica cambios uno tras otro, con anclaje que evita la deriva de color y estructura a lo largo de decenas de turnos.
- APIs sin estado de edición de imágenes: al re-codificar a pixel entre turnos, el servicio puede recibir y devolver PNG/JPEG en cada petición sin mantener estado en servidor, manteniendo la consistencia gracias al anclaje DSF.
- Flujos de trabajo en Photoshop o herramientas externas: la compatibilidad con fronteras de formato de 8 bits permite integrar el modelo en pipelines donde la imagen pasa por otras aplicaciones entre ediciones.
- Cadenas automatizadas de edición sobre un único backbone: el modo `latent` con PSNR de conservación de ~60 dB y latencia inferior a 0,80 s por turno es adecuado para procesos por lotes que aplican cientos de ediciones sin intervención humana.
- Generación de variaciones controladas de producto: aplicar secuencias de ediciones locales (añadir o quitar objetos, cambiar colores) manteniendo el resto de la escena intacto, útil en catálogos de e-commerce.
- Aceleración de pipelines de edición en producción: la composición con Revelio (502 ms por turno a 512 px, hasta 4,44× de speed-up) permite desplegar edición iterativa con latencias compatibles con aplicaciones en tiempo real.
- Investigación en edición multi-turno: el modelo sirve como referencia reproducible para comparar métodos de anclaje y deriva en cadenas largas, con benchmarks publicados (LME-15, A&P).

## Benchmarks y rendimiento

Resultados publicados en la model card para FLUX.2-klein-9B a 4 pasos:

| Metodo | Passing | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | A&P PSNR@10 ↑ | A&P LPIPS@10 ↓ | A&P DRS / CC ↑ | Latencia (512px) |
|---|---|---:|---:|---:|---:|---:|---:|
| Vanilla | Pixel | 29,07 | 0,0279 | 16,13 | 0,403 | 3,10 / 9,55 | 0,90 s |
| SpotEdit (CVPR26) | Pixel | 34,65 | 0,0148 | 20,15 | 0,281 | 3,52 / 9,80 | — |
| Revelio (arXiv 2026.12.07) | Pixel | 35,17 | 0,0147 | 20,16 | 0,282 | 3,53 / 9,89 | 0,50 s |
| ForceEdit | Pixel | 41,76 | 0,0029 | 32,04 | 0,016 | 3,83 / 10,00 | 0,90 s |
| ForceEdit + Revelio | Pixel | — | — | 32,90 (1024px) | 0,014 (1024px) | — | 0,50 s (0,56×) |
| ForceEdit* | Latent | 59,94 | 0,0000 | 32,37 | 0,014 | — | <0,80 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base FLUX.2-klein-9B de 9B parámetros en bfloat16 requiere del orden de 18-20 GB solo para pesos, más memoria para activaciones y VAE. El adaptador LoRA añade 0,1 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño del base, se requiere al menos una GPU con 24 GB o más (RTX 4090, A100, H100) para inferencia en bfloat16 sin cuantización.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en bfloat16 con gestión cuidadosa de memoria; no confirmado en la información disponible.
- Opciones de despliegue: diffusers con Flux2KleinPipeline, paquete forceedit (ForceEditSession, ForceEditRevelioSession), fusión del LoRA con load_forceedit_lora(..., fuse=True). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput: 0,90 s por turno a 512 px en modo pixel; 0,50 s por turno con Revelio; menos de 0,80 s en modo latent; 502 ms por turno a 512 px con ForceEdit + Revelio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-FLUX2-klein-9B | LoRA DSF rango 16 | 9B (FLUX.2-klein-9B) | Edición multi-turno hasta 1.000 turnos, O(1) memoria | Apache 2.0 | Hugging Face |
| Revelio (chih-hao-lin/revelio-klein-9b) | LoRA acelerador | 9B (FLUX.2-klein-9B) | Aceleración sparse del DiT (4,44×) | no disponible | Hugging Face |
| SpotEdit (CVPR26) | Método de edición | no disponible | Edición localizada por regiones | no disponible | paper CVPR26 |
| Vanilla FLUX.2-klein-9B | Modelo base | 9B | Edición directa sin anclaje | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado (10 de diciembre de 2026) sin validación comunitaria independiente.
- El adaptador solo funciona sobre el base FLUX.2-klein-9B; no es transferible a otros backbones sin reentrenamiento.
- El modo `latent` requiere mantener el LoRA fusionado para evitar que el sesgo de color en primer plano se acumule en cadenas largas.
- El modo `pixel` introduce pérdida de re-codificación VAE entre turnos; para cadenas largas con máxima fidelidad se recomienda `latent`.
- No se especifican sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación visual (introducción de elementos no solicitados) no cuantificado en la información disponible; el detector Lab y el anclaje mitigan la deriva, pero no se documentan tasas de fallo.
- No se documentan idiomas soportados (modelo de imagen; las instrucciones de edición se procesan presumiblemente en inglés, no confirmado).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base FLUX.2-klein-9B tiene su propia licencia que debe verificarse por separado.
- Los benchmarks publicados son del propio autor; no hay replicación independiente de los resultados de LME-15 y A&P.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ming0531/ForceEdit-FLUX2-klein-9B
- Modelo base FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- ForceEdit Model Zoo: https://huggingface.co/ming0531/ForceEdit
- Revelio (acelerador compatible): https://huggingface.co/chih-hao-lin/revelio-klein-9b
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Código en GitHub: https://github.com/ming053l/ForceEdit
