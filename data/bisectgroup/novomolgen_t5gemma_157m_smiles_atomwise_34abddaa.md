# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_34abddaa

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico (chemical language models) desarrollada por bisectgroup para la generación de moléculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_157m_smiles_atomwise_34abddaa`, se construye sobre la arquitectura t5gemma (un encoder-decoder derivado de Gemma 2 adaptado al paradigma T5) con 156.052.992 parámetros totales y una anchura de modelo (`d_model`) de 768. Se publica bajo licencia Apache 2.0 y está pensado para tareas de generación molecular condicionada, en concreto con tokenización atomwise de SMILES.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un requisito técnico crítico: los logits deben escalarse por `logit_mult = 384 / d_model = 0.5` antes del muestreo. La model card advierte explícitamente de que no debe usarse `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente sin aplicar este multiplicador, ya que la temperatura efectiva sería incorrecta. La carga debe hacerse mediante el helper `load_novomolgen`, que instala el hook de escalado del readout muP.

Es relevante ahora porque representa un caso de uso especializado (generación de moléculas) sobre una arquitectura moderna de encoder-decoder, con una receta de entrenamiento reproducible (muP) que permite transferir hiperparámetros entre anchuras. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivado de Gemma 2, paradigma T5) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un encoder-decoder transformer que adapta los bloques de Gemma 2 al esquema T5. Con 156 millones de parámetros y `d_model = 768`, se trata de un checkpoint de tamaño medio dentro de la familia NovoMolGen. La tokenización es atomwise sobre cadenas SMILES, lo que implica que la unidad de tokenización son átomos y no subcadenas arbitrarias, un enfoque que facilita la validez sintáctica de las moléculas generadas.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Bajo muP, los logits se escalan como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint con `d_model = 768`, el multiplicador es 0.5. Esta parametrización permite transferir hiperparámetros de entrenamiento entre anchuras de modelo, pero obliga a aplicar el escalado en inferencia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El sufijo `34abddaa` del identificador sugiere un hash de configuración o de ejecución de entrenamiento, pero no se documenta su significado.

## Capacidades

- Generación de moléculas en formato SMILES con tokenización atomwise.
- Generación condicionada texto-a-molécula (pipeline `text2text-generation`), típico de t5gemma.
- Modelado de lenguaje químico de dominio específico.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo está orientado a notación química, no a lenguaje natural multilingüe.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Diseño de moléculas de novo: el modelo genera cadenas SMILES válidas a partir de una condición textual, adecuado para explorar el espacio químico en fases tempranas de descubrimiento de fármacos.
- Filtrado y priorización virtual: generar candidatos y pasarlos a un pipeline de docking o de propiedades ADMET para seleccionar los más prometedores antes de síntesis.
- Aumento de datos químicos: producir moléculas sintéticas para ampliar datasets de entrenamiento de modelos de propiedades o de toxicidad.
- Búsqueda condicionada por scaffold: con el paradigma encoder-decoder, se pueden condicionar generaciones a descripciones textuales o fragmentos estructurales para explorar análogos.
- Prototipado de pipelines de generación molecular: al ser un checkpoint de 156M, es ligero para experimentación rápida en investigación académica y validación de recetas muP.
- Integración en servicios de quimioinformática: el tag `endpoints_compatible` permite desplegarlo tras una API de inferencia para consultas de generación bajo demanda.
- Estudio de transferencia muP: como checkpoint entrenado con `d_base = 384`, sirve para validar el escalado de logits y la transferencia de hiperparámetros a otras anchuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 156M parámetros en fp16, aproximadamente 0,3 GB de pesos; en fp32, unos 0,6 GB. El repo ocupa 5,0 GB, lo que sugiere que incluye múltiples artefactos o checkpoints además de los pesos principales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, con amplio margen, incluso en GPUs de 4-6 GB de VRAM.
- Opciones de despliegue: transformers (carga obligatoria vía `load_novomolgen` para aplicar el escalado muP del readout); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, t5gemma es una arquitectura encoder-decoder derivada de Gemma 2, pero no se aportan métricas que permitan comparar este checkpoint con alternativas de generación molecular.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_34abddaa | 156.052.992 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito crítico de muP: no muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model = 0.5`; de lo contrario la temperatura efectiva es incorrecta. Cargar siempre con `load_novomolgen`.
- Sesgos conocidos: no disponible; al ser un modelo de dominio químico, puede reflejar sesgos del dataset de moléculas usado en entrenamiento (no documentado).
- Riesgo de alucinación: no disponible; en generación molecular, el riesgo se traduce en SMILES inválidos o moléculas químicamente inestables, que deben validarse con herramientas de quimioinformática.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; idiomas no disponibles (orientado a notación SMILES, no a lenguaje natural).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del dataset de entrenamiento (no documentado).
- Caveats para producción: 0 descargas y 0 likes en el Hub; no hay benchmarks publicados; el repo ocupa 5,0 GB para 156M parámetros, lo que puede indicar artefactos adicionales o checkpoints duplicados que conviene inspeccionar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_34abddaa
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
