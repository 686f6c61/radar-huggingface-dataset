# bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_6b9d6c29

## Resumen

NovoMolGen_qwen3_5m_safe_gpe_6b9d6c29 es un punto de control de un modelo de lenguaje químico de tipo transformer, basado en la arquitectura Qwen3 y entrenado por bisectgroup bajo la parametrización muP (maximal-update parameterization). Con aproximadamente 4,92 millones de parámetros, está especializado en generación de moléculas representadas como lenguaje químico (por ejemplo, cadenas SMILES), no en texto general. Su relevancia radica en que demuestra el uso de muP para escalar modelos de dominio científico muy pequeños con un comportamiento de temperatura de muestreo predecible.

El checkpoint se distribuye en formato safetensors para la librería transformers, con licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB. La model card advierte de un detalle crítico: el modelo fue entrenado con un ancho base de 384 (d_base = 384), por lo que para este checkpoint de ancho 192 es obligatorio aplicar un multiplicador de logits de 384/192 = 2 durante la inferencia. Cargarlo directamente con `AutoModelForCausalLM` sin esa corrección produce una temperatura efectiva incorrecta.

No se dispone de información sobre idiomas, longitud de contexto, datos de entrenamiento ni benchmarks en la documentación proporcionada; la ficha refleja esa ausencia de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con parametrización muP (ancho d_model = 192, ancho base d_base = 384) |
| Parámetros totales | 4.922.304 (aprox. 4,9 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de generación de texto, adaptada a un tamaño muy reducido (d_model = 192, ~4,9 M de parámetros). La innovación técnica principal es el entrenamiento bajo parametrización muP con ancho base 384: los logits deben reescalarse como `raw_logits * (384.0 / d_model)`, lo que para este checkpoint equivale a multiplicar por 2. La model card insiste en cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado del readout muP, en lugar de usar directamente `AutoModelForCausalLM`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otros ajustes por preferencias. La etiqueta "safe" en el nombre del checkpoint y el sufijo "gpe" no se explican en la documentación proporcionada, por lo que no se puede afirmar qué implican.

## Capacidades

- Generación de texto en el dominio químico: produce representaciones de moléculas (lenguaje químico tipo SMILES) como secuencias de tokens.
- Modelado de lenguaje causal autoregresivo apto para muestreo condicionado por prefijo.
- Integración con el ecosistema transformers y compatibilidad con text-generation-inference y endpoints compatibles (según las etiquetas del Hub).
- Sin evidencia documentada de: soporte de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio o modo de razonamiento extendido (etiquetas think). No disponible.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear secuencias químicas válidas de forma masiva para alimentar cribados virtuales, aprovechando su tamaño mínimo para generar millones de candidatos en GPU de consumo.
- Filtrado y priorización en descubrimiento temprano: al ser un modelo de 4,9 M de parámetros, se puede desplegar en pipelines de generación de candidatos con coste computacional muy bajo y reescalado muP correcto para controlar la diversidad mediante la temperatura efectiva.
- Aumento de datos para modelos quimioinformáticos: generar moléculas sintéticas para preentrenar o aumentar datasets de predictores de propiedades (solubilidad, toxicidad, actividad) cuando no hay suficientes datos etiquetados.
- Prototipado de investigación en muP: sirve como referencia reproducible para estudiar el escalado de temperatura en modelos de dominio con d_model distinto de d_base, validando la corrección `logit_mult = 384 / d_model`.
- Experimentos de generación condicionada por prefijo: dado un fragmento químico inicial, completar la estructura para explorar análogos alrededor de un esqueleto conocido.
- Integración en servicios de inferencia ligeros: al ser compatible con text-generation-inference y endpoints estándar, puede desplegarse en entornos con recursos muy limitados para tareas de generación de dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para los ~4,9 M de parámetros; en fp16/bf16, del orden de decenas de MB de pesos, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en CPU para pruebas puntuales.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles según las etiquetas del Hub. No se documentan soportes específicos de vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput muy alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el checkpoint pertenece a la familia NovoMolGen basada en Qwen3, pero no se han publicado tablas comparativas con otros modelos de generación molecular (por ejemplo, modelos químicos de distinto tamaño o arquitectura) en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_safe_gpe_6b9d6c29 | ~4,9 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Carga incorrecta sin escalado muP: usar `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 384 / d_model = 2` produce logits con temperatura efectiva errónea; es obligatorio cargar con `load_novomolgen`.
- Dominio muy restringido: el modelo está entrenado para lenguaje químico; no debe esperarse calidad en texto general ni en tareas fuera de dominio.
- Riesgo de alucinación estructural: como modelo generativo de secuencias químicas, puede producir moléculas sintácticamente inválidas o químicamente inestables; se recomienda validación con herramientas quimioinformáticas (por ejemplo, parsers de SMILES y filtros de validez).
- Sesgos: no se documentan sesgos conocidos, pero el sesgo del dataset de entrenamiento (no descrito) condicionará la distribución de moléculas generadas.
- Longitud de contexto no documentada: impide planificar tareas que requieran secuencias largas o condicionamiento extenso.
- Idiomas: no disponible; no hay evidencia de capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones estándar de la licencia.
- Caveat de producción: el sufijo "safe" y "gpe" no está explicado en la model card; no asumir propiedades de seguridad o filtrado sin verificarlas en el código o documentación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_6b9d6c29
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este checkpoint.
