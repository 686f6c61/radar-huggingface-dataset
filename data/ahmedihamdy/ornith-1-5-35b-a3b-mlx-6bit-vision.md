# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit-vision es una compilacion comunitaria del modelo multimodal Ornith-1.5-35B-A3B, publicado por el usuario ahmedihamdy, que restaura la torre de vision original sobre los pesos de texto cuantizados a 6 bits del modelo base de ornith-ai. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35.107.180.016 parametros totales, de los cuales activa 8 de sus 256 expertos (aproximadamente 3B parametros) por cada token, lo que le permite responder con rapidez para su tamano. Esta variante anade la capacidad de procesar imagenes y texto (pipeline image-text-to-text) en un unico paquete de 29,08 GB, pensado para ejecutarse en Macs con Apple Silicon mediante la libreria MLX.

El problema que resuelve es concreto: la version cuantizada a 6 bits distribuida por ornith-ai habia perdido la torre de vision, y esta compilacion la reincorpora a plena precision bf16 (27 bloques, 447M parametros) verificando que la torre pertenece a esos pesos de texto (24 de 24 tensores de texto muestreados coinciden con el modelo base). El resultado es un modelo multimodal que corre de forma local y privada en un Mac, sin enviar datos a la nube, integrado en la aplicacion gratuita Astronomical y compatible con mlx-vlm 0.7.12, donde alcanzo un pico de 30,41 GB de memoria.

La relevancia actual reside en que permite desplegar un MoE de 35B con vision en hardware de consumo Apple Silicon, con licencia MIT y un formato de pesos safetensors en MLX. La model card indica que el modelo esta orientado a macOS 14 o superior y que se puede usar tambien a traves de una API local compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia qwen3_5_moe; incluye torre de vision de 27 bloques y 447M parametros en bf16 |
| Parametros totales | 35.107.180.016 |
| Parametros activos | 8 de 256 expertos por token (aproximadamente 3B parametros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en pesos de texto (expertos a 6 bits, routers a 8 bits); torre de vision en bf16; existe variante hermana de 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); torre en `model-vision.safetensors` y seis shards de texto sin modificar; indice en `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, ya que enruta cada token a 8 de sus 256 expertos. La familia declarada en los tags es qwen3_5_moe, lo que sitúa la arquitectura en la estirpe Qwen 3.5 MoE. Sobre esa base, esta compilacion anade la torre de vision original del modelo no cuantizado, compuesta por 27 bloques y 447M parametros en precision bf16, que procesa las imagenes y las proyecta al espacio de embeddings del texto.

El proceso de construccion no reentreno ni recuantizo nada: conserva los pesos de texto de Ornith a 6 bits byte por byte y reincorpora la torre de vision desde el repositorio base, verificando previamente la compatibilidad mediante la comprobacion de que 24 de 24 tensores de texto muestreados coinciden con el modelo base y que la anchura de la torre y los tokens de imagen encajan. El repositorio incluye `astronomical-build.json`, que registra los commits de origen y el SHA-256 de cada archivo de pesos y configuracion para permitir la verificacion o la reproduccion del build. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a preguntas sobre imagenes (image-text-to-text): descripcion de contenido, lectura de texto en capturas de pantalla, identificacion de colores y formas.
- Procesamiento multimodal de imagenes y texto combinados en un mismo prompt.
- Ejecucion local y privada en Apple Silicon, sin salida de datos a la nube.
- Compatibilidad con la API local de Astronomical, que habla los protocolos de OpenAI y Anthropic, lo que permite usarlo con clientes existentes.
- Uso como backend de un agente de codificacion lanzado desde terminal (`astronomical launch claude --model ...`).
- Capacidad de ejecutarse mediante la libreria mlx-vlm con generacion controlada por temperatura y max_tokens.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, modo thinking, audio ni razonamiento multi-paso explicito.

## Casos de uso

- Asistencia visual local en el escritorio: el modelo puede analizar capturas de pantalla y describir su contenido (nombres de modelo, tamanos en disco, uso de GPU) sin que la imagen salga del Mac, gracias a su torre de vision en bf16 y a la integracion con Astronomical.
- Atencion al cliente con imagenes: un agente puede recibir capturas de error o fotos de producto y responder en ingles describiendo lo que ve, ejecutandose en local para cumplir requisitos de privacidad.
- Agente de codificacion en terminal: mediante `astronomical launch claude --model Ornith-1.5-35B-A3B-MLX-6bit-vision` se puede levantar un agente que razone sobre capturas de interfaz o diagramas ademas de codigo, con los 3B parametros activos por token para mantener la latencia baja.
- Procesamiento por lotes de imagenes con descripcion textual: lectura de texto en capturas, clasificacion de contenido visual y generacion de descripciones, ejecutado con mlx-vlm sobre un Mac con suficiente memoria unificada.
- Prototipado de aplicaciones multimodales: al exponer una API compatible con OpenAI y Anthropic, sirve como backend local para probar clientes y frameworks sin coste de API ni dependencia de red.
- Investigacion y evaluacion de modelos MoE multimodales: el repositorio incluye hashes y commits verificables, lo que facilita reproducir el build y auditar la correspondencia entre torre y pesos de texto en experimentos.
- Uso educativo y demostraciones offline: al ser un modelo MIT que corre en un portatil Apple Silicon, permite ensenar conceptos de vision-lenguaje sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una prueba cualitativa con imagenes reales (lectura correcta del nombre de modelo, tamano en disco y uso de GPU en una captura, y descripcion correcta de texto, colores y formas en otra) y un pico de memoria de 30,41 GB en mlx-vlm 0.7.12 sobre Apple Silicon.

## Requisitos de hardware

- Memoria: pico medido de 30,41 GB en mlx-vlm 0.7.12 con este build; el repositorio ocupa 29,1 GB y la descarga desde Astronomical es de aproximadamente 27,1 GB.
- Plataforma: Apple Silicon (macOS 14 o superior), segun la model card.
- GPU: no se especifican modelos concretos de GPU; el modelo esta disenado para memoria unificada de Apple Silicon. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en equipos Apple Silicon con al menos 32 GB de memoria unificada, dado el pico de 30,41 GB; la aplicacion Astronomical permite limitar la memoria que el modelo puede usar para mantener el resto del Mac operativo.
- Despliegue: aplicacion Astronomical (descarga y verificacion integradas), CLI `astronomical`, libreria mlx-vlm y API local compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles. La model card solo indica que responde con rapidez para su tamano gracias a los 3B parametros activos por token.
- Existe una variante hermana de 8 bits (`ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision`) que requiere aproximadamente 9 GB mas de memoria y se acerca mas al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit-vision (este) | 35B totales, ~3B activos | no disponible | Si (torre de 447M en bf16) | MIT | Hugging Face, Astronomical, mlx-vlm |
| Ornith-1.5-35B-A3B-MLX-6bit (ornith-ai) | 35B totales, ~3B activos | no disponible | No (sin torre de vision) | MIT | Hugging Face |
| Ornith-1.5-35B-A3B-MLX-8bit-vision (ahmedihamdy) | 35B totales, ~3B activos | no disponible | Si | MIT | Hugging Face |
| Ornith-1.5-35B-A3B (modelo base original) | 35B totales, ~3B activos | no disponible | Si (torre original) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, salvo la diferencia de memoria (aproximadamente 9 GB mas para la variante de 8 bits) y la fidelidad al modelo original (la de 8 bits es la mas cercana).

## Limitaciones y advertencias

- Es una compilacion comunitaria, no una version oficial de Ornith; el autor lo indica explicitamente y remite a los autores originales para el modelo.
- Solo soporta ingles segun el campo de idiomas; no se documenta soporte multilingue.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar conversaciones o documentos largos con garantias.
- Al ser un modelo cuantizado a 6 bits, puede presentar una ligera perdida de calidad frente al modelo original en algunas tareas; el autor recomienda la variante de 8 bits si se busca maxima fidelidad.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones formales de robustez ni de sesgos.
- Requiere hardware Apple Silicon con memoria unificada suficiente (pico de 30,41 GB); no es desplegable en GPU NVIDIA segun la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar los terminos del repositorio base de ornith-ai para confirmar condiciones y atribucion.
- La model card no documenta soporte de tool calling, function calling ni modo thinking, por lo que no debe asumirse en produccion.
- El repositorio tiene muy pocas descargas (185) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version 6 bits sin vision: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-6bit
- Variante hermana de 8 bits con vision: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision
- Aplicacion Astronomical: https://getastronomical.com/
- Documentacion de la API local de Astronomical: https://getastronomical.com/local-api.html
