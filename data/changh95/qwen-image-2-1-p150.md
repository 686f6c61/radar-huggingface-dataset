# changh95/qwen-image-2.1-p150

## Resumen

qwen-image-2.1-p150 es un paquete de despliegue del modelo de difusion texto-a-imagen Qwen-Image-2.1, desarrollado originalmente por el equipo Qwen de Alibaba, adaptado y publicado por el usuario changh95 para ejecutarse sobre hardware Tenstorrent p150. No se trata de un modelo nuevo ni de un fine-tuning con pesos modificados: el autor indica explicitamente que los pesos son los originales del commit `790c926` del repositorio Qwen/Qwen-Image-2.1. El valor del paquete reside en la integracion completa del pipeline (encoder de texto, DiT y VAE) sobre aceleradores Tenstorrent, algo poco habitual en modelos de difusion de este tamano.

El modelo subyacente es un DiT (Diffusion Transformer) de 7.000 millones de parametros con 32 capas en configuracion single-stream, que utiliza Qwen3-VL-8B como encoder de texto y un VAE de 64 canales con salida RGBA. Genera imagenes de 1024x1024 pixeles mediante muestreo FlowMatch Euler, con 40 pasos por defecto y sin classifier-free guidance. El paquete sirve unicamente el modo texto-a-imagen; el modo de edicion de imagenes del modelo original no esta incluido.

La relevancia de esta ficha es doble: por un lado documenta una via de despliegue alternativa en hardware no NVIDIA para un modelo de difusion de gran tamano; por otro, advierte de las limitaciones practicas del paquete, entre ellas un tiempo de inferencia de aproximadamente 16.173 ms por imagen en el ejemplo publicado y una licencia estrictamente no comercial (Qwen Research License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) single-stream de 32 capas, con encoder de texto Qwen3-VL-8B y VAE de 64 canales RGBA |
| Parametros totales | 7.000 millones (DiT); el encoder de texto es Qwen3-VL-8B (parametros totales del conjunto no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el prompt admite de 1 a 2.000 caracteres y hasta 256 tokens usan la ruta precompilada |
| Tipos de cuantizacion | bfp8 para el encoder de texto, bf16 para el DiT |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement), uso no comercial |
| Formato de pesos | pesos originales de Qwen/Qwen-Image-2.1 en cache de Hugging Face; paquete distribuido como imagen Docker con manifiesto de tt-model-manager 0.1.0 (schema 5.1) |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Resolucion de salida | 1024x1024 (RGB compuesto sobre blanco; RGBA opcional) |
| Pasos de muestreo | 1 a 100, por defecto 40 (FlowMatch Euler, sin CFG) |
| Tamano del repo | 17,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen-Image-2.1, es un modelo de difusion texto-a-imagen basado en un Diffusion Transformer de 7.000 millones de parametros con 32 capas en disposicion single-stream. El texto se codifica con Qwen3-VL-8B, un modelo de lenguaje multimodal, y la decodificacion a pixeles se realiza con un VAE de 64 canales que produce imagenes RGBA. El muestreo emplea FlowMatch Euler con 40 pasos por defecto y prescinde de classifier-free guidance, lo que reduce el coste computacional por paso al no requerir dos evaluaciones del modelo por iteracion.

El paquete p150 no aporta informacion sobre el entrenamiento del modelo original: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card remite explicitamente a la model card original de Qwen/Qwen-Image-2.1 para esos detalles. La innovacion tecnica de este paquete es de despliegue: los tres componentes (encoder de texto en bfp8, DiT en bf16 y VAE) se ejecutan en el dispositivo Tenstorrent p150, con un servidor HTTP propio en el puerto 20000 y un API Python en proceso (`qwen_image_p150.QwenImage`). El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 pixeles a partir de un prompt de 1 a 2.000 caracteres.
- Salida RGB compuesta sobre fondo blanco y, opcionalmente, salida RGBA con canal alfa mediante el campo `return_rgba`.
- Control de reproducibilidad mediante semilla: el mismo prompt, semilla y numero de pasos producen la misma imagen.
- Control del numero de pasos de denoising entre 1 y 100.
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health`, `GET /info` y un stub `GET /v1/models`.
- API Python en proceso (`qwen_image_p150.QwenImage`) con los mismos valores por defecto que el servidor.
- No incluye tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No incluye el modo de edicion de imagenes del modelo original: las peticiones con imagenes de condicion se rechazan con HTTP 400 (HTTP 422 si se envian mas de 4 imagenes).
- No expone una API compatible con OpenAI Chat Completions; las formas de peticion y respuesta son propias del modelo.

## Casos de uso

- Investigacion no comercial en generacion texto-a-imagen: el paquete permite evaluar Qwen-Image-2.1 sobre aceleradores Tenstorrent sin portar el pipeline manualmente, util para laboratorios que ya dispongan de hardware p150.
- Evaluacion comparativa de hardware: con los tiempos por etapa que devuelve `timing_ms` (encode, prefix, denoise, decode, total) se puede medir el rendimiento del p150 frente a GPUs en la misma tarea y con los mismos prompts y semillas.
- Generacion de ilustraciones de referencia en proyectos de investigacion: prompts de hasta 256 tokens usan la ruta precompilada, lo que resulta adecuado para generar lotes de imagenes de prueba con semillas fijas y resultados reproducibles.
- Creacion de assets con transparencia: el campo `return_rgba` devuelve la imagen con canal alfa, util para prototipos de composicion sobre fondos distintos en entornos de investigacion.
- Pruebas de integracion de servidores de inferencia propios: el servidor HTTP en el puerto 20000 con cola de peticiones (una a una en el chip, con prioridad para prompts recientes y para peticiones que llevan 120 s esperando) sirve para validar clientes y colas de trabajo contra un backend no NVIDIA.
- Docencia y demostraciones sobre aceleradores alternativos: el quickstart con `tt serve` y una peticion `curl` permite montar una demo funcional de difusion en hardware Tenstorrent con unos 41 GB de disco y 33 GB de RAM de host.
- Benchmarking de compilacion de kernels: el primer arranque compila kernels y escribe una cache de 3,3 GB, lo que permite estudiar el coste de compilacion y el arranque en frio de pipelines de difusion en este hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento publicado es el tiempo de una peticion de ejemplo en el p150, con 40 pasos y semilla 42:

| Etapa | Tiempo (ms) |
|---|---|
| encode_s | 0,0 (prompt en dispositivo por calentamiento previo) |
| prefix_s | 0,0 |
| denoise_s (incluye decodificacion VAE) | 16.160,8 |
| decode_s (descarga de imagen) | 12,5 |
| total_s / total_ms | 16.173,3 / 16.173,3 |

No se dispone de datos de throughput en peticiones por segundo, latencia con cache fria ni comparaciones con GPUs en la informacion proporcionada.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150). No se documenta soporte para GPU.
- Disco: aproximadamente 41 GB libres, repartidos en la imagen Docker (4,1 GB, descargada como 0,9 GB), los pesos fijados (33,1 GB en la cache de Hugging Face) y la cache de compilacion del primer arranque (3,3 GB).
- RAM de host: aproximadamente 33 GB libres; el proceso servidor alcanza un pico de 32,1 GB (29,9 GiB) durante la carga de pesos.
- Software: Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`) y Docker. Alternativa sin tt-cli: `tt-model serve`.
- Despliegue: servidor HTTP propio en el puerto 20000 (o el siguiente libre) y API Python en proceso. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este paquete.
- Arranque: el primer inicio compila kernels durante varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia observada: aproximadamente 16,2 s por imagen de 1024x1024 con 40 pasos en el ejemplo publicado. No cabe en GPU de consumo porque requiere hardware Tenstorrent.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del paquete ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto / resolucion | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| qwen-image-2.1-p150 | 7B (DiT) + encoder Qwen3-VL-8B | prompt hasta 2.000 caracteres; salida 1024x1024 | qwen-research (no comercial) | Tenstorrent p150 | Hugging Face (0 descargas, 3 likes) |
| Qwen/Qwen-Image-2.1 | 7B (DiT) + encoder Qwen3-VL-8B | no disponible; incluye modo edicion | qwen-research | no disponible en la informacion | Hugging Face, modelo original de referencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Qwen Research: uso limitado a investigacion y evaluacion no comercial. Cualquier uso comercial requiere revisar el acuerdo de licencia enlazado en la model card.
- El paquete solo sirve texto-a-imagen; el modo de edicion del modelo original no esta incluido y las peticiones con imagenes de condicion se rechazan.
- Dependencia estricta de hardware Tenstorrent p150: no hay soporte documentado para GPU ni CPU, lo que limita su portabilidad.
- El API Python fuera de la imagen Docker requiere una compilacion de ttnn en el host del commit de tt-metal indicado en Provenance, con el parche `tt-metal-8b98410.local.patch` aplicado.
- Latencia alta en el ejemplo publicado (unos 16,2 s por imagen con 40 pasos) y procesamiento secuencial: las peticiones se encolan y se ejecutan una a una en el chip.
- Politica de cola no FIFO: una peticion cuyo prompt coincida con uno de los 4 prompts mas recientes puede adelantar a peticiones anteriores; una peticion que haya esperado 120 s se sirve a continuacion.
- Riesgo de alucinacion visual y sesgos: no se documentan en la informacion disponible; al tratarse de un modelo de difusion, la fidelidad al prompt y los sesgos de representacion dependen del entrenamiento original, cuyos detalles no se incluyen.
- Idiomas soportados no documentados; el comportamiento multilingue del encoder de texto no se detalla en la model card.
- Sin datos de benchmarks, evaluaciones de calidad ni comparaciones con otros modelos en la informacion disponible.
- El paquete tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/changh95/qwen-image-2.1-p150
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/790c92633540aa0cb11d9abf19eb46d861714758/LICENSE
- Codigo upstream: https://github.com/QwenLM/Qwen-Image-2.1
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
