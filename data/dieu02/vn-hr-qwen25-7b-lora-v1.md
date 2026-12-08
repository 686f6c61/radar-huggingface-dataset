# Dieu02/vn-hr-qwen25-7b-lora-v1

## Resumen

El modelo `Dieu02/vn-hr-qwen25-7b-lora-v1` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, que a su vez es una versión cuantizada a 4 bits del Qwen2.5-7B-Instruct de Alibaba. Lo desarrolla el usuario Dieu02 y se distribuye bajo licencia Apache 2.0. El nombre sugiere una especialización en el ámbito de recursos humanos ("hr") y posiblemente en vietnamita ("vn"), aunque la model card no documenta explícitamente el corpus de entrenamiento ni la tarea concreta.

Se trata de un adaptador LoRA (los tags incluyen `unsloth` y `trl`) entrenado con la librería Unsloth, que acelera el ajuste fino de modelos Qwen2. El repositorio ocupa solo 0,2 GB, lo que confirma que contiene únicamente los pesos del adaptador y no el modelo completo. La relevancia de esta ficha es limitada: es un experimento de ajuste fino de autor individual, con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica sustantiva.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.600 millones de parámetros y una ventana de contexto de 32.768 tokens (característica del modelo base). Sin embargo, al no publicarse detalles del dataset de ajuste ni resultados de evaluación, cualquier uso en producción debe considerarse con cautela y validarse empíricamente antes de desplegarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre base cuantizada a 4 bits |
| Parámetros totales | 7.600 millones (heredados del modelo base Qwen2.5-7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B) |
| Tipos de cuantización | El adaptador se entrenó sobre base bnb-4bit; no se publican pesos GGUF ni otras cuantizaciones del adaptador |
| Idiomas soportados | en (según la model card); el modelo base Qwen2.5 soporta multitud de idiomas, pero el ajuste se declara solo en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, una versión del Qwen2.5-7B-Instruct cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth. La arquitectura subyacente es un transformer decoder-only con atención por rotación posicional (RoPE), normalización RMSNorm y activación SwiGLU, propia de la familia Qwen2. El entrenamiento se realizó con las librerías Unsloth y TRL, que según la model card permiten un entrenamiento "2x más rápido" (sin especificar hardware ni duración).

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se detalla la configuración del LoRA (rango, alpha, módulos objetivo). Esta ausencia de información impide evaluar la calidad y el alcance real del ajuste, y limita su reproducibilidad.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen2.5-7B-Instruct.
- Respuesta a instrucciones y conversaciones multi-turno, siempre que el ajuste no haya degradado esta capacidad.
- Soporte de tool calling y function calling (capacidad del modelo base, no verificada tras el ajuste).
- Capacidades multilingües del modelo base (Qwen2.5 soporta decenas de idiomas), aunque el ajuste se declara solo en inglés.
- Posible especialización en dominio de recursos humanos ("hr" en el nombre), no documentada ni evaluada.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado de asistentes de RR. HH.: dado el nombre del modelo, podría emplearse para responder preguntas sobre políticas internas, siempre que se valide primero la calidad del ajuste con un conjunto de evaluación propio.
- Experimentación académica con LoRA: sirve como ejemplo de flujo de trabajo Unsloth + TRL para ajustar Qwen2.5-7B en 4 bits, replicable en una sola GPU consumer.
- Generación de borradores de textos administrativos: descripciones de puesto, correos de reclutamiento o resúmenes de candidaturas, con revisión humana obligatoria.
- Base para ajustes posteriores: al ser un adaptador pequeño (0,2 GB), puede combinarse con otros adaptadores LoRA o servir de punto de partida para especializaciones adicionales.
- Evaluación comparativa de adaptadores: útil en pipelines de investigación que comparan distintos fine-tunes sobre el mismo modelo base.
- Clasificación y extracción de información en textos de RR. HH.: con prompting adecuado, podría extraer entidades (puestos, fechas, requisitos) de currículos o descripciones de empleo, previa validación.
- Despliegue en entornos con recursos limitados: al partir de una base 4-bit, puede ejecutarse en GPUs de 16-24 GB, lo que facilita pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluación, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 4-5 GB de pesos; sumando el adaptador y el contexto, se estiman 8-12 GB para secuencias moderadas y hasta 16-24 GB con contexto largo (32k tokens).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 para inferencia en 4 bits; A100 o H100 si se despliega en precisión completa (fp16/bf16, ~15 GB de pesos) o con lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que se mantenga la cuantización 4 bits.
- Opciones de despliegue: transformers + bitsandbytes, vLLM (si se fusiona el adaptador y se convierte a un formato compatible), llama.cpp u Ollama (requiere convertir y fusionar el adaptador a GGUF), TGI (el tag `text-generation-inference` está presente).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dieu02/vn-hr-qwen25-7b-lora-v1 | 7,6 B (adaptador LoRA) | 32.768 | Apache 2.0 | Hugging Face (0 descargas) | Ajuste no documentado ni evaluado |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, muy extendido | Modelo base oficial, con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista de tamaño similar |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 | Llama 3.1 Community License | Hugging Face | Contexto mayor, licencia con restricciones |

La comparación directa con el modelo base Qwen2.5-7B-Instruct es la más relevante: este adaptador no aporta mejoras documentadas y, en cambio, introduce un ajuste no verificado que podría degradar capacidades generales. Para uso en producción, el modelo base oficial es la opción recomendada salvo que se valide empíricamente la mejora en el dominio de RR. HH.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, la configuración del LoRA y los criterios de evaluación.
- Riesgo de degradación de capacidades generales (olvido catastrófico) tras el ajuste, no cuantificado.
- Riesgo de alucinación inherente a los modelos de 7 B, agravado por la falta de evaluación.
- El ajuste se declara solo en inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Sesgos desconocidos: al no documentarse el corpus, no puede evaluarse el sesgo introducido.
- El repositorio contiene solo el adaptador LoRA; es necesario descargar el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` para usarlo.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías técnicas hace desaconsejable su despliegue en producción sin una evaluación previa exhaustiva.
- El modelo base cuantizado a 4 bits puede introducir pérdida de precisión adicional respecto al Qwen2.5-7B-Instruct original.

## Enlaces

- [Hugging Face: Dieu02/vn-hr-qwen25-7b-lora-v1](https://huggingface.co/Dieu02/vn-hr-qwen25-7b-lora-v1)
- [Modelo base: unsloth/Qwen2.5-7B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Modelo original Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
