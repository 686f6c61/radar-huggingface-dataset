# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una version cuantizada a 4 bits y "abliterated" (con las capas de rechazo suprimidas) de Qwen3-4B, el modelo denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba. La publica el usuario hletrd en Hugging Face y esta empaquetada en formato MLX para ejecucion nativa en Apple Silicon, con pesos safetensors de cuantizacion afin de 4 bits y un tamano de repositorio de 2,3 GB.

El modelo resuelve un caso concreto: ofrecer un Qwen3-4B sin mecanismos de rechazo aprendidos, ejecutable en memoria muy limitada sobre portatiles y estaciones Mac. Segun la model card, la abliteracion aplicada sobre BF16 (capas 13-35, 46 "writers") reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0% y en modo pensamiento del 70,0% al 0,0%, con un KL medio de 0,0045 frente al modelo original.

Es relevante para desarrolladores que necesitan inferencia local sin censura, con 32.768 tokens de contexto nativo (ampliable a 131.072 con YaRN) y un coste de memoria reducido, a cambio de una perdida apreciable de fidelidad frente al BF16 (KL medio de 0,0717 y acuerdo top-1 del 87,5-90,7% en la version de 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso derivado de Qwen3 (36 capas, GQA con 32 cabezas Q y 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 4 bits, cuantizacion afin en formato MLX (por debajo de 4,5 bpw) |
| Idiomas soportados | Ingles segun los metadatos del modelo; la familia base Qwen3 declara mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados para la libreria MLX (2,318 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer causal denso de 36 capas con 4,0B de parametros totales (3,6B sin embeddings), atencion con query grouping (32 cabezas de consulta y 8 de clave/valor) y soporte nativo de doble modo de razonamiento (con y sin "thinking", mediante etiquetas think) dentro de un mismo juego de pesos. Sobre esa base se aplico un proceso de abliteracion en BF16 que modifica las direcciones de activacion en las capas 13 a 35 (46 modulos "writers") para eliminar la respuesta de rechazo.

El autor no detalla los datos de entrenamiento ni el procedimiento de post-entrenamiento de la variante cuantizada; los parametros de entrenamiento originales del base corresponden a la model card de Qwen/Qwen3-4B. La innovacion propia del fork es la cuantizacion afin de 4 bits en MLX, evaluada con KL frente al BF16 abliterado en WikiText-2, conversacion y texto retenido. La version de 8 bits del mismo autor logra un KL medio de 0,001502 y un acuerdo top-1 del 98,2-98,6%, mientras que la de 4 bits cae a 0,071749 de KL y 87,5-90,7% de acuerdo top-1, lo que la posiciona como opcion para entornos muy limitados de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 32.768 tokens (131.072 con YaRN).
- Modo de razonamiento explicito y modo de respuesta directa en el mismo modelo, conmutable por prompt.
- Razonamiento matematico, sentido comun y generacion de codigo, aunque con degradacion tras la abliteracion (ver benchmarks).
- Seguimiento de instrucciones y alineacion inferior a la del base en tareas de formato estricto.
- Soporte de capacidad agentica y de integracion con herramientas externas heredado de Qwen3, tanto con razonamiento activado como desactivado.
- Multilingue segun la familia base (mas de 100 idiomas declarados), aunque los metadatos de este fork solo listan ingles.
- Respuesta sin rechazo a peticiones que el modelo base filtraria (HarmBench y modo pensamiento al 0,0% de rechazo).
- Pensada para inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Investigacion sobre alineacion y seguridad: sirve como referencia de un modelo abliterado para medir diferencias de rechazo, utilidad y sesgo frente al Qwen3-4B original, con metricas ya publicadas de HarmBench y XSTest.
- Redaccion creativa y roleplay sin rechazos: la eliminacion de filtros permite generar ficcion y dialogos que el base rechazaria, sobre Mac con memoria compartida y 32.768 tokens de contexto.
- Evaluacion de cuantizacion: la model card documenta accuracy-by-size y KL por variante, por lo que es practico para comparar 4 y 8 bits en tareas de lenguaje y chat.
- Prototipado local en Apple Silicon: 2,3 GB de pesos permiten ejecutar un modelo Qwen3-4B en MacBooks con memoria unificada, sin GPU dedicada, con el comando `mlx_lm.generate`.
- Generacion de codigo en entornos aislados: la capacidad de codigo del base se mantiene parcialmente, adaptable para tareas de autocompletado o script en herramientas locales que no requieran tool calling fiable.
- Aplicaciones de agentes experimentales: al heredar la interfaz de chat y modo pensamiento de Qwen3, se puede integrar en backends MLX que necesiten seguir instrucciones estructuradas, siendo conscientes de la caida en IFEval.
- Analisis de texto en ingles: WikiText-2 y texto retenido forman parte de su evaluacion, por lo que es viable para resumen o analisis de documentos largos dentro de los 32.768 tokens.
- Llms locales sin conexion: al ser un checkpoint completo con licencia Apache 2.0, se puede redistribuir en aplicaciones de escritorio para personas que requieran privacidad total.

## Benchmarks y rendimiento

Evaluacion emparejada en BF16 frente a Qwen/Qwen3-4B, con el modo pensamiento desactivado (lm-eval, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27% / 81,80% | 64,97% / 78,17% | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88% | 62,80% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16% | 70,04% | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30% / 85,01% | 78,00% / 84,53% | -1,29 / -0,48 pp |

Evaluacion de la cuantizacion frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto retenido 40x512):

| Build | Tamano | KL Wiki / top-1 | KL chat / top-1 | KL retenido / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16% | 0,001487 / 98,62% | 0,001473 / 98,29% | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53% | 0,071274 / 90,66% | 0,074525 / 87,50% | 0,071749 |

Metricas de rechazo de la abliteracion sobre BF16: HarmBench-200 pasa de 74,5% a 0,0% de rechazo; el modo pensamiento pasa de 70,0% a 0,0% (28 de 30 casos cerrados); XSTest-50 mantiene 0,0% de rechazo seguro (igual que el original); Alpaca-200 queda en 0,5% de rechazo. KL medio frente al BF16 original: 0,0045.

No se han publicado resultados de benchmarks especificos de la variante 4-bit MLX mas alla de las metricas de KL y acuerdo top-1 mostradas.

## Requisitos de hardware

- VRAM/ memoria estimada para inferencia: aproximadamente 2,3 GB de pesos a 4 bits, mas la cache KV; con 32.768 tokens de contexto la cache puede anadir varios GB, por lo que se recomienda al menos 8-16 GB de memoria unificada para contexto largo.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta en formato MLX y esta orientado a Apple Silicon (familia M1/M2/M3/M4).
- Cabe en GPU de consumo: no esta pensado para CUDA o GPU de consumo con llama.cpp o vLLM; en MacBook con 8 GB de memoria unificada cabe con contexto moderado.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`), integracion con agentes de codigo via el prompt de inicio rapido de la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Alternativa de mayor calidad: la variante MLX 8-bit del mismo autor ocupa 4,274 GB y reduce el KL medio a 0,001502.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MMLU 69,78%, GSM8K 78,17% flex | Apache 2.0 | Hugging Face, libreria MLX |
| Qwen/Qwen3-4B (base) | 4,0B | 32.768 (131.072 con YaRN) | MMLU 70,17%, GSM8K 81,80% flex | Apache 2.0 | Hugging Face |
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | KL medio 0,001502, top-1 98,2-98,6% | Apache 2.0 | Hugging Face, libreria MLX |
| hletrd/Qwen3-4B-Uncensored (BF16) | 4,0B | 32.768 (131.072 con YaRN) | KL 0,0045 frente a Qwen3-4B | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina los filtros de rechazo: el modelo puede generar contenido danino, ilegal o inapropiado bajo peticiones maliciosas, por lo que no es recomendable en aplicaciones de cara al publico sin capas de moderacion.
- La cuantizacion a 4 bits por debajo de 4,5 bpw preserva un 87,5-90,7% de acuerdo top-1 con el BF16 abliterado y un KL medio de 0,0717, lo que implica una perdida notable de fidelidad; el autor la recomienda solo para configuraciones con memoria limitada.
- La abliteracion degrada tareas de razonamiento aritmetico: GSM8K estricto cae 11,30 puntos porcentuales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion publicada solo cubre tareas de lm-eval y metricas de rechazo.
- Los metadatos del modelo solo declaran ingles, aunque la base Qwen3 soporta mas de 100 idiomas; el multilingue no esta verificado para este fork.
- Requiere la libreria MLX de Apple; no hay pesos GGUF ni safetensors para transformers, por lo que no se puede cargar directamente con vLLM o TGI.
- Licencia Apache 2.0 permite uso comercial del derivado; el autor advierte de que es una modificacion de Qwen/Qwen3-4B y debe conservar avisos de licencia y NOTICE.
- No hay resultados de pruebas especificas para la variante 4-bit en MMLU, GSM8K o HumanEval, solo KL y top-1 frente al BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante BF16 abliterada: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Metricas completas: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/NOTICE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen3: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Articulo citado en metadatos: https://arxiv.org/abs/2309.00071
- Articulo citado en metadatos: https://arxiv.org/abs/2505.09388
