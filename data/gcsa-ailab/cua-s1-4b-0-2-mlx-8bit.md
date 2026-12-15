# GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit

## Resumen

`GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit` es una cuantizacion en 8 bits para MLX de Cua-S1, un modelo vision-lenguaje de 4B orientado a computer use (interaccion con interfaces graficas mediante capturas de pantalla y texto). Lo publica la organizacion GCSA-AiLab y deriva de dos fuentes: el modelo base `Qwen/Qwen3.5-4B` y la version `cua-ai/cua-s1-4b-0.2`, sobre la que se aplico una fusion de LoRA multimodal.

El pipeline declarado es `image-text-to-text` y la libreria de ejecucion es MLX, el framework de Apple Silicon. La cuantizacion 8-bit reduce el peso en disco a unos 4,809 GiB en un unico archivo de pesos, manteniendo el componente de vision en BF16. La licencia es Apache-2.0.

Es relevante para desarrolladores que quieran ejecutar un agente de computer use en hardware Apple (Mac con chip M) sin depender de GPU NVIDIA ni de APIs en la nube, con la contrapartida de que el ecosistema MLX limita el despliegue a ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-4B con LoRA multimodal fusionado (detalles de arquitectura no disponibles) |
| Parametros totales | 4B nominales segun el nombre del modelo (recuento no verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); componente de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 1 archivo de pesos, ~4,809 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un modelo vision-lenguaje, al que se le ha fusionado un LoRA multimodal de Cua-S1 (`cua-ai/cua-s1-4b-0.2`). La model card indica explicitamente que el componente de vision permanece en BF16 tras la fusion, mientras que el resto se cuantiza a 8 bits para MLX. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion practica de esta release es el empaquetado: una unica publicacion MLX 8-bit pensada para ejecutarse con un runtime que soporte imagenes de Qwen3.5 y conserve los archivos del procesador. La model card advierte que una descarga correcta no garantiza que oMLX u otro backend puedan ejecutar el modelo, y que el tamano en disco excluye la memoria en tiempo de ejecucion.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Computer use: interpretacion de capturas de pantalla para decidir acciones sobre interfaces graficas, segun el tag `computer-use`.
- Razonamiento multimodal orientado a agentes que operan entornos de escritorio.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking o soporte de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el modelo puede recibir capturas de pantalla y decidir clics o entradas de texto, ejecutandose localmente en Apple Silicon gracias al formato MLX.
- Agentes de computer use en entornos de prueba: util para prototipar agentes que navegan aplicaciones o paginas web en un Mac de desarrollo sin coste de API.
- Asistentes de soporte que interpretan pantallas: dado su pipeline imagen-texto, puede analizar una captura del usuario y responder con instrucciones o acciones concretas.
- Automatizacion de QA visual: comparar el estado esperado de una interfaz con la captura real y generar informes o pasos de correccion.
- Prototipado de flujos RPA asistidos por IA: integrar el modelo en scripts que alternan captura de pantalla, inferencia y ejecucion de acciones.
- Evaluacion local de modelos de computer use: al ser una release cuantizada y ligera, sirve para comparar calidad frente al modelo base Qwen3.5-4B en tareas de interfaz sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma oficial; el repo ocupa ~4,809 GiB en disco y el componente de vision se mantiene en BF16, por lo que la memoria en ejecucion sera superior al tamano en disco.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (Mac con chip M); no se indican modelos concretos.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: runtime MLX con soporte de imagenes de Qwen3.5 (la model card menciona oMLX como posible backend); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit | 4B nominales | no disponible | MLX 8-bit | Apache-2.0 | Cuantizacion MLX de Cua-S1 para Apple Silicon |
| cua-ai/cua-s1-4b-0.2 | 4B nominales | no disponible | no disponible | no disponible | Modelo fuente con LoRA multimodal |
| Qwen/Qwen3.5-4B | 4B nominales | no disponible | no disponible | no disponible | Modelo base vision-lenguaje |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card advierte que una descarga correcta no garantiza que el modelo se ejecute en oMLX u otro backend; es necesario un runtime con soporte de imagenes de Qwen3.5 y los archivos del procesador.
- El formato MLX restringe el despliegue a entornos Apple Silicon; no es directamente portable a GPU NVIDIA ni a servidores Linux con CUDA.
- El componente de vision permanece en BF16, lo que incrementa el consumo de memoria respecto a una cuantizacion completa a 8 bits.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta release.
- Al ser un modelo de computer use, las acciones sugeridas sobre interfaces pueden ser erroneas; se recomienda supervision humana en produccion.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos de los modelos y software upstream.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo fuente Cua-S1: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Release GGUF-MLX original: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Repositorio Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit/blob/main/LICENSE
