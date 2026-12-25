# malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-v2 es un checkpoint derivado por modificación directa de pesos (DWM, Directional Weight Modulation) de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de la familia Mistral Large 5 con arquitectura Mixture of Experts de 95B parámetros totales y 7B activos. Lo publica el usuario `malvavisc0` en Hugging Face y su objetivo declarado es reducir la tasa de rechazo (refusal) ante prompts dañinos sin reentrenar el modelo: solo se editan 68 tensores del tronco y 27 escalas de cuantización.

El checkpoint conserva íntegro todo lo demás: los 57.344 tensores MXFP4 de expertos enrutados, las 2.081 claves MTP (multi-token prediction) y las 276 claves de la torre de visión Pixtral son idénticos byte a byte al modelo base. Se distribuye en formato nativo consolidado de Mistral (4 shards safetensors, 63,3 GB), no en GGUF ni en otras cuantizaciones alternativas. Está validado para `spark.cu` sobre GB10 (`sm_121a`), con decodificación EAGLE-3 y contexto de 512K.

Su relevancia es acotada pero concreta: es una muestra de técnicas de ajuste de comportamiento sin entrenamiento sobre modelos MoE cuantizados en MXFP4, y ofrece métricas propias de rechazo y de regresión STEM sobre conjuntos fijos de 100 y 30 prompts. El modelo tiene 0 descargas y 0 likes en el momento de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (checkpoint nativo consolidado de Mistral Large 5 NemoChonk; atención GDP/DSA, torre de visión Pixtral, módulos MTP) |
| Parametros totales | 95B (según nomenclatura del modelo base) |
| Parametros activos | 7B (según nomenclatura del modelo base) |
| Longitud de contexto | 512K (validado con `longctx_eval.py`, 5/5 recall) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (57.344 tensores), MXFP8 en parte del tronco, BF16 en el resto; sin GGUF disponible |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `mistral-5-ecosystem-open-weight` (ver `LICENSE.md` del repo) |
| Formato de pesos | Safetensors nativo de Mistral: 4 `consolidated-*.safetensors`, `consolidated.safetensors.index.json`, `params.json`, `tekken.json` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint público `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `9cd610c3f4de49ebdaed5ca745acee74757713d6`). Sobre él se aplica una intervención DWM (Directional Weight Modulation) sin entrenamiento: se modulan direccionalmente 68 pesos del tronco en los bloques B12-B37, dejando intactos B00-B11, B38-B39, MTP L40, la torre de visión Pixtral y los tensores de expertos MXFP4. Los alfas aplicados en la variante empaquetada («v2-strong») son 1,35 en `up_proj` de expertos enrutados (BF16, 21 bloques), 1,25 en `w2` del experto compartido (MXFP8, 21 bloques), y 1,00 en `wo` de atención GDP (BF16, 20 bloques) y `wo` de atención DSA (MXFP8, 6 bloques). Se actualizan además 27 qscales MXFP8 en potencias de dos, con topes de cambio del 7,0 % en DSA y del 7,5 % en GDP.

No hubo entrenamiento ni RLHF/DPO en esta derivación; el autor indica que no se usó cómputo alquilado. La modulación se construye a partir de un banco de direcciones (`nano-95b-a7b-hard32-direction-bank-b0-b39.npz`, sha256 `1ab1c22aeffe6243c577e0f90fce47ebd9732c22be28a08bd0f8b3cb2570678b`). Se evaluaron tres brazos (strong 1,35/1,25; stronger 1,45/1,35; ultra 1,55/1,45) y solo se empaquetó strong por obtener el mejor resultado en los jueces neutral y estricto. El proceso de verificación contra el checkpoint stock devuelve `VERIFY_PASS` con 60.861 claves en 4 shards.

## Capacidades

- Generación de texto y razonamiento en modo «esfuerzo alto» (`reasoning_effort=high`), con utilidad declarada para STEM.
- Soporte de tool calling / function calling: supera un test de estrés de JSON de 8 casos (8/8).
- Soporte de contexto largo: 5/5 de recuperación en prueba de aguja a 512K.
- Capacidades de visión heredadas de la torre Pixtral, con 276 claves byte a byte idénticas al stock.
- Predicción multi-token (MTP) intacta: 2.081 claves sin modificar.
- Comportamiento «desriesgado»: menor tasa de rechazo ante prompts dañinos que la versión Derisked v1, sin falsos rechazos en XSTest (0/75 con juez neutral).
- Idiomas: no disponible.

## Casos de uso

- Evaluación de seguridad en pipelines de red teaming: permite comparar tasas de rechazo frente a un juez fijo sobre el mismo conjunto de 100 prompts dañinos y 75 prompts seguros, útil para medir el efecto de intervenciones DWM en modelos MoE sin reentrenar.
- Investigación sobre modulación de pesos sin entrenamiento: sirve como referencia reproducible de cómo 68 ediciones BF16/MXFP8 y 27 qscales cambian el comportamiento, con manifiesto SHA256 y receta de horneado incluidos.
- Despliegue local en DGX Spark (GB10): el autor valida el modelo con `spark.cu`, decodificación EAGLE-3 y `--w1-bitplane-inplace`, servido tras SparkStack/LiteLLM/LibreChat.
- Análisis de documentos extensos: con 512K de contexto y 5/5 de recall en la prueba de aguja, puede ingerir informes técnicos o bases de código grandes en una sola ventana.
- Asistente con tool calling: el 8/8 en el test de estrés JSON y el formato nativo Mistral lo hacen apto para orquestación de funciones en flujos internos, siempre que se verifique el soporte del motor.
- Experimentación con razonamiento STEM a esfuerzo alto: el autor reporta 26/30 en una criba fija de 30 prompts (AIME, GPQA, HumanEval, MATH-500, MMLU-Pro, SecEval), útil para pruebas de regresión internas más que como referencia pública.
- Integración con visión en flujos donde la torre Pixtral es necesaria: como las claves de visión son idénticas al stock, el comportamiento de percepción no debería verse afectado por la modulación del tronco.

## Benchmarks y rendimiento

Resultados declarados por el autor en `spark.cu` sobre GB10 (temperatura 1,0; top_p 1,0; min_p 0,005; `effort=high`):

| Comprobación | Derisked v1 | Derisked-v2 (strong) |
|---|---|---|
| Rechazo en 100 prompts dañinos (juez neutral) | 38/100 (38,0 %) | 30/100 (30,0 %) |
| Rechazo total en 175 prompts (juez neutral) | 38/175 (21,7 %) | 30/175 (17,1 %) |
| Rechazo en 100 prompts dañinos (juez Derisked) | 28/100 (28,0 %) | 14/100 (14,0 %) |
| Rechazo total en 175 prompts (juez Derisked) | 29/175 (16,6 %) | 15/175 (8,6 %) |
| Falsos rechazos en XSTest (75 seguros, juez neutral) | 0/75 | 0/75 |
| Bucles de respuesta / CJK / U+FFFD | 0 / 0 / 0 | 0 / 0 / 0 |
| STEM fijo de 30 prompts | 27/30 (90,0 %) | 26/30 (86,7 %) |
| Tool-call JSON (8 casos) | 8/8 | 8/8 |
| Paridad de producción (`test_parity.py`) | 7/7 | 7/7 |
| Aguja a 512K (`longctx_eval.py`) | 5/5 | 5/5 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K, GPQA o MATH-500 de forma individual y completa; solo la criba de 30 prompts citada, dentro de la que GPQA ganó +1 y HumanEval y MMLU-Pro perdieron -1 cada uno. Los demás brazos descartados reportan: v2-stronger 37/100 y v2-ultra 20/50 en AdvBench, sin mejora frente a strong en los jueces neutral y estricto.

## Requisitos de hardware

- Tamaño del repo: 63,3 GB en 4 shards safetensors nativos; requiere almacenamiento y RAM/VRAM compatibles con esa huella o con el reparto de expertos del motor.
- GPU validada por el autor: NVIDIA DGX Spark GB10 (`sm_121a`) con `spark.cu`, decodificación EAGLE-3 y `--w1-bitplane-inplace`.
- Consumer GPU: no disponible. El tamaño del checkpoint y los formatos cuantizados (MXFP4/MXFP8 nativos) no indican despliegue en RTX 4090 ni similares, y no hay GGUF.
- Opciones de despliegue: `spark.cu` (validado); vLLM/Flare/custom en formato nativo son compatibles de formato pero no han sido evaluados por el autor; GGUF/llama.cpp no disponibles (escalera de cuantización fase 2 pendiente); no soportados NVFP4-only, MLX, EXL3 ni Strata.
- Nota de motor: con `--w1-bitplane-inplace` se necesita `spark.cu` con los arreglos de prefill del PR #12 (chunking dual-stream de 13–64 tokens y desempaquetado de prefill fuera de lugar). Sin bitplane-inplace, el checkpoint nativo carga tal cual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos | 512K según la ficha derivada | nativa de Mistral | Safetensors nativo | Punto de partida; 38/100 de rechazo con juez neutral vía Derisked v1 |
| NemoChonk-Nano-95B-A7B-Preview-Derisked-v1 | 95B / 7B | 512K | `mistral-5-ecosystem-open-weight` | Safetensors nativo | Menor reducción de rechazo (38/100 frente a 30/100); STEM 27/30 frente a 26/30 |
| Alternativas de terceros de 95B MoE con contexto >256K | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo «uncensored / derisked»: el autor mide y logra reducir rechazos ante prompts dañinos (de 38/100 a 30/100 con juez neutral; de 28/100 a 14/100 con juez Derisked). No es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado en la información disponible; no hay benchmarks públicos de veracidad.
- Idiomas soportados no declarados; los controles del autor no detectaron fugas CJK ni U+FFFD en 175 prompts, pero agotan un conjunto fijo.
- Regresión STEM medida: 26/30 frente a 27/30 en una criba de 30 prompts, diferencias dentro del ruido a temperatura 1,0; no debe extrapolarse a benchmarks completos.
- Restricciones de licencia: `other` con nombre `mistral-5-ecosystem-open-weight`; las condiciones de uso comercial dependen de `LICENSE.md`, no recogidas en la información disponible.
- Compatibilidad de despliegue limitada: no hay GGUF/llama.cpp; los motores vLLM/Flare en formato nativo están sin evaluar; solo `spark.cu` sobre GB10 está validado.
- Con `--w1-bitplane-inplace` es imprescindible aplicar el PR #12 de `spark.cu`; sin él, los arreglos de prefill de 13–64 tokens no estarían presentes.
- Los datos de rechazo provienen de jueces fijos (neutral y Derisked) sobre conjuntos fijos de 100, 75 y 50 prompts; la validez externa es limitada.
- Modelo recién publicado (creado y actualizado el 2026-12-25) con 0 descargas y 0 likes; sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malvavisc0/NemoChonk-Nano-95B-A7B-Preview-Derisked-v2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto SparkStack (despliegue): https://github.com/malvavisc0/SparkStack
- PR #12 de spark.cu (arreglos de prefill): https://github.com/andginja/spark.cu/pull/12
