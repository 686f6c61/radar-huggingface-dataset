# ming0531/ForceEdit-SenseNova-U1.5-8B

## Resumen

ForceEdit para SenseNova-U1.5-8B-MoT es un adaptador LoRA de rango 16 (194 MB) publicado por ming0531 que habilita edición de imagen multi-turno sostenida sobre el modelo base `sensenova/SenseNova-U1.5-8B-MoT`, un editor unificado basado en Mixture-of-Transformers (MoT) sin VAE que opera directamente en espacio de píxeles. El adaptador implementa la técnica Debiased Self-Forcing (DSF) descrita en el proyecto ForceEdit y está diseñado para ejecutarse en 8 pasos de muestreo con un escalado de LoRA recomendado de 1.00.

El problema que aborda es la degradación acumulativa en edición iterativa de imágenes: cuando un modelo recibe cientos de ediciones consecutivas, los métodos convencionales sufren drift, crecimiento de caché KV y pérdida de fidelidad. ForceEdit mantiene latencia y VRAM constantes (1,09 s por turno y 33,3 GiB según la model card) incluso escalando a 1.000 ediciones activas consecutivas, lo que lo posiciona como una pieza relevante para pipelines de edición interactiva de largo horizonte.

El adaptador se distribuye como pesos PEFT (`pytorch_lora_weights.safetensors` más `lora_meta.json`) bajo licencia Apache 2.0, con un tamaño de repositorio de 0,2 GB. Forma parte de un zoo de modelos ForceEdit con 11 backbones y requiere ejecutarse bajo recodificación en espacio de píxeles con PAB en espacio de píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre SenseNova-U1.5-8B-MoT, editor unificado MoT sin VAE con rectified flow |
| Parametros totales | 8B en el modelo base; adaptador LoRA de 194 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `pytorch_lora_weights.safetensors` + `lora_meta.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SenseNova-U1.5-8B-MoT, un editor de imágenes unificado basado en Mixture-of-Transformers que prescinde de VAE y trabaja con parches de píxeles. ForceEdit introduce Debiased Self-Forcing (DSF) como método de entrenamiento para edición multi-turno, con LoRA de rango 16 y 8 pasos de inferencia. La model card indica que debe ejecutarse siempre bajo recodificación `pixel` con PAB en espacio de píxeles (scripts `scripts/train_sensenova.py` y `forceedit/pab.py` del repositorio GitHub), lo que sugiere que el entrenamiento y la inferencia dependen de ese esquema de parcheado en píxeles.

La innovación principal es mantener latencia y VRAM constantes sin caché KV creciente: según los datos del autor, el método alcanza 1.000 ediciones activas consecutivas con 100% de adherencia dentro de caja (inside-box), a 1,09 s por turno y 33,3 GiB, frente a TailSteer (5,4× más lento) y MT Forcing con caché KV FIFO de 8 frames. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Edición de imagen multi-turno: aplica ediciones sucesivas sobre una misma imagen manteniendo coherencia a lo largo de cientos de turnos.
- Edición escalable a 1.000 turnos activos consecutivos con latencia y VRAM constantes según la model card (1,09 s/turno, 33,3 GiB).
- Edición en espacio de píxeles sin VAE (pixel-patch MoT), con recodificación `pixel` y PAB en espacio de píxeles.
- Inferencia en 8 pasos de muestreo con escalado LoRA recomendado de 1.00.
- Adherencia a instrucciones espaciales (inside-box adherence del 100% en ActiveEdit-1000 según el autor).
- Integración como adaptador PEFT sobre el modelo base SenseNova-U1.5-8B-MoT.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-step, visión general, audio ni modo thinking.

## Casos de uso

- Edición interactiva de imágenes en estudio: un usuario aplica correcciones sucesivas sobre una fotografía y el adaptador mantiene la fidelidad tras decenas o cientos de ediciones, gracias a la latencia constante de 1,09 s por turno.
- Herramientas de retoque por lotes con sesión larga: pipelines donde un operador encadena modificaciones sobre el mismo activo gráfico sin reiniciar el estado del modelo, aprovechando la ausencia de caché KV creciente.
- Edición guiada por regiones: casos donde se requiere adherencia estricta a una caja delimitadora (inside-box), como sustitución de objetos o recoloreado localizado, con la métrica de adherencia reportada por el autor.
- Prototipado de asistentes de edición conversacionales: integración del LoRA en un servicio que recibe instrucciones de edición en lenguaje natural turno a turno sobre una imagen persistente.
- Investigación en edición multi-turno: reproducción de los benchmarks LME-15, A&P y T200 del proyecto ForceEdit para comparar métodos de self-forcing y caché KV.
- Evaluación de robustez a largo horizonte: uso del adaptador como referencia en pruebas de estrés de 200 y 1.000 turnos para medir drift y degradación de fidelidad.
- Despliegue en infraestructura de gama alta: al requerir 33,3 GiB de VRAM según la model card, encaja en servidores con GPU de 40 GB o superiores para servicios de edición en producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (SenseNova-U1.5-8B-MoT, 8 pasos, recodificación en píxeles):

| Metodo | Pasos | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | A&P PSNR@10 ↑ | A&P COA@10 ↑ | T200 CLIP-I ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 8 | 29,47 | 0,0496 | 3,73 | 16,17 | — | 0,2435 | 1,09 s |
| TailSteer | 50 | 27,06 | 0,0910 | 5,24 | — | — | — | 5,91 s (5,4×) |
| MT Forcing (FIFO8 KV) | 8 | 25,39 | 0,0824 | 4,55 | 26,13 | 10,10% | — | 1,33 s (1,2×) |
| ForceEdit | 8 | 43,82 | 0,0051 | 0,88 | 29,15 | 78,00% | 0,9804 | 1,09 s (1,0×) |

## Requisitos de hardware

- VRAM estimada: 33,3 GiB según la model card del autor para el modelo base con el adaptador a 8 pasos.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el consumo de VRAM, encaja en A100 40 GB, A100 80 GB, H100 y GPUs profesionales con 40 GB o más.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) según el consumo reportado de 33,3 GiB; no se documentan variantes cuantizadas que lo permitan.
- Opciones de despliegue: no se detallan en la información disponible más allá de la librería PEFT y los scripts del repositorio GitHub (`scripts/train_sensenova.py`, `forceedit/pab.py`).
- Latencia y throughput: 1,09 s por turno de edición a 8 pasos según el autor, constante a lo largo de 1.000 turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LME-15 PSNR / T200 CLIP-I) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit (este adaptador) | LoRA r16 sobre 8B | no disponible | 43,82 / 0,9804 | Apache 2.0 | Hugging Face (ming0531) |
| TailSteer | no disponible | no disponible | 27,06 / no disponible | no disponible | no disponible |
| MT Forcing (FIFO8 KV) | no disponible | no disponible | 25,39 / no disponible | no disponible | no disponible |
| Vanilla (SenseNova-U1.5-8B-MoT sin adaptador) | 8B | no disponible | 29,47 / 0,2435 | Apache 2.0 (base) | Hugging Face (sensenova) |

## Limitaciones y advertencias

- El adaptador requiere ejecutarse bajo recodificación `pixel` con PAB en espacio de píxeles; no se garantiza el comportamiento correcto fuera de ese esquema.
- El consumo de VRAM reportado (33,3 GiB) impide su uso en GPUs de consumo de 24 GB sin cuantización adicional, que no se documenta.
- Los benchmarks provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- No se documentan sesgos conocidos, riesgos de alucinación visual ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SenseNova-U1.5-8B-MoT debe verificarse por separado para confirmar compatibilidad.
- No se detallan requisitos de versiones de PEFT, PyTorch ni del modelo base, lo que puede complicar la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ming0531/ForceEdit-SenseNova-U1.5-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Repositorio GitHub: https://github.com/ming053l/ForceEdit
