# mradermacher/SuperMente-7B-v2-GGUF

## Resumen
SuperMente-7B-v2-GGUF es la versión cuantizada en formato GGUF del modelo SuperMente-7B-v2, un merge de modelos de 7B desarrollado originalmente por Kukedlc y empaquetado para inferencia local por mradermacher. El modelo base se construye mediante la técnica de fusión de pesos (merge) combinando tres modelos: NousResearch/Hermes-2-Pro-Mistral-7B, mlabonne/AlphaMonarch-7B y Weyaxi/Einstein-v4-7B, lo que sugiere un intento de aunar capacidades conversacionales, de razonamiento y de instrucciones en un único checkpoint de 7.241.732.096 parámetros.

La relevancia de esta ficha radica en que ofrece un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta f16) listas para usar con llama.cpp y herramientas derivadas como Ollama o LM Studio, lo que permite desplegar el modelo en hardware de consumo. El modelo está orientado a conversación en inglés y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

No obstante, la información pública disponible es limitada: la model card del cuantizador es fundamentalmente logística (lista de cuantizaciones, instrucciones de uso de GGUF) y no incluye datos sobre arquitectura detallada, contexto, dataset de entrenamiento ni benchmarks. Esta ficha refleja esa escasez de datos de forma explícita, marcando como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B, inferida de los modelos base del merge; no confirmada en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (2.8 GB), Q3_K_S (3.3 GB), Q3_K_M (3.6 GB), Q3_K_L (3.9 GB), IQ4_XS (4.0 GB), Q4_K_S (4.2 GB), Q4_K_M (4.5 GB), Q5_K_S (5.1 GB), Q5_K_M (5.2 GB), Q6_K (6.0 GB), Q8_0 (7.8 GB), f16 (14.6 GB); también disponibles cuantizaciones con imatrix en el repo i1 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base SuperMente-7B-v2 es un merge construido con mergekit/lazymergekit a partir de tres checkpoints de 7B: NousResearch/Hermes-2-Pro-Mistral-7B, mlabonne/AlphaMonarch-7B y Weyaxi/Einstein-v4-7B. Los tres derivan de la familia Mistral-7B, por lo que la arquitectura subyacente es un transformer decoder-only con atención de ventana deslizante y RoPE, aunque la model card no detalla la configuración exacta de capas, cabezas ni dimensión oculta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o SFT posteriores al merge. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El cuantizador mradermacher aplica cuantización estática (quantize_version 2, output_tensor_quantised 1) y ofrece además una variante con imatrix (i1) para mayor calidad en tamaños pequeños, pero no se publican detalles sobre el proceso de calibración.

## Capacidades
- Generación de texto conversacional en inglés, orientada a instrucciones y diálogo multi-turno.
- Razonamiento de propósito general y resolución de problemas, heredado de los componentes del merge (Hermes-2-Pro aporta instrucciones; AlphaMonarch y Einstein-v4 aportan capacidades de razonamiento).
- Soporte de tool calling / function calling: probable por la inclusión de Hermes-2-Pro-Mistral-7B, que lo soporta, aunque no se confirma explícitamente en la model card.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- No se documentan capacidades de visión, audio, thinking mode ni agentes multi-paso.

## Casos de uso
- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en un portátil o estación de trabajo con GPU de consumo usando Q4_K_M (4.5 GB), adecuado para prototipos y demos sin depender de la nube.
- Generación de texto y redacción asistida: para borradores, resúmenes y reescritura en inglés, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin fricción.
- Experimentación con merges de modelos: investigadores que estudian el efecto de fusionar checkpoints de 7B pueden usar esta versión GGUF para evaluar rápidamente el comportamiento del merge en llama.cpp sin convertir pesos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (2.8 GB) y Q3_K_S (3.3 GB) permiten ejecución en CPU o GPU con poca VRAM, útil para pruebas de integración y CI.
- Base para fine-tuning ligero o LoRA: aunque el formato GGUF no es el ideal para entrenamiento, el modelo base en safetensors (Kukedlc/SuperMente-7B-v2) puede servir como punto de partida para adaptaciones con PEFT.
- Evaluación comparativa de cuantizaciones: el repo incluye 12 variantes de cuantización, lo que permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo, útil para documentación técnica y selección de despliegue.
- Chatbot de soporte en inglés para productos internos: con Q5_K_M (5.2 GB) en una RTX 3060 o superior, se obtiene una latencia aceptable para atención al cliente de bajo volumen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~2.8 GB (Q2_K), ~4.5 GB (Q4_K_M), ~6.0 GB (Q6_K), ~7.8 GB (Q8_0), ~14.6 GB (f16). Añadir ~1-2 GB para el contexto KV cache según longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100/H100 solo necesarias para f16 o despliegues con mucho contexto.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 4 GB hasta Q8_0 en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa; para esos se usaría el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SuperMente-7B-v2-GGUF | 7.24B | no disponible | Apache 2.0 | GGUF | Merge de Hermes-2-Pro, AlphaMonarch y Einstein-v4; 12 cuantizaciones |
| NousResearch/Hermes-2-Pro-Mistral-7B | 7B | 32k (según model card pública) | Apache 2.0 | safetensors, GGUF | Componente del merge; soporte de tool calling documentado |
| mlabonne/AlphaMonarch-7B | 7B | no disponible | Apache 2.0 | safetensors, GGUF | Componente del merge; orientado a razonamiento |
| Weyaxi/Einstein-v4-7B | 7B | no disponible | Apache 2.0 | safetensors, GGUF | Componente del merge; orientado a razonamiento matemático |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al derivar de Mistral-7B y merges comunitarios, es probable que herede sesgos de los datasets originales, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado; los merges de 7B sin RLHF específico suelen alucinar en tareas factuales y matemáticas complejas.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está confirmada y podría ser la de Mistral-7B (8k o 32k) sin garantía.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los tres modelos base del merge, ya que todos son Apache 2.0 según sus repos públicos.
- Caveats para producción: la model card del cuantizador no documenta evaluación de calidad; las cuantizaciones Q2_K y Q3_K_M están marcadas como de menor calidad por el propio autor. No hay garantía de soporte ni mantenimiento del modelo. El repo ocupa 63.9 GB, lo que requiere espacio en disco considerable si se descargan todas las variantes.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/mradermacher/SuperMente-7B-v2-GGUF
- Modelo base: https://huggingface.co/Kukedlc/SuperMente-7B-v2
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/SuperMente-7B-v2-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#SuperMente-7B-v2-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Componente Hermes-2-Pro-Mistral-7B: https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B
- Componente AlphaMonarch-7B: https://huggingface.co/mlabonne/AlphaMonarch-7B
- Componente Einstein-v4-7B: https://huggingface.co/Weyaxi/Einstein-v4-7B
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
