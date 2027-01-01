# harshit2312/qwen3.6-35b-a3b-tool-router

## Resumen
`harshit2312/qwen3.6-35b-a3b-tool-router` es un ajuste fino supervisado con LoRA de una sola pasada sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, orientado a enrutamiento de herramientas en un único turno: decidir si emitir una llamada estructurada a herramienta, pedir argumentos faltantes o rechazar la petición cuando ninguna herramienta ofrecida aplica. Lo publica el usuario `harshit2312` bajo licencia Apache 2.0 y se distribuye tanto como adaptador PEFT en BF16 como en un GGUF fusionado de 15,15 GiB listo para ejecutar.

El repositorio es relevante porque empaqueta el adaptador, el GGUF cuantizado de forma mixta, el subconjunto de entrenamiento (384 ejemplos, adaptación de `nvidia/When2Call` bajo CC BY 4.0) y los artefactos de evaluación con BFCL v4, lo que permite reproducir la fusión y verificar el comportamiento del enrutador. El modelo base es de tipo MoE con mezcla de capas de atención completa y capas de atención lineal (Gated DeltaNet), lo que reduce el coste de decodificación respecto a un transformer denso del mismo tamaño.

No hay datos públicos de descargas ni de interacciones (0 descargas, 0 likes en el momento de la consulta) y el idioma declarado es únicamente inglés, por lo que se trata de un recurso experimental más que de un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de capas de atención completa y atención lineal (Gated DeltaNet) y bloques MoE con expertos compartidos; ajuste LoRA sobre el modelo base `Qwen/Qwen3.6-35B-A3B` |
| Parametros totales | No disponible de forma verificada. El recuento del repositorio no está verificado; el nombre del modelo sugiere 35B totales. El adaptador LoRA tiene 28.508.160 parámetros entrenables |
| Parametros activos | No disponible (el nombre indica A3B, es decir, del orden de 3B activos, sin dato confirmado en el repositorio) |
| Longitud de contexto | No disponible como límite máximo del modelo. Los ejemplos de ejecución usan `-c 2048` |
| Tipos de cuantizacion | GGUF mixto: `Q8_0` en proyecciones de atención adaptadas, `Q6_K` en `token_embd.weight` y `output.weight`, `Q3_K` en los 120 tensores de expertos MoE congelados (3,75 BPW, formato texto) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen3.6-35B-A3B`) |
| Formato de pesos | Safetensors PEFT LoRA (`adapter_model.safetensors` + `adapter_config.json`), GGUF fusionado (`qwen-router-q3km.gguf`, 15.272.488.288 bytes) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.6-35B-A3B` (revisión `345d467b117d1fd5eda9b879a5988de9ae5f47a7`), un backbone de texto en BF16 con arquitectura híbrida: 10 capas de atención completa y 30 capas de atención lineal con Gated DeltaNet, más bancos de expertos MoE. El adaptador LoRA utiliza `r=32`, `lora_alpha=32`, `lora_dropout=0.0` y `bias="none"`, y se aplica sobre 130 proyecciones (28.508.160 parámetros entrenables): las cuatro proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 10 capas de atención completa, y las tres proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` en las 30 capas de atención lineal. Todos los bancos de expertos MoE permanecen congelados.

El entrenamiento es un ajuste supervisado de 48 pasos (registro de pasos incluido en `eval/train.json` y `config/experiment.json`) sobre 384 ejemplos de un turno adaptados de `nvidia/When2Call`, con selección reproducible mediante `data/selection.json` y `data/rebuild.py`. La distribución declarada del conjunto es de 256 llamadas a herramienta sobre 199 nombres de función distintos, 64 peticiones de aclaración y 64 rechazos por herramienta no disponible, con 2 a 4 herramientas ofrecidas por ejemplo. No se indica uso de RLHF, DPO ni decodificación especulativa en la documentación disponible. El GGUF se exporta con `llama.cpp` `b10330` desde el punto de control BF16 fusionado en CPU, usando precisión alta en las capas donde actúa el adaptador (`Q8_0` en atención, SSM y expertos compartidos) y `Q3_K` solo en los expertos congelados.

## Capacidades
- Enrutamiento de herramientas en turno único: decidir entre emitir una llamada estructurada, solicitar argumentos faltantes o rechazar una herramienta no aplicable.
- Generación de JSON estructurado para llamadas a función, evaluado con las trazas BFCL v4 incluidas en `eval/`.
- Conversación de un turno con plantilla de chat de Qwen; los ejemplos documentados desactivan el modo de razonamiento con la opción correspondiente de la plantilla (etiquetas think deshabilitadas).
- Compatibilidad con la plantilla de chat Jinja (`config/chat_template.jinja`) y con el formato de herramientas tipo OpenAI en `apply_chat_template`.
- Capacidad multilingüe no declarada: el modelo registra únicamente inglés.
- No se declaran capacidades de visión ni de audio; el GGUF distribuido es explícitamente solo de texto.
- Especialización reducida por diseño: el ajuste está dirigido al enrutamiento de herramientas, no a generación general.

## Casos de uso
- Enrutamiento de agentes en atención al cliente: dado un catálogo de herramientas acotado, el modelo decide si contestar con una llamada válida o pedir el dato que falta, lo que evita llamadas mal formadas. Es adecuado porque el ajuste cubre explícitamente los tres resultados (llamada, aclaración, rechazo).
- Servidor local con `llama-server` expuesto como API compatible con OpenAI: el GGUF de 15,15 GiB con cuantización mixta permite levantar un endpoint en una máquina con GPU de consumo o Apple Silicon con tiempos de respuesta bajos en el flujo de decodificación.
- Validación previa de argumentos en pipelines de integración de herramientas: el modelo puede actuar como capa intermedia que normaliza y rellena llamadas antes de ejecutarlas contra la API real.
- Clasificación de peticiones no cubiertas: el ejemplo entrenado de rechazo por herramienta no disponible permite filtrar consultas que ningún endpoint puede resolver, reduciendo llamadas innecesarias.
- Evaluación comparativa de código abierto para enrutadores: el repositorio incluye trazas emparejadas base/adaptador de BFCL v4, útiles como línea base reproducible para comparar otros adaptadores.
- Prototipado de flujos de función simple en inglés: el adaptador se carga con `peft` sobre el modelo base en BF16, lo que permite experimentar con fusión en FP8 o BF16 sin regenerar el GGUF.
- Integración en entornos con presupuesto de memoria restringido: el GGUF de 3,75 BPW preserva en `Q8_0` las capas donde actúa el LoRA, una alternativa razonable frente a cuantizar todo el modelo a 4 bits.

## Benchmarks y rendimiento
La documentación del repositorio describe trazas emparejadas de BFCL v4 (`eval/base.jsonl`, `eval/adapter.jsonl`, 880 trazas en total) y un archivo de resumen (`eval/comparison.json`, `eval/evidence.json`), pero no se incluyen las cifras concretas en la información disponible. Tampoco se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para el GGUF fusionado: tamaño de archivo de 15,15 GiB; la ejecución completa en memoria requiere del orden de 16 a 18 GB según la ventana de contexto. No se dispone de mediciones oficiales de uso de VRAM.
- VRAM estimada para el adaptador sobre el modelo base en BF16: el punto de control base de 35B en BF16 supera los 60 GB, por lo que requiere GPU de datacenter o CPU con memoria abundante; el adaptador suma unos 108,8 MiB.
- GPU recomendadas: no hay recomendación explícita en el repositorio. Para el GGUF, cualquier GPU con 24 GB o más puede alojar el archivo completo; para el adaptador en BF16 se necesitan aceleradores de gama alta (A100 80GB, H100 80GB o reparto multi-GPU con `device_map="auto"`).
- Compatibilidad con GPU de consumo: el GGUF cabe en tarjetas de 24 GB (por ejemplo RTX 4090) y en Apple Silicon mediante Metal; el repositorio verifica la ejecución en Apple Silicon con coincidencia exacta de la llamada a herramienta frente al adaptador BF16 en BFCL `multiple_2`.
- Rendimiento observado en el dispositivo de referencia: aproximadamente 467 tokens por segundo en evaluación del prompt y 43 tokens por segundo en decodificación.
- Límite de contexto en las pruebas: 2048 tokens.
- Opciones de despliegue: `llama.cpp` b10330 o posterior con soporte `qwen35moe` (`llama-server`, `llama-completion`), o `transformers` + `peft` 0.22.0 con el adaptador LoRA. No se documentan recetas para vLLM, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `harshit2312/qwen3.6-35b-a3b-tool-router` | 35B totales en el base (no verificado), adaptador de 28,5M | No disponible (ejemplos a 2048) | LoRA de enrutamiento de herramientas sobre base MoE híbrido | Apache 2.0 | Hugging Face, GGUF + PEFT |
| `Qwen/Qwen3.6-35B-A3B` (base) | 35B totales en el nombre (no verificado) | No disponible en esta ficha | Modelo base generalista sin ajuste de enrutamiento | Apache 2.0 | Hugging Face |
| Otros enrutadores de herramientas ajustados sobre Qwen | No disponible | No disponible | LoRA o ajuste completo con foco en function calling | Variable | No disponible |

Comparativa ampliada no disponible: no se dispone de otros modelos de la misma categoría con datos verificables en la información suministrada. Respecto al modelo base, la diferencia principal documentada es la especialización en los tres resultados de enrutamiento y la disponibilidad de un GGUF fusionado de baja precisión con trazas BFCL emparejadas.

## Limitaciones y advertencias
- Modelo experimental con 0 descargas y 0 interacciones; no hay validación externa del comportamiento en producción.
- Solo inglés: la evaluación y el conjunto de entrenamiento son íntegramente en inglés, por lo que el enrutamiento en castellano u otros idiomas no está respaldado.
- Alcance limitado a un solo turno: no está entrenado para conversaciones multi-turno ni para cadenas largas de herramientas; los ejemplos ofrecen 2 a 4 herramientas por petición.
- Riesgo de alucinación de herramientas: pese a los ejemplos de rechazo, el modelo puede emitir llamadas a funciones no ofrecidas o con argumentos inventados; conviene validar la salida contra el esquema.
- El GGUF está deliberadamente a `Q3_K` en los expertos MoE congelados; aunque las capas adaptadas están en `Q8_0`, la degradación respecto al adaptador BF16 en casos fuera de la distribución de entrenamiento no está medida.
- El modo de razonamiento debe desactivarse (etiquetas think deshabilitadas) para replicar la plantilla de entrenamiento; dejarlo activo puede alterar la salida.
- La cuantización y fusión con `llama.cpp` requieren una versión concreta (`b10330` o posterior); versiones anteriores sin soporte `qwen35moe` no pueden cargar el GGUF.
- Los datos de benchmarks de BFCL v4 no están publicados en la ficha; no se debe asumir una mejora cuantificada frente al modelo base sin consultar `eval/comparison.json` en el repositorio.
- Licencia Apache 2.0 válida, pero el subconjunto de datos `data/` es una adaptación CC BY 4.0 de `nvidia/When2Call` y requiere atribución si se redistribuye.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/harshit2312/qwen3.6-35b-a3b-tool-router
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Artículo referenciado en los tags del repositorio: https://arxiv.org/abs/2504.18851
