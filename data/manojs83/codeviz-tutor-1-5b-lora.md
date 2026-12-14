# manojs83/codeviz-tutor-1.5b-lora

## Resumen

codeviz-tutor-1.5b-lora es un adaptador LoRA publicado por el usuario manojs83 sobre el modelo base unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit. Se distribuye como un repositorio PEFT de aproximadamente 0,2 GB, lo que corresponde exclusivamente a los pesos del adaptador y no al modelo completo. El nombre sugiere un ajuste orientado a tareas de tutoria o explicacion de visualizacion de codigo, aunque la model card no documenta el proposito concreto ni el conjunto de datos empleado.

El modelo hereda la arquitectura del Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parametros y una ventana de contexto de 32.768 tokens, segun la documentacion publica del modelo base. El adaptador se entrena mediante SFT con las librerias TRL y Unsloth, y se publica en formato safetensors compatible con PEFT.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Se trata de un artefacto experimental sin descargas ni interacciones, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador se publica en safetensors (precision no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base emplea atencion con GQA (grouped query attention) y fue entrenado originalmente por Alibaba con un corpus centrado en codigo y texto multilingue. La version referenciada por el autor esta cuantizada en 4 bits mediante bitsandbytes.

El entrenamiento del adaptador se realizo con SFT (supervised fine-tuning) usando TRL y Unsloth, segun las etiquetas del repositorio. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni los hiperparametros utilizados. La model card mantiene la plantilla generica de Hugging Face con la mayoria de campos marcados como "More Information Needed". La unica referencia tecnica explicita es la cita al paper de Lacoste et al. (2019) sobre calculo de emisiones, incluida en la plantilla por defecto.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generacion y explicacion de codigo en multiples lenguajes de programacion, gracias al entrenamiento original del modelo base en corpus de codigo.
- Razonamiento matematico basico y resolucion de problemas de programacion de complejidad baja o media.
- Soporte de conversaciones multi-turno dentro de la ventana de contexto del modelo base (32.768 tokens).
- Posible especializacion en tutoria o explicacion de visualizacion de codigo, segun sugiere el nombre del adaptador, aunque no esta documentada.
- Soporte de tool calling y function calling: no confirmado para este adaptador; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero el ajuste puede haber alterado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero el adaptador no especifica cuales conserva.

## Casos de uso

- Asistente educativo de programacion: el adaptador puede emplearse para explicar fragmentos de codigo paso a paso en un entorno de aprendizaje, aprovechando el entrenamiento del modelo base en codigo y la posible especializacion en tutoria.
- Generacion de documentacion tecnica: dado un bloque de codigo, el modelo puede producir comentarios y descripciones de funciones, util para mantener documentacion actualizada en repositorios pequenos.
- Revisión de codigo en entornos de desarrollo integrado: con 1.500 millones de parametros cabe en GPU de consumo, lo que permite desplegarlo localmente como asistente de revision en el editor.
- Prototipado rapido de chatbots tecnicos: su tamano reducido facilita iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Explicacion de visualizaciones de datos: si el ajuste se orienta a codeviz, podria ayudar a interpretar graficos generados con librerias como Matplotlib o Plotly a partir del codigo que los produce.
- Filtrado y clasificacion de fragmentos de codigo: el modelo puede etiquetar o resumir snippets en pipelines de procesamiento por lotes, con coste computacional bajo.
- Educacion en entornos con recursos limitados: al ejecutarse en una unica GPU de consumo o incluso en CPU con cuantizacion, es viable en aulas o laboratorios sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1 GB de pesos; el adaptador anade una cantidad marginal. En fp16 el modelo completo requiere unos 3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizacion 4 bits (GTX 1650, RTX 3050, RTX 4060). Para fp16 se recomienda RTX 3060 o superior. Para despliegue con mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp con cuantizacion GGUF.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (previa fusion del adaptador con el modelo base), llama.cpp u Ollama tras convertir a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| codeviz-tutor-1.5b-lora (este) | 1.500 M (base) + LoRA | 32.768 tokens (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-1.3B-Instruct | 1.300 M | 16.384 tokens | DeepSeek License | Hugging Face |
| StarCoder2-3B | 3.000 M | 16.384 tokens | BigCode OpenRAIL-M | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para el adaptador. Frente al modelo base, el adaptador anade una especializacion no documentada y pierde la trazabilidad de la licencia original.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluacion, por lo que no es posible estimar sesgos especificos.
- Riesgo de alucinacion inherente a los modelos de 1.500 millones de parametros, especialmente en tareas de razonamiento complejo o codebases extensas.
- La licencia no esta declarada; el modelo base Qwen2.5-Coder se distribuye bajo Apache 2.0, pero el autor del adaptador no confirma la licencia del artefacto derivado. Verificar antes de uso comercial.
- El adaptador puede haber degradado capacidades del modelo base, como el tool calling o el multilingue, al no documentarse el proceso de ajuste.
- Sin descargas ni interacciones en Hugging Face, no hay evidencia de la comunidad sobre su calidad o estabilidad.
- El repositorio solo contiene los pesos del adaptador; es necesario descargar el modelo base por separado y cargarlo con PEFT.
- La cuantizacion bnb-4bit del modelo base puede introducir perdida de precision adicional respecto al modelo original en fp16.
- No se especifican los idiomas soportados tras el ajuste; el rendimiento en castellano no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manojs83/codeviz-tutor-1.5b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Modelo original Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
