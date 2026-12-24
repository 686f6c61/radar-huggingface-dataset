# AI-KSK/ksk-video-150-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-150-comfyui-workflows` no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que implementan generación de vídeo a partir de imagen (image-to-video) y extensión de vídeo mediante bucles de continuación sobre el modelo Wan 2.2 I2V A14B y el LoRA SVI 2.0 Pro. Lo publica el usuario AI-KSK como episodio 150 de su serie, con licencia Apache 2.0 y etiquetas en inglés y chino.

El problema que resuelve es concreto: Wan 2.2 I2V A14B genera clips de longitud limitada (81 fotogramas por fragmento) y se detiene. Los dos grafos incluidos encadenan fragmentos sucesivos anclando cada uno en el último fotograma del anterior, de modo que el plano continúa en lugar de cortarse. El repositorio no redistribuye pesos: los grafos referencian ficheros de terceros por nombre (checkpoints HIGH/LOW en fp8, LoRAs SVI Pro, LoRAs de destilación LightX2V y de atención Pusa, VAE y codificador de texto umt5-xxl).

Es relevante para quien ya trabaja con Wan 2.2 en ComfyUI y necesita planos largos sin reentrenar nada: la continuación se consigue por condicionamiento del sampler (embeddings SVI Pro) más una pila de LoRAs emparejados HIGH/LOW, no por un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: grafos de ComfyUI sobre Wan 2.2 I2V A14B (difusión de vídeo con dos expertos, ruido alto y ruido bajo) más LoRA SVI 2.0 Pro |
| Parametros totales | No disponible (el repositorio no incluye pesos; el modelo base referenciado es Wan 2.2 I2V A14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; ventana de generación de 81 fotogramas por fragmento |
| Tipos de cuantizacion | Los grafos referencian checkpoints fp8 (e4m3fn escalado) y LoRAs en fp16 y bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) y chino (zh), según las etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio (solo JSON de workflows); los pesos referenciados son safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Los dos grafos JSON se construyen con nodos de `ComfyUI-WanVideoWrapper`: `WanVideoSamplerv2`, `WanVideoSchedulerv2` (familia de planificador `er_sde`), `WanVideoLoraSelect` (nueve selectores, correspondientes a los pares HIGH/LOW más los aceleradores), `WanVideoSetLoRAs`, `WanVideoSetBlockSwap`, `WanVideoTextEncode` y `WanVideoSVIProEmbeds`, con 81 fotogramas por fragmento. El ensamblado y la codificación del vídeo se hacen con `VHS_VideoCombine` (H.264, `yuv420p`, CRF 19), y los nodos `GetNode`/`SetNode` actúan como puentes inalámbricos entre la sección de carga y la de muestreo.

El modelo base Wan 2.2 I2V A14B es un modelo de difusión de vídeo de dos expertos: un experto de ruido alto propone la estructura y uno de ruido bajo la refina. Ambos se cargan por separado, por lo que cada LoRA del repositorio existe como par HIGH/LOW; aplicar solo una mitad produce una continuación rota o demasiado blanda. SVI 2.0 Pro añade el comportamiento de continuación mediante pesos LoRA (rango 128 en fp16) más un nodo de embeddings (`WanVideoSVIProEmbeds`): no reentrena el modelo, sino que condiciona el sampler existente sobre el fragmento anterior. Los grafos incluyen además LoRAs de destilación por pasos (LightX2V, 4 pasos) y de atención (Pusa) que se pueden activar para intercambiar calidad por velocidad.

## Capacidades

- Generación de vídeo a partir de una sola imagen (ruta still-to-loop): genera el primer fragmento y vuelve a entrar en el sampler usando el último fotograma como nuevo ancla.
- Extensión de vídeo existente (ruta footage-extension): codifica una ventana final del vídeo de entrada, toma su último fotograma como ancla y continúa desde ahí.
- Fragmentación en bloques de 81 fotogramas con embeddings SVI Pro, concatenados en un único MP4 por `VHS_VideoCombine`.
- Prompt travel mediante el nodo `WanVideoTextEncode` con el marcador `= PROMPT TRAVEL =`, que permite cambiar el prompt entre fragmentos en lugar de mantenerlo fijo.
- Pila de LoRAs emparejados HIGH/LOW para aplicar los mismos ajustes de estilo y movimiento a ambos expertos.
- Ruta opcional de destilación a 4 pasos para iteración rápida, con pérdida de detalle fino en el movimiento.
- Control de la unión entre fragmentos ajustando el recuento de latentes de movimiento (pasar de 0 a 1 suavizó la unión en el ejemplo grabado).
- No se documentan capacidades de tool calling, agentes, visión general ni audio; la salida de audio del vídeo de entrada queda intacta.

## Casos de uso

- Extensión de planos en producción audiovisual: a partir de un clip ya rodado o generado, el grafo de extensión codifica una ventana final y continúa el plano, útil para alargar tomas de recurso sin volver a generar desde cero.
- Creación de bucles a partir de una fotografía fija: el grafo still-to-loop convierte una imagen en un plano continuo de varios fragmentos de 81 fotogramas, adecuado para fondos animados o transiciones.
- Prototipado rápido de secuencias: la ruta de destilación a 4 pasos permite iterar sobre prompts y anclas con menos coste de cómputo antes de lanzar la versión de mayor calidad.
- Animación de storyboards: cada fragmento puede recibir un prompt distinto gracias al prompt travel, de modo que un plano evoluciona (por ejemplo, de amanecer a noche) sin cortes.
- Generación de material para vídeo vertical o publicitario a partir de stills: la resolución de salida viene dada por la entrada y los fragmentos se concatenan automáticamente en MP4 H.264.
- Integración en pipelines de ComfyUI ya existentes: al ser grafos JSON con nodos estándar de `ComfyUI-WanVideoWrapper` y `ComfyUI-VideoHelperSuite`, se pueden versionar, automatizar por API de ComfyUI y reutilizar en lotes.
- Experimentación con LoRAs de atención y destilación: los nueve selectores de LoRA permiten comparar configuraciones (con y sin Pusa, con y sin LightX2V) sobre el mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Los grafos referencian el modelo base Wan 2.2 I2V A14B en fp8 escalado (HIGH y LOW por separado), LoRAs en fp16/bf16, VAE en bf16 y el codificador de texto `umt5-xxl-enc-bf16`; el repositorio no indica cifras de VRAM.
- GPU recomendadas: no disponible. No se mencionan modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible. El uso de checkpoints fp8 y de `WanVideoSetBlockSwap` sugiere que el autor contempla gestión de memoria, pero no se documenta en qué tarjetas cabe.
- Opciones de despliegue: ComfyUI con las extensiones `ComfyUI-WanVideoWrapper` (todos los nodos `WanVideo*`), `ComfyUI-VideoHelperSuite` (`VHS_VideoCombine`) y un paquete de nodos que aporte `GetNode`/`SetNode`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles. Solo se indica que la ruta de destilación a 4 pasos es más rápida a costa de detalle fino en el movimiento.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni especificaciones de alternativas en la información disponible. A modo de contexto estructural, el repositorio se sitúa en la misma categoría que otros flujos de ComfyUI para image-to-video basados en Wan 2.2, pero no hay cifras comparativas publicadas.

| Aspecto | Este repositorio | Alternativas de la misma categoría |
|---|---|---|
| Tipo | Grafos de workflow (JSON) sobre Wan 2.2 I2V A14B + LoRA SVI 2.0 Pro | Flujos de ComfyUI para Wan 2.2 u otros modelos I2V |
| Parametros | No aplica (pesos de terceros) | No disponible |
| Contexto / ventana | 81 fotogramas por fragmento, encadenables | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible |
| Licencia | Apache 2.0 (sobre los grafos) | No disponible |
| Disponibilidad | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: los checkpoints, LoRAs, VAE y codificador de texto son de terceros y deben obtenerse por separado; la licencia Apache 2.0 cubre los grafos, no necesariamente los pesos referenciados.
- Los dos grafos no son intercambiables: el de image-to-video parte de un fotograma y el de extensión exige vídeo o secuencia de imágenes de entrada.
- SVI degrada si se estira un único fragmento; para clips más largos hay que aumentar el número de fragmentos, no los fotogramas por fragmento.
- Aplicar solo una mitad (HIGH o LOW) de un par de LoRA produce una continuación rota o demasiado blanda.
- La ruta de destilación a 4 pasos sacrifica detalle fino en el movimiento.
- Dependencias frágiles: requiere una build reciente de ComfyUI (formato de nodos basado en widgets, sin subgrafos), `ComfyUI-WanVideoWrapper`, `ComfyUI-VideoHelperSuite` y un paquete de nodos con `GetNode`/`SetNode`; si faltan, hay que instalar el paquete que indique el error de consola.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación más allá del ejemplo grabado por el autor.
- Solo se declaran los idiomas inglés y chino para los prompts; no hay información sobre sesgos, riesgo de alucinación visual ni comportamiento con otros idiomas.
- No se documentan requisitos de hardware ni tiempos de ejecución, lo que dificulta planificar el coste en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-150-comfyui-workflows
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
