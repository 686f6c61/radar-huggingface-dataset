# ming0531/ForceEdit-FLUX1-Kontext-dev

## Resumen

ForceEdit es un adaptador LoRA de rango 16 (aproximadamente 50 MB) para el modelo de edicion de imagen FLUX.1-Kontext-dev de Black Forest Labs. Lo desarrolla ming0531 y esta disenado especificamente para escalar la edicion de imagen multi-turno, es decir, cadenas de instrucciones secuenciales sobre una misma imagen (anadir un objeto, mantener la imagen, eliminar otro objeto, etc.) sin que la calidad se degrade a lo largo de la cadena. La innovacion declarada es el metodo Debiased Self-Forcing (DSF), que estabiliza el modelo base en regimenes de muchas iteraciones.

El adaptador se presenta como compatible con Revelio Kontext (chih-hao-lin/revelio-kontext-dev) y puede combinarse con el mediante la clase `ForceEditRevelioKontextSession`, en modos de paso `pixel` y `latent`. El LoRA se fusiona linealmente en los pesos del modelo base, por lo que no anade sobrecarga en tiempo de inferencia. Se distribuye bajo licencia Apache 2.0 y esta pensado para usarse con la libreria diffusers.

Su relevancia actual radica en que ataca un problema poco cubierto por los modelos de edicion de imagen: la consistencia en cadenas largas de ediciones. Los benchmarks publicados por el autor muestran mejoras sustanciales frente al modelo base (vanilla) y frente a alternativas como Emu Edit, VAE-LFA o FreqEdit en pruebas de hasta 200 turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre FLUX.1-Kontext-dev (transformer de difusion con rectified flow) |
| Parametros totales | no disponible (adaptador de aproximadamente 50 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

ForceEdit no es un modelo completo, sino un adaptador LoRA de rango 16 que se aplica sobre FLUX.1-Kontext-dev, un transformer de difusion basado en rectified flow especializado en edicion de imagen condicionada por instrucciones. El adaptador se fusiona linealmente en los pesos del modelo base, de modo que la inferencia no requiere pasos adicionales ni memoria extra en tiempo de ejecucion.

El entrenamiento emplea el metodo Debiased Self-Forcing (DSF), segun la model card. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion principal es el entrenamiento para cadenas multi-turno largas: el modelo se evalua en pruebas de estres de hasta 200 turnos (stress test T200), y el adaptador esta disenado para mantener la fidelidad de la imagen a lo largo de ediciones encadenadas. Ademas, se declara compatible con Revelio Kontext mediante una sesion especifica que soporta modos de paso `pixel` y `latent`.

## Capacidades

- Edicion de imagen condicionada por instrucciones de texto (image-to-image).
- Edicion multi-turno: cadenas de instrucciones secuenciales sobre una misma imagen.
- Mantenimiento de la imagen ante instrucciones de no cambio ("Keep the image as is").
- Fusion lineal con el modelo base sin sobrecarga en inferencia.
- Composicion con Revelio Kontext via `ForceEditRevelioKontextSession`, en modo `pixel` y `latent`.
- Edicion dispersa (sparse editing) y edicion solo en espacio latente (latent-only), segun los tags.
- Compatible con la libreria diffusers.

## Casos de uso

- Edicion iterativa de producto en fotografia comercial: un disenador puede encadenar instrucciones (cambiar el fondo, anadir un accesorio, eliminar un reflejo) manteniendo la identidad del producto gracias a la estabilidad en cadenas largas.
- Retoque fotografico por pasos en flujos de trabajo profesionales: en lugar de una unica instruccion compleja, el usuario aplica ajustes incrementales y el adaptador preserva el resto de la imagen.
- Generacion de variaciones controladas para catalogos de e-commerce: cadenas de edicion sobre una imagen base para producir multiples versiones coherentes entre si.
- Previsualizacion de cambios en diseno de interiores: el usuario anade o elimina muebles de forma secuencial y el modelo mantiene la coherencia de la escena.
- Edicion asistida en herramientas creativas integradas con diffusers: el adaptador se carga junto al modelo base y se expone como funcion de edicion multi-turno en una interfaz.
- Investigacion en edicion de imagen multi-turno: el modelo sirve como referencia para comparar metodos de estabilizacion de cadenas largas (hasta 200 turnos en los benchmarks publicados).
- Composicion con Revelio Kontext en pipelines de edicion avanzada que requieran ambos adaptadores simultaneamente.

## Benchmarks y rendimiento

Resultados publicados por el autor para FLUX.1-Kontext-dev con re-codificacion en pixel:

| Metodo | LME-15 LPIPS (menor mejor) | LME-15 PSNR (mayor mejor) | T200 LPIPS (menor mejor) | T200 CLIP-I (mayor mejor) | T200 DINO (menor mejor) | VLM Qual / Pres |
|---|---:|---:|---:|---:|---:|---:|
| Vanilla | 0.1834 | 20.69 | 0.6769 | 0.3974 | 0.9986 | no disponible |
| Emu Edit | no disponible | no disponible | 0.3513 | 0.8352 | no disponible | 3.00 / no disponible |
| VAE-LFA | no disponible | no disponible | 0.8074 | 0.4750 | no disponible | 1.00 / no disponible |
| FreqEdit | no disponible | no disponible | 0.6456 | 0.3667 | no disponible | 1.25 / no disponible |
| ForceEdit | 0.1570 | 26.91 | 0.3415 | 0.8676 | 0.3382 | 5.00 / 4.00 |

## Requisitos de hardware

- VRAM: no disponible de forma especifica; depende del modelo base FLUX.1-Kontext-dev, que requiere una GPU con memoria suficiente para un transformer de difusion de gran tamano (tipicamente 16-24 GB en precision reducida, dato no confirmado en la informacion disponible).
- El adaptador en si ocupa aproximadamente 50 MB y se fusiona en los pesos, por lo que no incrementa el consumo de memoria en inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; se recomienda consultar los requisitos oficiales de FLUX.1-Kontext-dev.
- Despliegue: libreria diffusers; compatible con la sesion `ForceEditRevelioKontextSession`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento T200 (LPIPS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForceEdit (este) | LoRA sobre FLUX.1-Kontext-dev | aproximadamente 50 MB de adaptador | no disponible | 0.3415 | Apache 2.0 | Hugging Face |
| Revelio Kontext | Adaptador compatible | no disponible | no disponible | no disponible | no disponible | Hugging Face (chih-hao-lin/revelio-kontext-dev) |
| Emu Edit | Modelo de edicion | no disponible | no disponible | 0.3513 | no disponible | no disponible |
| FreqEdit | Metodo de edicion | no disponible | no disponible | 0.6456 | no disponible | no disponible |
| VAE-LFA | Metodo de edicion | no disponible | no disponible | 0.8074 | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere el modelo base FLUX.1-Kontext-dev; no funciona de forma autonoma.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez fuera de los benchmarks del autor.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede introducir elementos no solicitados o alterar regiones que deberian permanecer intactas, especialmente en cadenas muy largas.
- Los benchmarks publicados son del propio autor; no se dispone de evaluacion independiente.
- No se especifican idiomas soportados para las instrucciones de texto; la model card no lo detalla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLUX.1-Kontext-dev tiene sus propias condiciones que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La compatibilidad con Revelio Kontext depende de pesos de terceros que no se redistribuyen en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-FLUX1-Kontext-dev
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- Revelio Kontext: https://huggingface.co/chih-hao-lin/revelio-kontext-dev
- Coleccion ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
