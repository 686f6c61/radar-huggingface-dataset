# kerasformers/gemma-3n-e4b-it

## Resumen

Gemma 3n E4B IT es la variante instruction-tuned del modelo multimodal de Google diseñado para ejecución en dispositivo (on-device). Esta ficha concreta corresponde a la conversión a Keras 3 publicada por el usuario `kerasformers` bajo el proyecto ZeroModels, que reimplementa la arquitectura original de `google/gemma-3n-E4B-it` en un único código compatible con los backends TensorFlow, PyTorch y JAX. El modelo procesa texto, imagen y audio, y está pensado para tareas de conversación multimodal con requisitos de memoria reducidos.

La arquitectura parte del bloque decoder de la familia Gemma pero incorpora varias innovaciones orientadas a eficiencia: AltUp (actualizaciones alternas sobre flujos ocultos paralelos), LAuReL (residuales aumentados aprendidos), MatFormer (anchos anidados por capa), embeddings por capa y esparsidad de activaciones, junto con compartición de KV en las capas finales y un esquema de atención deslizante/global en proporción 5:1. La visión la cubre un encoder MobileNet-V5 y el audio un conformer USM, ambos proyectando tokens blandos al decoder.

Es relevante ahora porque permite probar y desplegar un modelo multimodal de Google en entornos Keras multi-backend sin depender del stack de `transformers`, y porque el checkpoint base es accesible vía `from_weights`. La licencia Gemma es gated: requiere aceptar los términos en el Hub upstream antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con AltUp, LAuReL, MatFormer, Per-Layer Embeddings, esparsidad de activaciones, KV-sharing y atencion sliding/global 5:1; encoders MobileNet-V5 (vision) y USM conformer (audio) |
| Parametros totales | no disponible (la nomenclatura E4B indica ~4B efectivos; el total no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (soportado por el loader); pesos nativos en bfloat16; float32 opcional |
| Idiomas soportados | en |
| Licencia | Gemma (gated, requiere aceptacion en el Hub upstream) |
| Formato de pesos | Pesos propios del proyecto ZeroModels (repo de 32,6 GB); compatible con safetensors upstream via prefijo `hf:` |

## Arquitectura y entrenamiento

El decoder sigue la forma de Gemma con modificaciones para eficiencia en dispositivo. AltUp mantiene varios flujos ocultos paralelos y alterna actualizaciones entre ellos; LAuReL añade residuales aprendidos; MatFormer define anchos anidados por capa, lo que permite extraer submodelos más pequeños del mismo entrenamiento; los Per-Layer Embeddings y la esparsidad de activaciones reducen el coste de memoria y cómputo. Las capas finales comparten claves y valores (KV-sharing) y la atención alterna capas deslizantes con capas globales en proporción 5:1. La visión usa un encoder MobileNet-V5 y el audio un conformer USM; ambos emiten tokens blandos que se inyectan en el decoder.

La variante `-it` está ajustada por instrucciones y debe usarse con la plantilla de chat a través de `Gemma3nProcessor`. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación (RLHF/DPO). Esta publicación es una conversión de pesos, no un reentrenamiento: el checkpoint base es `google/gemma-3n-E4B-it` y la implementación en Keras 3 ejecuta el mismo grafo en TensorFlow, PyTorch o JAX seleccionando `KERAS_BACKEND` antes de importar.

## Capacidades

- Generación de texto conversacional con plantilla de chat de instrucciones.
- Comprensión de imagen y texto (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre la imagen.
- Comprensión de audio (audio-text-to-text): transcripción y razonamiento sobre voz, pasando elementos `audio` en la conversación.
- Conversaciones multi-turno mediante el procesador de chat.
- Ejecución multi-backend: TensorFlow, PyTorch y JAX con el mismo código.
- Carga en bfloat16 por defecto y opción de cuantización int8 para reducir huella.
- Compatibilidad con pesos safetensors upstream mediante el prefijo `hf:`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.

## Casos de uso

- Asistente conversacional multimodal en dispositivo: el modelo puede mantener diálogos multi-turno combinando texto e imagen, adecuado para aplicaciones donde no se quiere enviar datos a la nube y se aprovecha la orientación on-device de Gemma 3n.
- Descripción y accesibilidad de imágenes: integrado en una app que recibe una foto y devuelve una descripción en una frase, usando el pipeline image-text-to-text con `Gemma3nConditionalGenerate`.
- Transcripción y análisis de audio: pasar contenido `audio` al procesador para transcribir o razonar sobre grabaciones cortas, útil en notas de voz o atención telefónica.
- Prototipado e investigación multi-backend: validar el mismo modelo en TensorFlow, PyTorch y JAX cambiando `KERAS_BACKEND`, lo que facilita comparativas de rendimiento y portabilidad entre stacks.
- Evaluación de modelos multimodales en pipelines de investigación: cargar el checkpoint con `from_weights` y medir latencia y calidad en tareas de visión y audio sin depender del stack de `transformers`.
- Extracción de información de documentos con imagen: enviar capturas o escaneos junto a una pregunta concreta y obtener una respuesta textual, aprovechando el encoder MobileNet-V5.
- Despliegue en entornos con memoria limitada: usar la cuantización int8 del loader para reducir la huella del checkpoint de 32,6 GB en repositorios de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo de pesos ocupa 32,6 GB; en bfloat16 la inferencia requiere aproximadamente esa cifra más overhead de activaciones. Con cuantización int8 la huella se reduce de forma sustancial, aunque no se especifica el tamaño resultante.
- GPU recomendadas: A100 80 GB o H100 para carga completa en bf16; GPUs de 24 GB (RTX 4090) quedan por debajo del peso del checkpoint en bf16 y requieren cuantización o partición.
- Cabe en GPU consumer: solo con cuantización int8 o menores y según el backend; no se garantiza en 24 GB en bf16.
- Opciones de despliegue: el loader propio de ZeroModels sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasformers/gemma-3n-e4b-it | no disponible (E4B) | no disponible | imagen + audio + texto | Gemma (gated) | Hub, conversion Keras 3 |
| google/gemma-3n-E4B-it | no disponible (E4B) | no disponible | imagen + audio + texto | Gemma (gated) | Hub upstream, safetensors |
| zeromodels/gemma-3n-e2b-it | no disponible (E2B) | no disponible | imagen + audio + texto | Gemma (gated) | Hub, misma coleccion ZeroModels |

La comparación con modelos de otros proveedores no está disponible en la información proporcionada. La diferencia principal frente al checkpoint upstream es el stack de ejecución (Keras 3 multi-backend frente a safetensors nativos) y el formato de pesos; el comportamiento del modelo debería ser equivalente al ser una conversión.

## Limitaciones y advertencias

- Licencia Gemma gated: es necesario iniciar sesión en Hugging Face y aceptar los términos de Google antes de descargar; el uso comercial está sujeto a dichos términos.
- Idioma: la etiqueta declara únicamente inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento visual o audio con entradas ambiguas.
- Conversión de terceros: los pesos los publica `kerasformers`, no Google; conviene validar la fidelidad frente al checkpoint upstream antes de producción.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos sin verificarla empíricamente.
- Tamaño del repo de 32,6 GB: la descarga y el almacenamiento requieren espacio considerable; la cuantización int8 es la vía documentada para reducirlo.
- Sin datos de benchmarks ni de tool calling: no hay evidencia publicada en esta ficha sobre rendimiento comparado ni sobre integración con funciones externas.
- El backend debe fijarse con `KERAS_BACKEND` antes de importar Keras o zeromodels; hacerlo después provoca fallos de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/gemma-3n-e4b-it
- Modelo base upstream: https://huggingface.co/google/gemma-3n-E4B-it
- Colección ZeroModels Gemma 3n: https://huggingface.co/collections/zeromodels/gemma-3n-6a8eae3398ab3b9e5848c2c7
- Repositorio ZeroModels en GitHub: https://github.com/IMvision12/ZeroModels
- Documentación Gemma 3n en ZeroModels: https://imvision12.github.io/ZeroModels/gemma3n/
- Documentación de carga de pesos: https://imvision12.github.io/ZeroModels/loading_weights/
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Variante e2b: https://huggingface.co/zeromodels/gemma-3n-e2b
- Variante e2b-it: https://huggingface.co/zeromodels/gemma-3n-e2b-it
- Variante e4b: https://huggingface.co/zeromodels/gemma-3n-e4b
- Variante e4b-it: https://huggingface.co/zeromodels/gemma-3n-e4b-it
