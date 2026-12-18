# M-TAQI-STUDIO/LYRA-QWEEN-PRO

## Resumen

LYRA-QWEEN-PRO es un modelo de generación de texto publicado por M-TAQI-STUDIO (Muhammad Taqi) en el Hub de Hugging Face. Se trata de un fine-tuning sobre `muhammad-taqi512/LYRA-QWEEN-PRO`, que a su vez deriva de la familia Qwen2, según indican los tags de arquitectura (`qwen2`) y la librería `transformers`. Con 72.706.203.648 parámetros totales (aproximadamente 72,7 mil millones), se sitúa en la categoría de modelos de gran escala orientados a conversación y chat en inglés.

El modelo está pensado para generación de texto y conversación multi-turno, con soporte de plantilla de chat (`apply_chat_template`) y una ventana de contexto configurada de 32.768 tokens, ampliable mediante YaRN (factor 4.0) para entradas más largas. Su relevancia es limitada: el repositorio no registra descargas ni likes, no publica benchmarks y la model card es esencialmente una plantilla de Qwen2 con el nombre del autor sustituido, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

La licencia declarada es `qwen` (etiquetada como `other` en el Hub), lo que implica que las condiciones de uso vienen determinadas por la licencia de la familia Qwen y no por una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 |
| Parametros totales | 72.706.203.648 (≈72,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ampliable con YaRN, factor 4.0) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión completa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen (`license: other`, `license_name: qwen`) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 145,4 GB |
| Modelo base | muhammad-taqi512/LYRA-QWEEN-PRO |
| Libreria | transformers (>= 4.37.0) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen2, tal como reflejan el tag `qwen2` y el requisito de `transformers>=4.37.0` (con versiones anteriores se produce el error `KeyError: 'qwen2'`). El modelo es un fine-tuning de `muhammad-taqi512/LYRA-QWEEN-PRO`, según los metadatos `base_model` y `base_model:finetune`. No se documenta si el ajuste se realizó mediante SFT, RLHF o DPO, ni el número de tokens de entrenamiento, la composición del dataset o si hubo mezcla con datos sintéticos.

La única innovación técnica documentada es el uso de YaRN (extensión de contexto por escalado de RoPE) para manejar entradas superiores a 32.768 tokens, configurable en `config.json` con `factor: 4.0`, `original_max_position_embeddings: 32768` y `type: yarn`. No se mencionan decodificación especulativa, atención lineal, ni arquitecturas híbridas.

## Capacidades

- Generación de texto en inglés con plantilla de chat (`apply_chat_template`) y roles de sistema, usuario y asistente.
- Conversación multi-turno con contexto de hasta 32.768 tokens, ampliable mediante YaRN.
- Razonamiento y generación de código: no documentado explícitamente en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo pensamiento, visión, audio): no documentadas.
- Uso mediante la librería `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, y compatibilidad con Text Generation Inference y endpoints compatibles según los tags del Hub.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno mediante la plantilla de chat y una ventana de 32.768 tokens, adecuado para prototipos de atención al cliente en inglés donde el contexto acumulado sea moderado.
- Resumen de documentos largos: con YaRN activado (factor 4.0) puede procesar entradas que superen los 32.768 tokens, útil para resumir informes o artículos extensos en inglés.
- Generación de texto creativo y redacción: el pipeline `text-generation` y el formato chat permiten usarlo para borradores, reescritura y generación de contenido en inglés.
- Prototipado de chatbots con `transformers`: la integración directa con `AutoModelForCausalLM` y `apply_chat_template` facilita experimentos de investigación sin infraestructura adicional.
- Evaluación comparativa de fine-tunings: al ser un ajuste sobre un modelo base Qwen2, sirve como caso de estudio para medir el efecto de fine-tunings comunitarios frente al modelo original.
- Despliegue en endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` permiten servir el modelo en infraestructura de Hugging Face o compatible con TGI, siempre que se disponga de hardware suficiente para 72,7 B de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 145 GB solo para pesos, más overhead de activaciones y KV cache; se necesita al menos una GPU de 80 GB en configuración multi-GPU (por ejemplo, 2× A100 80 GB o 2× H100 80 GB) o una H200/B200 de mayor capacidad.
- Cuantización: no se distribuyen versiones GGUF ni cuantizadas en el repositorio; sería necesario generarlas localmente (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos, aunque no hay garantía de soporte documentado para Qwen2 a 72 B en todas las herramientas.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, B200 en configuraciones multi-GPU; no cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización agresiva no oficial.
- Opciones de despliegue: `transformers` (recomendado por el autor), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles del Hub. No se documenta soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LYRA-QWEEN-PRO (este) | ≈72,7 B | 32.768 (YaRN) | Qwen (`other`) | Hub HF, 0 descargas | Fine-tuning comunitario sin benchmarks |
| Qwen2-72B (familia base) | ≈72,7 B | 32.768 (hasta 131.072 con YaRN) | Qwen | Hub HF, ampliamente usado | Modelo oficial con benchmarks publicados |
| Qwen2.5-72B | ≈72,7 B | 131.072 | Qwen | Hub HF, ampliamente usado | Versión posterior con mejor rendimiento documentado |
| Llama-3.1-70B | ≈70 B | 131.072 | Llama 3.1 Community | Hub HF, ampliamente usado | Alternativa de tamaño similar con benchmarks públicos |

La comparativa se basa en datos públicos de la familia Qwen2 y modelos de tamaño equivalente; no hay benchmarks del modelo evaluado que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que impide estimar su calidad real frente al modelo base.
- Model card plantilla: el README es esencialmente el de Qwen2 con el nombre del autor sustituido, incluyendo la frase "You are Qwen, created by MUHAMMAD TAQI", lo que sugiere una personalización superficial y no un ajuste documentado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación externa.
- Sesgos conocidos: no documentados; al derivar de Qwen2 y estar entrenado solo en inglés, es previsible que herede sesgos del modelo base y tenga un rendimiento pobre fuera del inglés.
- Riesgo de alucinación: no evaluado; los modelos de 72 B sin ajuste de alineación documentado pueden alucinar en tareas factuales.
- Limitación de idioma: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia Qwen (`other`) impone condiciones específicas de uso comercial que deben revisarse antes de desplegar el modelo en producción; no es una licencia permisiva estándar.
- Tamaño del repositorio (145,4 GB) y ausencia de cuantizaciones oficiales: dificulta el despliegue en infraestructura modesta y obliga a generar cuantizaciones propias.
- Fecha de creación futura (2026-12-18) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio antes de confiar en él.
- Requisito de `transformers>=4.37.0`: versiones anteriores fallan con `KeyError: 'qwen2'`.

## Enlaces

- Hugging Face: https://huggingface.co/M-TAQI-STUDIO/LYRA-QWEEN-PRO
- Modelo base declarado: https://huggingface.co/muhammad-taqi512/LYRA-QWEEN-PRO
- Paper de YaRN: https://arxiv.org/abs/2309.00071
