# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd bajo el paraguas de Xylolabs. Se trata de un finetune de tipo "abliterated" o "uncensored": el autor ha eliminado una direccion de rechazo por capa de los pesos del modelo base, de modo que el modelo deja de negarse a responder ante peticiones que el original rechazaria. El resultado se distribuye exclusivamente en cuantizaciones GGUF para su uso con llama.cpp y ecosistemas compatibles.

El modelo conserva la arquitectura y el tamano del Qwen3-4B original (4.022.468.096 parametros) y mantiene la licencia Apache 2.0. La intervencion es quirurgica: se elimina una direccion proyectada sobre la media de prompts inocuos en cada capa, con 57 canales de alta norma puestos a cero en las capas 7 a 30, mientras que los embeddings y la cabeza del modelo de lenguaje quedan intactos. Esto permite reducir la tasa de rechazo en HarmBench del 72,0 % al 2,0 % sin degradar la tasa de rechazo en Alpaca (0,0 % en ambos casos).

Su relevancia practica reside en que ofrece un modelo de 4B con contexto amplio, capacidad de razonamiento y tool calling, ejecutable en hardware de consumo, pero sin las capas de seguridad del original. Esto lo hace util para investigacion sobre alineamiento, generacion creativa sin restricciones y entornos controlados, y a la vez peligroso para despliegues en produccion sin moderacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), modificado por abliteration |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (mas importance matrix `.imatrix`) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esos pesos se aplica una tecnica de abliteration: se calcula una direccion de rechazo por capa (proyectada sobre la media de representaciones de prompts considerados inocuos) y se elimina de los pesos que escriben en el residual stream. En concreto, el autor indica que se ponen a cero 57 canales de alta norma en las capas 7 a 30, con una escala de 0,9 y un total de 48 tensores modificados. Los embeddings y la cabeza de lenguaje no se tocan.

No se ha realizado un reentrenamiento ni un ajuste con RLHF o DPO adicional sobre el modelo base: la intervencion es puramente de edicion de pesos. Esto implica que las capacidades cognitivas, el conocimiento y el estilo del Qwen3-4B original se conservan en gran medida, mientras que el comportamiento de rechazo se suprime. El autor publica ademas una importance matrix (`.imatrix`) generada para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen3-4B base.
- Razonamiento y matematicas a nivel de un modelo de 4B, con modo "thinking" del Qwen3 original (etiquetas think) segun la familia base.
- Generacion de codigo y soporte de tool calling / function calling, siempre que el template Jinja del modelo base se aplique correctamente (`--jinja` en llama.cpp).
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamano de 4B.
- Capacidades multilingues del modelo base, aunque la model card solo declara `en` como idioma soportado.
- Ausencia practica de rechazo ante peticiones sensibles (tasa de rechazo del 2,0 % en HarmBench-200).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como se comporta un modelo sin capas de rechazo, comparando respuestas con el Qwen3-4B original y midiendo diferencias de sesgo, toxicidad y utilidad en entornos de laboratorio.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas adultos o controvertidos, donde el modelo original se negaria a continuar; adecuado por su contexto de 8K y su bajo coste de inferencia.
- Analisis de contenido sensible en moderacion: usar el modelo como generador de ejemplos adversarios para entrenar o evaluar clasificadores de toxicidad, aprovechando su tendencia a producir contenido que otros modelos filtran.
- Asistente local en hardware de consumo: con la cuantizacion Q4_K_M (2,50 GB) se puede ejecutar en una GPU de 8 GB o incluso en CPU, ofreciendo conversacion multi-turno y tool calling sin dependencia de la nube.
- Prototipado de agentes con llama.cpp: integracion en pipelines locales mediante `llama-cli` o servidores compatibles con la API de OpenAI, usando el template Jinja para preservar el formato de herramientas del Qwen3 base.
- Red teaming y evaluacion de robustez: generar respuestas a prompts de HarmBench y comparar la tasa de rechazo (2,0 % frente al 72,0 % del original) para calibrar sistemas de defensa.
- Generacion de codigo en entornos aislados: uso en CI/CD o sandbox para tareas de autocompletado y refactorizacion, con la advertencia de que la ausencia de rechazo puede producir sugerencias inseguras si no se revisan.

## Benchmarks y rendimiento

La model card no incluye benchmarks de capacidad (MMLU, HumanEval, GSM8K). Solo publica metricas de rechazo y de fidelidad de cuantizacion.

Tasa de rechazo (BF16, thinking off, greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen/Qwen3-4B original (BF16) | 72,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 2,0 % | 0,0 % |

Fidelidad de cuantizacion frente a los pesos BF16 originales (chunks de 512 tokens):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,0031 | 97,72 % | 0,0032 | 97,66 % |
| Q6_K | 3,31 GB | 0,0077 | 96,24 % | 0,0082 | 96,37 % |
| Q5_K_M | 2,89 GB | 0,0153 | 94,92 % | 0,0147 | 94,89 % |
| Q4_K_M | 2,50 GB | 0,0439 | 91,44 % | 0,0426 | 91,25 % |
| IQ4_XS | 2,27 GB | 0,0590 | 90,31 % | 0,0537 | 91,15 % |
| Q3_K_M | 2,08 GB | 0,1490 | 84,68 % | 0,1488 | 84,48 % |
| Q2_K | 1,67 GB | 0,4120 | 75,53 % | 0,4604 | 72,87 % |

## Requisitos de hardware

- VRAM estimada: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; anadir KV cache segun contexto (a 8K con 4B suele suponer 1-2 GB adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones altas; A100/H100 no son necesarias pero permiten mayor throughput y contexto.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q4_K_M) hasta una RTX 4090 (Q8_0 con contexto largo).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI que acepten GGUF. vLLM y TGI no consumen GGUF directamente; requeririan convertir a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-GGUF | 4,02 B | no disponible (ejemplo 8K) | Apache 2.0 | GGUF | Abliterated, rechazo 2,0 % en HarmBench |
| Qwen/Qwen3-4B | 4,02 B | no disponible | Apache 2.0 | safetensors | Original, rechazo 72,0 % en HarmBench |
| Otros GGUF de Qwen3-4B | 4,02 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones sin modificacion de pesos |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento cognitivo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo suprime el comportamiento de seguridad del modelo original; puede producir contenido toxico, ilegal o danino sin filtro.
- Riesgo elevado de alucinacion, comun en modelos de 4B y no mitigado por la edicion de pesos.
- La model card solo declara soporte de ingles; el rendimiento en castellano no esta verificado y puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el despliegue en produccion exige moderacion externa.
- El contexto maximo no se especifica en la model card; el ejemplo de ejecucion usa 8192 tokens, pero no se confirma que sea el limite real del modelo base.
- Las cuantizaciones Q3_K_M y Q2_K muestran una divergencia notable (KL 0,1490 y 0,4120), por lo que no se recomiendan para tareas que requieran fidelidad al modelo original.
- No se han publicado evaluaciones de sesgo, toxicidad ni capacidad multilingue para esta version modificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/LICENSE
- Organizacion Xylolabs (referenciada en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
