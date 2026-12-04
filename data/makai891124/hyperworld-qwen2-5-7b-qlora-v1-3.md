# makai891124/HyperWorld-Qwen2.5-7B-QLoRA-v1.3

## Resumen

HyperWorld-Qwen2.5-7B-QLoRA-v1.3 es un adaptador LoRA (concretamente QLoRA) publicado por el usuario makai891124 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de rango 16 y alpha 32 que modifica 196 proyecciones (atención y MLP) a lo largo de las 28 capas del transformer original, sumando 40.370.176 parámetros entrenables. El adaptador se distribuye en formato safetensors (77,05 MB) junto con un segundo fichero de "fast weights" orientado a Rust.

El modelo está orientado a tareas de verificación formal (Lean 4), razonamiento multiagente, código Rust y CUDA, y lo que el autor denomina "agi-safety". La model card describe un entrenamiento corto (5 épocas, 129,4 segundos, 7,65 GB de VRAM en una RTX 4070 Ti SUPER) sobre un conjunto muy reducido de 21 pares verificados, con una validación held-out de solo 4 paráfrasras no vistas. La relevancia práctica es limitada: se trata de un experimento de ajuste fino de autor único, sin descargas ni validación externa, y con un conjunto de evaluación demasiado pequeño para extraer conclusiones generales.

El interés técnico está en la metodología declarada (auditoría de pesos por capa, comprobaciones anti-colapso y anti-olvido, y un adaptador complementario de "council" multiagente), más que en el rendimiento del modelo en sí. Cualquier uso en producción debería partir del modelo base Qwen2.5-7B-Instruct y tratar este adaptador como una prueba de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct); rango 16, alpha 32, 196 proyecciones en 28 capas |
| Parametros totales | 40.370.176 parametros entrenables en el adaptador (el modelo base tiene 7B, no incluidos en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA (entrenamiento en 4 bits declarado); pesos del adaptador en bfloat16; no se detallan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 77,05 MB; fast_adapters/hyperworld_fast_architect.safetensors, 5,10 MB) y adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. El ajuste es QLoRA con r=16 y alpha=32, cubriendo las proyecciones q, k, v, o, gate, up y down en las 28 capas (392 tensores bfloat16 en total). Según la model card, el entrenamiento se ejecutó en una RTX 4070 Ti SUPER durante 5 épocas en 129,4 segundos, con un consumo de 7,65 GB de VRAM, sobre 21 pares de datos verificados. La validación se realizó sobre 4 paráfrasis no vistas, con una pérdida que pasó de 4,2328 a 1,9649 (mejor valor en la época 3, 1,7710).

El autor declara comprobaciones de "anti-colapso" (distinct_3gram = 1,0000 y max_repeat = 1 en generación abierta), de "anti-olvido" (respuestas correctas a 17+25 y a la capital de Francia) y de recuperación interna de Lean 4 sin inyección en el prompt. También se incluye un fichero de "fast weights" en Rust con "active quaternion eviction readout", cuya función no se detalla técnicamente en la información disponible. No se especifica la composición del dataset, el número de tokens de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2.5-7B-Instruct.
- Razonamiento sobre Lean 4 y verificación formal, según los tags y la evaluación declarada de recuperación interna.
- Asistencia en código Rust y CUDA, según los tags del repositorio.
- Razonamiento multiagente mediante el adaptador complementario HyperWorld-MultiSage-Council-v1.2.
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base lo soporta, pero el adaptador no lo documenta).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Modo "thinking" o etiquetas think: no documentado.
- Visión y audio: no soportados.

## Casos de uso

- Prueba de concepto de ajuste fino con QLoRA: sirve como ejemplo reproducible de entrenamiento de un adaptador de rango 16 sobre Qwen2.5-7B en una GPU de consumo, con scripts de entrenamiento y publicación incluidos en el repositorio del autor.
- Experimentación con verificación formal en Lean 4: el adaptador declara recuperación interna de teoremas, por lo que puede usarse para explorar asistentes de prueba, aunque sin garantías de corrección.
- Generación asistida de código Rust y CUDA en entornos de investigación: útil para prototipos internos donde se pueda revisar manualmente la salida.
- Investigación en seguridad de AGI: el tag agi-safety y el adaptador de "council" multiagente permiten montar experimentos de debate entre agentes con roles diferenciados.
- Evaluación de metodologías anti-olvido y anti-colapso: el conjunto de métricas declarado (distinct_3gram, max_repeat, pruebas aritméticas) puede reutilizarse como plantilla de validación en otros ajustes finos.
- Docencia y formación: como caso práctico de PEFT/QLoRA con trazabilidad criptográfica de pesos (SHA256SUMS.txt) y scripts de reproducción.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas declaradas por el autor, no comparables con benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---:|---:|
| Train loss (21 pares) | 3,6680 | 0,0397 |
| Validation loss (4 parafrasis) | 4,2328 | 1,9649 (mejor epoca 3: 1,7710) |
| Aritmetica 17+25 | "42" | "42" (PASS) |
| Capital de Francia | "Paris" | "Paris" (PASS) |
| distinct_3gram / max_repeat | 1,0000 / 1 | 1,0000 / 1 (PASS) |
| Recuperacion Lean 4 (council_r1_a0_ex3) | false | true (PASS) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 77,05 MB y requiere cargar el modelo base Qwen2.5-7B-Instruct (aproximadamente 15 GB en bfloat16 o 4-5 GB en cuantización de 4 bits).
- Entrenamiento declarado: RTX 4070 Ti SUPER con 7,65 GB de VRAM para 5 épocas en 129,4 segundos.
- Inferencia en bfloat16: se estima alrededor de 15-16 GB de VRAM, lo que encaja en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB).
- Inferencia en 4 bits: cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070), aunque no se han publicado mediciones de latencia ni throughput.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; llama.cpp, Ollama y vLLM no están confirmados para este adaptador concreto (sí para el modelo base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperWorld-Qwen2.5-7B-QLoRA-v1.3 | 40,4 M entrenables (base 7B) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (modelo base) | apache-2.0 | Ampliamente disponible |
| Adaptadores QLoRA comunitarios sobre Qwen2.5-7B | variable | heredado del base | variable | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA sobre Qwen2.5) no está disponible con datos de rendimiento verificables. El modelo base Qwen2.5-7B-Instruct es la referencia natural y cuenta con benchmarks públicos que este adaptador no ha replicado.

## Limitaciones y advertencias

- Conjunto de entrenamiento de solo 21 pares y validación de 4 paráfrasis: los resultados no son estadísticamente significativos y no permiten generalizar.
- Riesgo elevado de sobreajuste y de alucinación en dominios distintos del conjunto de entrenamiento.
- Idiomas limitados a inglés y chino; el castellano no está cubierto explícitamente.
- Sin descargas ni likes en Hugging Face en el momento de la consulta, y sin validación independiente.
- El autor declara licencia apache-2.0, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen2.5-7B-Instruct antes de uso comercial.
- El fichero "fast_adapters/hyperworld_fast_architect.safetensors" no está documentado técnicamente; su uso en producción no está justificado.
- No hay datos de benchmarks estándar ni de latencia/throughput, lo que impide evaluar su idoneidad en producción.
- Las etiquetas y claims del autor ("AGI-safety", "quaternion eviction") no están respaldados por publicaciones revisadas por pares en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/makai891124/HyperWorld-Qwen2.5-7B-QLoRA-v1.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Adaptador complementario: https://huggingface.co/makai891124/HyperWorld-MultiSage-Council-v1.2
- Repositorio GitHub: https://github.com/makai891124-prog/DAS-AGI/tree/feature/quantum-macro-system (tag v1.3.0-audited-weight-finetune)
