# Nanthasit/sakthai-context-1.5b-tools-sft-v4

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v4 es un adaptador LoRA (PEFT) entrenado mediante QLoRA en 4 bits (NF4, r=16) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla Nanthasit (House of Sak) y está orientado específicamente a tool calling en inglés, con el objetivo de mejorar la selección y generación de llamadas a funciones en un modelo pequeño de 1.5B parámetros.

El adaptador se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 con configuración "zero-leak" (sin filtración de datos de evaluación), en una única GPU T4 de Kaggle, con precisión fp16, batch 1x16, secuencia de 1024 tokens, 3 épocas y un sobremuestreo x3 de llamadas paralelas. El autor documenta explícitamente que esta versión está deprecada y sustituida por sakthai-context-1.5b-tools-sft-v7.

Su relevancia radica en que demuestra que un adaptador de bajo rango sobre un modelo de 1.5B puede alcanzar un 90,12 % de selección en BFCL v3 Non-Live, aunque con un AST de solo 61,31 %, lo que ilustra la brecha entre elegir la función correcta y generar argumentos correctos en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA/QLoRA (PEFT, r=16, NF4) |
| Parametros totales | 1.5B (modelo base); adaptador LoRA de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (entrenamiento con seq 1024; contexto nativo de Qwen2.5-1.5B-Instruct no declarado aquí) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantización 4-bit NF4) sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. El entrenamiento se realizó con TRL (SFT) en una única GPU T4 de Kaggle, en fp16, con batch efectivo 1x16, longitud de secuencia 1024, tasa de aprendizaje 2e-4 y 3 épocas, además de un sobremuestreo x3 de ejemplos con llamadas paralelas a herramientas.

El autor reporta 729 pasos de entrenamiento en 4 horas y 3 minutos, con train_loss de 0,774, precisión de tokens en evaluación de 0,881, 0 valores NaN y 0 fugas de datos. La hipótesis comparada (3 épocas + paralelo x3 frente a la versión 1.5b-v3) resultó en un empate técnico: selección 90,0 frente a 90,2, strict 31,3 frente a 31,7, held-out 87,8 frente a 85,4 y BFCL 90,1/61,3 frente a 90,9/61,4. El autor concluye que 3 épocas sobreajustan a 1.5B, igual que observó en el modelo de 0.5B.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling: selección de herramientas y generación de llamadas, incluyendo llamadas paralelas (sobremuestreadas x3 durante el entrenamiento).
- Evaluado específicamente en selección de función (selection) y en generación de argumentos (AST) mediante BFCL v3 y SakThai Bench v2.
- Soporte de herramientas no vistas en entrenamiento (held-out tools, n=41, 87,8 % de selección).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni agentes multi-paso autónomos más allá del tool calling.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador selecciona la función adecuada con un 90,12 % en BFCL v3 Non-Live Selection, lo que lo hace apto para decidir qué API invocar en un asistente de bajo coste desplegado en CPU o GPU modesta.
- Generación de llamadas a funciones en pipelines de automatización: útil cuando el esquema de herramientas es estable y se prioriza elegir la función correcta; conviene validar los argumentos generados porque el AST es de 61,31 %.
- Prototipado rápido de agentes en entornos con recursos limitados: al ser un adaptador LoRA sobre 1.5B, se puede cargar junto al modelo base en una GPU consumer y ajustar el comportamiento sin reentrenar pesos completos.
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible de QLoRA r16 con 3 épocas y sobremuestreo paralelo, con métricas publicadas frente a versiones anteriores (v3) y posteriores (v7).
- Clasificación y extracción estructurada vía tool calling: el modelo puede mapear consultas en inglés a llamadas con parámetros cuando el número de herramientas es acotado y el esquema está bien definido.
- Integración en entornos de investigación educativa: el bajo coste de entrenamiento (una T4, 4 horas) y la licencia Apache 2.0 permiten reproducir el experimento y estudiar el sobreajuste a 3 épocas en modelos de 1.5B.
- No se recomienda su uso en producción como sustituto de la versión vigente: el propio autor lo marca como deprecado en favor de sakthai-context-1.5b-tools-sft-v7.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0 |
| SakThai Bench v2 | Overall Strict | 31,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 90,12 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 61,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 62,34 |

El autor añade 43,8 % de partial y 0 degeneraciones en SakThai Bench v2 (500 casos), medido en Colab T4. La comparación interna con la versión anterior (1.5b-v3) muestra selección 90,0 frente a 90,2, strict 31,3 frente a 31,7, held-out 87,8 frente a 85,4 y BFCL 90,1/61,3 frente a 90,9/61,4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 1.5B, la huella corresponde al modelo base más el adaptador (repo de 0,1 GB).
- GPU recomendadas: el entrenamiento se realizó en una única T4 (Kaggle/Colab), por lo que una T4 de 16 GB es suficiente para el flujo completo.
- GPU consumer: el modelo base de 1.5B cabe con holgura en GPUs consumer (por ejemplo, RTX 3060/4060 en fp16 o cuantizado); no se publican cifras exactas de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador con la librería `peft`; no se declaran conversiones a GGUF ni soporte directo en llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v4 (este) | 1.5B | Adaptador LoRA | 61,3 % | 90,0 % | 31,3 % | apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65,6 % | 90,6 % | no disponible | apache-2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | 34,0 % | no disponible en la información |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47,6 % | 84,4 % | no disponible | no disponible en la información |

La versión v7 del mismo tamaño mejora el AST en 4,3 puntos y la selección en 0,6 puntos, motivo por el que el autor marca v4 como deprecada. El modelo de 3B con pesos completos sube el AST a 77,3 % a costa de duplicar el tamaño. El de 0.5B reduce el AST a 47,6 % con una huella de aproximadamente 1 GB.

## Limitaciones y advertencias

- Versión deprecada: el autor indica explícitamente que v4 está sustituida por sakthai-context-1.5b-tools-sft-v7.
- Brecha selección/argumentos: aunque la selección de función alcanza el 90,12 %, el AST es de 61,31 %, lo que implica errores frecuentes en los argumentos generados.
- Sobreajuste: el autor concluye que 3 épocas sobreajustan a 1.5B, con un rendimiento equivalente o ligeramente inferior a la versión de 2 épocas (v3).
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: el entrenamiento usó secuencias de 1024 tokens; no se documenta el comportamiento en contextos más largos.
- Métricas no verificadas: todos los resultados del model-index figuran con `verified: false` y proceden de benchmarks del propio autor (SakThai Bench v2) o de ejecuciones en Colab T4.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre Qwen2.5-1.5B-Instruct conviene revisar también los términos del modelo base.
- Riesgo de alucinación de herramientas o parámetros: no se documentan tasas de invención de funciones fuera del conjunto evaluado; el dato de held-out (87,8 % de selección) sugiere que aún hay margen de error con herramientas no vistas.
- Al ser un adaptador PEFT, no se distribuyen pesos fusionados ni cuantizaciones GGUF, lo que complica el despliegue en motores que no soportan LoRA dinámico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Versión vigente recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL (Berkeley Function Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
