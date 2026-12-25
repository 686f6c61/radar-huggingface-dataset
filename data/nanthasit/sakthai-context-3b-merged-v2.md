# Nanthasit/sakthai-context-3b-merged-v2

## Resumen

SakThai Context 3B — Merged v2 es un modelo de 3B parámetros para generación de texto y, especialmente, para tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se obtiene por fusión de pesos completos (fp16, merge en CPU vía Colab) de `Qwen/Qwen2.5-3B-Instruct` con un adaptador QLoRA de rango 16 denominado `sakthai-context-3b-tools-sft-v2`, entrenado sobre el conjunto `sakthai-cycle-suite-v1` v1.4.0 (solo inglés, 2 épocas en Kaggle T4, enfoque zero-leak).

El modelo se distribuye íntegramente en safetensors (`transformers`, pipeline text-generation) y declara resultados propios en sakthai-bench-v2 y en BFCL v3 (n=1240): 93,38 % de selección de función en BFCL v3 non-live, 70,38 % AST non-live macro y 88,4 % de selección en bench-v2. Su relevancia hoy es doble: por un lado, muestra el estado del arte de la familia SakThai en el momento de su publicación; por otro, la propia model card lo marca como **deprecado/superado** por `sakthai-context-3b-merged-v6` (77,3 % AST en BFCL v3) y corrige la afirmación inicial sobre la licencia (Qwen Research, no Apache 2.0) y sobre el rendimiento frente al modelo base.

Es, por tanto, un modelo histórico dentro de la saga SakThai: útil para reproducir resultados y comparativas, pero no la opción recomendada para nuevos despliegues, y con restricción de uso no comercial heredada de Qwen.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (base: Qwen/Qwen2.5-3B-Instruct) |
| Parámetros totales | 3B (según la model card; alcance del recuento no verificado por la plataforma) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (el autor indica disponibilidad de GGUF en versiones hermanas como `3b-merged-v3` y `3b-merged-v6`, no en esta v2) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (merge en fp16) |
| Librería / pipeline | transformers, text-generation |
| Tamaño del repositorio | 6,2 GB |
| Base del modelo | Qwen/Qwen2.5-3B-Instruct |
| Método de ajuste | QLoRA r16 + merge de pesos completos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct. Sobre ese base se aplicó un ajuste QLoRA de rango 16 para especializar el comportamiento en tool calling y function calling, y posteriormente se hizo el merge de los pesos del adaptador con los pesos base en fp16 sobre CPU (entorno Colab). El resultado es un modelo de pesos completos, estándar en `transformers`, sin necesidad de cargar adaptadores LoRA.

Los datos de entrenamiento provienen de `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, un dataset en inglés con diseño "zero-leak" (separación estricta entre herramientas vistas en entrenamiento y evaluadas en test). El ajuste se ejecutó durante 2 épocas en GPU Kaggle T4. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT. Sí documenta una innovación metodológica relevante: el uso de un conjunto held-out de herramientas (n=41) para medir generalización a funciones nunca vistas, con un resultado del 85,4 % de selección en bench-v2.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno con uso de herramientas.
- Tool calling y function calling: generación de llamadas estructuradas a funciones a partir de esquemas JSON, evaluado en BFCL v3 y en sakthai-bench-v2.
- Selección de función (tool selection): destaca especialmente aquí, con 93,38 % en BFCL v3 non-live y 88,4 % en bench-v2.
- Razonamiento de varios pasos orientado a agentes: el modelo está etiquetado con `agent` y se entrenó para cadenas de llamada multi-step.
- Generalización a herramientas no vistas: 85,4 % de selección en el split held-out (n=41).
- Capacidades multilingües: solo inglés declarado; el resto de idiomas no está cubierto por la model card.
- Estabilidad de formato: la card reporta 0 casos degenerados ("0 degen") en bench-v2.
- No dispone de visión, audio ni modo de razonamiento extendido ("thinking").

## Casos de uso

- Agente de automatización de tareas internas: el modelo puede encadenar llamadas a herramientas (consultas a APIs internas, operaciones CRUD) gracias a su entrenamiento específico en tool calling y a su soporte para múltiples pasos.
- Asistente de centro de soporte técnico con acceso a herramientas: con contexto conversacional multi-turno, el modelo selecciona la herramienta correcta entre un catálogo grande (93,38 % de selección en BFCL v3), lo que reduce errores en el enrutamiento de incidencias.
- Orquestación de funciones en pipelines de datos: integrar el modelo como router de acciones para decidir qué script, endpoint o consulta ejecutar ante una petición en lenguaje natural.
- Prototipado de agentes autónomos en entornos de investigación: su tamaño de 3B permite iterar rápidamente y su base Qwen2.5 ofrece tokenizador y plantillas ya soportadas por la mayoría de servidores de inferencia.
- Servidor de herramientas para aplicaciones de escritorio: al ser un modelo de 3B con pesos fp16 (o cuantizable a 8/4 bits), puede desplegarse en portátiles con GPU consumer para asistentes locales que invocan funciones del sistema.
- Evaluación comparativa y reproducibilidad académica: como versión histórica dentro de la saga SakThai, sirve para reproducir los resultados publicados en bench-v2 y BFCL v3 y para estudiar el efecto del merge QLoRA frente a su modelo base.
- Generación de diálogo conversacional en inglés: uso como chatbot genérico en dominios donde se disponga de herramientas y no se requiera multiparada razonamiento complejo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por la plataforma; son datos de model-index de la model card).

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict | 33,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,38 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 70,38 |
| BFCL v3 (n=1240) | Overall AST (micro) | 70,65 |

Nota crítica del propio autor (actualización del 25 de diciembre de 2026): **este modelo no supera a su modelo base en BFCL v3**. Los resultados del base en la tarjeta original se midieron con el prompt SakThai, que penaliza a Qwen en torno a 16 puntos; con su plantilla nativa, Qwen2.5-3B-Instruct alcanza 84,1 % AST, frente al 70,4 % de este merged v2.

## Requisitos de hardware

- VRAM estimada: con pesos en fp16 (6,2 GB de repositorio), se necesitan aproximadamente 8 GB de VRAM para inferencia; no hay cifras oficiales de cuantización para esta versión v2.
- En cuantizaciones de 8 bits o 4 bits (si se generan a partir de los safetensors, que esta versión no incluye en GGUF), el consumo estimado caería en torno a 4 GB y 2,5 GB respectivamente; no obstante, no se ha publicado GGUF oficial para este ID.
- GPU recomendadas: adecuado para GPU consumer de 8 GB o más (RTX 3060/3070/4060/4090); también entra con holgura en A10G, L4, T4 (16 GB) y en cualquier A100/H100 sin necesidad de sharding.
- Opciones de despliegue: `transformers` (nativo, según la librería declarada); compatible con `text-generation-inference` y endpoints por los tags del repositorio. `vLLM` y `llama.cpp` funcionan con el formato Qwen2, pero no están documentados oficialmente para este ID.
- Latencia y throughput: no disponibles. La card solo cita el entorno de evaluación (Kaggle T4) sin cifras de latencia.
- Entrenamiento/merge: el merge se realizó en CPU en Colab, sin necesidad de GPU para reproducir la fusión.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| SakThai Context 3B Merged v2 (este) | 3B | Pesos completos | 70,4 % | 88,4 % | Qwen Research (no comercial) | Deprecado |
| SakThai Context 3B Merged v6 | 3B | Pesos completos + GGUF | 77,3 % | 89,4 % | Qwen Research (no comercial) | Recomendado |
| SakThai Context 3B Merged v3 | 3B | Pesos completos + GGUF | 74,3 % | 88,6 % | Qwen Research (no comercial) | Previo |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1 % (plantilla nativa) | No disponible | Qwen Research | Activo, base oficial |

La familia SakThai proporciona alternativas más pequeñas para entornos con poca memoria: `1.5b-tools-sft-v7` (adaptador LoRA, 65,6 % AST, 90,6 % selection) y `0.5b-merged-v8` (pesos completos, ~1 GB de VRAM, 47,6 % AST, 84,4 % selection).

## Limitaciones y advertencias

- Modelo **deprecado**: la propia model card indica que está superado por `sakthai-context-3b-merged-v6`. No se recomienda para nuevos desarrollos.
- **Corrección de licencia**: versiones anteriores de la tarjeta declaraban Apache 2.0 por error. La licencia real es Qwen Research License, **uso no comercial únicamente**. Para uso comercial hay que acudir a la licencia de Qwen2.5-3B-Instruct y sus términos.
- **Rendimiento inferior al base**: el autor reconoce que el modelo no supera a Qwen2.5-3B-Instruct en BFCL v3 (70,4 % vs 84,1 % con plantilla nativa del base). La mejora respecto al base no está demostrada en la métrica principal de tool calling.
- **Un solo idioma**: solo inglés declarado. Para castellano u otros idiomas no hay garantías.
- **Métricas no verificadas**: todos los resultados del model-index aparecen con `verified: false`; las cifras provienen del autor y no de un tercero independiente.
- **Sesgos**: no se documentan análisis de sesgo, toxicidad ni seguridad en la model card; deben evaluarse antes de cualquier uso en producción.
- **Riesgo de alucinación**: como cualquier modelo de 3B afinado por SFT, puede inventar nombres de funciones o argumentos. En tool calling conviene validar el esquema de salida con un parser estricto antes de ejecutar acciones.
- **Longitud de contexto**: no está documentada en esta tarjeta; no asumir valores por el modelo base sin verificar.
- **Sin GGUF oficial** para este ID: si se requiere despliegue en CPU o `llama.cpp`, es preferible la versión v3 o v6, que sí incluyen GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador LoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado (sucesor): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- BFCL (Berkeley Function Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
