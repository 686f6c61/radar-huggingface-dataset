# GanLin-AI-Models/Chesi-0.65B-Base

## Resumen

Chesi-0.65B-Base (澈思 0.65B 基座) es un modelo de lenguaje decoder-only de tipo transformer, desarrollado por GanLin-AI-Models (Chesi AI), preentrenado desde cero sobre un subconjunto chino de SkyPile-150B. Cuenta con 678.218.752 parámetros únicos y una arquitectura de 32 capas, dimensión oculta de 1536, atención con 12 cabezas y 4 cabezas KV (GQA-4), vocabulario de 48.000 tokens y una ventana de contexto máxima de 4096 tokens.

El modelo se entrenó durante 190.833 pasos (unos 12,5B de tokens procesados) en una única NPU Ascend 910B de 64 GB, en la plataforma OpenI/SCNet, con una duración de 200 horas y un pico de memoria de 37,94 GiB. La licencia es Apache-2.0, lo que permite uso comercial.

Su relevancia es principalmente experimental: se publica como modelo base sin ajuste por instrucciones ni alineación, sin tokenizador incluido y sin resultados de benchmarks en conjuntos reservados. Es útil como referencia reproducible de un entrenamiento desde cero a pequeña escala en hardware NPU, o como punto de partida para ajuste fino con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Chesi065B`), pre-LN, FFN con GELU, RoPE |
| Parametros totales | 678.218.752 (embedding de salida atado a la entrada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (límite estricto en código, sin extrapolación) |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 y fp32 sin cuantizar) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`chesi-0.65b-base-bf16.safetensors` y `chesi-0.65b-base-fp32.safetensors`) |

Detalles adicionales de arquitectura: `n_layer` = 32, `d_model` = 1536, 12 cabezas de atención y 4 cabezas KV (`d_head` = 128), FFN `d → 4096 → d` con dos matrices más GELU, bias en todas las proyecciones lineales (`wq/wk/wv/wo/fc1/fc2`), LayerNorm con bias, RoPE con theta = 10000 y `rotary_dim` = 128 (rotación completa, `half_split`), dropout = 0, pesos atados entre embedding de entrada y cabeza de salida (`head.weight` comparte almacenamiento con `tok.weight`).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con normalización pre-LN, atención por producto escalar con máscara causal implementada mediante `F.scaled_dot_product_attention(is_causal=True)` y expansión secuencial de las 4 cabezas KV mediante `repeat_interleave`. El FFN intermedio tiene 4096 unidades y función de activación GELU. La codificación posicional es RoPE con rotor completo (`rotary_dim` = 128). Los pesos se almacenan en fp32 e inferencia en bf16 autocast durante el entrenamiento.

El entrenamiento partió de inicialización aleatoria (seed 1234) con el corpus SkyPile-150B en su subconjunto chino (paquetes uint16, 24 fragmentos, 12.506.448.632 tokens disponibles). Se realizó muestreo con reemplazo: los 190.833 pasos (batch 16 × secuencia 4096 = 65.536 tokens por paso, total ≈ 12,5B tokens de entrada) cubrieron el 63,2 % de las ventanas únicas del corpus. Se usó AdamW con estados fp32, learning rate 6e-4 con calentamiento de 200 pasos y decaimiento coseno, checkpointing de gradientes y bloques de 1024 tokens para la entropía cruzada. No hubo RLHF, DPO, SFT ni ninguna forma de alineación.

El último registro de pérdida de entrenamiento (media móvil de 10 pasos en el paso 190.830) fue 2,8883, con una media de 2,9185 para los 83 registros posteriores al paso 190.000 (perplejidad aproximada de 18,5). La comprobación de carga realizada en CPU con 8 ventanas reales de 4096 tokens arrojó una pérdida media de 3,0687 (desviación estándar 0,27). Estos datos corresponden a pérdidas de entrenamiento y a una prueba de carga, no a una evaluación con datos reservados.

## Capacidades

- Generación de texto en chino como modelo base: completa secuencias a partir de ids de token, pero no mantiene conversación ni sigue instrucciones.
- Cálculo de logits y pérdida de entropía cruzada mediante la API `forward(idx, targets=...)` del módulo `chesi065b.py`.
- Procesamiento de secuencias de hasta 4096 tokens (límite estricto en código).
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multimodales, de audio, visión ni modo de razonamiento explícito.
- Multilingüismo limitado al chino (los demás idiomas solo aparecen como cobertura accidental en el espacio de tokens).
- No se incluye thinking mode ni ninguna capacidad de razonamiento encadenado.

## Casos de uso

- Investigación sobre entrenamiento desde cero en NPU: el repositorio incluye `chesi065b.py`, `load_example.py` y `train_result.json`, lo que permite reproducir la carga de pesos, la pérdida y la arquitectura como referencia de entrenamiento con Ascend 910B y OpenI/SCNet.
- Punto de partida para ajuste fino en chino: los pesos bf16 (1,26 GiB) permiten realizar fine-tuning con datos propios en una GPU de consumo o en una NPU, aprovechando la licencia Apache-2.0 para uso comercial.
- Evaluación de estrategias de tokenización: al no publicarse el tokenizador, el modelo sirve de banco de pruebas para experimentar con vocabularios alternativos de 48.000 tokens sobre ids [0, 48.000) y medir el impacto en la pérdida.
- Generación de datos sintéticos de control: dado que no tiene alineación ni rechazo de seguridad, puede usarse para generar continuaciones masivas sobre corpus de entrenamiento y estudiar la distribución de salidas de un modelo base de 0,65B.
- Pruebas de infraestructura de inferencia: con pesos fp32 y bf16 verificables por SHA-256 y comprobaciones de bytes exactos, es adecuado para validar canalizaciones de carga de safetensors, backends de atención SDPA o integraciones en plataformas NPU.
- Educación y experimentación sobre modelos de lenguaje: su código de una sola página con dependencias mínimas (`torch` y `safetensors`) facilita explicar el ciclo completo de preentrenamiento a escala reducida, incluidos el atado de embeddings y el escalado de RoPE.
- Estudio de efectos de muestreo con reemplazo: la documentación detalla que solo se cubrió el 63,2 % de las ventanas únicas, por lo que el modelo permite analizar cómo el submuestreo del corpus afecta a la pérdida final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe conjunto de evaluación reservado ni puntuaciones de MMLU, C-Eval, CMMLU o perplejidad de validación. Las únicas cifras publicadas son pérdidas de entrenamiento (2,8883 en el último registro, 2,9185 de media tras el paso 190.000) y una comprobación de carga en CPU (3,0687 de pérdida media en 8 ventanas reales de 4096 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los pesos ocupan aproximadamente 1,26 GiB y en fp32 2,53 GiB; añadiendo caché KV y activaciones, el consumo cabe en tarjetas con 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de memoria; las pruebas de entrenamiento se realizaron en una NPU Ascend 910B de 64 GB con pico de 37,94 GiB (incluyendo estados del optimizador en fp32).
- Cabida en GPU de consumo: sí; cabe en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia puntual, siempre que se instale PyTorch 2.x con safetensors.
- Opciones de despliegue: carga directa con `chesi065b.py` y PyTorch; no se documenta conversión a GGUF, Ollama, vLLM ni TGI. La model card indica que el backend SDPA puede retroceder al backend por defecto en CPU y NPU, y que la variable `CHESI_ATTN_BACKEND=plain` fuerza la desactivación del backend fijado.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo, ni se han realizado optimizaciones de cuantización o de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Chesi-0.65B-Base | 678,2 M | 4096 | Apache-2.0 | Hugging Face + GitHub Release | No disponible |
| Qwen2-0.5B (base) | ≈ 494 M | 32.768 | Apache-2.0 | Hugging Face | Sí (MMLU, C-Eval, etc.) |
| Llama-3.2-1B (base) | ≈ 1,24 B | 131.072 | Llama 3.2 Community License | Hugging Face | Sí |
| Gemma-2-2B | ≈ 2,6 B | 8192 | Gemma Terms of Use | Hugging Face | Sí |

La comparación se limita a características declaradas: el contexto de Chesi es sustancialmente menor (4096 frente a decenas de miles), su tamaño está en el rango de los modelos base de menos de 1B, y no publica puntuaciones de evaluación, por lo que no es posible una comparación numérica de capacidad. La licencia Apache-2.0 es más permisiva que las licencias comunitarias de algunos de los modelos listados.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha realizado ninguna evaluación de sesgos ni de seguridad; el corpus (SkyPile-150B) y el idioma chino introducen los sesgos propios de esos datos.
- Riesgo de alucinación: elevado por tratarse de un modelo base de 0,65B sin alineación, sin ajuste por instrucciones y entrenado con muestreo con reemplazo.
- Limitaciones de contexto e idioma: la ventana de 4096 tokens es un límite estricto (el código lanza `AssertionError` si se supera) y no se admite extrapolación de RoPE; solo hay entrenamiento en chino, por lo que el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución, siempre que se cumplan las cláusulas habituales de notificación y atribución.
- Caveats de producción: no se publica el tokenizador, así que el modelo no puede usarse con texto real sin emparejarlo a un vocabulario compatible de 48.000 tokens; el token id 0-47.999 no tiene mapeo documentado. Además, la falta de SFT y de seguridad hace inviable su despliegue directo ante usuarios finales sin una capa de control.
- El indicador "0.65B" del nombre es un código aproximado; el número real de parámetros es 678.218.752, y la cabeza de salida está atada a la entrada, de modo que `head.weight` no aparece en los safetensors y debe asignarse manualmente al cargar.
- Las afirmaciones de rendimiento publicadas son pérdidas de entrenamiento sobre datos que también se usaron durante el preentrenamiento, no métricas de generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GanLin-AI-Models/Chesi-0.65B-Base
- Release en GitHub: https://github.com/Chesi-AI-Models/Chesi-AI/releases/tag/chesi-0.65b-base-20261225
- Cuenta de GitHub del autor: https://github.com/Chesi-AI-Models
- Fichero de modelo: `chesi065b.py` (incluido en el repositorio de Hugging Face)
- Ejemplo de carga: `load_example.py` (incluido en el repositorio de Hugging Face)
- Resultados de entrenamiento: `train_result.json` (incluido en el repositorio de Hugging Face)
- Sumas de verificación: `SHA256SUMS.txt` (incluido en el repositorio de Hugging Face)
