# kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX

## Resumen

Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise-v3 MLX es una cuantización de 6 bits en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kataguru para su ejecución en Apple Silicon. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35 000 millones de parámetros totales y 3 000 millones activos, a los que se añaden cartuchos quirúrgicos especializados en finés, código y alineación direccional SOMA, además de una torre de visión BF16 intacta y un módulo de predicción multi-token (MTP).

La release ocupa 29,75 GiB repartidos en 8 shards de safetensors, con etiquetado de paridad exacta de claves (3 260/3 260) frente a mlx-community/Qwen4-35B-A3B-oQ4e-mtp y sin parches de motor, por lo que es directamente utilizable en mlx-vlm y LM Studio en Macs con 48 GB o más de memoria unificada. Su interés radica en combinar una cuantización calibrada (QuantWise v3, con reducciones declaradas de KLD del 22-28 % frente a RTN estándar a igual tamaño) con cartuchos de especialización en finés y código que no sobrescriben las capacidades generales del modelo base.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación, y está orientado a cargas multimodales (image-text-to-text) en entornos locales de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión BF16 y módulo MTP de predicción multi-token |
| Parametros totales | 35 000 millones (según el identificador del modelo; no verificado) |
| Parametros activos | 3 000 millones (según el identificador del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en densas, atención, embeddings y cabeza; 3 bits en gate/up_proj; 4 bits en down_proj; 4 bits con group size 32 en PLE; expertos y densas con group size 64 |
| Idiomas soportados | No disponibles (la model card menciona finés, inglés y código como idiomas de evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 shards, 29,75 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE de 40 capas con 256 expertos enrutados por capa (10 240 expertos en total). Sobre esos pesos BF16 se injertan cuatro cartuchos quirúrgicos disjuntos: SOMA v2.1b para ablación direccional de rechazos (52 proyecciones del tronco y 2 053 expertos selectivos), Step 1C Coder (384 expertos enrutados en capas L06-L37), Sovereign v2.0 FI/Euro (384 expertos) y Sovereign v2.1 Industrial-FI + Kotus (384 expertos), con 1 152 expertos entrenados y cero solapamiento entre cartuchos. Se preservan además el módulo MTP oficial de 1 207 (76 tensores, denso en 6 bits y MoE en 4 bits), los 128 shards de Per-Layer Embedding en 4 bits con group size 32, la torre de visión completa en BF16 (333 tensores) y un escudo de desinicización de dos capas con factor gamma 0,93 sobre 55 328 filas CJK en lm_head.

La cuantización QuantWise v3 se calibró con una Hessiana balanceada en tres idiomas (finés, inglés y código, 64 × 512 tokens) usando Ridge en forma cerrada para SwiGLU y GPTQ con Cholesky en bloques de 64. La model card no detalla el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de texto en finés, inglés y código, con especialización declarada en terminología técnica finlandesa e industrial.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión BF16 preservada.
- Decodificación especulativa mediante el módulo MTP oficial de 1 207.
- Razonamiento multi-turno y generación estructurada de código y herramientas según la model card (cartucho Step 1C Coder).
- Modo sin censura declarado (SOMA v2.1b): reduce rechazos falsos manteniendo, según el autor, un umbral de seguridad frente a daño severo.
- Reducción de contaminación de caracteres CJK en salidas finlandesas e inglesas mediante el escudo gamma 0,93 en lm_head.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Asistencia en finés para documentación técnica: el modelo integra cartuchos de finés estándar y vocabulario Kotus, adecuado para redactar manuales y especificaciones de ingeniería en finés sin mezcla de otros alfabetos.
- Generación y depuración de código en local: el cartucho Step 1C Coder (384 expertos) permite autocompletado y depuración en Macs con 48 GB o más de memoria unificada, útil en flujos de desarrollo offline.
- Análisis de imágenes y documentos escaneados: la torre de visión BF16 intacta permite extraer texto y describir diagramas en un pipeline image-text-to-text ejecutado con mlx-vlm.
- Inferencia especulativa de baja latencia: el módulo MTP de 1 207 acelera la decodificación en tareas de chat o resumen en Apple Silicon.
- Procesamiento de documentos legales y científicos europeos: el cartucho FI/Euro cubre conocimiento legal y científico europeo, adecuado para resumen y extracción de cláusulas.
- Flujos con contenido sensible o filtrado agresivo: el ajuste SOMA v2.1b evita rechazos innecesarios en tareas legítimas de análisis de seguridad y redacción técnica.
- Prototipado local sin conexión: al distribuirse en MLX y ser compatible con LM Studio, permite desplegar asistentes multimodales en estaciones de trabajo Mac sin acceso a la nube.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantización QuantWise v3 frente a RTN estándar de MLX y frente a la referencia BF16 en corpus no vistos de finés, inglés y código (4 096 tokens por idioma, 12 288 tokens puntuados).

| Métrica | BF16 | MLX RTN (29,75 GiB) | QuantWise v3 MLX (29,75 GiB) | Mejora vs. RTN |
|---|---:|---:|---:|---:|
| KLD medio 3 idiomas | 0,000000 | 0,107665 | 0,079952 | -25,7 % |
| KLD finés | 0,000000 | 0,123974 | 0,089408 | -27,9 % |
| Perplejidad finés | 3,9282 | 4,1030 | 3,9832 | -0,1198 |
| Top-1 finés | 100,00 % | 87,33 % | 89,04 % | +1,71 pp |
| KLD inglés | 0,000000 | 0,100637 | 0,078096 | -22,4 % |
| Perplejidad inglés | 3,4676 | 3,5833 | 3,5522 | -0,0311 |
| Top-1 inglés | 100,00 % | 87,96 % | 89,58 % | +1,62 pp |
| KLD código | 0,000000 | 0,098385 | 0,072352 | -26,5 % |
| Perplejidad código | 3,3219 | 3,3963 | 3,3684 | -0,0279 |
| Top-1 código | 100,00 % | 89,09 % | 90,44 % | +1,35 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repo de 29,75 GiB (8 shards safetensors): requiere al menos 31,9 GB de disco según el tamaño del repo en Hugging Face.
- VRAM/memoria unificada recomendada: 48 GB o más en Apple Silicon según la propia model card.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (por ejemplo, configuraciones M2/M3/M4 Max o Ultra). No está indicado soporte para CUDA ni GPUs dedicadas.
- Opciones de despliegue: mlx-vlm y LM Studio (formato MLX); compatibilidad declarada de claves 3 260/3 260 frente a mlx-community/Qwen4-35B-A3B-oQ4e-mtp y verificación en MLX 0.32.5. vLLM, llama.cpp, Ollama y TGI no están mencionados.
- Latencia y throughput: no disponibles; la model card solo indica decodificación especulativa mediante MTP sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise-v3 MLX | 35B totales / 3B activos (no verificado) | No disponible | MLX safetensors, 29,75 GiB | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | No disponible | BF16 safetensors | Apache 2.0 | Modelo base |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos (no verificado) | No disponible | MLX, cuantización oQ4e | No disponible | Comunidad MLX |

## Limitaciones y advertencias

- Los recuentos de parámetros (35B totales, 3B activos) proceden del identificador del modelo y están marcados como no verificados; no se debe inferir VRAM a partir de ellos.
- La model card no detalla el dataset de entrenamiento ni si el modelo base recibió RLHF, DPO u otros ajustes de alineamiento.
- El ajuste SOMA v2.1b elimina direcciones de rechazo y el autor incluye una salvaguarda declarada frente a daño severo; en producción conviene evaluar filtros adicionales por riesgo de respuestas inapropiadas.
- El escudo gamma 0,93 sobre filas CJK en lm_head está pensado para salidas finlandesas e inglesas; puede degradar la calidad del modelo si se usa en chino, japonés o coreano.
- La medición de calidad publicada se limita a KLD, perplejidad y Top-1 en tres idiomas; no hay benchmarks estándar ni evaluación de seguridad independiente.
- El modelo solo está publicado en formato MLX y orientado a Apple Silicon; el despliegue en GPUs CUDA no está soportado según la información disponible.
- El modelo base Qwen4-35B-A3B no se ha verificado en esta ficha; la relación de cuantización y la paridad de claves provienen únicamente de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- Metodología QuantWise v3 (Zenodo): https://zenodo.org/record/25645040 (DOI 10.5281/zenodo.25645040)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de cuantización MLX citada: mlx-community/Qwen4-35B-A3B-oQ4e-mtp
