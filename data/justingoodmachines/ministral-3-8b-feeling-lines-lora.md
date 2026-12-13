# JustinGoodMachines/ministral-3-8b-feeling-lines-lora

## Resumen

`JustinGoodMachines/ministral-3-8b-feeling-lines-lora` es un adaptador LoRA de tipo SFT (supervised fine-tuning) entrenado sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Lo desarrolla el usuario JustinGoodMachines en el contexto de la "White Circle Halo Competition", empleando la herramienta de entrenamiento Halo. El adaptador no es un modelo autónomo: requiere cargar el modelo base Mistral de 8B parámetros y aplicar los pesos delta del adaptador para su uso.

El objetivo declarado del adaptador es ajustar el estilo de generación del modelo base para producir "feeling lines" (líneas de sensación o reactividad emocional) con mayor intensidad percibida. La evaluación presentada en la model card mide, mediante un juez LLM (`google/gemma-4-12B-it`), si la línea de alta reactividad generada se percibe como más fuerte que la de baja reactividad, en un protocolo de comparación por pares.

El adaptador tiene un tamaño de repositorio de 0,4 GB y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. Su relevancia es acotada: se trata de un artefacto de competición, con 0 descargas y 0 likes en el momento de la consulta, y con una validación del juez aún provisional. Es útil como ejemplo de flujo de fine-tuning LoRA reproducible (semillas fijas, determinismo completo, hashes de datos y configuración) más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (Mistral) |
| Parametros totales | no disponible (adaptador LoRA de 0,4 GB; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento); contexto del modelo base: no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16 según el nombre del base) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango `lora_r=64` y `lora_alpha=128`, aplicado sobre los módulos de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las capas del `language_model` del modelo base. El entrenamiento se realizó con la herramienta Halo, batch size 1, acumulación de gradiente 2, 2 épocas, learning rate 1e-4 con scheduler coseno, 6 pasos de warmup, `max_length` de 4096 y packing activado. Se fijaron las semillas de datos y de entrenamiento a 42 y se activó `full_determinism`, lo que hace el proceso reproducible.

El dataset de entrenamiento es `JustinGoodMachines/feeling-lines-sft`, con 3885 filas y un hash SHA-256 documentado en la model card. La configuración de entrenamiento también se referencia con hash. No se documentan en la información disponible el número total de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; el tag `sft` indica únicamente supervisión directa. La innovación metodológica destacable es la trazabilidad: revisión exacta del modelo base, hashes de datos y configuración, y evaluación con intervalos de confianza al 95 % por semilla.

## Capacidades

- Generación de texto en inglés con el estilo ajustado del adaptador (líneas de "feeling" o reactividad emocional).
- Fine-tuning de estilo sobre un modelo instruct ya alineado, por lo que hereda las capacidades conversacionales del base Mistral.
- Razonamiento y generación de código: no evaluados específicamente en este adaptador; dependen del modelo base.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`).
- Capacidad especial: ajuste de intensidad estilística medible mediante comparación por pares con juez LLM.

## Casos de uso

- Generación de diálogo con carga emocional controlada: el adaptador puede emplearse para producir réplicas de personajes o narradores con un nivel de intensidad emocional calibrado, aprovechando el ajuste SFT sobre líneas de reactividad alta y baja.
- Prototipado de videojuegos narrativos: integración en motores de diálogo donde se necesita variar la intensidad de las respuestas de un personaje sin reentrenar el modelo base, cargando el adaptador LoRA junto al base Mistral 8B.
- Investigación en evaluación de estilo: sirve como caso de estudio reproducible (semillas fijas, hashes, determinismo) para medir la eficacia de LoRA SFT en tareas de preferencia estilística con jueces LLM.
- Generación de contenido creativo breve: poemas, microrelatos o letras de canciones en inglés donde la intensidad de la línea es un criterio de calidad, con contexto de hasta 4096 tokens.
- Baseline para comparación de adaptadores: al documentar métricas base frente a ajustadas (0,5143 frente a 0,7733 en el conjunto eval), permite comparar futuros adaptadores de estilo sobre el mismo base.
- Reproducción de pipelines de fine-tuning: el repositorio incluye configuración y hashes que permiten replicar el entrenamiento en entornos con GPU única, dado el batch size 1 y el tamaño del adaptador (0,4 GB).

## Benchmarks y rendimiento

La model card reporta una evaluación de orden de fuerza ("strength-order eval") con juez `google/gemma-4-12B-it` (revisión `43c9d014b231474fa7212dbb48a762566c2b255d`), media de 3 semillas:

| Metrica | Base | Ajustado (tuned) | Diferencia |
|---|---|---|---|
| Order mean, eval | 0,5143 | 0,7733 | +0,259 |
| Order mean, fresh | 0,4983 | 0,7833 | +0,285 |

Por semilla en el conjunto eval: base 0,5206 [0,4928-0,5472], 0,5056 [0,4789-0,5317] y 0,5167 [0,4894-0,5433]. El juez no está validado: contra las etiquetas del team lead obtuvo 48 de 63 (0,762) en pares decididos, por debajo del umbral de 0,8, y los resultados son provisionales hasta que se nombre el juez final. No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 0,4 GB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB, y en cuantización de 4 bits unos 5-6 GB (estimación orientativa, no documentada en la model card).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con BF16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requerirían fusión previa del adaptador con el base y conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| ministral-3-8b-feeling-lines-lora | Adaptador sobre 8B | 4096 (entrenamiento) | apache-2.0 | LoRA SFT de estilo |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | apache-2.0 | Instruct general |
| Adaptadores LoRA de estilo comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores alternativos de la misma competición ni de resultados comparables publicados.

## Limitaciones y advertencias

- El adaptador solo funciona junto al modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` en la revisión indicada; no es un modelo autónomo.
- El juez de evaluación no está validado (0,762 frente al umbral de 0,8) y los resultados son provisionales; las cifras de mejora deben tomarse con cautela.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación heredado del modelo base, no evaluado en este adaptador.
- Sesgos: no documentados; al ser un ajuste de estilo sobre líneas emocionales, puede amplificar sesgos de tono del dataset de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías ni validación de calidad para producción.
- Artefacto de competición con 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- No se documentan requisitos de hardware ni latencias medidas.

## Enlaces

- Hugging Face: https://huggingface.co/JustinGoodMachines/ministral-3-8b-feeling-lines-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/JustinGoodMachines/feeling-lines-sft
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
