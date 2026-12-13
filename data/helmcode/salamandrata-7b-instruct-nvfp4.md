# Helmcode/salamandraTA-7b-instruct-NVFP4

## Resumen

salamandraTA-7b-instruct-NVFP4 es una cuantización de 4 bits (NVFP4, W4A4) del modelo de traducción automática BSC-LT/salamandraTA-7b-instruct, desarrollado originalmente por el Grupo de Traducción Automática del Instituto de IA del Barcelona Supercomputing Center (BSC). La cuantización la realizó Helmcode S.L. con llm-compressor y se publicó para el hackathon del BSC de diciembre de 2026. El modelo base deriva de BSC-LT/salamandra-7b, un transformer de 7.768 millones de parámetros entrenado específicamente para las lenguas de la península ibérica.

El objetivo de esta versión es reducir el peso del checkpoint de aproximadamente 15,5 GB en bf16 a unos 7,4 GB manteniendo el pipeline de traducción, lo que permite servir el modelo en GPUs con menos memoria y con soporte nativo de vLLM para el formato NVFP4. No se ha reentrenado ningún peso: únicamente se cuantizaron las capas `Linear` (salvo `lm_head`) mediante calibración con 504 prompts de traducción extraídos de FLORES-200.

Es relevante ahora porque combina un modelo especializado en catalán, español, euskera, gallego e inglés con un esquema de cuantización de 4 bits para pesos y activaciones (W4A4) pensado para hardware Blackwell, lo que facilita el despliegue en infraestructura europea con requisitos de soberanía de datos. La licencia GPL-3.0 del modelo original se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de BSC-LT/salamandra-7b), cuantizado con compressed-tensors |
| Parámetros totales | 7.768.117.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`max_position_embeddings`) |
| Tipos de cuantización | NVFP4 (W4A4): pesos y activaciones de entrada en FP4 (E2M1), grupo de 16, escalas de grupo FP8 (E4M3) y escala global por tensor; `lm_head` en bf16 |
| Idiomas soportados | ca, es, en, eu, gl |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors 0.20.1, esquema `nvfp4-pack-quantized`), un único archivo de ~7,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 7.768 millones de parámetros, fruto del proyecto Salamandra del BSC y especializado en traducción automática mediante ajuste de instrucciones (instruct) sobre BSC-LT/salamandra-7b. La model card de esta cuantización no detalla la composición del dataset de preentrenamiento ni el volumen de tokens; esa información corresponde a la model card original, que aquí no se reproduce.

La modificación introducida por Helmcode consiste exclusivamente en cuantización post-entrenamiento. Se aplicó `QuantizationModifier` de llm-compressor sobre todos los módulos `Linear` excepto `lm_head`, con esquema NVFP4, grupo de 16 y escalas de grupo en FP8. La calibración usó 504 prompts de traducción construidos a partir de FLORES-200 dev+devtest (2.009 frases por lengua), con 42 pares por dirección en 12 direcciones (es→ca, ca→es, en→ca, ca→en, en→es, es→en, gl→es, eu→es, fr→ca, de→es, ca→fr, pt→es), renderizados con la plantilla de chat del modelo y el prompt de traducción original con mensaje de sistema vacío. La longitud máxima de calibración fue de 1.024 tokens con semilla 1234. El proceso se ejecutó con llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y datasets 5.2.0, con `pipeline="sequential"`, en una única RTX PRO 6000 Blackwell. No se reentrenó ningún peso.

## Capacidades

- Traducción automática entre catalán, español, inglés, euskera y gallego, incluyendo direcciones cruzadas con francés, alemán y portugués según la calibración.
- Traducción con terminología controlada: la model card original documenta plantillas específicas para imponer glosarios.
- Traducción con control de registro (formal/informal).
- Traducción preservando marcado HTML/XML, según las plantillas del modelo original.
- Generación de texto instructiva general, heredada del ajuste del modelo base.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Traducción institucional catalán-español: el modelo está entrenado y calibrado específicamente para esta dirección, lo que lo hace adecuado para documentos administrativos y publicaciones oficiales en entornos de la Generalitat o administración local.
- Localización de productos para el mercado ibérico: permite traducir fichas, interfaces y documentación entre es, ca, gl y eu manteniendo coherencia terminológica mediante las plantillas de glosario.
- Traducción de documentación técnica con marcado: la plantilla HTML/XML-preserving permite traducir contenidos web o documentación con etiquetas sin romper la estructura.
- Servicio de traducción autoalojado con requisitos de soberanía: al ocupar ~7,4 GB y ejecutarse en vLLM sobre GPU Blackwell, se puede desplegar en infraestructura europea sin enviar datos a terceros, algo relevante para banca, salud o sector público.
- Traducción de euskera y gallego a español: direcciones cubiertas en la calibración (eu→es, gl→es), útiles para administraciones bilingües.
- Preprocesado multilingüe en pipelines de datos: traducción por lotes de corpus entre las cinco lenguas soportadas con prefix caching activado en vLLM para reducir latencia en prompts repetidos.
- Evaluación comparativa de cuantización: servir como referencia para medir la degradación de calidad de NVFP4 frente al bf16 original en tareas de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha publicado ninguna evaluación de calidad de esta cuantización frente al original en bf16, y remite a la model card original para los resultados de BLEU/COMET del modelo base. Tampoco se documentan métricas de latencia o throughput, más allá de la configuración de servicio empleada en el hackathon (15% de memoria de GPU, `--max-num-seqs 96`, `--max-model-len 8192`, KV cache en FP8).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~7,4 GB; con KV cache FP8 y contexto de 8.192 tokens, el consumo adicional depende del número de secuencias concurrentes.
- GPU validadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, sm_120), la única probada según la model card, con vLLM 0.25.1, CUDA 13.0 y cuDNN 9.24.
- El esquema NVFP4 requiere hardware con soporte de FP4 nativo (arquitectura Blackwell); no se documenta funcionamiento en GPUs consumer anteriores (RTX 4090, etc.).
- Opciones de despliegue: vLLM es el motor probado; la model card no menciona llama.cpp, Ollama ni TGI para este checkpoint.
- Variables de entorno recomendadas: `TORCH_CUDA_ARCH_LIST="12.0+PTX"`, `VLLM_USE_DEEP_GEMM_E8M0=0`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- El KV cache FP8 de vLLM se usa sin escalas calibradas (vLLM emite un aviso); se puede desactivar con `--kv-cache-dtype fp8` omitido para usar KV en bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Helmcode/salamandraTA-7b-instruct-NVFP4 | 7,77 B | 8.192 | ca, es, en, eu, gl | GPL-3.0 | safetensors NVFP4 (~7,4 GB) |
| BSC-LT/salamandraTA-7b-instruct | 7,77 B | 8.192 | ca, es, en, eu, gl | GPL-3.0 | safetensors bf16 (~15,5 GB) |
| BSC-LT/salamandra-7b | 7 B (aprox.) | no disponible | ca, es, en, eu, gl | no disponible en esta ficha | safetensors |

La comparación relevante es con el checkpoint bf16 original: misma arquitectura y mismos idiomas, con la mitad de tamaño a costa de una posible pérdida de calidad no cuantificada. No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- No se ha publicado ninguna evaluación de calidad de esta cuantización frente al original en bf16; la degradación por NVFP4 es desconocida.
- El conjunto de calibración incluyó FLORES-200 devtest, por lo que no se debe evaluar este checkpoint en FLORES devtest (fuga de datos en la calibración).
- El esquema NVFP4 está pensado para hardware Blackwell; en GPUs sin soporte FP4 nativo el rendimiento o la compatibilidad no están garantizados.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribución de obras derivadas debe publicarse bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; aplican los del modelo original, no reproducidos aquí.
- El modelo está especializado en traducción; su uso como asistente general puede dar resultados inferiores a modelos instruct de propósito general del mismo tamaño.
- El contexto máximo es de 8.192 tokens; documentos más largos requieren segmentación.
- Las plantillas de prompt deben respetarse exactamente (mensaje de sistema vacío y espacios finales en el prompt de traducción general) para reproducir el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helmcode/salamandraTA-7b-instruct-NVFP4
- Modelo base: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct
- Modelo original previo: https://huggingface.co/BSC-LT/salamandra-7b
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
- Web de Helmcode: https://helmcode.com/
- Web de Helmcode en español: https://helmcode.com/es
- GitHub de Helmcode: https://github.com/helmcode
- Contacto del grupo de TA del BSC: ai_institute_mt@bsc.es
