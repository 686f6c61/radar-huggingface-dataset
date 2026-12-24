# mando2222/flux3-klein-tt

## Resumen

FLUX 3 Image Klein para Tenstorrent Blackhole (repositorio `mando2222/flux3-klein-tt`) es un paquete fino ("thin bundle") de `tt-model-manager` v6 que permite servir el modelo de generacion de imagenes `black-forest-labs/flux-3-image-klein` sobre aceleradores Tenstorrent Blackhole (tarjetas p150a) a traves de la API de imagenes compatible con OpenAI de vLLM-Omni. El repositorio no contiene pesos: solo incluye codigo y un lanzador, y los pesos se descargan aparte del modelo base, que esta restringido por la FLUX Kommunity License.

El sistema ejecuta en ttnn los tres componentes del pipeline: el codificador de texto (`Qwen/Qwen3-VL-4B-Instruct`, Apache-2.0), el DiT de difusion y el codificador y decodificador VAE. Ofrece generacion texto-a-imagen con tamanos arbitrarios multiplos de 16 (probados de 512x512 a 2048x2048 y relaciones de hasta 6:1 en dos tarjetas), edicion con hasta 10 imagenes de referencia, cajas de layout, LoRAs fusionados en los pesos del DiT y un upsampler de prompts opcional que delega en un servidor de chat compatible con OpenAI.

Su relevancia es de nicho pero clara: es una via para desplegar FLUX 3 Klein en hardware que no es NVIDIA, con perfiles de una o dos tarjetas p150a, soporte de batching de LoRAs por peticion y una API estandar que permite integrarlo en pipelines existentes sin reescribir el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de FLUX 3 Klein con codificador de texto Qwen3-VL-4B-Instruct y VAE; ejecucion en ttnn sobre Tenstorrent Blackhole |
| Parametros totales | no disponible (no se indica el tamano del DiT en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los perfiles usan pesos bf16 |
| Idiomas soportados | no disponible (la generacion de imagenes depende del codificador de texto Qwen3-VL-4B-Instruct) |
| Licencia | FLUX Kommunity License (etiqueta `license: other`); el texto encoder es Apache-2.0 |
| Formato de pesos | no disponible en este repo (bundle fino sin pesos); el modelo base se distribuye como safetensors, y las LoRAs admitidas son `.safetensors` |

## Arquitectura y entrenamiento

El pipeline combina un DiT de difusion de FLUX 3 Klein con un codificador de texto Qwen3-VL-4B-Instruct y un VAE, todos ejecutados en ttnn. En el perfil de dos tarjetas (`p150x2`, malla 1x2) el DiT se reparte con tensor parallelism y el decodificador VAE con row-split; el perfil de una tarjeta (`p150`) usa malla 1x1 con los mismos pesos bf16 y aproximadamente la mitad de velocidad. En edicion, las imagenes de referencia pasan por su propia proyeccion de entrada y 5 bloques tempranos del DiT antes de unirse a los bloques conjuntos, siguiendo el diseno de BFL.

Klein es un modelo destilado de 16 pasos: `num_inference_steps` se respeta hasta 32 y los valores mayores (por ejemplo, 50 desde ComfyUI) vuelven a 16 con aviso, salvo control explicito mediante `FLUX3_HONOR_STEPS`. Las LoRAs se fusionan en los pesos del DiT al lanzar el servidor y por peticion; en un p150 se midieron 13-16 segundos para re-fusionar y resubir los 43 bloques cuando cambia el conjunto de LoRAs, y coste nulo si el conjunto se repite. No se especifican datos de entrenamiento, numero de tokens ni etapas de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion texto-a-imagen mediante `/v1/images/generations`, con cualquier tamano cuyos lados sean multiplos de 16; probado de 512x512 a 2048x2048 y relaciones de hasta 6:1 (3072x512, 512x3072) con dos tarjetas, y hasta 2048x2048 con una.
- Edicion de imagen mediante `/v1/images/edits` con 1 a 10 imagenes de referencia; con `size=auto` la salida toma el tamano de la primera referencia y las referencias se citan por posicion en el prompt.
- Control por cajas de layout (`extra_args.boxes`) en generacion y edicion, y tambien mediante la tabla de caption de BFL anexada al prompt.
- Upsampling de prompts opcional, desactivado por defecto: envia la peticion a un servidor de chat compatible con OpenAI configurado via `FLUX3_PROMPT_URL`; para edicion requiere un modelo con vision.
- LoRAs arbitrarias al lanzar (`TT_LORAS`) y por peticion (campo `lora`), en formatos BFL-nativo, diffusers/PEFT y kohya; no se admiten LoKr, LoHa, DoRA, LoRAs de convolucion ni checkpoints completos.
- API HTTP compatible con OpenAI en el puerto 20000, consumible con `curl` u otros clientes.
- No se documentan capacidades de texto, codigo, matematicas, tool calling ni agentes: el modelo es exclusivamente de sintesis y edicion de imagenes.

## Casos de uso

- Generacion de imagenes de producto en catalogo: creacion de imagenes 1024x1024 o 2048x2048 a partir de descripciones completas de escena, aprovechando que el modelo esta entrenado con captions largos y que el upsampler opcional puede enriquecer prompts cortos.
- Edicion iterativa de fotografias publicitarias: cambiar elementos concretos ("put a red bandana around the dog's neck") pasando una o varias referencias a `/v1/images/edits`, manteniendo el tamano de la primera con `size=auto`.
- Prototipado de composiciones con control espacial: definicion de cajas de layout en `extra_args.boxes` o con la tabla de caption para fijar la posicion de objetos antes de renderizar.
- Personalizacion por estilo con LoRAs: carga de LoRAs artisticas o de dominio (por ejemplo, una LoRA de tarot) al lanzar el servidor o por peticion, util en estudios pequenos que cambian de estilo con frecuencia y quieren evitar coste por imagen una vez fusionada la LoRA.
- Despliegue en infraestructura no NVIDIA: servir el pipeline en una o dos tarjetas Tenstorrent Blackhole p150a mediante `tt-model pull` y `tt-model serve`, exponiendo la misma API compatible con OpenAI que usan los clientes habituales.
- Integracion en pipelines de generacion automatizada: llamadas HTTP a `/v1/images/generations` desde scripts o servicios internos; el campo `extra_args.upsample: false` permite desactivar el upsampling por peticion cuando los prompts ya llegan como captions completos.
- Generacion de formatos panoramicos: relaciones de hasta 6:1 (3072x512 y 512x3072) en el perfil de dos tarjetas, adecuadas para banners o cabeceras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p150a. Perfil `p150x2` (por defecto) con 2 tarjetas en malla 1x2, tensor-parallel para el DiT y row-split para el decodificador VAE; perfil `p150` con 1 tarjeta en malla 1x1 y aproximadamente la mitad de velocidad.
- VRAM o memoria: no disponible. No se publica el tamano del DiT ni el consumo de memoria en las tarjetas.
- GPUs: no aplica en este bundle; el despliegue descrito es sobre aceleradores Tenstorrent, no sobre A100, H100 ni RTX 4090.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull mando2222/flux3-klein-tt`, `tt-model serve ... --profile p150|p150x2`) y servidor vLLM-Omni con API compatible con OpenAI en `localhost:20000`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas. Se indica que el perfil p150 rinde aproximadamente la mitad que p150x2, y que re-fusionar y resubir los 43 bloques al cambiar el conjunto de LoRAs cuesta 13-16 segundos en un p150; repetir el mismo conjunto no tiene coste.
- Tamano de salida soportado: de 512x512 a 2048x2048 en dos tarjetas, con hasta 6:1 de relacion de aspecto; hasta 2048x2048 en una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mando2222/flux3-klein-tt` | no disponible (DiT de FLUX 3 Klein + Qwen3-VL-4B-Instruct) | no disponible | sin benchmarks publicados; perfil p150a ~mitad de velocidad que p150x2 | FLUX Kommunity License | repo en Hugging Face con 0 descargas y 0 likes, creado el 17-12-2026 |
| `black-forest-labs/flux-3-image-klein` | no disponible | no disponible | sin datos en la informacion proporcionada | FLUX Kommunity License (pesos con acceso restringido) | modelo base oficial en Hugging Face |
| `Qwen/Qwen3-VL-4B-Instruct` | 4B (codificador de texto del pipeline) | no disponible | sin datos en la informacion proporcionada | Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparado entre estas opciones en la informacion disponible; la unica comparacion cuantitativa es entre los perfiles p150x2 y p150 del propio bundle.

## Limitaciones y advertencias

- El repositorio no contiene pesos; sin aceptar la FLUX Kommunity License en la pagina del modelo base con la cuenta de Hugging Face que los descarga, el bundle no puede funcionar.
- La FLUX Kommunity License permite uso no comercial y uso comercial solo para "Qualifying Users" dentro de su limite de ingresos; debe revisarse antes de cualquier despliegue en produccion.
- Sesgos del modelo: no se documentan en la informacion disponible.
- Riesgo de alucinacion visual: no se documenta; al tratarse de un modelo destilado de 16 pasos, los valores de `num_inference_steps` superiores a 32 se ignoran con aviso y vuelven a 16, lo que puede afectar a la calidad si se esperaba un muestreo mas largo.
- El modelo esta entrenado con captions completos de escena; sin el upsampler activado, prompts breves pueden degradar el resultado.
- El upsampler requiere un servidor de chat compatible con OpenAI externo y, para edicion, un modelo con vision; el caption final se registra en los logs del servidor.
- Las LoRAs no soportadas (LoKr, LoHa, DoRA, de convolucion, checkpoints completos) se rechazan con un mensaje; las LoRAs del text encoder se omiten con un aviso.
- Cambiar el conjunto de LoRAs por peticion introduce una penalizacion de 13-16 segundos en un p150, relevante para cargas con estilos alternantes.
- No se documentan idiomas soportados ni limitaciones de contexto del codificador de texto.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 17-12-2026) sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mando2222/flux3-klein-tt
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia del modelo base (FLUX Kommunity License): https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- Codificador de texto (Qwen3-VL-4B-Instruct): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
