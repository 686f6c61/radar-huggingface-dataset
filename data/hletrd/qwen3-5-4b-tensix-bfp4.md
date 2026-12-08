# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion del modelo Qwen3.5-4B de Alibaba Qwen, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publica el usuario hletrd bajo el paraguas de Xylolabs, con el objetivo de ofrecer pesos empaquetados en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix puede consumir directamente a traves de tt-metal y ttnn. El modelo base es un transformer multimodal de unos 5.295 millones de parametros reales (segun los safetensors del repo) con capacidad image-text-to-text.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una distribucion de pesos optimizada para un acelerador no convencional. El repo contiene dos variantes de cuantizacion: BFP4 (bfloat4_b en atencion, DeltaNet y MLP, con el resto en bf16/float32, 3.281 GB empaquetados, KL medio de 0,04447 frente a BF16) y BFP8 (bfloat8_b en las mismas capas, 5.065 GB, KL medio de 0,00084). La licencia Apache 2.0 heredada del modelo base permite uso comercial.

El contexto, los idiomas y los datos de entrenamiento del modelo base no aparecen detallados en la informacion proporcionada; la model card se centra exclusivamente en el proceso de cuantizacion y en las instrucciones de despliegue en Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet; base Qwen3.5-4B |
| Parametros totales | 5.295.564.288 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la demo de tt-metal referencia una variante "traced_128k", lo que sugiere soporte de hasta 128k, sin confirmacion explicita) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares quant4.json, quant8.json y model.safetensors.index.json para el empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer con capas DeltaNet, segun se deduce de la nomenclatura de las capas cuantizadas en la model card (atencion, DeltaNet y MLP). Esta es una variante hibrida que combina atencion clasica con mecanismos de estado recurrente lineal, orientada a reducir el coste computacional en contextos largos. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del autor se limita al proceso de cuantizacion. La innovacion tecnica destacable de esta distribucion es el uso de formatos block floating point (bfloat4_b y bfloat8_b) compatibles con las NPU Tensix, junto con scripts (`pack_tensix.py` y `verify_grid.py`) que permiten empaquetar y verificar las matrices en el dispositivo. La evaluacion de calidad se realizo mediante divergencia KL sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Razonamiento y respuesta a preguntas en formato instructivo.
- Soporte multilingue parcial: la evaluacion cubre ingles y coreano, aunque no se detalla la lista completa de idiomas.
- Ejecucion en hardware Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn, con empaquetado nativo en BFP4 y BFP8.
- Compatibilidad con `transformers` para inferencia en GPU/CPU convencional usando los pesos cuantizados.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo multimodal de ~5.300 millones de parametros en NPU Wormhole o Blackhole usando los pesos BFP4 o BFP8 ya empaquetados, sin necesidad de reconvertir el modelo.
- Inferencia de vision-lenguaje en el borde: al caber en 3.281 GB (BFP4) o 5.065 GB (BFP8), el modelo puede destinarse a tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos con NPU de baja potencia.
- Evaluacion de calidad de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten a investigadores medir la fidelidad del empaquetado BFP frente a BF16 y comparar la divergencia KL entre formatos.
- Prototipado de pipelines multimodales: con `transformers` y `device_map="auto"` se puede validar el comportamiento del modelo en GPU antes de portarlo a Tensix, reduciendo el ciclo de desarrollo.
- Generacion de texto asistida en ingles y coreano: la evaluacion KL sugiere un comportamiento aceptable en ambos idiomas, lo que lo hace util para tareas de resumen o traduccion en esos mercados.
- Investigacion en arquitecturas hibridas: al incluir capas DeltaNet, sirve como banco de pruebas para estudiar el comportamiento de mecanismos de atencion lineal bajo cuantizacion agresiva (BFP4).

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 3.281 | 0.04447 |
| Xylolabs BFP8 | 5.065 | 0.00084 |

La evaluacion KL cubre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU convencional: aproximadamente 6-8 GB en bf16 para el modelo completo; la variante BFP4 empaquetada ocupa 3.281 GB y la BFP8 5.065 GB en disco.
- GPU recomendadas para validacion previa al port: RTX 4090 (24 GB), A100 (40/80 GB) o H100, aunque el modelo cabe en GPUs consumer de gama media-alta con cuantizacion.
- Hardware objetivo: NPU Tenstorrent Wormhole o Blackhole, con tt-metal v0.81.1 y ttnn.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bf16; en BFP4 el espacio en disco es de 3.281 GB.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), tt-metal/ttnn para Tensix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La demo de tt-metal incluye un test `traced_128` (y una variante `traced_128k` excluida), lo que sugiere flujos de decodificacion trazada, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | 5.295 M | No disponible | Apache 2.0 | Hugging Face | Cuantizado para Tensix, multimodal |
| Qwen/Qwen3.5-4B (base) | ~4B nominales | No disponible | Apache 2.0 | Hugging Face | Pesos originales en bf16, sin cuantizar |
| Qwen3.5-4B-Tenstorrent-Tensix (BFP8) | 5.295 M | No disponible | Apache 2.0 | Hugging Face | Variante BFP8 del mismo autor, mayor fidelidad KL |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La informacion sobre sesgos, alucinacion y limitaciones del modelo base no esta incluida en la model card; se heredan las del Qwen3.5-4B original, no documentadas aqui.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 es mucho mas fiel (0,00084).
- El modelo esta pensado para hardware Tensix; en GPU convencional los pesos cuantizados requieren conversion o uso a traves de `transformers`, con posible perdida de las optimizaciones de empaquetado.
- La lista completa de idiomas soportados no esta disponible; la evaluacion solo cubre ingles y coreano.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes complejos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` para conocer los cambios introducidos por Xylolabs.
- El repo tiene 176 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
