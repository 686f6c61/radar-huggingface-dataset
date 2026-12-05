# mrzenin/Decka-4B

## Resumen

Decka-4B es un modelo de lenguaje causal de 4.539.265.536 parámetros (aproximadamente 4,54B) desarrollado por el usuario mrzenin, que parte de empero-ai/Qwen3.8-4B y aplica una ablación de la dirección de rechazo mediante la herramienta Heretic v1.4.0. El resultado es una variante «descensurada» (abliterated) que reduce drásticamente las negativas del modelo original: de 99/100 rechazos a 6/100, con una divergencia KL de 0,0167 respecto al modelo de partida. Está pensado para desarrolladores que necesitan un modelo pequeño, ejecutable en hardware de consumo, sin los filtros de seguridad heredados del ajuste original.

El modelo base, Qwen3.8-4B, es a su vez una destilación de parámetros completos (full fine-tune) del modelo docente Qwen3.8 2.4T A95B hacia la arquitectura densa de Qwen3.5-4B, entrenada sobre aproximadamente 45.000 trazas de cadena de pensamiento (chain-of-thought) destiladas y filtradas por calidad, centradas en matemáticas, razonamiento general y seguimiento de instrucciones. De ahí hereda una ventana de contexto nativa de 262.144 tokens, function calling nativo y un modo de razonamiento que abre cada respuesta con un bloque de etiquetas think.

Su relevancia actual radica en la combinación de tres factores poco habituales en un modelo de este tamaño: contexto extremadamente largo (256K), razonamiento destilado de un docente de escala frontera y ausencia de rechazos por contenido, todo bajo licencia Apache 2.0 y con pesos en safetensors compatibles con transformers, vLLM y SGLang. El repositorio ocupa 18,2 GB y acumula 127 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso de la familia Qwen3.5 (con capas de atención lineal Gated DeltaNet), ruta de texto de una base visión-lenguaje |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No especificados en la model card; al ser safetensors en bf16 se pueden generar GGUF/AWQ/GPTQ con herramientas estándar (no confirmado por el autor) |
| Idiomas soportados | Inglés (en) y chino (zh) según los metadatos; la model card solo declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Decka-4B hereda la arquitectura de Qwen3.5-4B: un transformer causal denso que combina capas de atención estándar con capas de atención lineal basadas en Gated DeltaNet, lo que requiere kernels específicos (flash-linear-attention y causal_conv1d compilado contra la versión de CUDA) para un rendimiento adecuado; sin ellos, las capas lineales caen a operaciones PyTorch lentas y con alto consumo de memoria. El modelo es la ruta de texto de una base visión-lenguaje, por lo que la torre visual existe en el base pero no fue evaluada en este fine-tune.

El entrenamiento del modelo base consistió en una destilación off-policy de parámetros completos (todos los pesos actualizados, no un adaptador LoRA) sobre aproximadamente 45.000 trazas del docente Qwen3.8 2.4T A95B, con filtrado de calidad previo. La innovación principal de Decka-4B es la ablación de la dirección de rechazo aplicada con Heretic v1.4.0, con parámetros documentados (direction_index 20.01, pesos máximos y mínimos por proyección attn.o_proj y mlp.down_proj). El proceso es reproducible: el repositorio incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento destilada: cada respuesta abre con un bloque de etiquetas think aprendido de las trazas del docente.
- Razonamiento matemático (problemas tipo GSM8K) y razonamiento general multidisciplinar (MMLU, 57 materias).
- Function calling nativo según la especificación de Qwen3.5, sin necesidad de wrapper ni fine-tune específico de herramientas.
- Soporte de conversaciones multi-turno con contexto muy largo (262.144 tokens).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.
- Comportamiento descensurado: reduce los rechazos del modelo original de 99/100 a 6/100, manteniendo una divergencia KL baja (0,0167) respecto al base.
- Reproducibilidad del proceso de ablación documentada en el repositorio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación de la dirección de rechazo comparando directamente con empero-ai/Qwen3.8-4B, con métricas de rechazo y divergencia KL ya publicadas.
- Generación de código y scripting en local: con 4,54B parámetros en bf16 cabe en unos 8 GB de VRAM, por lo que se puede integrar en flujos de autocompletado o generación de scripts en estaciones de trabajo sin GPU de datacenter.
- Asistentes conversacionales de dominio cerrado: el contexto de 262.144 tokens permite cargar manuales, documentación o historiales extensos en una sola ventana sin técnicas de recuperación.
- Procesamiento de documentos largos en inglés o chino: resumen, extracción de entidades y preguntas sobre contratos, informes o código fuente que superen los 100.000 tokens.
- Pipelines de agentes con tool calling: el soporte nativo de function calling permite construir agentes multi-paso que invocan APIs o ejecutan herramientas sin capas intermedias.
- Entornos con restricciones de censura: aplicaciones de escritura creativa, roleplay o investigación que requieran respuestas sin negativas por contenido, asumiendo la responsabilidad legal y ética del despliegue.
- Prototipado rápido en portátiles: al ser un modelo de 4B, se puede servir con llama.cpp u Ollama en CPU o GPU integrada para pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base empero-ai/Qwen3.8-4B, no a la variante descensurada. Se midieron con lm-evaluation-harness, backend de Hugging Face, protocolos CoT y muestreo temperature=0.6, top_p=0.95, top_k=20.

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

Para Decka-4B solo se publican las métricas de ablación: divergencia KL de 0,0167 frente al modelo original y 6/100 rechazos frente a 99/100 del original. No se han publicado resultados de benchmarks de razonamiento específicos para la variante descensurada en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9 GB para los pesos (4,54B parámetros x 2 bytes), más overhead de activaciones y caché KV; el autor indica que bf16 cabe en unos 8 GB, lo que sugiere cuantización o gestión agresiva de memoria.
- Cuantización a 8 bits: alrededor de 5 GB; a 4 bits: alrededor de 2,5-3 GB, viable en GPUs de consumo con 6-8 GB.
- GPUs recomendadas: A100 o H100 para contexto completo de 262K tokens y throughput alto; RTX 4090 (24 GB) para bf16 con contexto largo; RTX 3060/4060 Ti (8-16 GB) para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, especialmente con cuantización.
- Opciones de despliegue: transformers (requiere versión reciente con soporte Qwen3.5), vLLM, SGLang, llama.cpp y Ollama (previa conversión a GGUF), TGI no confirmado.
- Dependencias críticas: kernels flash-linear-attention y causal_conv1d compilados contra la versión de CUDA; sin ellos el rendimiento cae drásticamente en las capas de atención lineal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Decka-4B | 4,54B | 262.144 | Apache 2.0 | Descensurado (6/100 rechazos), KL 0,0167 frente al base |
| empero-ai/Qwen3.8-4B | 4B | 262.144 | Apache 2.0 | Modelo original con filtros; 99/100 rechazos; MMLU CoT 0,553 |
| Qwen/Qwen3.5-4B | 4B | 262.144 | Apache 2.0 | Base no destilado; GSM8K 0,850, MMLU CoT 0,354 |
| empero-ai/Qwen3.8-9B | 9B | 262.144 | Apache 2.0 | Misma familia, recomendado por el autor para código; mayor VRAM |

## Limitaciones y advertencias

- La ablación de rechazo elimina filtros de seguridad: el modelo puede generar contenido dañino, ilegal o explícito. El despliegue en producción exige revisión legal y ética propia.
- Riesgo de alucinación inherente a un modelo de 4B destilado; el contexto largo no garantiza fidelidad a los documentos.
- El modelo base pierde rendimiento en GSM8K frente a Qwen3.5-4B (-0,065 en exact_match), por lo que no es la mejor opción para matemáticas de precisión.
- Capacidades de código no evaluadas; el autor recomienda Qwen3.8-9B para el mejor rendimiento en código de la familia.
- Idiomas limitados a inglés y chino; no hay evidencia de calidad en castellano.
- La torre de visión existe en el base pero no fue evaluada en este fine-tune; el uso multimodal no está validado.
- La decodificación greedy en generaciones largas produce bucles de repetición; se recomienda muestreo con temperature=0.6, top_p=0.95, top_k=20.
- Es necesario eliminar el bloque de etiquetas think antes de mostrar la salida al usuario final.
- El repositorio tiene solo 127 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- Sin kernels flash-linear-attention y causal_conv1d, el rendimiento y el consumo de memoria se degradan notablemente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrzenin/Decka-4B
- Modelo base empero-ai/Qwen3.8-4B: https://huggingface.co/empero-ai/Qwen3.8-4B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo recomendado para código empero-ai/Qwen3.8-9B: https://huggingface.co/empero-ai/Qwen3.8-9B
- Heretic: https://heretic-project.org
- Empero: https://empero.org
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
