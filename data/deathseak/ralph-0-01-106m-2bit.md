# DeathSeak/Ralph-0.01-106M-2bit

## Resumen

Ralph-0.01-106M (2-Bit Native) es un modelo de lenguaje causal de 106,4 millones de parametros desarrollado por DeathSeak (Debmalya Pyne, estudiante de grado en el Heritage Institute of Technology de Kolkata) y publicado en Hugging Face bajo licencia MIT. Su propuesta diferencial no es el tamano, sino el metodo de entrenamiento: se entreno desde cero con pesos cuantizados de forma nativa a 2,00 bits por peso en las proyecciones lineales no de embedding, sobre 1.500 millones de tokens con licencia abierta y en un TPU v6e-4 de Google Cloud usando JAX puro.

El interes actual del modelo es de investigacion y reproducibilidad: demuestra que un entrenamiento nativo a 2 bits puede igualar a un control en BF16 (16 bits) en la suite zero-shot de EleutherAI lm-eval, con un promedio de 43,27 % frente a 43,00 % en siete tareas. Los pesos se exportan de forma descomprimida a FP16 en `model.safetensors` (212,8 MB) junto con un wrapper minimo de inferencia en PyTorch que requiere `trust_remote_code=True`.

Es, por tanto, una pieza de laboratorio para estudiar cuantizacion extremadamente agresiva y eficiencia de entrenamiento, no un modelo pensado para produccion: 106 millones de parametros, contexto de 2.048 tokens y solo ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`RalphForCausalLM`), 12 capas en 3 macro-bloques de 4, H=768, FFN=1536 |
| Parametros totales | 106.390.320 (embeddings de entrada/salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | Entrenamiento nativo a 2,00 bits por peso en capas lineales no de embedding; pesos exportados en FP16 descomprimido |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 212,8 MB), codigo Python con `custom_code` / `trust_remote_code=True` |
| Vocabulario | 49.152 tokens |
| Precision de entrenamiento | 2,00 bpw (nativo) |
| Hardware de entrenamiento | Google Cloud TPU v6e-4, JAX puro |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer causal con 12 capas organizadas en tres macro-bloques de cuatro capas, dimension oculta de 768 y capa feed-forward de 1.536. La atencion usa agrupacion de consultas (GQA) con 12 cabezas de consulta y 4 de clave/valor, `head_dim=64`, y un esquema mixto 3:1 de atencion con ventana deslizante y RoPE (W=512) alternada con atencion global sin RoPE (NoPE). Sobre esa base se anaden varias innovaciones de estabilizacion y flujo de senal: residuales por bloque (Block AttnRes), residuales de valor SkipV1, convoluciones causales depthwise de 4 tomas (Canon-ABC), atencion con compuerta de salida (OGA), QK-RMSNorm y SubLN. La capa feed-forward utiliza una variante ReGLU al cuadrado con SubLN (`ffn_type="reglu2"`).

El entrenamiento se realizo desde cero con pesos nativos de 2,00 bits en las proyecciones lineales no de embedding, sobre 1.500 millones de tokens de licencia abierta, con `seq_len=1024`, `global_batch=256` y 5.723 pasos, en TPU v6e-4 con JAX. El control en BF16 se entreno con el mismo presupuesto de tokens y pasos, lo que permite una comparacion controlada del efecto de la cuantizacion nativa. No se documenta en la informacion disponible si hubo fases de ajuste fino supervisado, RLHF o DPO, ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 2.048 tokens.
- Razonamiento basico de sentido comun y respuesta a preguntas zero-shot, evaluado en PIQA, ARC-Easy, ARC-C, HellaSwag, WinoGrande, OpenBookQA y BoolQ.
- Capacidad de modelado de lenguaje en contexto largo relativo a su escala (ventana deslizante de 512 tokens combinada con atencion global).
- Inferencia en `transformers` mediante `AutoModelForCausalLM` con `trust_remote_code=True` y wrapper PyTorch minimo incluido en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni capacidades multilingues mas alla del ingles.
- No se documenta soporte de decodificacion especulativa ni aceleracion especifica de inferencia.

## Casos de uso

- Investigacion sobre cuantizacion nativa: reproducir el experimento de entrenamiento a 2 bits frente al control BF16 usando el mismo presupuesto de 1.500 millones de tokens y la misma configuracion de lm-eval, para estudiar la degradacion (o ausencia de ella) en tareas de sentido comun.
- Evaluacion comparativa de tecnicas de arquitectura: servir como banco de pruebas para medir el efecto de componentes como Block AttnRes, SkipV1, Canon-ABC, OGA o SubLN-ReGLU2 en un modelo de 106 millones de parametros entrenable en un solo TPU v6e-4.
- Docencia y formacion en eficiencia de LLM: el modelo cabe en 0,2 GB de repositorio y se carga en FP16 en GPU de consumo, lo que permite ilustrar en clase conceptos de bpw, GQA, atencion deslizante y cuantizacion.
- Generacion de texto de baja latencia en entornos con recursos muy limitados: con 106 millones de parametros y contexto de 2.048 tokens puede ejecutarse en CPU o en GPU integrada para tareas de autocompletado o generacion corta en ingles.
- Baseline para pipelines de evaluacion: integrarse en un harness de lm-evaluation-harness como referencia de modelo pequeno entrenado a baja precision antes de escalar a modelos mayores.
- Estudio de reproducibilidad en JAX/TPU: el codigo y los pesos permiten verificar resultados de entrenamiento en hardware TPU frente a implementaciones en PyTorch, dado que el modelo se exporta a FP16 estandar.

## Benchmarks y rendimiento

Resultados zero-shot de EleutherAI `lm-evaluation-harness` (`--max-batch-size 256`, `seq_len=1024`, `global_batch=256`, 5.723 pasos) sobre el mismo presupuesto de 1.500 millones de tokens:

| Modelo | bpw | PIQA | ARC-E | ARC-C | HellaSwag | WinoGrande | OBQA | BoolQ | 6 tareas sin BoolQ | Media 7 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ralph-0.01-106M (2-Bit Native) | 2,00 | 60,12 | 44,57 | 25,09 | 29,50 | 52,25 | 30,80 | 60,55 | 40,39 % | 43,27 % |
| Ralph-0.01-106M (BF16 Control) | 16,00 | 61,26 | 44,87 | 25,60 | 30,40 | 49,57 | 30,60 | 58,69 | 40,38 % | 43,00 % |

La comparacion directa con el control BF16 muestra paridad practica en la media de siete tareas (43,27 % frente a 43,00 %) y en la media de seis tareas excluyendo BoolQ (40,39 % frente a 40,38 %). No se han publicado resultados de benchmarks frente a otros modelos de la misma escala en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP16 (212,8 MB de pesos mas activaciones y cache KV para contexto de 2.048 tokens con GQA 12Q/4KV).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es demasiado pequeno para aprovechar A100 o H100 en un solo flujo, aunque puede usarse para pruebas de throughput por lotes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado su tamano de 106 millones de parametros.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `torch_dtype=torch.float16`; no se documenta soporte en vLLM, TGI, llama.cpp u Ollama, ya que los pesos se distribuyen en FP16 y no en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoria en la informacion disponible. Como referencia de categoria, Ralph-0.01-106M se situa en la franja de modelos causales de ~100 millones de parametros (tipo GPT-2 small o Pythia-70M/160M), pero la informacion proporcionada no incluye datos de benchmarks de esos modelos para una comparacion directa.

| Aspecto | Ralph-0.01-106M (2-Bit Native) | Alternativas de ~100M |
|---|---|---|
| Parametros | 106,4 M | no disponible en la informacion |
| Contexto | 2.048 tokens | no disponible en la informacion |
| Entrenamiento a baja precision | Nativo a 2,00 bpw | no disponible en la informacion |
| Licencia | MIT | no disponible en la informacion |
| Benchmarks comparativos | Solo frente a su control BF16 | no disponible en la informacion |

## Limitaciones y advertencias

- El modelo tiene solo 106 millones de parametros y 1.500 millones de tokens de entrenamiento: su calidad linguistica y de razonamiento es propia de un modelo de laboratorio, no de un asistente general.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de documentos largos o conversaciones extensas.
- Riesgo de alucinacion alto por escala y por el limitado corpus de entrenamiento; no debe usarse para generacion factual sin verificacion.
- La cuantizacion nativa a 2 bits puede introducir sesgos y artefactos no caracterizados; la model card no documenta analisis de sesgos.
- Los pesos se distribuyen descomprimidos en FP16, por lo que el beneficio de memoria de la cuantizacion a 2 bits no se traslada directamente a la inferencia con `transformers`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno de inferencia; conviene revisar el wrapper antes de usarlo en produccion.
- No se documentan datos sobre tool calling, agentes, seguridad o filtrado de contenido; no es adecuado como componente de sistemas en produccion sin capas adicionales de control.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de evaluaciones de robustez desaconseja su uso fuera de contextos de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeathSeak/Ralph-0.01-106M-2bit
- Licencia MIT del repositorio: https://huggingface.co/DeathSeak/Ralph-0.01-106M-2bit/blob/main/LICENSE
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Perfil del autor en Hugging Face: https://huggingface.co/DeathSeak
