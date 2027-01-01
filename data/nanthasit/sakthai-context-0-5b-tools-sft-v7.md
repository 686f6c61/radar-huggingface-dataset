# Nanthasit/sakthai-context-0.5b-tools-sft-v7

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v7 es un adaptador LoRA (r16, rsLoRA) entrenado mediante SFT con TRL sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla Nanthasit (House of Sak) y está especializado en tool calling y function calling para agentes, en inglés y con licencia Apache 2.0. El problema que aborda es el de dotar a un modelo de 0,5B parámetros de una fiabilidad razonable en la selección de herramientas y la generación de argumentos, algo que el modelo base no ofrece de forma consistente.

El adaptador se entrenó con QLoRA sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con 8.744 pares de entrenamiento y 494 de evaluación, en una Tesla T4 de Google Colab (fp16, batch 2x8, secuencia 1.536, 3 épocas, LR 0,0002). El autor lo marca explícitamente como obsoleto y superado por sakthai-context-0.5b-tools-sft-v8, aunque sigue publicado y disponible para su descarga.

Su relevancia práctica está en el segmento edge: un adaptador de 0,5B que puede ejecutarse en entornos con menos de 1 GB de VRAM, con métricas declaradas de 84,2 % en selección de herramientas y 30,7 % en coincidencia estricta de argumentos sobre su propio banco de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), adaptador LoRA con rsLoRA sobre el modelo base |
| Parametros totales | Aproximadamente 0,5B en el modelo base (tamaño del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en el entrenamiento se usó una secuencia de 1.536 tokens; el contexto nativo del modelo base no se detalla en la ficha) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; cuantizaciones del modelo fusionado no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | peft (safetensors) con config del adaptador, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con rsLoRA aplicado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El ajuste se realizó con QLoRA mediante TRL y la librería PEFT, manteniendo los pesos del modelo base congelados y entrenando únicamente las matrices de baja precisión del adaptador. Se utilizó la plantilla de chat del modelo base y una secuencia máxima de 1.536 tokens.

El entrenamiento se ejecutó en una Tesla T4 de Google Colab en fp16, con batch efectivo de 2x8, 3 épocas, learning rate de 0,0002 y un sobremuestreo de llamadas paralelas con factor x3. El dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 consta de 8.744 pares de entrenamiento y 494 de evaluación, en inglés y verificado contra fugas (leak-checked). La duración del entrenamiento fue de 4.478,4 segundos, sin eventos NaN, y la mejor precisión de token en evaluación fue del 87,34 % en el checkpoint 702. No se menciona el uso de RLHF ni DPO en la información disponible. El adaptador incluye además el tokenizador, la plantilla de chat y los ficheros train_log.json y v7_t4_fp16_eval.json.

## Capacidades

- Generación de texto en inglés orientada a conversaciones multiturno.
- Tool calling y function calling: selección de herramientas a partir de un conjunto de definiciones y generación de argumentos.
- Uso en agentes con razonamiento de varios pasos, orientado a la invocación de herramientas.
- Manejo de llamadas paralelas (el entrenamiento aplica un sobremuestreo x3 de llamadas paralelas).
- Evaluado específicamente en selección de herramientas con conjuntos en los que las herramientas no aparecen en el conjunto de entrenamiento (held-out tools, n=41).
- Capacidades multilingües: limitado a inglés según la ficha del modelo.
- Capacidades especiales: no se declaran modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Selección de herramientas en agentes de bajo coste: el adaptador permite enrutar una consulta del usuario hacia una de varias herramientas disponibles en un entorno con menos de 1 GB de memoria, lo que encaja en despliegues edge o embebidos.
- Asistentes de línea de comandos en terminal: el modelo puede decidir qué comando o función ejecutar y qué parámetros pasarle en un flujo de automatización local, con el ventajoso coste de un modelo de 0,5B.
- Clasificación y enrutamiento de funciones en backends con restricciones: para flujos donde la selección de herramienta importa más que los argumentos exactos, los valores declarados de selección (84,2 %) y held-out (82,9 %) son la referencia útil.
- Prototipado rápido de agentes: permite iterar sobre esquemas de herramientas y prompts sin necesidad de GPU de gama alta, usando una Tesla T4 o una GPU de consumo antigua.
- Generación de llamadas paralelas en pipelines de automatización: el sobremuestreo de llamadas paralelas durante el entrenamiento hace al adaptador adecuado para consultar varias APIs en una sola pasada.
- Investigación sobre destilación de capacidades de tool calling: útil para experimentos académicos que requieren comparar un adaptador de 0,5B con alternativas mayores sin presupuesto de cálculo.
- Base para fusionar en el modelo completo y servir con GGUF: al tratarse de un adaptador PEFT, puede fusionarse con Qwen2.5-0.5B-Instruct y cuantizarse para despliegue en CPU, como hace el autor con sus variantes merged.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero) sobre SakThai Bench v2 (multiset-selection-v2) y datos comparativos de la propia familia publicados en la model card:

| Metrica | Valor |
|---|---|
| Overall Selection | 84,2 % |
| Overall Strict / Args | 30,7 % |
| Partial Arguments | 41,2 % |
| Held-Out Tools (n=41) | 82,9 % |

Comparación con otros modelos de la familia (datos del autor):

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |
| 0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |
| 0.5b-tools-sft-v10 | 0,5B | Adaptador | 44,4 % | 83,6 % | 31,0 % |
| 0.5b-merged-v9 | 0,5B | Pesos completos | 44,2 % | 83,8 % | 30,7 % |
| 0.5b-tools-sft-v7 (este) | 0,5B | Adaptador | No declarado | 84,2 % | 30,7 % |

No se han publicado resultados de BFCL u otros benchmarks externos para esta versión concreta en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado, según el autor, funciona en aproximadamente 1 GB; el adaptador LoRA añade una sobrecarga mínima sobre el modelo base de 0,5B.
- GPU recomendadas: Tesla T4 (usada por el autor para el entrenamiento y la evaluación) o superior; una RTX 3060 o RTX 4090 lo ejecuta sobradamente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU con cuantización.
- Opciones de despliegue: PEFT directamente sobre Hugging Face Transformers; fusionado con el modelo base y servido con vLLM, TGI, llama.cpp o Ollama mediante GGUF (el autor publica variantes merged con GGUF de la familia).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Notas |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v7 | 0,5B | No disponible | Apache 2.0 | Adaptador LoRA | Obsoleto; superado por v8 |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | No disponible | Apache 2.0 | Adaptador LoRA | Recomendado por el autor; 47,6 % BFCL v3 AST, 84,4 % selection, 32,0 % strict |
| sakthai-context-0.5b-merged-v8 | 0,5B | No disponible | Apache 2.0 | Pesos completos | Fusión de v8; ~1 GB, 47,6 % BFCL v3 AST |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Apache 2.0 | Pesos completos | Modelo base; sin ajuste específico para tool calling según la información disponible |

## Limitaciones y advertencias

- El autor marca este adaptador como obsoleto y recomienda usar sakthai-context-0.5b-tools-sft-v8; v10 fue rechazado en el nivel de 0,5B, por lo que no debe tomarse como referencia.
- La coincidencia estricta de argumentos es baja (30,7 %), lo que indica que la generación de parámetros exactos es un punto débil claro del modelo; la selección de herramientas es considerablemente mejor que la generación de argumentos.
- Modelo en inglés únicamente; no hay soporte multilingüe declarado.
- Las métricas son declaradas por el autor y no verificadas (verified: false en el model-index); no hay resultados de BFCL publicados para esta versión concreta.
- Se trata de un adaptador PEFT: requiere Qwen/Qwen2.5-0.5B-Instruct para su uso y no puede desplegarse de forma autónoma sin fusionar o cargar el modelo base.
- Riesgo de alucinación en la generación de argumentos y en la selección de herramientas fuera del dominio de entrenamiento, dado el tamaño reducido del modelo (0,5B) y el carácter experimental del artefacto.
- El repositorio tiene un tamaño de 0,0 GB según la ficha de Hugging Face, lo que sugiere un contenido mínimo; verificar los ficheros disponibles antes de usarlo en producción.
- Licencia Apache 2.0: uso comercial permitido, pero al derivar del modelo base conviene revisar también la licencia y las condiciones de Qwen2.5-0.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante recomendada (adaptador v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Variante fusionada recomendada (0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
