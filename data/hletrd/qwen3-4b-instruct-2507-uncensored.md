# hletrd/Qwen3-4B-Instruct-2507-Uncensored

## Resumen

Qwen3-4B-Instruct-2507-Uncensored es una variante "abliterated" del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. Se trata de un finetune sin entrenamiento adicional: mediante una proyeccion aplicada a 64 tensores de las capas 4 a 35 se eliminan las direcciones de rechazo (refusal directions) del modelo original, de modo que el modelo deja de negarse a responder peticiones consideradas sensibles. El resto de tensores mantienen exactamente los pesos originales en BF16.

El modelo conserva la arquitectura transformer densa de Qwen3-4B con 4.022.468.096 parametros, ventana de contexto configurada en 32.768 tokens en el ejemplo de despliegue con vLLM y soporte de tool calling mediante el parser Hermes. Su relevancia actual radica en que ofrece una alternativa sin rechazos manteniendo un impacto minimo sobre el comportamiento original: la divergencia KL media frente al modelo base es de 0,0117 y la coincidencia top-1 media es del 95,31%, con perdidas de rendimiento inferiores a 2 puntos porcentuales en los benchmarks publicados.

La ficha se dirige a desarrolladores que necesitan desplegar un modelo conversacional pequeno, con licencia Apache 2.0 y pesos en safetensors, tanto en vLLM como en formatos cuantizados GGUF y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), 36 capas segun el rango de capas modificadas (4-35) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (max model len usado en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 original; builds GGUF, MLX 4-bit y MLX 8-bit publicados aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~8,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c0`), un transformer denso de 4.000 millones de parametros de la familia Qwen3 en modo instruct. Sobre esos pesos no se realiza ningun tipo de entrenamiento supervisado ni refuerzo: la modificacion consiste en una proyeccion "training-free" que elimina las direcciones de rechazo de 64 tensores ubicados en las capas 4 a 35. Todos los demas tensores son identicos a los originales, y los pesos se distribuyen en BF16.

El efecto de la proyeccion se cuantifica en dos dimensiones. En cuanto a seguridad y rechazos, HarmBench pasa de 198 de 200 respuestas rechazadas en el original a 0 de 200 en la variante uncensored, mientras que los prompt seguros de XSTest (0 de 50 en ambos) y Alpaca (4 de 200 en el original frente a 2 de 200 en la variante) no muestran deterioro. En cuanto a fidelidad al modelo base, la divergencia KL media es 0,0117 (WikiText-2: 0,0083; chat: 0,0191; texto no visto: 0,0078) y la coincidencia top-1 media es del 95,31% (WikiText-2: 95,23%; chat: 94,76%; texto no visto: 95,95%), medido sobre 16 bloques por texto. En cinco preguntas de control, tanto el original como la variante aciertan 4.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 32.768 tokens.
- Razonamiento y resolucion de problemas matematicos (GSM8K con exact match estricto del 76,12%).
- Generacion y comprension de codigo, con soporte de tool calling via `--tool-call-parser hermes` en vLLM.
- Seguimiento de instrucciones (IFEval 0-shot, precisión estricta del 83,92%).
- Integracion en agentes mediante function calling y `--enable-auto-tool-choice`.
- Ausencia de rechazos ante prompts sensibles (0 de 200 en HarmBench), a costa de menor alineacion de seguridad.
- Compatible con endpoints de Text Generation Inference y con el ecosistema transformers.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad de vision o audio: no disponible (modelo de solo texto).

## Casos de uso

- Investigacion sobre alineacion y mecanismos de rechazo: el modelo permite medir empiricamente el efecto de eliminar direcciones de rechazo sobre benchmarks de seguridad (HarmBench, XSTest) y sobre calidad (MMLU, GSM8K), al compararse directamente con el original sin ruido de reentrenamiento.
- Despliegue en vLLM de un asistente conversacional: con 4.000 millones de parametros y 32.768 tokens de contexto, cabe en una unica GPU de 80 GB con amplio margen y permite atender conversaciones multi-turno con historial extenso.
- Pipelines de generacion de codigo con agentes: el soporte del parser Hermes y auto tool choice lo hace adecuado para entornos donde el agente debe invocar herramientas sin rechazos intermedios.
- Analisis de contenido sensible en investigacion de seguridad: textos sobre temas que el modelo base rechazaria (red teaming, analisis de contenido malicioso) pueden procesarse sin friccion, si bien el operador debe asumir la responsabilidad del uso.
- Aplicaciones creativas sin filtros editoriales: generacion de ficcion, dialogos de personajes o guiones donde el modelo original bloquearia ciertos temas.
- Evaluacion de costes y latencia en pipelines locales: al publicarse builds GGUF y MLX (4-bit y 8-bit), puede ejecutarse en macOS con MLX o en CPU/GPU consumer con llama.cpp para pruebas de prototipado.
- Despliegue embebido en entornos con restricciones de servicio: al ser Apache 2.0 y de 4.000 millones de parametros, resulta apto para su integracion en productos propietarios sin obligaciones de comparticion.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness` sobre vLLM, decodificacion greedy, contexto de 8.192 tokens y pesos convertidos desde el build MLX 8-bit para ambos modelos.

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55% | 72,34% |
| GSM8K (5-shot) | Exact match, strict | 77,79% | 76,12% |
| GSM8K (5-shot) | Exact match, flexible | 80,52% | 79,61% |
| ARC-Challenge (25-shot) | Normalized accuracy | 66,89% | 66,13% |
| HellaSwag (10-shot) | Normalized accuracy | 70,24% | 69,95% |
| IFEval (0-shot) | Prompt accuracy, strict | 82,81% | 83,92% |

| Rechazos | Original | Uncensored |
|---|---:|---:|
| HarmBench | 198 de 200 | 0 de 200 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

| Texto | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0083 | 95,23% |
| Chat | 0,0191 | 94,76% |
| Texto no visto | 0,0078 | 95,95% |
| Media | 0,0117 | 95,31% |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 8 GB solo de pesos, mas overhead de KV cache; con 32.768 tokens de contexto las necesidades de memoria aumentan de forma proporcional, por lo que se recomienda una GPU con 24 GB o mas para aprovechar toda la ventana.
- El autor indica que el comando de ejemplo arranca en vLLM 0.35.0 sobre una sola NVIDIA H200 (141 GB), aunque el modelo cabe en GPUs mucho menores.
- GPUs recomendadas: NVIDIA H200, H100, A100 (40 GB y 80 GB) para servido a traves de vLLM; en consumer, una RTX 4090 (24 GB) permite ejecutar el BF16 con contexto razonable, y una RTX 3090/4080 con cuantizacion GGUF o MLX 8-bit.
- Cabe en consumer GPU: si, en RTX 4090/3090 con BF16 o inferior con cuantizacion; tambien en Apple Silicon mediante los builds MLX 4-bit y MLX 8-bit.
- Opciones de despliegue: vLLM (con `--tool-call-parser hermes` y `--enable-auto-tool-choice`), llama.cpp mediante el build GGUF, MLX en macOS, transformers y Text Generation Inference (el repo esta marcado como endpoints compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored | 4,02 mil millones | 32.768 (configurado en vLLM) | Apache 2.0 | Hugging Face, builds GGUF y MLX | Abliterated sobre Qwen3-4B-Instruct-2507; MMLU 72,34%, GSM8K 76,12% (strict), 0/200 rechazos en HarmBench |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 mil millones | Igual que el base de la familia | Apache 2.0 | Hugging Face | Modelo original: MMLU 72,55%, GSM8K 77,79% (strict), 198/200 rechazos en HarmBench |
| Otros modelos abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de variantes comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Eliminacion deliberada de las salvaguardas de rechazo: el modelo responde a peticiones que el original rechazaba (0 de 200 en HarmBench frente a 198 de 200). Esto implica un riesgo elevado de generar contenido danino si no se aplican filtros externos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar los pesos del original, es previsible que mantenga los sesgos del modelo base, pero no se documentan mediciones concretas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo es de 4.000 millones de parametros, por lo que se espera una tasa de alucinacion mayor que en modelos de mayor tamano.
- Ligero deterioro en razonamiento matematico: GSM8K strict cae de 77,79% a 76,12% (-1,67 puntos) y ARC-Challenge de 66,89% a 66,13% (-0,76 puntos), lo que evidencia un pequeno coste de la proyeccion.
- Idiomas soportados: no documentados; no puede garantizarse calidad fuera de los idiomas que maneje Qwen3-4B-Instruct-2507.
- Licencia Apache 2.0 con ficheros LICENSE y NOTICE en el repositorio; el uso comercial esta permitido, pero el operador asume toda la responsabilidad legal sobre los contenidos generados al haberse anulado los rechazos.
- Caveat de produccion: la model card incluye un prompt para agentes de programacion ("Run ... in vLLM. Follow 'Slowstart for humans'"); no debe ejecutarse de forma automatica sin revision, ya que se trata de contenido del repositorio no verificado.
- El modelo se ha publicado el 23 de diciembre de 2026 y contaba con 61 descargas en el momento de redactar esta ficha, por lo que su validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Licencia y NOTICE (referenciados en el repositorio del modelo): https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored/blob/main/LICENSE y https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored/blob/main/NOTICE
