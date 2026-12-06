# hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged

## Resumen

`hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario Hardik Dwivedi en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a la decisión de cuándo invocar una herramienta o función ("when to call"), seguido de una fase de optimización por preferencias directas (DPO) y una fusión de pesos ("merged") con el modelo base. El resultado es un checkpoint de 1.543.714.304 parámetros en formato safetensors, listo para usarse con la librería `transformers`.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con un tamaño de 1,5 mil millones de parámetros, lo que lo sitúa en la gama de modelos pequeños aptos para inferencia en hardware de consumo. Su propósito declarado, deducido del identificador, es mejorar la fiabilidad en escenarios de tool calling y function calling, un área donde los modelos pequeños suelen fallar al decidir si deben responder directamente o delegar en una herramienta externa.

La relevancia de esta ficha radica en que la model card publicada es la plantilla automática de Hugging Face, sin información sustantiva sobre datos de entrenamiento, licencia, idiomas o evaluación. Por tanto, la mayor parte de las especificaciones técnicas se infieren del modelo base Qwen2.5-1.5B y del nombre del repositorio, y se indican explícitamente como no disponibles cuando no hay confirmación. El repositorio tiene 91 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), inferida del modelo base |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-1.5B soporta 32.768 tokens nativos (hasta 131.072 con YaRN) |
| Tipos de cuantizacion | No disponible en el repositorio; al ser compatible con transformers se pueden generar GGUF/AWQ/GPTQ externamente |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 es multilingüe (ingles, chino, y otros) |
| Licencia | No disponible en la model card (el modelo base Qwen2.5 usa Apache 2.0, pero la licencia de este ajuste no se declara) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion | 2026-11-15 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen2, con 1,5 mil millones de parámetros. El identificador del repositorio indica que se partió de Qwen2.5-1.5B-Instruct, se aplicó un ajuste fino supervisado orientado a la tarea de "when to call" (decidir cuándo invocar una función), se realizó una fase de DPO (Direct Preference Optimization) y finalmente se fusionaron los pesos resultantes con el modelo base ("merged"). Esta técnica de fusión suele emplearse para mitigar el olvido catastrófico y preservar las capacidades generales del modelo original mientras se incorpora el comportamiento aprendido.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, los hiperparámetros, el régimen de precisión (fp16, bf16, etc.) ni el hardware utilizado. La model card no documenta ninguna innovación técnica adicional más allá de la combinación de SFT, DPO y fusión de pesos. No hay evidencia de decodificación especulativa, atención lineal ni mecanismos híbridos SSM en este checkpoint.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad media, limitado por el tamaño de 1,5B parámetros.
- Tool calling / function calling: el ajuste "when2call" sugiere una mejora específica en la decisión de invocar o no una herramienta, aunque no hay evaluación publicada que lo confirme.
- Soporte de conversaciones multi-turno, sujeto a la ventana de contexto del modelo base.
- Capacidades multilingües heredadas del modelo base (no confirmadas para este checkpoint concreto).
- No se ha documentado soporte de visión, audio, modo thinking ni agentes multi-paso autónomos en la información disponible.

## Casos de uso

- Enrutamiento de consultas en asistentes: el modelo puede decidir si una pregunta del usuario requiere llamar a una API externa (clima, búsqueda, calculadora) o si puede responderse directamente, gracias al ajuste específico sobre la decisión de invocación.
- Agentes ligeros en el borde (edge): con 1,5B parámetros y 3,1 GB en safetensors, puede desplegarse en dispositivos con recursos limitados para tareas de clasificación de intención y selección de herramientas.
- Prototipado rápido de pipelines de function calling: sirve como banco de pruebas económico antes de escalar a modelos mayores, validando esquemas de herramientas y prompts.
- Automatización de soporte técnico de primer nivel: puede gestionar turnos conversacionales y derivar a herramientas de consulta de estado o base de conocimiento cuando detecta que la respuesta requiere datos externos.
- Filtrado y preprocesado en pipelines RAG: puede clasificar si una consulta necesita recuperación documental o puede contestarse con conocimiento paramétrico.
- Investigación sobre DPO y fusión de pesos: el checkpoint es útil para estudiar el efecto de DPO y model merging en modelos pequeños orientados a tool calling, comparándolo con el base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-5 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB; en 4 bits: alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo en fp16; en cuantización 4 bits cabe en GPUs con 4 GB o incluso en CPU.
- Cabe en GPU consumer: sí, ampliamente, en toda la gama RTX y en muchas iGPU con cuantización agresiva.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag presente), vLLM, llama.cpp/Ollama (requiere conversión a GGUF), TGI endpoints compatibles.
- Latencia y throughput: no disponibles; para un modelo de 1,5B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen2.5-1.5b-when2call-dpo-merged (este) | 1,54B | No disponible (base: 32K) | No disponible | Tool calling con DPO + merge |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Instrucciones generales |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Instrucciones generales |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Instrucciones generales |

La comparativa se basa en datos públicos de los modelos alternativos; no hay benchmarks de este checkpoint que permitan comparar rendimiento real. La ventaja diferencial declarada es la especialización en la decisión de invocación de herramientas, pero carece de validación publicada.

## Limitaciones y advertencias

- La model card es la plantilla automática de Hugging Face: no documenta sesgos, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial libre sin verificar la licencia del modelo base Qwen2.5 (Apache 2.0) y la del ajuste, que el autor no especifica.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, especialmente en razonamiento complejo y matemáticas.
- El ajuste "when2call" no está validado con benchmarks públicos; la mejora en tool calling es una inferencia del nombre, no un hecho confirmado.
- Idiomas no declarados: el comportamiento multilingüe puede degradarse respecto al base tras el ajuste fino y la fusión.
- Contexto efectivo no confirmado para este checkpoint; asumir el del base (32K) es una suposición.
- Adopción muy baja (91 descargas, 0 likes) y fecha de creación futura (2026-11-15), lo que sugiere un repositorio reciente o posiblemente de prueba; no recomendable para producción sin evaluación propia.
- Sin garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de Qwen2.5 (referencia del base): https://arxiv.org/abs/2412.15115
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
