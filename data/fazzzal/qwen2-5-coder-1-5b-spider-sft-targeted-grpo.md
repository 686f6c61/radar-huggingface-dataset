# Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo

## Resumen

`Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo` es un adaptador LoRA (PEFT) de post-entrenamiento sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, especializado en generación de consultas SQLite a partir de esquemas y preguntas en lenguaje natural (text-to-SQL). Lo desarrolla el usuario de Hugging Face Fazzzal como segunda etapa de un pipeline de ajuste: primero un QLoRA SFT sobre el split de entrenamiento de Spider (datasets `xlangai/spider`) y después una fase de aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) guiada por un verificador determinista de ejecución en SQLite con penalización por alucinación de esquema.

El modelo resuelve un problema muy concreto: reducir el porcentaje de SQL inválido o semánticamente incorrecto que produce un modelo base pequeño (1.5B parámetros) cuando se le pide traducir preguntas a SQL sobre bases de datos que no ha visto. Según la model card, el adaptador eleva la Execution Accuracy en el split de validación completo de Spider (1.034 preguntas, 20 bases de datos no vistas) del 42,94 % del modelo base al 63,73 %, y reduce las alucinaciones de esquema un 52,2 % en términos relativos.

Es relevante ahora porque demuestra que es posible aplicar RL con verificación ejecutable (GRPO + ejecución SQLite) sobre hardware de consumo: el entrenamiento se realizó en una única GPU T4 de 16 GB en la capa gratuita de Kaggle usando QLoRA de 4 bits en formato NF4. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. El adaptador debe cargarse obligatoriamente sobre los pesos ya fusionados del adaptador SFT de la etapa 1, no directamente sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación usó `max_length=1536`) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (BitsAndBytes) durante entrenamiento e inferencia; fp16 para fusión de pesos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros orientado a código. El post-entrenamiento se estructura en dos etapas. La etapa 1 es un QLoRA SFT (2 épocas, 610 prompts) sobre el dataset Spider, que produce el adaptador compañero `Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft`. La etapa 2, correspondiente a este repositorio, aplica GRPO con `G=6` (seis muestras por prompt) durante 2 épocas sobre los pesos SFT ya fusionados en fp16, con una recompensa basada en un verificador determinista de ejecución SQLite y una penalización de `-0.3` por alucinación de esquema.

La decisión técnica clave es anclar la referencia KL de `GRPOTrainer` a la política SFT (62,57 % EX) en lugar del modelo base en frío (42,94 % EX). El ablation diagnóstico de la model card muestra que un GRPO en frío (`qlora_grpo`, G=4, 1 época) eleva el cumplimiento estricto de formato con etiquetas think al 83,6 %, pero deriva hacia alucinaciones de esquema (40,4 %) y baja la Execution Accuracy al 42,8 %. El calentamiento con SFT y el filtrado de prompts evitan ese colapso. El entrenamiento completo se ejecutó en una T4 de 16 GB con QLoRA de 4 bits en NF4.

## Capacidades

- Generación de consultas SQLite a partir de DDL de esquema y preguntas en lenguaje natural.
- Salida estructurada con etiquetas `<sql>...</sql>` (la model card menciona también etiquetas think para el razonamiento, aunque en la práctica los adaptadores SFT y GRPO emiten SQL directo sin trazas de razonamiento).
- Razonamiento multi-paso implícito en la generación de SQL (joins, agregaciones, subconsultas).
- Cumplimiento de esquema: instrucción explícita de usar solo tablas y columnas definidas en el DDL.
- Capacidad multilingüe: limitada al inglés según la model card.
- No dispone de tool calling, function calling, visión, audio ni modo agente declarados en la información disponible.

## Casos de uso

- Asistentes de análisis de datos internos: el modelo traduce preguntas de negocio en SQLite sobre esquemas conocidos, con una tasa de SQL válido del 86,17 % en Spider dev, lo que reduce la intervención manual en consultas exploratorias.
- Generación de consultas en pipelines de BI: integrado como paso previo a la ejecución contra una base de datos de solo lectura, el modelo produce SQL ejecutable con una latencia mediana de 889,3 ms en T4, adecuada para interfaces interactivas.
- Evaluación automática de esquemas: el modelo puede usarse para validar que una consulta propuesta referencia solo tablas y columnas existentes, gracias a su entrenamiento con penalización por alucinación de esquema (12,7 % de alucinaciones frente al 26,5 % del base).
- Prototipado de chatbots de consulta sobre bases de datos pequeñas: con 1.5B parámetros y cuantización 4-bit NF4, el adaptador cabe en GPUs de consumo y permite desplegar un asistente text-to-SQL local sin dependencia de APIs externas.
- Investigación en RL para código: el pipeline SFT + GRPO con verificador ejecutable sirve como referencia reproducible para experimentar con recompensas basadas en ejecución sobre modelos pequeños.
- Formación y benchmarking: el adaptador y su adaptador compañero permiten reproducir la comparativa base vs. SFT vs. GRPO sobre el split de validación de Spider (1.034 preguntas) para estudiar el efecto del RL en modelos de 1.5B.
- Generación de consultas en entornos con restricciones de privacidad: al ejecutarse localmente y no requerir servicios en la nube, es apto para bases de datos internas con datos sensibles.

## Benchmarks y rendimiento

Evaluación sobre el split de validación completo de Spider (N = 1.034, 20 bases de datos no vistas), decodificación greedy (`do_sample=False`, `max_length=1536`, `batch_size=8`):

| Modelo | SQL válido % | Execution Accuracy | Alucinaciones de esquema | SQL válido con resultado erróneo | Latencia mediana |
|---|---|---|---|---|---|
| `base_zero_shot` (Qwen2.5-Coder-1.5B-Instruct) | 70,89 % | 42,94 % (444/1034) | 26,5 % (274) | 27,9 % (289) | 2818,8 ms |
| `qlora_sft` (etapa 1: 2 épocas, 610 prompts) | 84,14 % | 62,57 % (647/1034) | 15,0 % (155) | 21,6 % (223) | 917,7 ms |
| `sft_targeted_grpo` (etapa 2: este adaptador) | 86,17 % | 63,73 % (659/1034) | 12,7 % (131) | 22,4 % (232) | 889,3 ms |

Ganancias del adaptador frente al modelo base: +20,79 puntos porcentuales de Execution Accuracy, +15,28 puntos de SQL válido, −52,2 % relativo de alucinaciones de esquema y 3,17× menos latencia mediana. Frente a `qlora_sft`, corrige 36 fallos de EX y rompe 24 (neto +12 EX), y corrige 43 consultas no ejecutables frente a 22 rotas (neto +21 SQL válido).

Ablation diagnóstico (n = 250):

| Ejecución (n = 250) | Formato estricto % | SQL válido % | EX % | Alucinación de esquema % | Latencia mediana |
|---|---|---|---|---|---|
| `base_zero_shot` | 0,0 % | 64,8 % | 43,6 % | 33,6 % | 2624,0 ms |
| `qlora_grpo` (cold-start, G=4, 1 época) | 83,6 % | 58,0 % | 42,8 % | 40,4 % | 3528,7 ms |
| `qlora_sft` | 0,0 % | 77,2 % | 58,0 % | no disponible | 934,3 ms |
| `sft_then_grpo` (filtrado por base, G=4, 1 época) | 0,0 % | 78,4 % | 58,8 % | 21,2 % | 916,8 ms |
| `sft_targeted_grpo` (filtrado por SFT, G=6, 2 épocas) | 0,0 % | 80,0 % | 58,8 % | 18,8 % | 956,1 ms |

Nota sobre `format_pct`: los adaptadores SFT y GRPO emiten SQL directo sin trazas de razonamiento, por lo que la métrica estricta de formato con etiquetas think marca 0,0 %, aunque la extracción de SQL funcionó en 1.033 de 1.034 consultas (0,1 % sin SQL extraído).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en cuantización 4-bit NF4 con el modelo base de 1.5B y el adaptador; el proceso de fusión del adaptador SFT requiere cargar el base en fp16 (unos 3 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el flujo completo de fusión y carga en 4 bits; la model card indica que el entrenamiento se realizó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado en la model card); el adaptador es PEFT/LoRA, por lo que requiere fusionar el adaptador SFT de la etapa 1 antes de cargarlo. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: latencia mediana de 889,3 ms por consulta en la evaluación sobre T4 (batch de 8, greedy decoding, `max_length=1536`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EX en Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sft_targeted_grpo` (este adaptador) | 1.5B + LoRA | no disponible (evaluado a 1536 tokens) | 63,73 % | Apache 2.0 | Hugging Face (PEFT) |
| `qlora_sft` (etapa 1, Fazzzal) | 1.5B + LoRA | no disponible | 62,57 % | Apache 2.0 | Hugging Face (PEFT) |
| `Qwen2.5-Coder-1.5B-Instruct` (base zero-shot) | 1.5B | 32.768 tokens (según documentación de Qwen) | 42,94 % | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de otros modelos text-to-SQL comparables (por ejemplo, variantes especializadas de mayor tamaño) evaluados con el mismo protocolo.

## Limitaciones y advertencias

- Dependencia de carga en dos etapas: aplicar este adaptador directamente sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct` sin fusionar antes el adaptador SFT de la etapa 1 produce salidas degradadas, según advierte la model card.
- Idioma: solo inglés; el rendimiento en preguntas en castellano no está evaluado.
- Alucinaciones de esquema: persisten en el 12,7 % de las consultas del split dev, lo que exige validación contra el DDL antes de ejecutar en producción.
- SQL válido con resultado erróneo: el 22,4 % de las consultas son ejecutables pero devuelven un resultado incorrecto, por lo que la validación sintáctica no basta.
- Formato: el modelo no emite trazas de razonamiento con etiquetas think pese a que el prompt del sistema las solicita; los consumidores deben extraer el SQL de las etiquetas `<sql>...</sql>`.
- Licencia: Apache 2.0 en el adaptador, pero la model card recomienda verificar la compatibilidad con los términos del modelo base y del dataset `xlangai/spider` antes de publicar o usar comercialmente.
- Entrenamiento limitado: 2 épocas de SFT (610 prompts) y 2 épocas de GRPO sobre un único dataset (Spider); la generalización a otros dialectos SQL (PostgreSQL, MySQL) o esquemas muy grandes no está demostrada.
- Repositorio con 31 descargas y 0 likes: no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo
- Adaptador SFT de etapa 1: https://huggingface.co/Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft
- Repositorio GitHub: https://github.com/Fazzzal/text-to-sql-grpo-slm
- Explorador de benchmarks (Streamlit): https://text-to-sql-grpo-slm.streamlit.app
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
