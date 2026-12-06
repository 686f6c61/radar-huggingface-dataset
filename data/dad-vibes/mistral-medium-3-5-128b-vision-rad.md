# dad-vibes/Mistral-Medium-3.5-128B-vision-rad

## Resumen

Mistral-Medium-3.5-128B-vision-rad es un sidecar de pesos que anade capacidad de vision al contenedor de texto `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad`, una cuantizacion Q4_K_M del modelo Mistral Medium 3.5 de Mistral AI (128B parametros). El autor, dad-vibes, lo publica para el motor de inferencia Brilliance, un fork para Windows del motor Radiance orientado a GPUs AMD con arquitectura RDNA4 y backend HIP/ROCm. El archivo no reescribe el modelo de 73 GiB: el motor carga este sidecar de 5,4 GB junto al contenedor de texto.

El sidecar contiene exclusivamente la torre de vision Pixtral de Mistral Medium 3.5: 294 pesos en bf16 que incluyen la torre de 48 capas con anchura 1664 y RoPE 2D, el fusionador de parches 2x2 y el proyector hacia la anchura del modelo (12288), mas 36 claves de metadatos de vision. Procede de la conversion mmproj en bf16 de bartowski. El resultado es un pipeline image-text-to-text que permite introducir imagenes en el modelo de texto cuantizado a 4 bits.

La relevancia es acotada pero concreta: es una de las pocas vias documentadas para ejecutar vision de un modelo de 128B en hardware AMD RDNA4 de consumo profesional, con verificacion practica sobre cuatro Radeon AI PRO R9700 en tensor parallel 4. El estado es preview y depende de una build especifica del motor (Brilliance 0.4.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de vision Pixtral (torre ViT de 48 capas, anchura 1664, RoPE 2D, fusionador de parches 2x2 y proyector a anchura 12288) sobre modelo base transformer Mistral Medium 3.5 |
| Parametros totales | 128B en el modelo base (no disponible el desglose exacto de la torre de vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Sidecar en bf16; el contenedor de texto asociado es Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT (atribucion obligatoria; sin derechos para empresas con ingresos consolidados mensuales globales superiores a 20 millones de USD) |
| Formato de pesos | `.rad` (formato propietario del motor Radiance/Brilliance); origen mmproj GGUF en bf16 |

## Arquitectura y entrenamiento

El sidecar no entrena nada: es un empaquetado de pesos. Contiene la torre de vision Pixtral extraida del mmproj bf16 de bartowski para Mistral Medium 3.5, con 294 tensores: la torre de 48 capas de anchura 1664 con RoPE 2D, el fusionador de parches 2x2 y el proyector que mapea las representaciones visuales a la anchura 12288 del modelo de lenguaje. Se anaden 36 claves de metadatos de vision. El motor Brilliance carga este archivo junto al contenedor de texto Q4_K_M y conecta ambos mediante el perfil `mistral-medium-35-4card-b32-vision`, que referencia el sidecar mediante la clave `weight-sidecar:`.

El modelo base Mistral Medium 3.5 es un transformer de 128B de Mistral AI; los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica del sidecar es de ingenieria de despliegue: permite anadir vision sin reescribir el archivo de 73 GiB del modelo cuantizado, reduciendo el coste de almacenamiento y distribucion. El autor documenta una limitacion de rendimiento concreta: un kernel del codificador toma una ruta escalar a la anchura de cabeza de esta torre (104), lo que penaliza imagenes muy grandes.

## Capacidades

- Entrada de imagen ademas de texto (pipeline image-text-to-text): lectura de texto en imagenes, descripcion de formas y colores, y reconocimiento de contenido visual simple.
- Generacion de texto y razonamiento heredados del modelo base Mistral Medium 3.5 (128B), sujeto a la cuantizacion Q4_K_M.
- Verificacion practica documentada: una imagen de texto se lee como "HELLO 42", una de formas como "a blue circle and a green square", y un cuadrado rojo como rojo solido.
- Procesamiento de imagenes redimensionadas a un maximo de 1540 px en el lado mas largo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada para este empaquetado.
- No se documentan modos especiales (thinking, audio) en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos escaneados en hardware AMD: el sidecar permite pasar imagenes de facturas, formularios o tickets al modelo de 128B para extraer texto y estructurarlo, aprovechando la ventana del modelo base y la lectura de texto verificada.
- Inspeccion visual en entornos de fabricacion o laboratorio: descripcion de formas, colores y disposicion de objetos en imagenes capturadas por camaras, con la latencia medida de 0,7-1,1 s por imagen sobre cuatro R9700.
- Asistencia a personas con discapacidad visual: descripcion de escenas o imagenes en castellano y otros idiomas, sujeta a la calidad del modelo base y a la cuantizacion a 4 bits del texto.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes enviadas por usuarios en plataformas, con el modelo ejecutandose en infraestructura AMD RDNA4 propia.
- Analisis de capturas de pantalla en soporte tecnico: el modelo lee texto en imagenes, lo que permite interpretar capturas de error o interfaces y generar respuestas tecnicas.
- Prototipado de pipelines multimodales en ROCm: util para equipos que quieren validar vision sobre un modelo grande en GPUs AMD antes de invertir en infraestructura, dado el estado preview y el requisito de cuatro tarjetas.
- Verificacion cruzada de conversiones: el autor usa Ministral 3 3B para comprobar que la ruta de imagen coincide palabra por palabra con Hugging Face transformers, lo que sirve como referencia de validacion de empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta mediciones practicas de inferencia:

| Metrica | Valor |
|---|---|
| Latencia por imagen (4x Radeon AI PRO R9700, TP4) | 0,7-1,1 s con la torre en las tarjetas |
| VRAM maxima por tarjeta | 27,8 GiB |
| Resolucion maxima de imagen | 1540 px en el lado mas largo |
| Verificacion cualitativa | Coincidencia palabra por palabra con transformers en Ministral 3 3B |

## Requisitos de hardware

- VRAM: hasta 27,8 GiB por tarjeta medidos en la configuracion de referencia (cuatro Radeon AI PRO R9700). El contenedor de texto Q4_K_M ocupa 78.407.712.768 bytes en disco y se distribuye entre las tarjetas con tensor parallel 4.
- GPU recomendadas: cuatro Radeon AI PRO R9700 (RDNA4) es la configuracion verificada. No hay datos de otras GPUs AMD ni de GPUs NVIDIA.
- GPU de consumo: no disponible; el modelo base de 128B y el requisito de cuatro tarjetas en la configuracion documentada lo alejan del hardware de consumo convencional.
- Despliegue: exclusivamente mediante el motor Brilliance (fork Windows de Radiance), build 0.4.1 o superior, con el plugin `mistral3` y el perfil `mistral-medium-35-4card-b32-vision`. No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 0,7-1,1 s por imagen en la configuracion verificada; no se documenta throughput de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-vision-rad | 128B (base) | no disponible | Si (sidecar Pixtral) | Modified MIT (limite de ingresos) | Hugging Face, motor Brilliance |
| Mistral-Medium-3.5-128B-Q4_K_M-rad (contenedor de texto) | 128B | no disponible | No | Modified MIT | Hugging Face, motor Brilliance |
| Mistral Medium 3.5 original (mistralai) | 128B | no disponible | Si (Pixtral integrado) | Modified MIT | Peso completo en Mistral AI |
| Ministral 3 3B | 3B | no disponible | Si | no disponible | Usado por el autor como referencia de validacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado preview: requiere la build 0.4.1 de Brilliance y el plugin `mistral3`; no funciona con otras versiones ni con otros motores.
- Compatibilidad cerrada: el motor rechaza cualquier otro archivo de modelo; solo funciona con el contenedor Q4_K_M de 78.407.712.768 bytes indicado.
- Resolucion limitada: las imagenes se redimensionan a un maximo de 1540 px en el lado mas largo, lo que puede perder detalle en documentos densos.
- Rendimiento degradado en imagenes muy grandes por la ruta escalar de un kernel del codificador a anchura de cabeza 104.
- El token `[IMG_BREAK]` usa el embedding de texto a 4 bits, lo que puede introducir perdida de fidelidad en la representacion visual.
- Licencia restrictiva: Modified MIT exige atribucion y excluye a empresas con ingresos consolidados mensuales globales superiores a 20 millones de USD; los mismos terminos se aplican a este derivado.
- Sesgos y alucinaciones: no documentados en la informacion disponible; al tratarse de un modelo de 128B cuantizado a 4 bits en el texto, el riesgo de alucinacion persiste y no se ha evaluado en este empaquetado.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y no esta verificado.
- Sin benchmarks publicados: las unicas metricas son latencia y VRAM en una configuracion concreta de cuatro GPUs AMD.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-vision-rad
- Contenedor de texto asociado: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Motor Brilliance: https://github.com/adamczhang/Brilliance
- Conversion mmproj de origen: https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF
