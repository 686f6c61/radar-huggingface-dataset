# kiel2/Kiel-2-Sol

## Resumen

Kiel-2-Sol es un ajuste fino por LoRA de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por KielTech (usuario `kiel2` en Hugging Face) y orientado a un uso empresarial de conversación e instrucciones estructuradas. Se construye sobre la arquitectura Transformer causal de Llama 3.2 3B Instruct y aplica adaptación parametral eficiente (PEFT/LoRA) sobre los módulos de atención y MLP, con el objetivo de reforzar el razonamiento multi-paso, el cumplimiento estricto de formatos (JSON, esquemas de API) y la gestión de diálogos multi-turno.

El entrenamiento se realizó sobre una mezcla curada de 10.000 muestras extraídas de `mlabonne/FineTome-100k` y `Arcee-AI/Llama-3.1-SuperNova-Lite`, en un entorno de 4 bits (NF4) sobre una única GPU NVIDIA T4 de 16 GB de VRAM, con 100 pasos de entrenamiento. El modelo se publica como adaptador PEFT (safetensors) y también en formato GGUF, con licencia Apache 2.0 declarada y soporte únicamente en inglés.

Su relevancia radica en que ofrece un ajuste ligero y desplegable en hardware modesto (una T4 o GPUs de consumo), pensado para integraciones serverless y despliegues con vLLM, aunque el alcance real del ajuste (100 pasos, 10.000 muestras) es limitado y debe evaluarse con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del Hub no está verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (según el ejemplo de vLLM de la model card; el modelo base soporta más, pero no se especifica el contexto efectivo tras el ajuste) |
| Tipos de cuantizacion | 4-bit NormalFloat (NF4) para entrenamiento; GGUF disponible para inferencia; bitsandbytes en vLLM |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un Transformer causal denso de 3.000 millones de parámetros. Sobre él se aplica un ajuste fino PEFT/LoRA con rango `r=16` y `alpha=32`, dirigido a los módulos `q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, tanto la atención como los bloques MLP. El entrenamiento se ejecutó en una única GPU NVIDIA T4 con carga de pesos en 4 bits NF4 y precisión de cálculo `bfloat16`, usando `transformers`, `peft`, `trl` (SFTTrainer) y `bitsandbytes`. El optimizador fue `paged_adamw_8bit`, con tasa de aprendizaje 2e-4, scheduler de decaimiento coseno, batch por dispositivo de 2, acumulación de gradiente de 4 y un máximo de 100 pasos.

Los datos de entrenamiento consisten en una mezcla curada de 10.000 muestras, ingeridas en streaming (`streaming=True`) con la plantilla de chat oficial de Llama 3: `mlabonne/FineTome-100k` (para alineación conversacional y fluidez) y `Arcee-AI/Llama-3.1-SuperNova-Lite` (para razonamiento multi-paso e instrucciones complejas). No se menciona RLHF, DPO ni ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Llama 3.
- Razonamiento multi-paso y resolución de problemas algorítmicos (según la model card, inyectado vía `SuperNova-Lite`).
- Cumplimiento estricto de formatos estructurados: salida JSON, sintaxis de código y esquemas de llamadas a API.
- Gestión de diálogos multi-turno con contexto de hasta 2048 tokens en el ejemplo de despliegue.
- Soporte de tool calling / function calling: no se declara explícitamente; se infiere únicamente por la mención a "API calling schemas", sin confirmación técnica.
- Soporte de agentes y razonamiento multi-paso: parcialmente declarado en la model card, sin evaluación publicada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se declaran visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con una ventana de 2048 tokens, suficiente para sesiones de soporte típicas con historial moderado, y su ajuste sobre `FineTome-100k` favorece un tono conversacional natural.
- Generación de código en producción: su énfasis en sintaxis de código y esquemas de API lo hace apto para asistentes de autocompletado o generación de fragmentos en pipelines de CI/CD, siempre con validación posterior.
- Generación de respuestas JSON estructuradas: útil en backends que necesitan extraer información de texto libre y devolver objetos JSON validables, gracias al entrenamiento orientado a cumplimiento estructural.
- Orquestación de llamadas a API en flujos empresariales: puede actuar como capa de enrutamiento que decide qué endpoint invocar y con qué parámetros, integrándose en motores como vLLM para alto throughput.
- Prototipado rápido en hardware modesto: al ser un adaptador LoRA sobre un modelo de 3B y ofrecerse en GGUF, permite desplegar en una T4, una RTX 3060/4060 o incluso CPU con llama.cpp para demos y pruebas internas.
- Clasificación y etiquetado de tickets o correos: con instrucciones de formato estricto, puede devolver categorías y campos estructurados para sistemas de triaje, aunque requiere validación por el limitado alcance del ajuste.
- Asistente interno de documentación técnica: generación de resúmenes de arquitectura o informes (como el ejemplo de la model card) en entornos controlados con guardarraíles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 3B parámetros; en FP16 requiere aproximadamente 6-7 GB de VRAM, en 8 bits unos 3,5-4 GB y en 4 bits (NF4/GGUF Q4) alrededor de 2-2,5 GB. El adaptador LoRA añade una sobrecarga mínima (rango 16).
- GPU recomendadas: NVIDIA T4 (16 GB), RTX 3060/4060 (12/8 GB), RTX 4090, A10, L4, A100 y H100 para despliegues de mayor throughput. El propio entrenamiento se realizó en una T4, lo que confirma que cabe en GPU de gama media.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores, e incluso en GPUs de 6 GB con cuantización Q4.
- Opciones de despliegue: vLLM (con `quantization="bitsandbytes"`, según el ejemplo de la model card), llama.cpp/Ollama mediante los ficheros GGUF publicados, Hugging Face `transformers` + `peft` para cargar el adaptador, y TGI como alternativa no documentada explícitamente.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kiel-2-Sol | 3B (base) + LoRA r=16 | 2048 (según ejemplo) | Apache 2.0 | Hugging Face (PEFT + GGUF) | Ajuste ligero de 100 pasos sobre Llama 3.2 3B Instruct |
| Llama-3.2-3B-Instruct | 3B | 128k (modelo base) | Llama 3.2 Community License | Hugging Face | Modelo base oficial de Meta, con contexto mucho mayor y licencia más restrictiva |
| Qwen2.5-3B-Instruct | 3B | 32k | Apache 2.0 | Hugging Face | Alternativa multilingüe con licencia permisiva y contexto amplio |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Buen rendimiento en razonamiento y código, con licencia muy permisiva |

La comparativa debe interpretarse con cautela: Kiel-2-Sol hereda las capacidades del modelo base, pero su ajuste es muy acotado (100 pasos, 10.000 muestras) y no hay benchmarks que confirmen mejoras frente a Llama-3.2-3B-Instruct. Además, la licencia Apache 2.0 declarada en el adaptador puede entrar en conflicto con la Llama 3.2 Community License del modelo base, lo que conviene revisar antes de un uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documenta ningún proceso de mitigación específico.
- Riesgo de alucinación: presente, como en cualquier modelo de 3B; el ajuste breve no reduce este riesgo de forma demostrable.
- Limitaciones de contexto e idioma: solo inglés; el contexto efectivo tras el ajuste se cita en 2048 tokens en el ejemplo de despliegue, muy por debajo de los 128k del modelo base.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; el uso comercial debe verificar el cumplimiento de ambas.
- Caveats para producción: el entrenamiento se limitó a 100 pasos y 10.000 muestras, lo que sugiere un ajuste superficial; no hay benchmarks publicados que validen las afirmaciones de "enterprise-grade" o "high-performance". El recuento de parámetros del Hub no está verificado y el tamaño del repositorio (11,9 GB) es desproporcionado para un adaptador LoRA de 3B, lo que puede indicar pesos duplicados o ficheros GGUF adicionales. Se recomienda evaluación propia antes de desplegar en entornos críticos.
- Uso fuera de alcance: no debe emplearse en sistemas de seguridad críticos sin supervisión ni en generación de contenido malicioso, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Sol
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset `mlabonne/FineTome-100k`: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset `Arcee-AI/Llama-3.1-SuperNova-Lite`: https://huggingface.co/datasets/Arcee-AI/Llama-3.1-SuperNova-Lite
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
