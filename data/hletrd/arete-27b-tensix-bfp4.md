# hletrd/Arete-27B-Tensix-BFP4

## Resumen
Arete-27B-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B, publicada por el usuario hletrd y orientada a su ejecucion sobre aceleradores Tenstorrent Tensix (familia Blackhole). El modelo conserva la arquitectura del base, un transformer de 27.356.728.560 parametros con atencion hibrida que incluye capas DeltaNet, y anade una torre de vision heredada del modelo original. El repositorio empaqueta los pesos en formatos de coma flotante por bloques (BFP4 y BFP8) especificos del hardware Tensix, no en formatos convencionales de GPU.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue en NPU para un modelo de 27B con licencia Apache 2.0, y por otro ilustra el estado del ecosistema de cuantizacion especifica de hardware, donde los pesos dejan de ser universales y pasan a estar ligados a un backend concreto (tt-metal, TT-NN, tt-forge). El autor reporta metricas de divergencia KL frente a BF16 y throughput en una TT-QuietBox 2, lo que permite evaluar la perdida de calidad de forma objetiva.

El modelo base resuelve tareas de generacion de texto, razonamiento y codigo, con soporte de plantilla de chat y capacidades multimodales. Esta version cuantizada mantiene el pipeline text-generation y esta pensada para inferencia en dispositivos Tenstorrent, aunque los pesos tambien pueden cargarse con transformers en bfloat16 si se dispone de memoria suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (capas de atencion estandar y capas DeltaNet) y torre de vision |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloques; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (los datos de calibracion KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); no se publican GGUF ni AWQ/GPTQ estandar |

## Arquitectura y entrenamiento
El modelo base NousResearch/Arete-27B es un ajuste fino supervisado de Qwen/Qwen3.8-27B. La arquitectura combina capas de atencion clasica con capas DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste computacional en secuencias largas, y conserva la torre de vision del modelo original. Esta version no reentrena el modelo: aplica una cuantizacion de coma flotante por bloques (block floating point) sobre las matrices de atencion, DeltaNet y MLP, manteniendo la cabeza de lenguaje (LM head) en bfloat8_b y el resto de tensores en bf16.

La cuantizacion la realiza la herramienta tensix-bfp-gptq de Xylolabs, que produce dos variantes con distinto compromiso entre tamano y fidelidad. La carpeta BFP4 ocupa 17,596 GB empaquetados y presenta una divergencia KL media de 0,02909 frente a BF16; la carpeta BFP8 ocupa 30,963 GB y reduce la KL a 0,00071. La metrica KL se calcula sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. No se documentan en la informacion disponible detalles sobre el dataset de ajuste fino, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento y resolucion de problemas de conocimiento general, heredados del modelo base.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen3.8-27B.
- Capacidades multimodales de vision en el modelo base, aunque la torre de vision no se ejecuta todavia en el dispositivo Tensix segun la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no detalladas; la calibracion KL cubre ingles y coreano.
- Modo thinking con etiquetas think: no confirmado en la informacion proporcionada.

## Casos de uso
- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para NPUs Tensix (Blackhole), lo que permite ejecutar un modelo de 27B en una TT-QuietBox 2 con un consumo medido de 65 W en decodificacion, util en entornos con restricciones energeticas.
- Inferencia de bajo consumo en edge o laboratorio: con BFP4 el peso empaquetado baja a 17,596 GB, lo que facilita su almacenamiento y distribucion en equipos con recursos limitados de memoria.
- Evaluacion de cuantizacion por bloques: los datos de KL permiten comparar BFP4 frente a BFP8 y decidir el formato segun la tolerancia a la perdida de calidad en tareas de generacion abierta.
- Generacion de texto asistida por chat: el modelo admite la plantilla de chat de transformers, por lo que puede integrarse en asistentes conversacionales que corran sobre TT-NN o sobre transformers en bfloat16.
- Investigacion en atencion lineal: al incluir capas DeltaNet, sirve para estudiar el comportamiento de modelos hibridos en secuencias largas y comparar su rendimiento con transformers clasicos.
- Prototipado de pipelines multimodales: aunque la vision no corre en Tensix, en transformers el modelo conserva la torre de vision y puede usarse para experimentar con entradas de imagen en bfloat16.
- Benchmarking de hardware: el repositorio incluye scripts (pack_tensix.py, verify_grid.py) y un runner (tensix-runner) que permiten reproducir las mediciones de prefill y decodificacion en Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), carpeta BFP8, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 1.162 |
| Primer token con prompt de 512 tokens (ms) | 440,4 |
| Decodificacion tg128 (tok/s) | 8,6 |
| Decodificacion a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decodificacion (W) | 65,0 |

Calidad de cuantizacion (divergencia KL media frente a BF16 sobre 16.240 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---|---|
| BFP4 | 17,596 | 0,02909 |
| BFP8 | 30,963 | 0,00071 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, salvo una discrepancia en la que los dos logits superiores de transformers quedan dentro de un paso de bfloat16.

## Requisitos de hardware
- VRAM estimada para inferencia en GPU: con pesos BFP4 empaquetados (17,596 GB) mas overhead de activaciones y cache KV, se requiere aproximadamente 24 GB o mas; con BFP8 (30,963 GB) se necesitan alrededor de 40 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, solo viable con BFP4 y contexto moderado); no se han publicado mediciones de latencia en GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con la variante BFP4 y contexto limitado, aunque la decodificacion en transformers no esta optimizada para estos formatos.
- Opciones de despliegue: TT-NN y tt-metal (backend nativo Tensix), tt-forge, tensix-runner y transformers con dtype bfloat16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos formatos.
- Latencia y throughput: en Blackhole, 1.162 tok/s en prefill pp512, 8,6 tok/s en decodificacion tg128 y 440,4 ms hasta el primer token con prompt de 512 tokens; consumo de 65 W en decodificacion.
- Almacenamiento: el repositorio completo ocupa 106,0 GB, aunque cada carpeta puede descargarse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27,36 B | no disponible | Apache 2.0 | BFP4/BFP8 para Tensix | Cuantizacion especifica de NPU Tenstorrent |
| NousResearch/Arete-27B (base) | 27,36 B | no disponible | Apache 2.0 | safetensors bf16 | Modelo original sin cuantizar, ejecutable en GPU |
| Qwen/Qwen3.8-27B (ancestro) | 27 B aprox. | no disponible | no disponible | safetensors | Modelo preentrenado del que deriva Arete |
| Alternativas de 27B en GPU | no disponible | no disponible | no disponible | GGUF/AWQ/GPTQ | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precision; BFP8 reduce la KL a 0,00071 a costa de casi duplicar el tamano.
- Los formatos BFP4 y BFP8 son especificos de Tenstorrent Tensix; no son directamente compatibles con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La torre de vision no se ejecuta en el dispositivo Tensix segun la model card; el soporte multimodal queda restringido a ejecucion en transformers.
- No se documentan los idiomas soportados ni el contexto maximo en la informacion disponible, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en esta version cuantizada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a NOTICE para los cambios; conviene revisar ambos antes de produccion.
- El repositorio tiene 167 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- El rendimiento medido (8,6 tok/s en decodificacion) es bajo para uso interactivo en tiempo real y corresponde a un unico chip Blackhole en batch 1.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo ancestro: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de benchmarks: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4/blob/main/LICENSE
