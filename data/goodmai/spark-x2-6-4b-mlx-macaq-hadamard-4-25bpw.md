# goodmai/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw

## Resumen

Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw es una cuantización de 4 bits del modelo XHToken/Spark-X2.6-4B, publicada por el usuario goodmai como espejo sin modificar del checkpoint original de hermitdave. El modelo base pertenece a la familia Spark-X2.6 de XHToken/SparkLLM y está pensado para generación de texto y conversación en inglés. Esta variante emplea el método MACaQ (arXiv:2611.10649) con rotación Walsh-Hadamard de bloques de 32 y formato MLX nativo MXFP4, lo que da como resultado un peso medio de 4,25 bits por parámetro.

La relevancia de esta ficha no está en el modelo base, sino en la técnica de cuantización: el autor demuestra con estadística pareada (McNemar exacto y corrección de Bonferroni sobre cinco tareas) que la cuantización Hadamard es estadísticamente indistinguible del BF16 en zero-shot, mientras reduce el uso de memoria de 8,98 GB a 3,71 GB y duplica el throughput de decodificación en un M3 Max. Es, por tanto, un caso de estudio útil sobre cuantización post-entrenamiento de calidad en Apple Silicon.

El checkpoint contiene 926.670.336 parámetros reales según safetensors (pese al "4B" del nombre comercial) y el repositorio ocupa 2,7 GB. La licencia es Apache-2.0 y la librería de despliegue es mlx-lm, por lo que está orientado exclusivamente a hardware Apple con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Spark-X2.6; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 926.670.336 (segun safetensors); el nombre comercial indica "4B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la validacion usa contexto 2048 |
| Tipos de cuantizacion | MACaQ Hadamard 4.25 bpw (mxfp4-w4a16); variantes comparadas: MACaQ weight-only 4.25, RCO 4.5, MXFP4 RTN 4.25, BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX nativo, MXFP4 E8M0); requiere `trust_remote_code=True` por el shim `model_file` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Spark-X2.6 de XHToken/SparkLLM. No se dispone en la informacion proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El checkpoint aquí descrito no reentrena el modelo: aplica cuantización post-entrenamiento sobre los pesos de XHToken/Spark-X2.6-4B.

La innovación técnica está en el pipeline MACaQ. Para cada capa lineal cuantizada se aplica una escala por canal `t`, se rota a una base Walsh-Hadamard de bloques de 32, se criban exponentes bajo la Hessiana diagonal y se refina con Flip-Refinement bajo la Hessiana rotada completa. Los pesos se almacenan como códigos MXFP4 E8M0 nativos de MLX y las activaciones se rotan en línea mediante el `macaq_model.py` incluido. La calibración usó 65.536 tokens de WikiText en secuencias de 512 tokens, con ridge 1.0, alpha 1.0 y 256 barridos de flip, empleando el kernel fusionado de `macaq_refine.py`.

## Capacidades

- Generación de texto y conversación en inglés (pipeline text-generation, tag conversational).
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande y MMLU).
- Inferencia en Apple Silicon mediante MLX, con rotación Hadamard en línea de activaciones.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad de visión, audio ni modo de pensamiento (etiquetas think).
- Multilingüismo limitado al inglés según el campo `language: en`.

## Casos de uso

- Despliegue local en Mac con memoria limitada: con 3,71 GB de pico en M3 Max de 64 GB, el modelo cabe holgadamente en MacBooks de 16 GB o 24 GB unificados, lo que permite prototipado offline sin GPU dedicada.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para comparar MACaQ Hadamard frente a weight-only, RCO y MXFP4 RTN usando las tablas de perplejidad y McNemar publicadas.
- Generación de texto en inglés de baja latencia: 96 tokens/s de decodificación en M3 Max lo hacen adecuado para asistentes conversacionales locales en tiempo casi real.
- Servicio de inferencia con `basalt serve`: el comando documentado levanta un endpoint HTTP sobre MLX, útil para integrar el modelo en aplicaciones de escritorio macOS.
- Investigación sobre rotaciones Hadamard en pesos: el código `macaq_model.py` y el shim `model_file` permiten inspeccionar cómo se aplica la rotación en línea y adaptar la técnica a otros checkpoints.
- Pruebas de regresión de pipelines MLX: al ser un espejo estable con validación pareada, sirve como baseline para detectar degradaciones al actualizar versiones de mlx-lm.
- Docencia sobre cuantización post-entrenamiento: las tablas de PPL (23,14 BF16 frente a 25,73 Hadamard) y de throughput ilustran el compromiso calidad/memoria/velocidad de forma cuantitativa.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (199.902 tokens, contexto 2048):

| Modelo | PPL |
|---|---:|
| BF16 | 23,14 |
| MACaQ Hadamard 4.25 | 25,73 |
| MACaQ weight-only 4.25 | 25,78 |
| RCO 4.5 nominal | 27,71 |
| MXFP4 RTN 4.25 | 129,63 |

Throughput en M3 Max (64 GB), prompt de ~988 tokens, 256 tokens generados, `mlx_lm.generate`:

| Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---:|---:|---:|
| BF16 | 1292,7 | 41,3 | 8,98 GB |
| MACaQ Hadamard 4.25 | 1171,3 | 96,0 | 3,71 GB |
| MACaQ weight-only 4.25 | 1274,0 | 122,2 | 3,24 GB |
| RCO 4.5 nominal | 1272,0 | 104,6 | 3,85 GB |

Zero-shot, 400 items por tarea, intervalos de confianza Wilson al 95%:

| Tarea | BF16 | MACaQ Hadamard | Δ | p (McNemar) | MACaQ weight-only | RCO 4.5 |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,3475 | 0,3550 | +0,0075 | 0,7359 | 0,3025 | 0,3000 |
| ARC-Easy | 0,5775 | 0,5775 | 0,0000 | 1,0000 | 0,5175 | 0,5225 |
| HellaSwag | 0,4000 | 0,3800 | −0,0200 | 0,0386 | 0,4000 | 0,3800 |
| WinoGrande | 0,5350 | 0,5575 | +0,0225 | 0,3425 | 0,5200 | 0,5175 |
| MMLU | 0,3225 | 0,3050 | −0,0175 | 0,3240 | 0,2825 | 0,2700 |

El autor concluye que la degradación no es estadísticamente significativa bajo corrección de Bonferroni (α = 0,01) en las cinco tareas. HellaSwag cae nominalmente con p = 0,0386, que no sobrevive a la corrección. Frente a weight-only, Hadamard gana en ARC-Challenge (p = 0,0046) y ARC-Easy (p = 0,0079); frente a RCO, gana en ARC-Challenge (p = 0,0038) y ARC-Easy (p = 0,0103).

## Requisitos de hardware

- VRAM/unificada estimada: 3,71 GB de pico en M3 Max con 64 GB para el checkpoint Hadamard; 3,24 GB para weight-only; 8,98 GB para BF16.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 en sus variantes Pro, Max y Ultra). No hay soporte CUDA documentado.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; en 16 GB se puede ejecutar con margen amplio.
- Opciones de despliegue: `mlx-lm` (librería declarada), `basalt run` y `basalt serve`, y oMLX (según la model card). Requiere `trust_remote_code=True` por el shim `model_file`.
- Latencia y throughput: 96,0 tokens/s de decodificación y 1171,3 tokens/s de prompt en M3 Max de 64 GB con prompt de ~988 tokens. La variante weight-only alcanza 122,2 tokens/s de decodificación a costa de menor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B MACaQ Hadamard 4.25 (este) | 926,7 M reales | no disponible (validado a 2048) | 0,3050 | Apache-2.0 | Hugging Face, MLX |
| Spark-X2.6-4B MACaQ weight-only 4.25 | 926,7 M reales | no disponible | 0,2825 | Apache-2.0 | Hugging Face, MLX |
| Spark-X2.6-4B RCO 4.5 | 926,7 M reales | no disponible | 0,2700 | Apache-2.0 | Hugging Face, MLX |
| Spark-X2.6-4B BF16 | 926,7 M reales | no disponible | 0,3225 | Apache-2.0 | Hugging Face, MLX |

No se dispone de datos de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language: en` restringe el uso multilingüe; no se ha validado su comportamiento en castellano.
- Riesgo de alucinación inherente a un modelo de 926 M parámetros con MMLU de 0,3050 en BF16; no es adecuado para tareas que exijan precisión factual alta.
- La ventana de contexto no está documentada; la validación se hizo a 2048 tokens, por lo que no hay garantías más allá de esa longitud.
- La cuantización Hadamard presenta una caída nominal en HellaSwag (p = 0,0386) que no sobrevive a Bonferroni pero sí a un α = 0,05 sin corregir; conviene tenerlo en cuenta si la tarea se parece a HellaSwag.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar `macaq_model.py` antes de usarlo en producción.
- Dependencia exclusiva de MLX y Apple Silicon: no hay soporte para CUDA, ROCm ni CPU x86 documentado, lo que limita el despliegue en servidores convencionales.
- El modelo es un espejo sin modificar de otro repositorio (hermitdave); la autoría real de la cuantización y la validación corresponde a ese autor, no a goodmai.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a XHToken/SparkLLM, Huawei CSL (MACaQ) y rgarcia-fx (kernel fusionado).
- El nombre "4B" del checkpoint no coincide con los 926,7 M parámetros reales; conviene verificar expectativas de capacidad antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw
- Repositorio original espejado: https://huggingface.co/hermitdave/Spark-X2.6-4B-MLX-MACaQ-Hadamard-4.25bpw
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ de Huawei CSL: https://github.com/huawei-csl/MACaQ
- Port a MLX del kernel fusionado: https://github.com/rgarcia-fx/macaq-mlx
- Herramienta de desarrollo citada: https://hermes-agent.nousresearch.com/
