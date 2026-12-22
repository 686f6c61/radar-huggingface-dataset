# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3ef342fc

## Resumen

NovoMolGen (checkpoint `NovoMolGen_qwen3_157m_smiles_atomwise_3ef342fc`) es un modelo de lenguaje químico preentrenado por bisectgroup, construido sobre una arquitectura Qwen3 de aproximadamente 158 millones de parámetros totales (d_model = 768) y orientado a la generación de moléculas representadas como cadenas SMILES en modo atomwise. Se distribuye en formato transformers/safetensors bajo licencia Apache 2.0 y está etiquetado para generación de texto con fines de química y generación molecular.

Su rasgo técnico más relevante es que se entrena bajo parameterización de actualización máxima (muP) con ancho base d_base = 384, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 0.5` en este checkpoint) para que la temperatura efectiva de muestreo sea correcta. El modelo debe cargarse mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado de logits; usarlo directamente con `AutoModelForCausalLM` produce logits mal escalados.

El checkpoint tiene un uso muy específico (diseño y generación de moléculas), un tamaño pequeño que permite inferencia en GPU de consumo y una adopción incipiente en el Hub (23 descargas, 0 likes en el momento de la consulta). No se dispone de información sobre idiomas, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (familia `qwen3`), con parameterización muP (d_base = 384) |
| Parámetros totales | 158.240.256 (~158 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo orientado a notación SMILES, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración decoder-only, con dimensión de modelo d_model = 768 y 158.240.256 parámetros totales según los metadatos del Hub. Está entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384: la capa de salida debe escalarse con `logits = raw_logits * (384.0 / d_model)`, lo que en este checkpoint equivale a un factor 0.5. Esta corrección es imprescindible para que la temperatura efectiva del muestreo sea la esperada; sin ella, los logits quedan mal calibrados.

La especialización declarada es la generación molecular atomwise en formato SMILES, dentro del proyecto NovoMolGen. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales (decodificación especulativa, atención lineal, etc.). Tampoco se documenta la longitud de contexto ni el tokenizador empleado.

## Capacidades

- Generación de texto especializada en notación SMILES para moléculas (modo atomwise).
- Generación molecular condicionada por prompt de texto químico (el formato exacto de prompt no está documentado en la información disponible).
- Compatible con el ecosistema transformers y con text-generation-inference (`text-generation-inference` y `endpoints_compatible` aparecen en los tags).
- Carga mediante utilidad propia `load_novomolgen`, que aplica el escalado muP de la capa de salida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidades multilingües: no disponibles; el modelo opera sobre representaciones químicas, no sobre lenguaje natural.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear cadenas SMILES válidas a partir de un prompt químico, lo que permite construir cribados virtuales de compuestos para descubrimiento temprano de fármacos o materiales.
- Filtrado y priorización en pipelines de diseño molecular: al ser un modelo de 158 M, puede ejecutarse en GPU de consumo para generar y puntuar grandes lotes de moléculas antes de pasar a métodos más costosos (docking, DFT, simulaciones MD).
- Aumento de datos para modelos predictivos de propiedades: generando moléculas sintéticas plausibles se puede ampliar el conjunto de entrenamiento de modelos de predicción de solubilidad, toxicidad o afinidad.
- Exploración de espacio químico en investigación académica: su licencia Apache 2.0 y su tamaño reducido facilitan experimentos reproducibles en entornos con recursos limitados.
- Integración en servicios de generación de texto compatibles con TGI: los tags `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse detrás de una API estándar de generación de texto para servir moléculas bajo demanda.
- Prototipado de asistentes de química computacional: combinado con validadores de SMILES (por ejemplo, RDKit) puede servir como generador de candidatos en un bucle de optimización iterativa.
- Fine-tuning específico de dominio: al ser un checkpoint preentrenado de 158 M con licencia permisiva, es una base razonable para ajuste fino en familias químicas concretas (por ejemplo, inhibidores de una diana).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB en fp16/bf16 (158 M parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funcionan RTX 3060, RTX 4060, RTX 4090, A100, H100, etc. El modelo es claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (carga obligatoria vía `load_novomolgen` para aplicar el escalado muP), text-generation-inference (según los tags), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado). vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles. Por el tamaño (158 M), se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 en tamaño ~158 M, pero no se han publicado métricas que permitan compararlo con alternativas de generación molecular (por ejemplo, modelos especializados en SMILES de otros proyectos) ni con otros Qwen3 pequeños.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158 M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o químicamente implausibles; se recomienda validar la salida con herramientas como RDKit antes de usarla en pipelines reales.
- El modelo requiere obligatoriamente el escalado muP (`logit_mult = 384 / d_model = 0.5`) en la capa de salida; cargarlo con `AutoModelForCausalLM` sin el hook de `load_novomolgen` produce logits mal calibrados y temperaturas efectivas incorrectas.
- No se documenta la longitud de contexto, lo que impide garantizar el comportamiento en prompts largos.
- No hay información sobre sesgos, datos de entrenamiento ni cobertura química; no puede evaluarse su sesgo hacia clases de moléculas sobrerrepresentadas en el corpus.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la validez química de las moléculas generadas.
- Adopción muy baja en el Hub (23 descargas, 0 likes) y ausencia de benchmarks publicados: el modelo debe considerarse experimental hasta validación propia.
- No se documentan capacidades de lenguaje natural, tool calling ni agentes; no debe usarse como modelo generalista de chat.
- El repositorio ocupa 8,9 GB, muy por encima de lo esperable para 158 M parámetros en fp16, lo que sugiere la presencia de checkpoints adicionales o artefactos no documentados; conviene revisar el contenido del repo antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3ef342fc
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
