# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_e40dc874

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, especializado en generación de moléculas representadas en formato SELFIES. Con 161,8 millones de parámetros totales y una anchura de modelo (`d_model`) de 768, está pensado como modelo base para tareas de diseño molecular y generación de estructuras químicas válidas mediante modelado autoregresivo de texto.

El checkpoint emplea una parametrización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la escala de lectura de logits debe ajustarse con un multiplicador `logit_mult = 384 / d_model = 0,5` para este modelo. Esta decisión de diseño permite transferir hiperparámetros y tasas de aprendizaje entre distintas anchuras de la familia NovoMolGen sin reajustar manualmente la temperatura efectiva.

Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para generación molecular en pipelines de descubrimiento de fármacos o materiales, integrable con el ecosistema transformers y con despliegue en entornos de inferencia de texto estándar. La información disponible sobre el modelo es escasa y no incluye datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 |
| Parametros totales | 161.814.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio quimico, formato SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer causal de la familia Qwen3 con `d_model = 768`, entrenado bajo parametrización muP con anchura base `d_base = 384`. El modelo se presenta como un checkpoint preentrenado de la familia NovoMolGen orientado a generación de texto químico en formato SELFIES, con el tag `atomwise` que sugiere una tokenización o representación a nivel de átomo.

La innovación técnica destacable es el uso de muP: la salida de logits debe escalarse con `logit_mult = 384 / d_model`. Para este checkpoint concreto (`d_model = 768`), el multiplicador es 0,5. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits sería incorrecta en anchuras distintas de 384. Se recomienda cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación autoregresiva de texto en formato SELFIES para representar moléculas.
- Generación de estructuras químicas válidas (según el dominio declarado por los tags `chemistry` y `molecular-generation`).
- Integración con el ecosistema transformers y text-generation-inference.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documentan capacidades multilingües ni de visión o audio.

## Casos de uso

- Generación de moléculas candidatas en cribado virtual: el modelo puede muestrear cadenas SELFIES válidas para proponer estructuras químicas que después se filtran con criterios fisicoquímicos o de docking, aprovechando su naturaleza generativa autorregresiva.
- Aumento de datos en quimioinformática: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de predicción de propiedades (ADMET, solubilidad, toxicidad).
- Exploración de espacio químico en pipelines de diseño de fármacos: usar el modelo como generador base dentro de bucles de optimización guiada (por ejemplo, con filtros de actividad o puntuaciones de docking).
- Generación condicionada a prefijos SELFIES: al ser un modelo causal, permite continuar o completar fragmentos moleculares, útil para decoración de scaffolds o edición de estructuras.
- Prototipado e investigación en modelos de lenguaje químico: su tamaño reducido (161,8 M parámetros) facilita experimentos de ajuste fino con recursos limitados.
- Integración en servicios de inferencia de texto: al ser compatible con text-generation-inference y endpoints de HF, puede desplegarse como servicio HTTP para generación molecular en aplicaciones web o APIs internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32, ~648 MB de pesos) alrededor de 1-2 GB de VRAM; en fp16/bf16 (~324 MB) aproximadamente 0,5-1 GB; en cuantización de 8 bits o 4 bits, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference, endpoints de Hugging Face. No se documenta soporte específico para llama.cpp, Ollama o vLLM, aunque al ser un transformer Qwen3 estándar podría ser compatible con vLLM si se aplica el escalado de logits.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157m (este) | 161,8 M | No disponible | Apache 2.0 | Hugging Face |
| Modelos de lenguaje químico comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa rigurosa con alternativas concretas de la misma categoría. La categoría (modelos de lenguaje químico basados en SELFIES con arquitectura transformer) incluye propuestas como ChemGPT o MolGPT, pero no se han aportado datos de rendimiento, parámetros ni contexto de dichos modelos en la información disponible, por lo que no se incluyen cifras que no puedan verificarse.

## Limitaciones y advertencias

- Riesgo de alucinación química: aunque el modelo genera cadenas SELFIES, no hay garantía de que las moléculas resultantes sean sintetizables, estables o farmacológicamente viables; se requiere validación posterior con herramientas de quimioinformática.
- Escalado muP obligatorio: usar `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 0,5` produce una temperatura efectiva incorrecta y degrada la calidad de las muestras.
- Sesgos conocidos: no disponibles; el modelo está entrenado sobre un dataset químico no documentado, por lo que puede reflejar sesgos del corpus (sobrerrepresentación de ciertas familias moleculares).
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el dominio es exclusivamente químico (SELFIES), no es un modelo de propósito general ni multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: el checkpoint tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un modelo recién publicado o poco validado por la comunidad; se recomienda evaluar exhaustivamente antes de usarlo en pipelines críticos.
- Dependencia de código externo: la carga recomendada requiere el módulo `src.utils.runtime` del repositorio del autor, no incluido en el paquete estándar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_e40dc874
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
