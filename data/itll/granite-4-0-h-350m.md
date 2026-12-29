# ITLL/granite-4.0-h-350m

## Resumen

Granite-4.0-H-350M es un modelo de lenguaje instructivo ligero desarrollado por el Granite Team de IBM, obtenido por ajuste fino de Granite-4.0-H-350M-Base. Con 340.332.224 parámetros de pesos (aproximadamente 350 millones), está diseñado para despliegues en dispositivo y casos de investigación que requieren un modelo compacto con buenas capacidades de seguimiento de instrucciones. Su arquitectura es `granitemoehybrid`, un diseño híbrido de tipo MoE que reduce el coste computacional manteniendo capacidad expresiva.

La versión publicada bajo el espacio `ITLL/granite-4.0-h-350m` es una réplica (finetune del mismo modelo base) con licencia Apache 2.0, distribuida en formato `safetensors` y compatible con la librería `transformers`. El modelo original se lanzó el 28 de octubre de 2025 y soporta doce idiomas, incluyendo español, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.

Es relevante ahora porque ofrece herramientas avanzadas de función y RAG en un tamaño que cabe en GPUs de consumo y dispositivos móviles, con licencia permisiva que facilita el ajuste fino en dominios especializados sin requisitos masivos de cómputo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (`granitemoehybrid`) |
| Parámetros totales | 340.332.224 (~350 M) |
| Parámetros activos | No disponible (arquitectura MoE, número de expertos activos no especificado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en `safetensors` de precisión completa) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `granitemoehybrid`, una variante híbrida con componentes MoE (Mixture of Experts) sobre un transformer. La model card no detalla la proporción de capas densas frente a MoE, ni el número de tokens de entrenamiento, ni la composición exacta del dataset. Se indica que fue ajustado mediante una combinación de conjuntos de instrucciones de código abierto con licencias permisivas y datasets sintéticos recopilados internamente.

El proceso de ajuste combina *supervised finetuning*, *reinforcement learning* y *model merging*. El modelo base es `ibm-granite/granite-4.0-h-350m-base`. No se describe en la información proporcionada el uso de técnicas como decodificación especulativa, atención lineal o procesado de contexto extendido.

## Capacidades

- Generación de texto conversacional multi-turno y seguimiento de instrucciones.
- Resumen de documentos y textos largos.
- Clasificación de texto y extracción de información estructurada.
- Respuesta a preguntas (*question answering*).
- Recuperación aumentada por generación (RAG) con integración de contexto externo.
- Tareas relacionadas con código, incluyendo completado Fill-In-the-Middle (FIM).
- Llamada a funciones / *tool calling* con esquema compatible con la definición de funciones de OpenAI (objetos JSON con parámetros tipados).
- Diálogo multilingüe en los doce idiomas listados.
- Uso en agentes de múltiples pasos (capacidad implícita del soporte de *tool calling*).

## Casos de uso

- **Asistente de atención al cliente embebido**: el modelo gestiona conversaciones multi-turno con historial de chat; su tamaño de 350 M permite ejecutarlo en servidores modestos o dispositivos. Su soporte multilingüe (doce idiomas) cubre clientes en español, inglés, francés y alemán.
- **Generación y autocompletado de código en editores**: el soporte de Fill-In-the-Middle permite integrarlo en IDE para completar código entre cursor y línea, sin salir del entorno local.
- **Pipelines de RAG sobre documentos internos**: el modelo recibe contexto recuperado de un vector store y responde con *question answering*. Su capacidad de conversación mantiene trazas de la consulta original.
- **Automatización de clasificación y extracción de datos**: sobre lotes de documentos (facturas, correos, contratos) el modelo clasifica por categoría y extrae campos clave en formato JSON.
- **Orquestación de agentes con *tool calling***: en un agente que necesita consultar APIs (clima, calendario, búsqueda) el modelo emite llamadas a función y recibe resultados para construir la respuesta final. El esquema JSON compatible con OpenAI simplifica la integración con frameworks existentes.
- **Asistentes off-line en dispositivos**: por su tamaño de ~350 M es viable desplegarlo en portátiles o dispositivos edge, permitiendo resúmenes locales de notas y correos sin conexión a la nube.
- **Ajuste fino rápido en dominio especializado**: la licencia Apache 2.0 y los 340 M de parámetros permiten hacer *fine-tuning* en una sola GPU de consumo, adaptándolo a terminología médica, legal o de soporte técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en `safetensors` (precisión completa/FP16 típica) el modelo ocupa aproximadamente 0,7 GB en el repositorio, lo que implica ~0,7–1,4 GB de VRAM según la precisión de carga. En cuantización de 4 bits (no publicada pero factible) bajaría a ~200–300 MB.
- **GPU recomendadas**: cualquier GPU con ≥ 2 GB de VRAM; funciona también en CPU.
- **GPU de consumo**: sí, cabe sobradamente en RTX 3060, RTX 4060, RTX 4090 y en GPU integradas modernas. También es viable en CPU con `device_map` omitido.
- **Opciones de despliegue**: `transformers` (librería oficial), `vLLM` (soportado por arquitectura, aunque el tamaño es pequeño para exprimir su batching), `llama.cpp`/`Ollama` (requiere conversión a GGUF, no disponible en el repo), `TGI`. El ejemplo de la model card muestra carga con `AutoModelForCausalLM` y `device_map`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ITLL/granite-4.0-h-350m | ~340 M | No disponible | Apache 2.0 | Hugging Face (`safetensors`) |
| ibm-granite/granite-4.0-h-350M | ~340 M | No disponible | Apache 2.0 | Hugging Face (oficial) |
| Modelos de la misma clase (~350M) como Qwen2.5-0.5B o Llama-3.2-1B | 500 M–1,2 B | No disponible | Apache 2.0 / Llama License | Hugging Face |

No se dispone de datos comparativos de rendimiento en la información proporcionada. La principal diferencia frente a `ibm-granite/granite-4.0-h-350M` es el espacio de publicación (mirror de ITLL); los pesos y base son idénticos.

## Limitaciones y advertencias

- **Tamaño reducido**: 350 M de parámetros implican menor capacidad que modelos de 7 B o superiores en razonamiento complejo; no se recomienda para tareas de matemáticas avanzadas o razonamiento de múltiples pasos extenso.
- **Contexto**: la longitud de contexto no está documentada en la información; se debe asumir un límite modesto (posiblemente 4 K–8 K tokens) y validar empíricamente antes de producción.
- **Riesgo de alucinación**: como modelo de generación, puede producir hechos incorrectos, especialmente en preguntas abiertas o fuera de los idiomas dominantes.
- **Sesgos**: no se documentan sesgos conocidos, pero al entrenarse mayoritariamente con datos en inglés puede presentar peor rendimiento en idiomas no dominantes.
- **Licencia y uso comercial**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. Sin embargo, el espacio `ITLL` no es el oficial; se recomienda usar el espacio `ibm-granite/granite-4.0-h-350M` para trazabilidad.
- **Estado del repo**: 0 descargas y 0 likes en el momento de la ficha; es un mirror no verificado, lo que introduce riesgo de integridad si no se contrasta con los pesos oficiales.
- **Idiomas**: aunque lista doce idiomas, la model card advierte que los datos de entrenamiento pueden no cubrir uniformemente todos ellos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ITLL/granite-4.0-h-350m
- Repositorio oficial: https://huggingface.co/ibm-granite/granite-4.0-h-350M
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m-base
- Colección Granite 4.0 Nano: https://huggingface.co/collections/ibm-granite/granite-40-nano-language-models-68e5775c80b60e43b72cfa16
- GitHub: https://github.com/ibm-granite/granite-4.0-nano-language-models
- Documentación: https://www.ibm.com/granite/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Esquema de *function calling* de OpenAI (referencia): https://platform.openai.com/docs/guides/function-calling
