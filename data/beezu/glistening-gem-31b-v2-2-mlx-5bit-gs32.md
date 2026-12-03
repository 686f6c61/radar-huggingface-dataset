# beezu/Glistening-Gem-31B-v2.2-mlx-5bit-gs32

## Resumen

Glistening-Gem-31B-v2.2-mlx-5bit-gs32 es una cuantizacion en formato MLX de 5 bits (group size 32) del modelo de fusion Glistening-Gem-31B-v2.2, desarrollado por el usuario sophosympatheia y convertido a MLX por beezu mediante mlx-lm 0.32.2. Se trata de un merge de modelos (mergekit) construido sobre google/gemma-4-31B-it como base, combinando ingredientes como Artemis-31B-v1.2, G4-MeroMero-v2-31B, G4-LuneLight-31B y gemma-4-Ortenzya-The-Creative-Wordsmith-31B. Su proposito es ofrecer un modelo de generacion de texto orientado a creatividad y coherencia conversacional, empaquetado para ejecucion eficiente en hardware Apple Silicon.

El modelo cuenta con aproximadamente 30.700 millones de parametros (30.697.345.280 segun los safetensors publicados) y un repositorio de 23,1 GB, coherente con una cuantizacion de 5 bits. Esta pensado para inferencia local en Mac mediante la libreria MLX, lo que lo hace relevante para desarrolladores que quieren ejecutar un modelo de ~31B en equipos con memoria unificada en lugar de GPUs dedicadas.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. La model card advierte explicitamente de que el modo "thinking" de Gemma 4 no funciona bien con esta fusion, ya que los ingredientes priorizan la creatividad sobre la coherencia del razonamiento. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it, fusion via mergekit) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 5-bit con group size 32 (gs32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) de varios modelos derivados de la familia Gemma 4, realizada con mergekit y tomando google/gemma-4-31B-it como base. Los ingredientes declarados son TheDrummer/Artemis-31B-v1.2, una version experimental Artemis-31B-v1p (descuantizada desde GGUF a bf16 para poder participar en el merge), zerofata/G4-MeroMero-v2-31B, zerofata/G4-LuneLight-31B y llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic. La arquitectura subyacente es un transformer decoder-only de tipo Gemma 4, aunque no se detallan en la informacion disponible el numero de capas, dimensiones ocultas ni el esquema de atencion.

No se especifican datos de entrenamiento (numero de tokens, composicion del dataset) ni procesos de RLHF/DPO, ya que al tratarse de un merge no hay un entrenamiento adicional documentado mas alla de la combinacion de pesos. La innovacion principal de esta publicacion concreta es la conversion a MLX con cuantizacion de 5 bits y group size 32, que reduce el peso del repositorio a 23,1 GB y permite la ejecucion en Apple Silicon. El autor del merge indica que esta version es una mejora incremental sobre sus releases anteriores de Glistening Gem, con mejor creatividad y coherencia segun su valoracion subjetiva.

## Capacidades

- Generacion de texto conversacional y creativo en ingles, con enfasis en coherencia narrativa y creatividad.
- Escritura creativa: relatos, dialogos, poesia y continuaciones de texto.
- Conversacion multi-turno orientada a rol-play y asistencia creativa.
- Generacion de texto general (pipeline text-generation).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles declarado.
- El modo "thinking" de Gemma 4 no se recomienda y probablemente no funcione bien segun el autor.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Escritura creativa asistida: el modelo esta optimizado para tareas de creatividad y coherencia, por lo que resulta adecuado para generar relatos, dialogos y borradores literarios en ingles.
- Role-play y narrativa interactiva: su orientacion conversacional y su ajuste hacia la creatividad lo hacen util para personajes y simulaciones narrativas multi-turno.
- Generacion de contenido de marketing y copy creativo: puede producir variaciones de texto con tono expresivo, aprovechando los ingredientes del merge orientados a la escritura.
- Prototipado local en Mac: al estar en formato MLX 5-bit, permite experimentar con un modelo de ~31B en equipos Apple Silicon sin GPU dedicada, ideal para pruebas de concepto.
- Asistencia de escritura en ingles para documentacion no critica: generacion de borradores, resumenes creativos y reformulaciones donde no se requiere razonamiento estricto.
- Investigacion sobre tecnicas de merge: sirve como caso de estudio de fusion de modelos con mergekit y de cuantizacion MLX para quienes investigan combinacion de pesos.
- Generacion de texto sin restricciones de contenido (el repo incluye el tag not-for-all-audiences), en entornos controlados y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 23,1 GB en cuantizacion MLX 5-bit gs32, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, mas overhead para el contexto.
- Hardware objetivo: Apple Silicon (MLX esta disenado para chips M-series). Se recomienda un Mac con 32 GB de memoria unificada o superior para margen de contexto; 24 GB puede ser ajustado.
- GPU dedicadas: no es el formato nativo; para NVIDIA/AMD habria que recurrir a otras cuantizaciones (GGUF, AWQ, etc.) del modelo base.
- Cabe en GPU consumer: no en el formato MLX; en otras cuantizaciones de 4-5 bits podria caber en GPUs de 24 GB como la RTX 4090, aunque no se documenta en esta ficha.
- Opciones de despliegue: mlx-lm (libreria declarada), con posibilidad de usar herramientas compatibles con MLX en macOS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| beezu/Glistening-Gem-31B-v2.2-mlx-5bit-gs32 | ~30,7B | No disponible | Apache 2.0 | MLX safetensors 5-bit | Cuantizacion MLX para Apple Silicon |
| sophosympatheia/Glistening-Gem-31B-v2.2 | ~31B | No disponible | Apache 2.0 | safetensors (bf16) | Modelo base original del merge |
| google/gemma-4-31B-it | ~31B | No disponible | No disponible | safetensors | Base instructiva oficial de Gemma 4 |
| TheDrummer/Artemis-31B-v1.2 | ~31B | No disponible | No disponible | safetensors | Ingrediente del merge, orientado a creatividad |

## Limitaciones y advertencias

- El modo "thinking" de Gemma 4 no se recomienda y probablemente no funcione bien; el autor advierte de que los ingredientes creativos degradan la coherencia del razonamiento.
- Pueden aparecer artefactos en la generacion; el autor sugiere subir Min-P y usar ajustes de sampler mas conservadores.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- Al ser una fusion orientada a creatividad, el riesgo de alucinacion y de deriva narrativa es mayor que en modelos instructivos estandar.
- El repositorio incluye el tag not-for-all-audiences, lo que implica posible contenido no apto para todos los publicos; requiere moderacion en produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos ingredientes del merge, que pueden imponer condiciones adicionales.
- No hay benchmarks publicados que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-5bit-gs32
- Modelo base del merge: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Base oficial: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya-The-Creative-Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia (arxiv:2406.11617): https://arxiv.org/abs/2406.11617
