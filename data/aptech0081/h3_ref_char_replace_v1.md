# aptech0081/h3_ref_char_replace_v1

## Resumen

H3 Character Swap LoRA v1.1 es un adaptador LoRA de bajo rango desarrollado por el usuario aptech0081 para el modelo de generación de vídeo MiniMax-H3, concretamente para la variante ref2va (referencia a vídeo con audio). Su función es sustituir a una o varias personas presentes en un vídeo corto por personajes definidos mediante imágenes de referencia, manteniendo la escena, el movimiento de cámara, la acción y la pista de audio del vídeo original. El adaptador se publica como complemento del modelo base de MiniMaxAI y se distribuye con un workflow listo para ComfyUI.

El modelo resuelve un problema concreto de los pipelines de edición de vídeo generativa: la sustitución de identidad controlada por referencia visual, sin necesidad de reentrenar el modelo base ni de describir el personaje únicamente con texto. La LoRA incorpora un token disparador (`ero_swap`) y una sintaxis de prompt específica que el nodo de prompt del autor genera automáticamente. Está entrenada a 736x416 píxeles, 24 fps y clips de 3, 5 y 10 segundos, con entre 3 y 9 imágenes de referencia por clip.

La relevancia actual del adaptador radica en que opera sobre MiniMax-H3, un modelo de vídeo con audio integrado, y lo hace dentro del ecosistema ComfyUI, lo que facilita su integración en flujos de posproducción existentes. El repositorio ocupa 0,5 GB e incluye dos variantes del LoRA: la completa (298 MB) y una versión reducida por rango de Frobenius 0,99 (102 MB) que sacrifica nitidez a cambio de tamaño. La licencia es la MiniMax-H3 Community License Agreement, no una licencia de código abierto estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión MiniMax-H3 ref2va |
| Parámetros totales | no disponible (el LoRA completo pesa 298 MB; la variante reducida, 102 MB) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El LoRA se distribuye en safetensors; el modelo base se usa en int8 (`minimax_h3_ref2va_int8_convrot`, text encoder `qwen3vl_32b_minimax_h3_int8_convrot`, VAE de vídeo int8 y VAE de audio fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es una LoRA que se aplica sobre MiniMax-H3 en su variante ref2va, un modelo de difusión para generación de vídeo con audio a partir de referencias visuales. El pipeline completo, tal como lo describe el autor, combina el modelo de difusión principal en int8, un text encoder basado en Qwen3-VL de 32B en int8, dos VAE (uno de vídeo en int8 y uno de audio en fp32) y una LoRA adicional de aceleración de 8 pasos (`MiniMax-H3-Ref2VA-Acc-8Step_comfy`). La inferencia se realiza en 8 pasos, lo que reduce el coste computacional frente a muestreos más largos.

El entrenamiento de la LoRA se realizó sobre pares de sustitución que incluyen acciones que el modelo base no contempla de forma nativa. Los datos se estructuraron a resolución 736x416, 24 fps, con clips de 3, 5 y 10 segundos y entre 3 y 9 imágenes de referencia por clip. El adaptador utiliza un token disparador específico, `ero_swap`, que el nodo de prompt añade automáticamente. La sintaxis del prompt permite indicar qué persona se sustituye mediante descripciones posicionales (`the woman on the left`, `the man in the foreground`) y admite la sustitución simultánea de dos personas, con un reparto de imágenes por personaje controlado mediante el parámetro `Their pictures start at`. No se especifican en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un adaptador de este tipo.

## Capacidades

- Sustitución de identidad en vídeo: reemplaza a una persona del vídeo fuente por un personaje definido con 1 a 9 imágenes de referencia.
- Preservación de escena y movimiento: la escena, la cámara, la acción y el audio del vídeo original se mantienen, con el personaje sustituido integrado en ellos.
- Sustitución múltiple: permite reemplazar a dos personas a la vez, con descripciones posicionales diferenciadas y conjuntos de imágenes separados por personaje.
- Control selectivo: permite indicar qué personas permanecen en la escena (`People who stay`) y dónde está la persona a sustituir (`Who they replace`).
- Asignación semántica de referencias: cada imagen de referencia puede etiquetarse para un atributo concreto (cara, pelo, cuerpo, vestimenta).
- Generación de vídeo con audio: hereda del modelo base la capacidad de producir pista de audio sincronizada, ya que el pipeline incluye un VAE de audio dedicado.
- Sincronización temporal: el nodo TARA-H3 mantiene el movimiento alineado con el vídeo fuente, con modo de redistribución y 50 % de descarte de tokens.
- Integración en ComfyUI: se distribuye con un workflow JSON funcional y depende de tres paquetes de nodos personalizados.
- Idioma: el prompt y las instrucciones están en inglés; no se documenta soporte multilingüe.

## Casos de uso

- Posproducción de vídeo publicitario: sustituir a un actor por un personaje de marca en un clip ya rodado, manteniendo la iluminación, el encuadre y el audio originales, sin repetir el rodaje.
- Creación de contenido para redes sociales: generar variantes de un mismo vídeo con distintas identidades a partir de imágenes de referencia, útil para pruebas A/B de creatividades con personajes ficticios.
- Prototipado de personajes en animación: validar el aspecto de un personaje diseñado previamente (por ejemplo, con H3 Character Sheet Creator) dentro de escenas reales antes de comprometer recursos de producción.
- Doblaje y localización visual: adaptar un clip para una versión regional sustituyendo al protagonista por un personaje asociado al mercado objetivo, conservando la pista de audio.
- Educación y formación: recrear escenarios con personajes ficticios en lugar de personas reales, reduciendo problemas de consentimiento de imagen en materiales docentes.
- Investigación en generación de vídeo: estudiar el comportamiento de LoRAs de sustitución de identidad sobre modelos con audio integrado, con un pipeline reproducible en ComfyUI y parámetros documentados.
- Iteración rápida en estudios pequeños: el flujo de 8 pasos a 736x416 y clips de 5 segundos permite generar borradores en tiempos contenidos antes de un render de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El LoRA completo ocupa 298 MB; la variante reducida, 102 MB. El coste real de VRAM lo determina el modelo base, no el adaptador.
- El pipeline requiere cargar simultáneamente el modelo de difusión MiniMax-H3 ref2va en int8, el text encoder Qwen3-VL de 32B en int8 y dos VAE (vídeo int8 y audio fp32), además de la LoRA de aceleración de 8 pasos y esta LoRA de sustitución.
- No se dispone de cifras oficiales de VRAM mínima en la información proporcionada; por el tamaño del text encoder de 32B y del modelo de difusión, se requiere previsiblemente hardware de gama alta (A100, H100 o GPUs de consumo con 24 GB o más, con cuantizaciones adicionales si el pipeline lo permite).
- El nodo TARA-H3 requiere `sageattention` y `triton` instalados para su modo de redistribución con 50 % de descarte de tokens.
- Opciones de despliegue: ComfyUI con los nodos personalizados H3 Character Swap Prompt, TARA-H3 (probado en v0.5.1) y ComfyUI-VideoHelperSuite. No se documentan otros backends (vLLM, llama.cpp, TGI) para este adaptador.
- Latencia y throughput: no disponibles. El workflow usa 8 pasos de muestreo, lo que reduce el coste frente a configuraciones de más pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| H3 Character Swap LoRA v1.1 (este) | LoRA sobre MiniMax-H3 ref2va | Sustitución de personajes en vídeo con referencias visuales y audio preservado | MiniMax-H3 Community License | Hugging Face, workflow ComfyUI incluido |
| MiniMax-H3 ref2va (base) | Modelo de difusión vídeo+audio | Generación de vídeo con audio a partir de referencias, sin especialización en sustitución de identidad | MiniMax-H3 Community License | Hugging Face (MiniMaxAI) |
| H3 Character Sheet Creator (aptech0081) | Herramienta/modelo complementario | Generación de hojas de personaje que sirven como referencia para esta LoRA | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de otros adaptadores de sustitución de identidad comparables sobre MiniMax-H3, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax-H3 Community License Agreement no es una licencia de código abierto estándar; es necesario revisar sus términos antes de cualquier uso comercial, especialmente en lo relativo a redistribución y a la generación de contenido con personas.
- Uso sobre personas reales: la sustitución de identidad en vídeo plantea riesgos legales y éticos (derechos de imagen, suplantación, desinformación). El autor no documenta salvaguardas específicas contra usos abusivos.
- Idiomas: el modelo está documentado únicamente en inglés; el prompt y las instrucciones posicionales están en ese idioma.
- Resolución y duración limitadas: el entrenamiento se realizó a 736x416 y clips de 3, 5 y 10 segundos; no se garantiza calidad fuera de ese rango.
- Requisito de audio: el vídeo fuente debe tener pista de audio estéreo, según las instrucciones del autor.
- Variante reducida: la versión `_fro99` preserva el parecido pero produce una salida más blanda, con pérdida de nitidez.
- Dependencias frágiles: el workflow depende de tres paquetes de nodos personalizados y de `sageattention` y `triton`; TARA-H3 está probado solo en la versión v0.5.1.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o fallos de integración del personaje, especialmente en escenas con oclusiones o movimientos rápidos.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al heredar el modelo base y sus datos de entrenamiento, es probable que arrastre sesgos demográficos y estilísticos no caracterizados.
- Sin benchmarks: no hay métricas publicadas que permitan estimar la fidelidad de la sustitución ni compararla con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptech0081/h3_ref_char_replace_v1
- LoRA completo v1.1: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/h3_ref_char_replace_v1.1.safetensors?download=true
- Workflow ComfyUI: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/H3%20Character%20Swap%20LoRA%20v1.1%20-%20Simple.json?download=true
- Nodo de prompt (GitHub): https://github.com/Jalen-Brunson/ComfyUI-H3-Character-Swap-Prompt
- Nodo TARA-H3 (GitHub): https://github.com/alisson-anjos/TARA-H3
- ComfyUI-VideoHelperSuite (GitHub): https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos del modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- LoRA de aceleración de 8 pasos (Kijai): https://huggingface.co/Kijai/MiniMax-H3-experimental/tree/main/loras
- H3 Character Sheet Creator: https://huggingface.co/aptech0081/H3-Character-Sheet-Creator
