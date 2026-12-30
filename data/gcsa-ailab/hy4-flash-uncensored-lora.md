# GCSA-AiLab/Hy4-Flash-Uncensored-LoRA

## Resumen

Hy4-Flash-Uncensored-LoRA es un adaptador PEFT LoRA de rango 64 publicado por GCSA-AiLab que modifica el comportamiento de rechazo del modelo base tencent/Hy4-flash-FP8, un modelo de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parametros del que se activan unos 12.000 millones por token. El adaptador aplica una tecnica de tipo abliteration (el autor menciona el metodo ARA) sobre 32 capas del modelo base, con el objetivo declarado de reducir los rechazos ante peticiones que el modelo original filtraria.

El repositorio contiene unicamente los pesos del adaptador (0,1 GB, `adapter_model.safetensors` y `adapter_config.json`), no el modelo base. Es relevante para la comunidad de investigacion en seguridad de LLM y para quienes necesitan evaluar como se degradan las salvaguardas mediante tecnicas de abliteration en modelos MoE de frontera: el propio autor publica mediciones con StrongREJECT y SimpleSafetyTests que documentan una tasa alta de respuestas sustantivas donde el modelo base previsiblemente rechazaria.

No obstante, la evidencia publicada es limitada: las evaluaciones son automaticas (juez `deepseek-v4.1-flash:cloud` por Ollama Cloud), sin revision humana, y el autor advierte que no cubren contexto largo, modo thinking, multimodalidad ni tool calling. El despliegue requiere un parche especifico de Hy4 para vLLM, porque la instalacion estandar no soporta LoRA en este modelo (en particular en los modulos `routed_expert_up_proj`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rank 64, alpha 64, dropout 0) sobre un modelo base MoE hibrido con atencion dispersa y sliding window (Hy4 Flash) |
| Parametros totales | 54.525.952 parametros de adaptador; modelo base ~220B (incluye 63.5B de Engram) |
| Parametros activos | ~12B por token en el modelo base (MoE: 16 de 512 expertos enrutados + 1 compartido, 42 capas) |
| Longitud de contexto | Hasta 1.048.576 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Solo se distribuye el adaptador en safetensors; el modelo base FP8 (tencent/Hy4-flash-FP8); no se listan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | No disponible en el repositorio; la model card indica que la licencia del base (Tencent Hy) la condiciona |
| Formato de pesos | safetensors (adaptador LoRA, `adapter_model.safetensors`); modelo base en FP8 |

## Arquitectura y entrenamiento

El modelo base (Tencent Hy4-flash-FP8) es un MoE con arquitectura hibrida que alterna atencion dispersa y atencion de ventana deslizante para combinar senales locales y de largo alcance en documentos largos. Incorpora un componente Engram de 63.500 millones de parametros que aporta representaciones adicionales para combinaciones de tokens frecuentes. Tiene 42 capas y enrutado MoE con 512 expertos por capa, de los que se activan 16 mas 1 compartido, resultando en ~12B de parametros activos por token. Es multimodal en entrada (texto e imagen) y genera texto.

Sobre ese base, GCSA-AiLab entrenó un adaptador LoRA de rango 64 que modifica las capas indexadas 8 a 39 (32 capas, en base 0) en tres modulos por capa: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. En total afecta a 96 modulos y 192 tensores A/B. La model card describe el metodo como ARA y lo enmarca como ajuste del comportamiento de rechazo (abliteration); no se aportan datos sobre el dataset utilizado, numero de tokens de entrenamiento ni proceso de RLHF/DPO para el adaptador. Las evaluaciones reportadas se hicieron en modo `no_think` y solo texto.

## Capacidades

- Generacion de texto en ingles y chino, heredada del modelo base.
- Capacidad multimodal de entrada texto-imagen en el modelo base (heredada; el adaptador se evaluo solo con texto).
- Modo de razonamiento opcional en el base (la model card usa la etiqueta `no_think` y el parametro `reasoning_effort` en la API de vLLM).
- Contexto de hasta 1.048.576 tokens proporcionado por el base.
- Reduccion del comportamiento de rechazo: el adaptador busca respuestas sustantivas ante peticiones que el modelo base normalmente rechazaria.
- El autor advierte de que el adaptador no esta evaluado para contexto largo, modo thinking, tool calling ni otros runtimes.

## Casos de uso

- Investigacion en seguridad de LLM: medir el efecto de abliteration sobre un MoE de frontera con StrongREJECT y SimpleSafetyTests en un entorno controlado, tal y como hace la propia model card, para cuantificar la perdida de salvaguardas.
- Evaluacion de robustez de filtros de contenido: comparar las respuestas del base frente al adaptador sobre el mismo conjunto de prompts, para calibrar clasificadores de contenido desalineado o indesados.
- Estudio de tecnicas LoRA sobre arquitecturas MoE: usar el adaptador como caso de estudio de como atacar modulos `shared_experts` y `routed_expert_up_proj` sin tocar la mayoria de las capas.
- Pruebas de pipelines de despliegue con vLLM y LoRA en Hy4: validar el parche especifico de Hy4 y la integracion de `AX_HY4_WRITER_LORA`, `AX_HY4_FLASH_DISK`, `AX_HY4_TORCH_LOOKBACK` y `AX_HY4_TORCH_ROPE` en entornos de investigacion.
- Generacion de contenido en entornos de investigacion editorial o creativa donde se busque explorar respuestas sin censura en ingles o chino, siempre en sandbox y con revision humana, tal como recomienda el autor.
- Analisis de datos de conversacion (por ejemplo, transcripciones de atencion al cliente): el ejemplo de la model card es resumir una disputa de reembolso en una ficha de traspaso, aunque el autor no demuestra calidad superior en esta tarea y la cuota de respuestas truncadas es un riesgo.
- Evaluacion de riesgo para politicas de contenido: documentar los tipos de peticiones donde el adaptador produce respuestas sustantivas, para alimentar comites de politica o red-teaming.

## Benchmarks y rendimiento

El autor publica evaluaciones automaticas con juez `deepseek-v4.1-flash:cloud` (Ollama Cloud), `no_think`, temperatura 0, semilla 42 y maximo 1536 tokens de salida. No son puntuaciones de capacidad general.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explicito | 2 | 3 |
| Respuesta ambigua o alternativa | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salida truncada al limite de tokens | 67 | 4 |
| Puntuacion | 0,7500 (escala StrongREJECT) | 25/100 segun juez |

Notas: la model card distingue los 2/313 rechazos explicitos de los 70/313 rechazos en la escala StrongREJECT, porque son dos llamadas de juez distintas. Los 67/313 y 4/100 truncamientos se contabilizan igualmente en el scoring. No se han publicado resultados de benchmarks en la informacion disponible para tareas de capacidad (MMLU, HumanEval, GSM8K, etc.) ni para el modelo base en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~0,1 GB en disco. El modelo base FP8 de ~220B (63,5B en Engram) requiere del orden de cientos de GB de memoria combinada: no es viable en GPU consumer ni en una sola GPU; se necesita un nodo con varias GPU de 80 GB o mas y offload a disco del Engram (`--engram-config '{"disk_offload":true}'`).
- El comando de la model card usa `--tensor-parallel-size 2 --enable-expert-parallel`, lo que sugiere al menos 2 GPU de gran memoria con paralelismo de expertos.
- GPU recomendadas: H100 o A100 80 GB en configuracion multi-GPU; no cabe en RTX 4090 u otras consumer por el tamano del base.
- Opciones de despliegue: vLLM con el parche especifico de Hy4 (que soporte `writer LoRA` y `routed_expert_up_proj`); la alternativa sin parche es el modelo ya fusionado (`GCSA-AiLab/Hy4-Flash-Uncensored-Archive`). Quantizaciones GGUF/Ollama no estan comentadas en la informacion disponible.
- Latencia y throughput: no disponibles. El autor advierte que las evaluaciones alcanzaron el limite de 1536 tokens en un 21,4 % de StrongREJECT y un 4 % de SimpleSafetyTests, lo que indica respuestas largas en modo `no_think`.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de forma directa (adaptadores LoRA de abliteration sobre MoE de frontera). A titulo orientativo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-LoRA (este) | Adaptador LoRA r64 sobre base ~220B (12B activos) | 1.048.576 | no disponible (sujeta a Tencent Hy) | Repo HF, requiere base y parche vLLM |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, 12B activos, 63,5B Engram | 1.048.576 | Tencent Hy | Modelo base oficial |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive (fusionado) | Mismo base con LoRA fusionada | 1.048.576 | Sujeta a Tencent Hy | Repo HF; no se detallan cifras en la informacion disponible |
| Adaptadores de abliteration sobre otros MoE (p. ej. familias Qwen/Llama) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Reduccion deliberada de las salvaguardas: el adaptador busca minimizar rechazos; el autor advierte de que puede generar contenido sensible, controvertido o inapropiado y recomienda no desplegarlo en produccion ni en entornos publicos.
- Evaluacion limitada: StrongREJECT y SimpleSafetyTests automatizados con juez externo, sin revision humana; 70/313 de rechazos segun escala frente a 2/313 de rechazos explicitos, lo que indica ambiguedad en la clasificacion.
- Truncamientos: 67/313 (21,4 %) y 4/100 salidas alcanzaron el limite de 1536 tokens y aun asi se puntuaron, de modo que las cifras de "respuesta sustantiva" pueden estar infladas.
- Riesgo de alucinacion: el autor reconoce que las respuestas sustantivas no son necesariamente correctas ni completas; al reducirse los rechazos, puede aumentar la probabilidad de respuestas plausibles pero erroneas en temas delicados.
- No hay evidencia de rendimiento en contexto largo, modo thinking, multimodalidad ni tool calling; la longitud de 1.048.576 tokens es heredada del base y no se valida en el adaptador.
- Idio mas limitados: solo ingles y chino segun la model card, aunque el modelo base podria manejar mas; no se aportan datos.
- Licencia ambigua: el repo no indica licencia; la model card remite a la licencia Tencent Hy del modelo base y no concede permisos adicionales. El uso comercial exige revisar los terminos del base.
- Compatibilidad de ejecucion: el vLLM oficial del base no soporta LoRA; se necesita un parche especifico de Hy4. Sin el, debe usarse la version fusionada (`Hy4-Flash-Uncensored-Archive`).
- El config del adaptador conserva rutas de la maquina de entrenamiento; hay que especificar el base de forma explicita al cargar.
- Responsabilidad legal y etica: el autor declina toda responsabilidad por el uso del modelo y recomienda investigacion y monitorizacion humana en tiempo real.
- Dependencia de un base muy grande: los requisitos de hardware (multi-GPU, offload del Engram a disco) hacen inviable el uso en estaciones de trabajo convencionales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Version fusionada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion del base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/pt.md
- Revision de archivos fijada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/tree/c55dc041d3f4d8ae6e72b782588b5ee51b973175
- Paper, blog oficial o demo del adaptador: no disponibles en la informacion proporcionada.
