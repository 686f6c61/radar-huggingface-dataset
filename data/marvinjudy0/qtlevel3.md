# Marvinjudy0/QTLevel3

## Resumen

QTLevel3 es una aplicación de edición de imágenes construida sobre la pipeline Qwen-Image-Edit-2511, empaquetada como Space de Gradio (SDK 6.32.0, Python 3.12) y publicada por el usuario Marvinjudy0 en Hugging Face. No se trata de un modelo de lenguaje con pesos propios, sino de un ensamblaje de inferencia que combina un transformer en formato diffusers (linoyts/Qwen-Image-Edit-Rapid-AIO), un LoRA de destilación Lightning de 4 pasos de lightx2v, un segmentador SAM2.1-hiera-tiny residente en CPU y una capa de gestión de adaptadores LoRA persistentes.

El objetivo declarado es la edición de imágenes por regiones: el usuario hace clic sobre la imagen de entrada, SAM2.1 segmenta la zona seleccionada y la edición se recompone de vuelta de modo que todo lo que queda fuera de la máscara permanece idéntico píxel a píxel. Incluye además un flujo específico de cambio de ropa ("outfit swap") con prompting de estado objetivo.

La relevancia es limitada y de nicho: se trata de una demo de investigación con etiqueta `not-for-all-audiences`, sin licencia declarada, sin pipeline definido en los metadatos y con cero descargas. Es un artefacto de aplicación, no un modelo publicable como base para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión para edición de imágenes (Qwen-Image-Edit-2511) con transformer en formato diffusers (Rapid-AIO merge) y LoRA Lightning de destilación |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (el LoRA Lightning se cita en fp32; el resto de precisión no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA y transformer en formato diffusers); pesos base no incluidos en el repo |

## Arquitectura y entrenamiento

La pieza central es Qwen-Image-Edit-2511, un modelo de edición de imágenes de la familia Qwen-Image, cargado a través de un merge en formato diffusers denominado Rapid-AIO. Sobre esa base se fusiona al arranque un LoRA Lightning de 4 pasos (V1.0, fp32) de lightx2v, tras lo cual se elimina la maquinaria PEFT para que el delta quede horneado en los pesos y no exista una capa fusionada que bloquee la aplicación posterior de otros adaptadores. El scheduler sigue el contrato de destilación Lightning: shift=3, dynamic shifting, shift_terminal=None y 4 pasos de inferencia.

La innovación técnica destacable no está en el modelo sino en la orquestación: al hornear el LoRA Lightning se libera la ranura de adaptadores, de modo que un LoRA de usuario cargado después sí se aplica de forma efectiva. Esa carga acepta un repo de Hugging Face, un enlace o ID de versión de Civitai o una URL directa a un safetensors, con reparación automática de claves (inyección de alpha y filtrado de claves). El segmentador SAM2.1-hiera-tiny se mantiene residente en CPU de forma deliberada: un SAM2 en CUDA se empaquetaría en cada ventana de ZeroGPU y provocaría OOM. No se aportan datos sobre el entrenamiento original de Qwen-Image-Edit ni sobre el dataset del LoRA Lightning.

## Capacidades

- Edición de imágenes guiada por prompt sobre una imagen de entrada, con 4 pasos de muestreo gracias al LoRA Lightning destilado.
- Segmentación interactiva por clic mediante SAM2.1-hiera-tiny, con puntos de adición y exclusión para proteger zonas concretas.
- Composición regional: los píxeles donde alpha == 0 permanecen exactos, de modo que la edición queda confinada a la máscara.
- Cambio de ropa ("outfit swap"): selección de una región de ropa no vacía y descripción de la prenda sustituta, manteniendo pose, cuerpo, cara, vista y fondo.
- Prompting de estado objetivo para el outfit swap, solicitando la prenda completa con costuras y pliegues naturales.
- Gestión de adaptadores LoRA persistentes con nombre, carga única, descarga explícita y control deslizante de intensidad en vivo.
- Prompt negativo corto de estilo QTlv2 (`blurry,low quality,identity drift`), desactivado por defecto y aplicado solo cuando CFG > 1.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso

- Retoque localizado de producto: seleccionar con clic la zona del envase y reemplazar la etiqueta manteniendo intactos el fondo, la iluminación y el resto de la escena gracias a la composición por alpha.
- Prueba virtual de vestuario: usar el flujo de outfit swap para sustituir una prenda por otra descrita en texto (por ejemplo, "chaqueta azul marino sobre camisa blanca") conservando la pose del sujeto.
- Limpieza de imágenes de archivo: segmentar un objeto no deseado y regenerar solo esa región, evitando alteraciones en el resto del encuadre.
- Prototipado rápido de variantes visuales: con 4 pasos de inferencia y CFG 1.0 por defecto, iterar sobre una misma máscara con distintos prompts de edición.
- Experimentación con LoRA de terceros: cargar adaptadores desde Civitai o Hugging Face y ajustar su intensidad en caliente para estudiar su efecto sobre la edición, aprovechando que la base horneada no bloquea la fusión.
- Demostración docente de segmentación + edición: el segmentador en CPU permite clics sin consumir cuota de GPU, lo que abarata el uso interactivo en un Space público.
- Evaluación comparativa de estrategias de prompting negativo: activar o desactivar el negativo corto y comprobar su efecto solo cuando CFG > 1, con la etiqueta de ejecución indicando si se aplicó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El Space declara ZeroGPU en modalidad `xlarge` para la generación y `large` para la carga de LoRA; las descargas de LoRA se ejecutan fuera de la tarjeta para no consumir cuota.
- El segmentador SAM2.1-hiera-tiny reside en CPU, por lo que los clics de segmentación no consumen cuota de GPU.
- VRAM estimada para inferencia: no disponible. No se especifican precisiones ni tamaño del transformer, por lo que no es posible calcularla.
- GPU recomendadas: no disponible más allá de la asignación de ZeroGPU del Space.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: Gradio (app_file `app-region2.py`, sdk_version 6.32.0, Python 3.12) sobre ZeroGPU; no se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión.
- Latencia y throughput: no disponible; solo se indica que la generación usa 4 pasos con CFG 1.0 por defecto.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTLevel3 | Aplicación Gradio sobre Qwen-Image-Edit-2511 + LoRA Lightning | 4 | Imagen + prompt + máscara SAM2.1 | no disponible | Space de Hugging Face, 0 descargas |
| Qwen/Qwen-Image-Edit-2511 | Modelo base de edición de imágenes | no disponible | Imagen + prompt | no disponible en la informacion proporcionada | Hugging Face |
| linoyts/Qwen-Image-Edit-Rapid-AIO | Merge en formato diffusers | no disponible | Imagen + prompt | no disponible en la informacion proporcionada | Hugging Face |
| lightx2v/Qwen-Image-Edit-2511-Lightning | LoRA de destilación | 4 (V1.0 fp32) | Adaptador sobre el base | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Etiqueta `not-for-all-audiences` y declaración explícita de merge "NSFW-capable", restringido a mayores de 18 años; inadecuado para entornos sin control de edad.
- El autor indica explícitamente que no existe preset de nudificación ni de desnudado; cualquier uso en ese sentido queda fuera del diseño declarado.
- Licencia no declarada: no hay base legal clara para uso comercial, redistribución o despliegue en producción.
- Sin pipeline declarado en los metadatos de Hugging Face y con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No se especifican parámetros, precisión ni VRAM, lo que impide planificar el despliegue fuera del Space original.
- La calidad depende de la máscara: una selección incompleta de la silueta antigua y la deseada en outfit swap puede producir costuras o artefactos en el borde.
- El prompt negativo solo se aplica con CFG > 1; con el valor por defecto de 1.0 no tiene efecto, lo que puede confundir a quien espere su influencia.
- El segmentador en CPU limita la interactividad frente a una implementación en GPU y puede añadir latencia por clic.
- Riesgo de deriva de identidad en ediciones de rostro o cuerpo pese al término `identity drift` del prompt negativo; no hay métricas publicadas que lo cuantifiquen.
- Idiomas soportados no declarados: se desconoce el comportamiento del prompt en castellano.
- Dependencia de la disponibilidad y cuota de ZeroGPU, lo que condiciona la reproducibilidad del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Marvinjudy0/QTLevel3
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Transformer Rapid-AIO: https://huggingface.co/linoyts/Qwen-Image-Edit-Rapid-AIO
- LoRA Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
