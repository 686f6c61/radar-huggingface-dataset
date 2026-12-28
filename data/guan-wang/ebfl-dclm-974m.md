# guan-wang/EBFL-DCLM-974M

## Resumen

EBFL-DCLM-974M es un modelo de lenguaje de 974 millones de parámetros publicado por el autor guan-wang dentro del marco Energy-based Foundation Learning (EBFL), una propuesta de aprendizaje basado en energía para modelos fundacionales. El modelo se distribuye como modelo de tipo masked language modeling (pipeline `fill-mask`) con arquitectura personalizada implementada en código remoto (`trust_remote_code=True`), y se acompaña del trabajo *Evidence for Scalable Energy-based Foundation Learning*.

El entrenamiento se realizó en etapa de pre-training sobre DCLM-Baseline con 10.000 millones de tokens, con un backbone transformer de 26 bloques, dimensión de embedding de 1664, 13 cabezas de atención, ventana de contexto de 2048 tokens y vocabulario de 32768 entradas. El repositorio ocupa 3,9 GB e incluye pesos en `safetensors`, configuración y código de modelado propios, además de activos de tokenizer para evaluación en bits por byte (BPB).

Su relevancia ahora es experimental y de investigación: explora si el paradigma de energía puede escalar como alternativa a los objetivos autorregresivos o de enmascaramiento convencionales, y lo hace con un tamaño intermedio (974M) entrenado con un presupuesto de datos de 10B tokens. Es un modelo recién publicado (28 de diciembre de 2026), con cero descargas y cero likes en el momento de redactar esta ficha, y sin idiomas declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer + cabeza de energía + cabeza generativa (variante `d26`); arquitectura personalizada con código remoto |
| Parametros totales | 973.749.504 según metadatos del Hub; la model card indica 973.643.009 parámetros entrenables |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors sin versiones cuantizadas) |
| Idiomas soportados | No disponible (no declarados en los metadatos ni en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) más código Python remoto (`modeling_ebfm.py`, `configuration_ebfm.py`) |

Detalles adicionales de configuración: 26 bloques transformer, dimensión de embedding de 1664, 13 cabezas de atención, vocabulario de 32768 tokens y pipeline declarado `fill-mask`.

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer de 26 bloques con dimensión de embedding de 1664 y 13 cabezas de atención, sobre el que se añaden dos cabezas: una cabeza de energía y una cabeza generativa. Esta combinación es la que da nombre al paradigma Energy-based Foundation Learning (EBFL / EBFM), en el que la función de energía modela la compatibilidad entre entradas y salidas en lugar de limitarse a una distribución condicional clásica. La implementación no es estándar de `transformers`: requiere cargar código remoto del repositorio (`modeling_ebfm.py` y `configuration_ebfm.py`) con `trust_remote_code=True`, y el pipeline declarado es `fill-mask`, orientado a predicción de tokens enmascarados.

El entrenamiento corresponde a una etapa de pre-training sobre DCLM-Baseline con 10.000 millones de tokens. No se documentan en la información disponible detalles sobre la composición del dataset, el uso de RLHF, DPO u otras fases de alineación, ni innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio incluye `token_bytes.pt` y un tokenizer basado en `tiktoken`, coherente con la evaluación en bits por byte (BPB) que suele usarse en modelos entrenados sobre DCLM.

## Capacidades

- Rellenado de tokens enmascarados (`fill-mask`), tarea principal declarada en el pipeline del Hub.
- Modelado de lenguaje general sobre texto en inglés presumiblemente, dado el corpus DCLM-Baseline, aunque el idioma no está declarado explícitamente en los metadatos.
- Representación basada en energía: la cabeza de energía permite puntuar compatibilidades entre entradas, lo que abre la puerta a tareas de puntuación y reranking, aunque no se documentan evaluaciones específicas.
- Cabeza generativa adicional, según la descripción de la arquitectura, si bien no se detalla su modo de uso en inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo de pensamiento ni capacidades multilingües específicas.

## Casos de uso

- Predicción de tokens enmascarados para investigación en modelos de energía: sirve como banco de pruebas para comparar el paradigma EBFL frente a objetivos de enmascaramiento estándar con un presupuesto de cómputo manejable (974M parámetros, 10B tokens).
- Evaluación reproducible en bits por byte (BPB): el repositorio incluye `token_bytes.pt` y tokenizer `tiktoken`, lo que facilita reproducir métricas de compresión de lenguaje sobre DCLM-Baseline y comparar con modelos de tamaño similar.
- Estudio de arquitecturas personalizadas en `transformers`: al requerir `trust_remote_code=True`, es un caso práctico para desarrolladores que quieren inspeccionar cómo se integran cabezas de energía y generativas en el ecosistema de Hugging Face.
- Prototipado de scoring de candidatos: la cabeza de energía puede emplearse para puntuar alternativas en tareas de completado, siempre que se valide empíricamente en el caso concreto, ya que no hay benchmarks publicados.
- Base para fine-tuning de bajo coste en investigación académica: con 974M parámetros y licencia MIT, el ajuste completo o con adaptadores sobre una GPU de gama alta es viable para experimentos de dominio específico.
- Referencia en estudios de escalado de objetivos basados en energía: el informe asociado *Evidence for Scalable Energy-based Foundation Learning* lo sitúa como evidencia empírica en la discusión sobre si el aprendizaje basado en energía escala con datos y parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en precisión completa (fp32): unos 3,9 GB solo de pesos (coherente con el tamaño del repositorio), más activaciones; del orden de 6-8 GB en inferencia con lotes pequeños.
- VRAM estimada en fp16/bf16: alrededor de 2 GB de pesos, con margen para activaciones y KV cache sobre 2048 tokens; cabría en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16/bf16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090); A100 o H100 solo serían necesarias para entrenamiento o ajuste fino.
- Compatibilidad con GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más en fp16/bf16, y en 16 GB con comodidad; no hay versiones GGUF publicadas, por lo que la cuantización de 4 bits requeriría convertir los pesos manualmente.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True` (método documentado por el autor, con `AutoModelForMaskedLM` y `AutoTokenizer`); no se documenta soporte en vLLM, TGI, llama.cpp ni Ollama, y la arquitectura personalizada complica su integración directa en esos motores.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación se limita a características estructurales frente a modelos de enmascaramiento de tamaño comparable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EBFL-DCLM-974M | 974M | 2048 | MIT | safetensors + código remoto | Arquitectura de energía personalizada, pre-training sobre DCLM-Baseline (10B tokens), sin benchmarks publicados |
| RoBERTa-base | 125M | 512 | MIT | safetensors | Modelo de enmascaramiento estándar, ampliamente evaluado y soportado de forma nativa |
| ModernBERT-base | 149M | 8192 | Apache 2.0 | safetensors | Enmascaramiento con contexto largo y soporte nativo en `transformers` |
| DeBERTa-v3-base | 184M | 512 | MIT | safetensors | Buen rendimiento en NLU con enmascaramiento, sin código remoto |

La comparación de rendimiento con estas alternativas no está disponible; el modelo EBFL destaca por su paradigma de energía, su contexto de 2048 tokens y la necesidad de ejecutar código remoto, no por métricas publicadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos estándar de tamaño similar, por lo que no debe asumirse un rendimiento competitivo.
- Modelo experimental de investigación: publicado como evidencia de un paradigma (EBFL), no como modelo listo para producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio del autor; conviene auditar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en entornos sensibles.
- Idiomas no declarados: el entrenamiento sobre DCLM-Baseline sugiere predominio del inglés, pero no hay confirmación oficial ni evaluación multilingüe.
- Contexto limitado a 2048 tokens, insuficiente para tareas de documentos largos o conversaciones multi-turno extensas.
- No se documentan fases de alineación (RLHF/DPO) ni mitigaciones de sesgos; es esperable un riesgo de alucinación y sesgos heredados del corpus de pre-training, sin cuantificar.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; el cumplimiento de la licencia exige conservar el aviso de copyright.
- Sin versiones cuantizadas oficiales (GGUF, AWQ, GPTQ): el despliegue en entornos con poca VRAM requiere conversión manual y validación de que la arquitectura personalizada es compatible con el motor elegido.
- Repositorio con cero descargas y cero likes en el momento de la publicación: no existe comunidad ni validación externa que respalde el funcionamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-DCLM-974M
- Repositorio de código: https://github.com/datamllab/openebfm
- Colección de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Colección de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
