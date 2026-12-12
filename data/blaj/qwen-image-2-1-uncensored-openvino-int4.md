# blaj/Qwen-Image-2.1-Uncensored-OpenVINO-INT4

## Resumen

Qwen-Image-2.1 Uncensored OpenVINO INT4 es una compilacion en formato OpenVINO IR del modelo de generacion de imagenes Qwen-Image-2.1, publicada por el usuario blaj en Hugging Face. Se trata de una cuantizacion INT4 asimetrica pensada para ejecutar text-to-image en GPUs integradas Intel Arc, con un consumo de memoria medido de 7,1 GB de RSS pico. El modelo base es Qwen/Qwen-Image-2.1, desarrollado por el equipo Qwen de Alibaba, y la modificacion principal consiste en sustituir el codificador de texto Qwen3-VL original por una version abliterated procedente de pottokao/Qwen-Image-2.1-Text-Encoder-Heretic.

La particularidad tecnica mas relevante es que el proceso de "uncensoring" se aplica exclusivamente en la ruta de embeddings del prompt: el transformer, el VAE y el codificador visual son los componentes originales sin modificar. Esto reduce el riesgo de degradacion de la calidad visual, ya que solo cambia la interpretacion del texto de entrada. El autor verifica la abliteracion comparando los embeddings generados por ambos codificadores para un mismo prompt, con diferencias medias absolutas de 10,13 y maximas de 1550,99.

El modelo es relevante para desarrolladores que necesitan generar imagenes sin las restricciones de contenido del modelo original y que disponen de hardware Intel con OpenVINO, especialmente en entornos de GPU integrada donde las alternativas de mayor precision no caben. El repositorio ocupa 12,9 GB y la licencia heredada es qwen-research, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (text-to-image) con codificador de texto Qwen3-VL, transformer de difusion, VAE y codificador visual; exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica (text_encoder, text_encoder_i2i, transformer); INT8 (vision_encoder, vae_decoder, vae_encoder) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (heredada de Qwen-Image-2.1) |
| Formato de pesos | OpenVINO IR (compatible con OVDiffusionPipeline de optimum-intel) |

Desglose de componentes y tamanos:

| Componente | Precision | Tamano |
|---|---|---|
| text_encoder | INT4 asim | 3,9 GB |
| text_encoder_i2i | INT4 asim | 3,9 GB |
| transformer | INT4 asim | 3,5 GB |
| vision_encoder | INT8 | 553 MB |
| vae_decoder | INT8 | 243 MB |
| vae_encoder | INT8 | 76 MB |
| Total | mixta | ~13 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un pipeline de difusion para generacion de imagenes, no un modelo de lenguaje. La arquitectura subyacente de Qwen-Image-2.1 combina un codificador de texto basado en Qwen3-VL, un transformer de difusion para la generacion de latentes, un VAE para decodificar a pixeles y un codificador visual para tareas de edicion con imagenes de referencia. En esta build, el codificador de texto ha sido reemplazado por una version abliterated (procedente de pottokao/Qwen-Image-2.1-Text-Encoder-Heretic) que elimina los comportamientos de rechazo del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica de esta build es el proceso de conversion: exportacion del codificador de texto abliterated a IR fp16 con optimum (57 s, 14,4 GB), compresion a INT4 con NNCF usando group_size=-1 (obligatorio, ya que 128 y 64 lanzan InvalidGroupSizeError) y sustitucion de los directorios text_encoder y text_encoder_i2i en un pipeline INT4 ya convertido. El autor documenta que la exportacion completa del pipeline de 33 GB agota la memoria (exit 137) en una maquina de 30 GB, por lo que es necesario exportar por componentes.

## Capacidades

- Generacion de imagenes text-to-image con resoluciones configurables (verificado a 512x512 y con soporte de 1024x1024 en el ejemplo de uso).
- Edicion de imagenes con una o dos imagenes de referencia, mediante el slot text_encoder_i2i y el parametro image.
- Generacion sin restricciones de contenido gracias al codificador de texto abliterated, que modifica la ruta de embeddings del prompt.
- Ejecucion en GPUs integradas Intel Arc mediante OpenVINO, con compilacion a dispositivo GPU.
- Control de reproducibilidad mediante semilla en el generador de torch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio, al tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Generacion de arte conceptual sin filtros: el modelo permite a estudios y artistas explorar prompts que el modelo original rechazaria, manteniendo la calidad del transformer y el VAE originales. Adecuado para prototipado rapido en equipos con GPUs Intel Arc.
- Edicion de imagenes por referencia en local: con una o dos imagenes de referencia y el slot text_encoder_i2i, se pueden realizar ediciones guiadas por texto sin enviar datos a servicios en la nube, util para material sensible o confidencial.
- Despliegue en portatiles con GPU integrada: el consumo pico de 7,1 GB de RSS y los 12,9 s por imagen a 512x512 y 10 pasos lo hacen viable en equipos Intel Core Ultra sin GPU dedicada.
- Investigacion sobre abliteration en modelos multimodales: la build permite estudiar como afecta la sustitucion del codificador de texto a la fidelidad prompt-imagen, comparando embeddings y resultados con el modelo stock.
- Generacion de contenido para videojuegos y narrativa interactiva: la ausencia de rechazos permite generar assets para escenas de ficcion adulta o violenta dentro de un flujo de trabajo controlado por el desarrollador.
- Pruebas de pipelines OpenVINO en CI: el formato IR y la integracion con optimum-intel permiten automatizar pruebas de regresion de calidad de imagen en infraestructura Intel sin depender de CUDA.
- Demos educativas de difusion cuantizada: util para explicar el impacto de la cuantizacion INT4 en la calidad final comparando con el modelo base en fp16.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Intel Core Ultra 7 258V (Arc 130V/140V iGPU, 8 nucleos, 30 GB de RAM):

| Prueba | Resultado |
|---|---|
| Carga del pipeline | 43,5 s |
| 512x512, 10 pasos | 12,9 s (1,29 s/paso) |
| RSS pico | 7,1 GB |
| Edicion con una referencia, 6 pasos (en caliente) | 23,8 s |
| Edicion con dos referencias, 6 pasos (en caliente) | 36,9 s |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 13 GB de pesos en disco; el autor mide 7,1 GB de RSS pico durante la inferencia a 512x512, aunque el ejemplo de uso a 1024x1024 puede requerir mas memoria.
- GPU recomendadas: GPUs integradas Intel Arc (verificado en Arc 130V/140V de Core Ultra 7 258V); previsiblemente compatible con GPUs dedicadas Intel Arc y con CPU mediante OpenVINO, aunque no se documenta.
- Cabe en consumer GPU: si, en iGPU Intel Arc con al menos 16 GB de RAM compartida; no se documenta compatibilidad con GPUs NVIDIA o AMD en esta build.
- Opciones de despliegue: OpenVINO mediante OVDiffusionPipeline de optimum-intel, con compilacion a dispositivo GPU. Requiere diffusers y optimum-intel desde main y OpenVINO 2026.5.0 nightly.
- Latencia y throughput: 1,29 s por paso a 512x512 en la iGPU de referencia; la carga inicial del pipeline es de 43,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 Uncensored OpenVINO INT4 (este) | no disponible | no disponible | OpenVINO IR INT4/INT8 | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | safetensors (fp16, ~33 GB) | qwen-research | Hugging Face, oficial |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | no disponible | no disponible | safetensors | no disponible | Hugging Face, comunitario |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al modelo base es la cuantizacion INT4 (menor huella de memoria) y el codificador de texto abliterated (sin rechazos), a costa de posibles cambios de comportamiento no documentados en detalle.

## Limitaciones y advertencias

- La abliteration se aplica solo en el codificador de texto; el resto del pipeline es el modelo stock, por lo que los sesgos visuales del modelo original persisten.
- El codificador de texto abliterated es un artefacto comunitario y conlleva cambios de comportamiento mas alla de la eliminacion de rechazos, no cuantificados en la model card.
- La licencia qwen-research heredada condiciona el uso comercial; es responsabilidad del usuario revisar sus terminos antes de desplegar en produccion.
- La generacion de contenido sin censura es responsabilidad del usuario; el autor lo indica explicitamente.
- La edicion de imagenes solo esta verificada a 512x512 con una y dos referencias; resoluciones mayores y el potenciador de prompts de edicion no estan verificados.
- El parametro output_resolution debe fijarse a 512 en edicion, ya que el valor por defecto (1024) puede agotar la memoria de la GPU en la decodificacion del VAE.
- Es necesario usar un pipeline nuevo para edicion y fijar pipe.text_encoder = None antes de la primera llamada.
- Requiere un stack nightly (diffusers y optimum-intel desde main, OpenVINO 2026.5.0 nightly) y Python 3.12 para la conversion; en Python 3.14 la exportacion falla con un TypeError documentado.
- No se documentan idiomas soportados ni resultados de benchmarks estandar, lo que limita la evaluacion objetiva de la calidad frente al modelo base.
- El repositorio tiene 0 descargas, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-Uncensored-OpenVINO-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador de texto abliterated: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Write-up completo de la conversion: https://devnotes.page/how-to-convert-qwen-image-2-1-to-openvino-ir-and-build-an-uncensored-version
- Perfil del autor: https://huggingface.co/blaj
