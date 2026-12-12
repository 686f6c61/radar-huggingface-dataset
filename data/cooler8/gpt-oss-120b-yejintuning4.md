# cooler8/gpt-oss-120b-yejintuning4

## Resumen

`cooler8/gpt-oss-120b-yejintuning4` es un ajuste fino por destilación del modelo `openai/gpt-oss-120b`, desarrollado por el usuario cooler8 para la pista K-AI Large Model (modelos de más de 30B) de un leaderboard coreano. El modelo parte de la arquitectura MoE de gpt-oss-120b (116.829B parámetros totales, 5.1B activos, 36 capas, 128 expertos por capa) y añade capacidades de razonamiento en coreano mediante destilación multi-profesor a partir de modelos con licencia Apache-2.0 o MIT.

La innovación principal es la receta "Frozen-Router Full-4,608-MXFP4-MoE": se congelan los 36 routers MoE nativos (lr_router = 0.0) para preservar la distribución de enrutamiento original, mientras se adaptan las 144 proyecciones de atención BF16, las 4.608 biases de expertos y los 4.608 expertos MoE MXFP4 mediante un repack L2-óptimo de un solo paso desde el checkpoint prístino. El resultado es un modelo que mantiene el formato Harmony nativo y la compatibilidad con vLLM, con una mejora medible en benchmarks coreanos.

El modelo está pensado para investigadores y desarrolladores que necesiten un modelo de razonamiento coreano-inglés de gran escala con licencia permisiva (Apache-2.0), formato de pesos safetensors en MXFP4 y soporte de tool calling mediante Harmony. Su relevancia radica en ser un ejemplo de destilación transparente y auditable (0 hits de contaminación 13-gram en 14 benchmarks) sobre una base abierta de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 36 capas y 128 expertos por capa |
| Parametros totales | 116.829.156.672 (~116,83B) |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint ~60,77 GiB en 15 shards); 8-bit segun tags |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-120b`: 36 capas transformer con 128 expertos por capa y aproximadamente 5,1B parámetros activos sobre 116,83B totales. El checkpoint nativo está en MXFP4 (formato de cuantización de 4 bits con escalas por bloque de 32 elementos), distribuido en 15 shards de ~60,77 GiB. La atención se mantiene en BF16 en las 144 proyecciones q/k/v/o.

El entrenamiento combina tres estrategias. Primero, destilación multi-profesor desde `ActionPower/ActionPower-ELLI-v3` (11.777 filas verificadas, profesor de razonamiento coreano) y `Qwen/Qwen3.5-397B-A17B-FP8` (2.107 filas verificadas, profesor MoE de 397B), más 7.095 filas de anclas Harmony nativas del propio gpt-oss-120b (@medium), totalizando 20.979 filas con filtro COPD de longitud (≤5.200 caracteres). Segundo, adaptación con LoRA r=24, alpha=64 sobre las 144 proyecciones de atención BF16, los 4.608 biases de expertos y los 4.608 expertos MoE MXFP4 (1.664B parámetros entrenables, 1 época, lr_attn=4,5e-5, lr_router=0,0, lr_ebias=1,2e-4, lr_expert=2,2e-4). Tercero, repack L2-óptimo de un solo paso de los expertos MXFP4 directamente desde el checkpoint prístino, sin doble cuantización.

La innovación clave es el principio R3 (Frozen-Router): todos los routers MoE permanecen congelados durante entrenamiento y merge para evitar deriva de enrutamiento y preservar el instruction-following y el razonamiento narrativo nativos. El checkpoint seleccionado es G4M4_ep10_a100. El esfuerzo de razonamiento por defecto es "medium", fijado en `chat_template.jinja` y `tokenizer_config.json`. La auditoría de pureza reporta 0/1.170.030 hits de contaminación 13-gram en 14 benchmarks coreanos e ingleses, y 0 fugas de caracteres chinos en las trazas de razonamiento destiladas.

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés, con modo de razonamiento configurable (reasoning_effort = "medium" por defecto).
- Razonamiento matemático y STEM: cubierto por el profesor Qwen3.5-397B en problemas de licenciatura y STEM multi-paso (benchmark Hard-STEM-500).
- Conocimiento lingüístico y cultural coreano: cubierto por el profesor ActionPower-ELLI-v3 (KoBALT, KMMLU, CLIcK, Com2-Ko).
- Formato Harmony nativo: cumplimiento de canales analysis/final y del protocolo de mensajes de gpt-oss, con tasas de finalización del canal final de 0,9929-1,0000 en los benchmarks evaluados.
- Tool calling / function calling: heredado del formato Harmony de la base gpt-oss-120b.
- Instruction following en coreano: evaluado con SNU Ko-IFEval (0,8889 prompt-strict, 0,9109 mean4).
- Capacidades multilingües limitadas a coreano e inglés; no se declaran otros idiomas.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Razonamiento y respuesta a preguntas en coreano para dominio académico: el modelo puede resolver preguntas de exámenes de licenciatura y KMMLU-Pro (0,6176) gracias a la destilación desde profesores especializados en esos dominios.
- Atención al cliente en coreano: conversaciones multi-turno con formato Harmony y tool calling para consultar sistemas internos, con instruction following medido en SNU Ko-IFEval (0,9109 mean4).
- Generación de código y soporte técnico bilingüe coreano-inglés: el modelo hereda las capacidades de código de gpt-oss-120b y puede integrarse en pipelines de CI/CD mediante el protocolo Harmony de function calling.
- Evaluación lingüística y cultural coreana: análisis de textos con conocimiento de gramática, cultura y terminología coreana (CLIcK 0,7559), útil en herramientas de corrección o clasificación.
- Razonamiento STEM multi-paso: resolución de problemas de matemáticas y ciencias en coreano (Hard-STEM-500 0,7460), adecuado para asistentes educativos.
- Investigación en destilación y MoE: el checkpoint y la receta R3 (routers congelados, repack MXFP4) sirven como referencia reproducible para estudiar adaptación de MoE sin deriva de enrutamiento.
- Despliegue en producción con vLLM: el formato MXFP4 nativo de 15 shards y la compatibilidad con vLLM permiten servir el modelo con cuantización de 4 bits sin conversión adicional.

## Benchmarks y rendimiento

Evaluación interna `eval8` (8.209 ítems, canal final Harmony, reasoning_effort="medium", temperature=0,0):

| Metrica | base0 (gpt-oss-120b) | yejintuning3 | yejintuning4 | Delta vs v3 | Delta vs base0 |
|---|---:|---:|---:|---:|---:|
| K-AI 7-Axis Strict (kai7_strict) | 0,5857 | 0,5946 | 0,6003 | +0,0057 | +0,0146 |
| K-AI 7-Axis Mean4 (kai7_mean4) | 0,5899 | 0,5985 | 0,6035 | +0,0050 | +0,0136 |
| K-AI 5-Axis (kai5) | 0,5605 | 0,5682 | 0,5754 | +0,0072 | +0,0149 |
| Mean4 (KP/CL/MU/CO) | 0,6856 | 0,6953 | 0,7042 | +0,0089 | +0,0186 |
| KMMLU-Pro (2.822) | 0,6042 | 0,6109 | 0,6176 | +0,0067 | +0,0134 |
| CLIcK (1.995) | 0,7323 | 0,7363 | 0,7559 | +0,0196 | +0,0236 |
| Ko-MuSR (750) | 0,6920 | 0,7320 | 0,7293 | -0,0027 | +0,0373 |
| Com2-Ko (500) | 0,7140 | 0,7020 | 0,7140 | +0,0120 | +0,0000 |
| KoBALT-700 strict (700) | 0,4557 | 0,4443 | 0,4486 | +0,0043 | -0,0071 |
| SNU Ko-IFEval prompt-strict (342) | 0,8596 | 0,8889 | 0,8889 | +0,0000 | +0,0293 |
| SNU Ko-IFEval mean4 (342) | 0,8894 | 0,9157 | 0,9109 | -0,0048 | +0,0215 |
| Hard-STEM-500 (500) | 0,7220 | 0,7460 | 0,7460 | +0,0000 | +0,0240 |
| Multi-Marker-600 (600) | 0,6967 | 0,6900 | 0,7133 | +0,0233 | +0,0166 |
| HLE-Ko Proxy | 0,0420 | 0,0480 | 0,0480 | +0,0000 | +0,0060 |

Salud de finalización del canal Harmony (final_rate): KoBALT-700 0,9929; SNU Ko-IFEval 1,0000; 4-Bench (6.067) 0,9982; Hard-STEM-500 1,0000; Multi-Marker-600 1,0000.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo MXFP4 ocupa ~60,77 GiB en 15 shards, por lo que se necesita al menos ~64 GB de VRAM para cargar los pesos sin overhead; con overhead de activaciones y KV cache, se recomienda 80 GB o más.
- GPU recomendadas: A100 80GB, H100 80GB, H200. El checkpoint seleccionado se entrenó en A100 (etiqueta G4M4_ep10_a100).
- No cabe en GPUs de consumo (RTX 4090 24GB, RTX 3090 24GB) en su formato nativo MXFP4 completo; se requeriría cuantización adicional o descarga por capas, no documentada en la información disponible.
- Opciones de despliegue: vLLM (compatibilidad declarada explícitamente en la model card); otras opciones como llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning4 | 116,83B | ~5,1B | no disponible | Apache-2.0 | Destilación coreana, MXFP4, kai7_strict 0,6003 |
| openai/gpt-oss-120b (base) | 116,83B | ~5,1B | no disponible | Apache-2.0 | Base sin ajuste coreano, kai7_strict 0,5857 |
| ActionPower/ActionPower-ELLI-v3 | no disponible | no disponible | no disponible | Apache-2.0 | Profesor coreano; KoBALT 0,749, KMMLU-Pro 0,719, CLIcK 0,846 |
| Qwen/Qwen3.5-397B-A17B-FP8 | 397B | 17B | no disponible | Apache-2.0 | Profesor MoE de mayor escala usado en la destilación |

## Limitaciones y advertencias

- El modelo está especializado en coreano e inglés; no se declaran capacidades en otros idiomas y el rendimiento fuera de esos dos idiomas no está evaluado.
- KoBALT-700 strict empeora ligeramente respecto a la base (0,4486 frente a 0,4557), lo que indica una posible regresión en tareas de conocimiento lingüístico coreano de nivel avanzado.
- Ko-MuSR baja ligeramente respecto a yejintuning3 (-0,0027), aunque mejora sobre la base (+0,0373); el ajuste no es monotónicamente mejor en todas las métricas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mecanismos específicos de mitigación más allá del filtrado de destilación.
- El checkpoint nativo MXFP4 (~60,77 GiB) requiere hardware de gama alta (A100/H100 80GB) y no cabe en GPUs de consumo sin cuantización adicional no documentada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de gpt-oss-120b y de profesores con licencias Apache-2.0/MIT; conviene verificar las condiciones de los profesores si se redistribuye.
- El esfuerzo de razonamiento por defecto es "medium"; cambiarlo puede alterar el cumplimiento del formato Harmony y las tasas de finalización del canal final.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad sobre los resultados reportados.
- Los benchmarks son una evaluación interna del autor (eval8), no una evaluación independiente; deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning4
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
