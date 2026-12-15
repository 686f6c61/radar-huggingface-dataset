# alphaedge-ai/gemma-3-270m-it-tgl-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-tgl-32768` es una version podada (trimmed) del modelo instructivo `google/gemma-3-270m-it` de Google, optimizada para el idioma tagalo (codigo ISO `tl`). El autor, `alphaedge-ai`, aplica la tecnica de reduccion de vocabulario conocida como trimming para recortar el vocabulario original de 262.144 tokens a 32.768, lo que reduce el numero de parametros del modelo de 268.098.176 a 121.297.536 (un 54,76% menos) y el peso del repositorio a unos 0,2 GB.

El objetivo es obtener un modelo conversacional muy ligero, con una huella de memoria mucho menor, que mantenga un comportamiento similar al original para el tagalo a costa de degradar el rendimiento en otros idiomas cuyos tokens han sido eliminados del vocabulario. Es relevante para despliegues en entornos con recursos muy limitados (edge, movil, CPU) donde se necesite generacion de texto en tagalo y no se requiera cobertura multilingue amplia.

La arquitectura subyacente es la de Gemma 3 en su variante de texto (`gemma3_text`), un transformer decoder-only de 270M de parametros en su version original, con pesos en formato `safetensors` y soporte para `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 (modelo podado); 268.098.176 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en `torch_dtype="auto"` |
| Idiomas soportados | Tagalo (`tl`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Tamano de vocabulario | 32.768 tokens (original: 262.144; reduccion del 87,50%) |
| Modelo base | google/gemma-3-270m-it |
| Metodo de compresion | Trimming de vocabulario |
| Dataset de minado | lbourdois/fineweb-2-trimming (110.351 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a generacion de texto e instrucciones. No se ha reentrenado el modelo desde cero: la adaptacion consiste en un proceso de trimming que identifica los tokens del vocabulario original menos relevantes para el tagalo, usando 110.351 textos del dataset `lbourdois/fineweb-2-trimming` para el minado, y elimina esas entradas del vocabulario y de las matrices de embedding y de proyeccion de salida. Esto reduce el numero de parametros en un 54,76% y el vocabulario en un 87,50%.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original, ni si se aplicaron tecnicas de RLHF o DPO en la version instructiva. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El ajuste conversacional proviene del modelo base instructivo, y el modelo podado conserva la plantilla de chat (`apply_chat_template`) para uso conversacional.

## Capacidades

- Generacion de texto conversacional en tagalo mediante plantilla de chat (`apply_chat_template`).
- Instrucciones de un solo turno y multi-turno basicas, heredadas del modelo instructivo original.
- Generacion de texto autoregresiva con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`).
- Compatibilidad con text-generation-inference y endpoints compatibles (segun los tags del Hub).
- Capacidad multilingue muy limitada: al eliminar tokens no usados en tagalo, el rendimiento en otros idiomas se degrada significativamente.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de texto en tagalo en dispositivos con recursos muy limitados: con 121M de parametros y un repositorio de 0,2 GB, el modelo puede ejecutarse en CPU o en GPU de gama baja para tareas de generacion de texto y respuestas conversacionales sencillas en tagalo.
- Asistentes conversacionales locales en tagalo: el modelo conserva la plantilla de chat del modelo instructivo, por lo que puede integrarse en aplicaciones de chat offline para usuarios filipinos sin depender de la nube.
- Prototipado rapido de pipelines de NLP en tagalo: su bajo coste de carga y ejecucion permite iterar sobre prompts y plantillas de chat en entornos de desarrollo con poca VRAM.
- Clasificacion y etiquetado de texto en tagalo mediante generacion condicionada: se puede usar para tareas de resumen corto, reescritura o extraccion simple de informacion en tagalo.
- Educacion e investigacion sobre tecnicas de trimming: el modelo sirve como caso de estudio reproducible de reduccion de vocabulario y su impacto en el rendimiento, con el dataset de minado y el blog de referencia disponibles.
- Despliegue en entornos edge o moviles: el tamano reducido del vocabulario y de los embeddings facilita la integracion en aplicaciones con restricciones de memoria, siempre que el dominio linguistico sea exclusivamente tagalo.
- Filtrado o preprocesado de texto en tagalo en pipelines de datos: el modelo puede generar etiquetas o transformaciones simples sobre corpus en tagalo antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" para tagalo, sin cifras concretas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 121M de parametros en `safetensors` (aproximadamente 0,2 GB en el repositorio), la inferencia en precision completa o media requiere del orden de 0,5-1 GB de memoria, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (121M de parametros).
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito para llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tgl-32768 | 121.297.536 | 32.768 | no disponible | Tagalo (`tl`) | Gemma Terms of Use | Version podada del base, 54,76% menos parametros |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | Multilingue (segun modelo base) | Gemma Terms of Use | Modelo original instructivo |
| Otros modelos de ~100-300M | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de benchmarks ni de otros modelos de la misma categoria para contrastar.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del tagalo se degrada de forma significativa porque los tokens no usados en tagalo fueron eliminados del vocabulario.
- Riesgo de alucinacion propio de un modelo de 121M de parametros y de la familia Gemma 3 pequena; no se han publicado evaluaciones que lo cuantifiquen.
- No se documentan sesgos conocidos especificos del modelo podado; hereda los del modelo base `google/gemma-3-270m-it`.
- La licencia es la Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que establece dicho acuerdo; el modelo no esta afiliado ni respaldado por Google.
- El sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la longitud de contexto; no se debe asumir una ventana de contexto de 32.768 tokens.
- No se documenta soporte para tool calling, agentes, vision ni modo de razonamiento, por lo que no es adecuado para flujos agenticos complejos.
- El modelo tiene un numero de descargas muy bajo (58) y cero likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se han publicado resultados de benchmarks que permitan verificar la afirmacion de que el rendimiento en tagalo es similar al del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tgl-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
