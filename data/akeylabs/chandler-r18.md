# AKeyLabs/Chandler-R18

## Resumen

Chandler-R18 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen2.5-7B-Instruct en cuantizacion MLX de 4 bits, desarrollado por aKey Labs. No se trata de un modelo de proposito general, sino de un adaptador de personalidad conversacional que modela el personaje ficticio Chandler Bing de la serie *Friends*, con el objetivo de investigar el comportamiento dialogico de personajes ficticios, el aprendizaje por preferencias y la gestion de memoria conversacional.

El adaptador introduce una capa de decision denominada R18 que verifica si un hecho mencionado en la conversacion corresponde realmente a la persona u objeto sobre el que se pregunta, apoyandose en el historial previo y en las correcciones del usuario. Esta capa se entreno con 180 ejemplos sinteticos y se evaluo frente a la version anterior (R16) en pruebas reducidas de recall factico dentro de una conversacion.

Su relevancia es principalmente de investigacion: demuestra como combinar SFT y DPO sobre un adaptador pequeno (5.046.272 parametros entrenables) para esculpir rasgos de personalidad y habitos conversacionales sin reentrenar el modelo base. El repositorio no contiene los pesos completos, solo el adaptador y archivos auxiliares, y requiere la revision exacta del modelo base MLX indicada en `adapter_config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B (modelo base) + 5.046.272 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | Base en MLX 4-bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh (entrenamiento principalmente en ingles, con comprobaciones seleccionadas en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) sobre base MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct en su version MLX de 4 bits, con rango LoRA 8, alpha 16 y 5.046.272 parametros entrenables. Las capas objetivo son las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`. El modelo base permanece congelado durante todo el proceso; solo se actualiza el adaptador.

El entrenamiento sigue un esquema en dos fases. Primero se aplica supervised fine-tuning (SFT) para mostrar respuestas plausibles del personaje, y despues direct preference optimization (DPO) para comparar pares de respuestas ante la misma situacion. La model card indica que el linaje incluye dos ejecuciones SFT de 32 pasos, seguidas de 12 y 20 pasos de DPO, con la ultima ronda centrada en afirmaciones sobre eventos y acciones pasadas. Los escenarios se organizan en torno a ocho temas de desarrollo inspirados en Erik Erikson; una de las rondas incluyo 32 escenarios (cuatro por tema) dentro de un conjunto de 128 ejemplos. La capa de decision R18 se entreno por separado con 180 ejemplos sinteticos y utiliza `evidence_v12.route(history, policy)` junto con `decision.json` y modulos de evidencia incluidos.

## Capacidades

- Generacion de texto conversacional con un estilo de personalidad definido (humor, evasion, calidez tardia) inspirado en Chandler Bing.
- Modelado de personalidad y consistencia de personaje mediante SFT y DPO.
- Gestion de memoria conversacional: verificacion de si un hecho pertenece a la persona u objeto preguntado, incluyendo correcciones del usuario.
- Solicitud de aclaracion cuando falta evidencia en el historial.
- Cambio de tema y aceptacion de correcciones durante el dialogo.
- Capacidades multilingues limitadas: entrenamiento principalmente en ingles con comprobaciones seleccionadas en chino.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre modelado de personalidad: permite estudiar como SFT y DPO sobre un adaptador pequeno modifican rasgos conversacionales sin alterar el modelo base, usando el linaje documentado como referencia reproducible.
- Experimentos de aprendizaje por preferencias: el par de respuestas generado por DPO facilita analisis comparativos de preferencias en dialogos con carga emocional y humor.
- Evaluacion de memoria conversacional: la capa R18 sirve para probar mecanismos de verificacion factica dentro de una conversacion, incluyendo el manejo de correcciones y la deteccion de informacion ausente.
- Desarrollo de personajes virtuales para prototipos: el adaptador puede integrarse en aplicaciones de chat que gestionen externamente el historial y las memorias del personaje.
- Pruebas de robustez ante alucinacion factica: el comportamiento de la capa de decision ante hechos no respaldados por el historial es un caso de estudio util para evaluar estrategias de abstenerse o pedir aclaracion.
- Investigacion en dialogos multilingues: las comprobaciones en chino permiten explorar la transferencia de rasgos de personalidad desde un entrenamiento predominantemente en ingles.
- Base para experimentos de memoria externa: la model card separa explicitamente el adaptador (tendencias aprendidas) de la gestion de registros de conversacion por parte de la aplicacion anfitriona, lo que facilita integrar memorias externas y medir su efecto.

## Benchmarks y rendimiento

La model card presenta una comparacion reducida entre las capas de decision R16 y R18 sobre los mismos grupos de dialogo reservados y con el mismo adaptador subyacente:

| Comportamiento | R16 | R18 |
|---|---:|---:|
| Reconocio informacion ausente | 0/4 | 4/4 |
| Uso el valor corregido | 2/4 | 4/4 |
| Mantuvo un nombre u objeto conocido | 2/2 | 2/2 |
| Ignoro un hecho no relacionado | 0/2 | 2/2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores corresponden a comprobaciones dirigidas y de muestra muy pequena sobre el sistema combinado, no a evaluaciones generales del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits MLX ocupa aproximadamente 4-5 GB de pesos; se recomienda reservar al menos 8 GB de memoria unificada para contexto y runtime.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no es directamente compatible con CUDA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (8 GB o mas); en GPUs NVIDIA consumer requeriria reconvertir los pesos.
- Opciones de despliegue: runtime MLX (mlx-lm) con soporte de adaptadores PEFT; para otros entornos seria necesario convertir el adaptador y el modelo base a formatos como GGUF, vLLM o TGI, lo cual no esta documentado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chandler-R18 (aKey Labs) | 7B base + 5,05M adaptador | no disponible | Adaptador de personalidad sobre Qwen2.5-7B-Instruct 4-bit MLX | no disponible | Hugging Face (solo adaptador) |
| Qwen2.5-7B-Instruct (Alibaba) | 7B | 128K tokens (segun documentacion publica del modelo base) | Modelo instructivo generalista | Apache 2.0 (segun documentacion publica del modelo base) | Hugging Face, multiples formatos |
| Adaptadores de personaje LoRA genericos | variable | depende del base | Ajuste de estilo o personaje | variable | Hugging Face |

La comparacion con alternativas de la misma categoria (adaptadores de personalidad conversacional) no esta disponible en la informacion proporcionada. Los datos del modelo base Qwen2.5-7B-Instruct se incluyen como referencia contextual y deben verificarse en su propia model card.

## Limitaciones y advertencias

- La licencia no esta indicada en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible aclararlo con el autor antes de cualquier despliegue productivo.
- El adaptador esta vinculado a una revision exacta del modelo base MLX 4-bit; usar otra revision puede romper la carga o degradar el comportamiento.
- Los pesos del modelo base no se incluyen en el repositorio; es necesario descargarlos por separado y verificar los digests SHA-256 listados en `manifest.json`.
- El entrenamiento se realizo principalmente en ingles, con comprobaciones limitadas en chino; el rendimiento en otros idiomas no esta evaluado.
- Las evaluaciones presentadas son de muestra muy pequena (4, 4, 2 y 2 casos por comportamiento) y no permiten conclusiones estadisticas robustas.
- La model card reconoce que queda abierto si una experiencia pasada cambia de forma fiable una decision futura; la consistencia de memoria a largo plazo no esta garantizada.
- Riesgo de alucinacion factica: la capa R18 mejora el recall dentro de la conversacion, pero no se documenta su comportamiento ante conocimiento externo al historial.
- El personaje se basa en una obra de ficcion ajena (*Friends*); pueden existir implicaciones de derechos de propiedad intelectual no abordadas en la model card.
- El codigo Python incluido debe revisarse antes de ejecutarlo, segun advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AKeyLabs/Chandler-R18
- Organizacion aKey Labs en Hugging Face: https://huggingface.co/AKeyLabs
- Sitio web de aKey Labs: https://akeylabs.com/
- Modelo base (Qwen2.5-7B-Instruct MLX 4-bit, revision fijada): https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit/tree/c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed
- Referencia sobre el personaje (fan wiki): https://friends.fandom.com/wiki/Chandler_Bing
