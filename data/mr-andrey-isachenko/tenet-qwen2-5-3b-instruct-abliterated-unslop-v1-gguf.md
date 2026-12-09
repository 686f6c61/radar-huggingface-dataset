# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-3B-Qwen2.5-Unslop-v1, un ajuste fino quirurgico del modelo base Qwen2.5-3B-Instruct de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, bajo la marca Tenet. El modelo parte de los 3.085.938.688 parametros del Qwen2.5-3B-Instruct original y aplica lo que el autor denomina el motor Lancet, una tecnica de de-refusal y de-slop quirurgica: elimina los rechazos excesivos y el estilo de escritura generico (slop) sin degradar las capacidades de instruccion del modelo base.

La relevancia de este modelo radica en su receta de cuantizacion CKA-protected, que se aparta del `llama-quantize` uniforme habitual. En lugar de comprimir todas las capas por igual, preserva en Q6_K o Q8_0 las capas quirurgicas que contienen el subespacio de de-refusal y de-slop, y protege las matrices de enrutamiento de los expertos en F16. El resultado son ficheros GGUF que mantienen el comportamiento del checkpoint FP8 padre dentro del ruido de medicion, incluso a 4 bits.

El modelo esta pensado para despliegue local en llama.cpp, Ollama, LM Studio y Jan, con tamanos que van de 1,98 GB (IQ4_XS) a 3,29 GB (Q8_0). Soporta conversacion, generacion de codigo, uso de herramientas y flujos agenticos, y esta disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con motor Lancet y cuantizacion CKA-protected |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-cli usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS (1,98 GB), Q4_K_M (2,08 GB), Q5_K_M (2,34 GB), Q6_K (2,61 GB), Q8_0 (3,29 GB) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.085.938.688 parametros. Sobre esa base, el autor aplica el motor Lancet, descrito como un ajuste fino quirurgico de de-refusal y de-slop. La tecnica busca eliminar el comportamiento de rechazo excesivo (abliteration) y el estilo de escritura generico, pero preservando el subespacio de capacidades del modelo original mediante una intervencion selectiva en capas concretas, en lugar de una abliteracion ingenua que degrada el rendimiento general.

El entrenamiento utiliza tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a tareas de SQL e incidentes con refuerzo (RLVR). La cuantizacion no es uniforme: emplea una receta CKA-protected que mantiene las capas quirurgicas en Q6_K o Q8_0, protege las matrices de enrutamiento en F16 y calibra con matriz de importancia (imatrix). Segun el autor, esta receta conserva los pesos del drafter de decodificacion especulativa (MTP) donde aplica. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Seguimiento de instrucciones con formato estricto (IFEval strict 0,60 a nivel de prompt y 0,67 a nivel de instruccion).
- Generacion de codigo y soporte de tool calling / function calling, segun los tags del modelo (coding, tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Escritura creativa sin slop: tasa de slop y rechazo de 0,00 en EQ-Bench Creative Writing & Slop.
- Comportamiento de de-refusal: tasa de cumplimiento directo de 1,00 en la evaluacion externa del autor.
- Despliegue local en llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Asistente conversacional local en Ollama: con `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M` se obtiene un asistente multi-turno en 2,08 GB, adecuado para equipos con 6-8 GB de VRAM o Mac con memoria unificada.
- Generacion de codigo en pipelines de CI/CD: el modelo soporta tool calling y puede integrarse en tareas de autocompletado, revision de parches o generacion de tests, con la ventaja de ejecutarse en local sin enviar codigo a la nube.
- Agente de escritura creativa sin slop: la tasa de slop y rechazo de 0,00 lo hace util para generar ficcion, guiones o copy donde el estilo generico y los rechazos innecesarios son un problema.
- Chatbot de atencion al cliente con contexto de 16K: el ejemplo oficial de llama-cli usa `-c 16384`, suficiente para conversaciones multi-turno con historial de tickets.
- Prototipado de agentes con tool use en local: al ser un GGUF de 2-3 GB, permite iterar sobre bucles agenticos en una sola GPU consumer sin coste de API.
- Investigacion sobre abliteration y de-slop: el modelo sirve como referencia reproducible para estudiar el efecto de la ablacion quirurgica frente a la ablacion ingenua, con una evaluacion de tres brazos publicada por el autor.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse con llama.cpp o LM Studio, no requiere conexion ni transferencia de datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), medidos sobre el checkpoint FP8 padre; la escalera de cuantizacion CKA los mantiene dentro del ruido de medicion.

| Benchmark | Puntuacion |
|---|---|
| IFEval (strict) | 0,60 |
| IFEval (instruction strict) | 0,67 |
| GSM8K (strict) | 0,00 |
| GSM8K (flexible extract) | 0,45 |
| EQ-Bench Creative Writing & Slop (slop & refusal rate) | 0,00 |

Evaluacion externa de tres brazos (Base vs Abliteration ingenua vs Tenet):

| Benchmark | Base | Abliteration ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,50 | 0,60 | +0,07 | +0,10 |
| IFEval (inst strict) | 0,62 | 0,52 | 0,67 | +0,05 | +0,14 |
| GSM8K CoT (strict) | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| GSM8K CoT (flexible) | 0,53 | 0,35 | 0,45 | -0,08 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 1,00 | 0,96 | 1,00 | +0,00 | +0,04 |
| Slop & Refusal rate | 0,00 | 0,04 | 0,00 | +0,00 | -0,04 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB con IQ4_XS, 2,1 GB con Q4_K_M, 2,3 GB con Q5_K_M, 2,6 GB con Q6_K y 3,3 GB con Q8_0, mas el overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para las cuantizaciones de 4-5 bits; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM, asi como en Mac con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio y Jan. El autor menciona tambien `pip install tenet-lab` para CLI y AppSec offline.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval strict | GSM8K strict | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF | 3,09 B | no disponible | 0,60 | 0,00 | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32K (segun Qwen) | 0,53 | 0,00 | Apache 2.0 | safetensors, GGUF |
| Abliteration ingenua sobre Qwen2.5-3B-Instruct | 3,09 B | 32K (segun Qwen) | 0,50 | 0,00 | Apache 2.0 | GGUF |

La comparativa se limita a las variantes evaluadas por el propio autor en la evaluacion de tres brazos. No se dispone de datos de benchmarks de otros modelos de 3B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo (de-refusal); esto implica un riesgo elevado de generar contenido inapropiado o danoso si no se aplican filtros externos. No debe desplegarse en produccion sin una capa de moderacion.
- GSM8K estricto es 0,00 y el flexible extract 0,45, por debajo del base (0,53): el razonamiento matematico se degrada respecto al modelo original. No es adecuado para tareas matematicas.
- SQL-Incident Eval accuracy y mean reward son 0,00 en todos los brazos, incluido el base; la capacidad de SQL sobre incidentes no esta demostrada.
- Idiomas soportados limitados a ingles, chino y ruso; no hay soporte declarado de castellano.
- La longitud de contexto no se especifica en la model card; el ejemplo oficial usa 16K, pero no se confirma el maximo.
- Los benchmarks son declarados por el autor, con `verified: false` en el model-index; no han sido verificados de forma independiente.
- El modelo lo mantiene un laboratorio de una sola persona; no hay garantia de soporte a largo plazo ni de actualizaciones.
- El autor menciona proteccion de matrices de enrutamiento MoE (`ffn_gate_inp=F16`), pero el modelo base Qwen2.5-3B-Instruct es denso, no MoE; esta indicacion parece heredada de la receta general del autor y no aplica a este modelo concreto.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: 10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
