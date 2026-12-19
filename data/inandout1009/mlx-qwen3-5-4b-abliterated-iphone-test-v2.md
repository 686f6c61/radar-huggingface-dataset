# InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2

## Resumen

MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2 es un checkpoint cuantizado a 4 bits en formato MLX-VLM derivado de huihui-ai/Huihui-Qwen3.5-4B-abliterated, publicado por el usuario InAndOut1009. Se trata de una adaptacion de un modelo multimodal Qwen3.5 de 4.000 millones de parametros con la "abliteracion" aplicada (eliminacion selectiva de direcciones de rechazo en los pesos), pensada para ejecutarse en dispositivos Apple, en concreto iPhone mediante la aplicacion Atomic Chat.

El checkpoint incluye pesos, tokenizer, plantilla de chat y procesador de imagen/video en la raiz del repositorio, con cuantizacion afina de 4 bits y tamano de grupo 64. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto. El repositorio ocupa 3,2 GB.

Su relevancia es practica: demuestra un flujo de despliegue de un VLM de 4B en un telefono con iOS 26 o superior, algo poco habitual en modelos multimodales abliterados. La ficha se limita a los datos disponibles; muchos campos tecnicos (arquitectura exacta, contexto, licencia, benchmarks) no estan documentados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, transformer multimodal) |
| Parametros totales | no disponible (el nombre indica 4B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX afina, group size 64 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-4B ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO o similares). Lo unico documentado es que se trata de un modelo multimodal de la familia Qwen3.5 con pipeline image-text-to-text, que el checkpoint deriva de huihui-ai/Huihui-Qwen3.5-4B-abliterated y que este ultimo ha sido sometido a un proceso de abliteracion (retirada de direcciones de rechazo en los pesos).

La innovacion tecnica destacable de este checkpoint concreto es la cuantizacion MLX a 4 bits con group size 64, orientada a inferencia en hardware Apple (Apple Silicon y, segun la model card, iPhone con iOS 26 o superior). El repositorio incluye tokenizer, plantilla de chat y procesador de imagen/video, lo que permite un uso autonomo sin dependencias adicionales del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y video como entrada (pipeline image-text-to-text).
- Capacidad multimodal: respuestas basadas en contenido visual combinado con texto.
- Comportamiento "abliterated": el modelo base ha eliminado direcciones de rechazo, lo que reduce las negativas a ciertas peticiones.
- Soporte de plantilla de chat incluida en el repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente visual en iPhone: la model card indica explicitamente que se puede cargar en Atomic Chat para iOS (iOS 26 o superior) mediante el navegador de modelos o el flujo de importacion, permitiendo consultas sobre imagenes desde el telefono sin conexion a servidores externos.
- Descripcion y analisis de imagenes en local: al ser un VLM de 4B cuantizado a 4 bits, puede generar descripciones, resumenes o respuestas sobre fotos capturadas en el dispositivo, manteniendo los datos en el terminal.
- Prototipado de aplicaciones iOS con modelos de lenguaje: permite a desarrolladores integrar un VLM conversacional en apps nativas usando MLX, con un peso de repositorio de 3,2 GB.
- Pruebas de modelos abliterados en movilidad: util para investigar el comportamiento de modelos sin mecanismos de rechazo en entornos de bajo consumo, comparando respuestas frente a la version no abliterada.
- Analisis de video corto en dispositivo: el checkpoint incluye procesador de video, por lo que puede usarse para resumir o responder preguntas sobre clips breves en un telefono.
- Evaluacion de cuantizacion 4-bit en calidad multimodal: sirve como referencia para medir la perdida de calidad de un VLM al pasar a 4 bits con group size 64 frente al modelo base en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma verificada; el tamano del repositorio es de 3,2 GB en pesos 4-bit, y la model card indica que se requiere memoria libre suficiente para un modelo de 4B en iPhone.
- GPU recomendadas: hardware Apple con soporte MLX (Apple Silicon). En iPhone, la model card exige iOS 26 o superior.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a hardware Apple, no a GPU NVIDIA.
- Opciones de despliegue: libreria MLX / MLX-VLM; aplicacion Atomic Chat en iOS; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2 | no disponible (nombre indica 4B) | no disponible | imagen-texto-texto | no disponible | Hugging Face, formato MLX 4-bit |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | no disponible (nombre indica 4B) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Qwen3.5-4B (base original) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible | no disponible en esta ficha |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o no filtradas; no se recomienda su uso en produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Idioma limitado a ingles; no se declara soporte de castellano ni de otros idiomas.
- Licencia no disponible: no puede confirmarse si se permite uso comercial.
- La cuantizacion 4-bit con group size 64 puede degradar la calidad respecto al modelo base en precision completa; no hay evaluaciones que lo midan.
- El modelo esta orientado a MLX y hardware Apple; su despliegue en otros entornos no esta documentado.
- Requiere iOS 26 o superior y memoria libre suficiente en iPhone; puede no aparecer en el catalogo de Atomic Chat sin una entrada especifica en el catalogo movil.
- El recuento de parametros no esta verificado; el tamano "4B" proviene del nombre del modelo.
- Repositorio con muy poca traccion (74 descargas, 1 like) y sin documentacion tecnica extensa; conviene validar su comportamiento antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
