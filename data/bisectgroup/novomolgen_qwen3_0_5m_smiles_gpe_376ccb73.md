# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_376ccb73

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_376ccb73 es un checkpoint de lenguaje químico preentrenado de la familia NovoMolGen, publicado por bisectgroup, orientado a la generación de moléculas en representación SMILES. Se construye sobre una arquitectura tipo Qwen3 (transformer causal) de apenas 528.512 parámetros totales, lo que lo sitúa en la categoría de modelos extremadamente pequeños para text-generation, con librería `transformers` y pesos en `safetensors`.

El modelo está entrenado bajo parameterización muP (maximal-update parameterization) con anchura base `d_base = 384`, y este checkpoint concreto tiene `d_model = 64`, por lo que requiere aplicar un multiplicador de lectura `logit_mult = 384 / 64 = 6` sobre los logits crudos. El autor advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin ese escalado, ya que la temperatura efectiva sería incorrecta; la carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado.

Su relevancia es acotada pero específica: es un modelo de dominio químico, de licencia Apache 2.0 y tamaño mínimo, útil para experimentación con generación molecular y para estudiar el comportamiento de muP en modelos de lenguaje especializados. No hay información pública sobre idiomas, contexto o benchmarks en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, según indican los tags de la model card (`transformers`, `qwen3`, `text-generation`). El checkpoint pertenece a la familia NovoMolGen y está especializado en generación molecular en formato SMILES, con tags `chemistry`, `molecular-generation`, `mup` y `novomolgen`.

El detalle técnico más relevante es el entrenamiento bajo parameterización muP con anchura base `d_base = 384`. En este esquema, la escala de los logits de salida debe ajustarse según la anchura real del modelo: para este checkpoint, con `d_model = 64`, el multiplicador es `logit_mult = 384 / 64 = 6`. El autor indica que la carga debe realizarse con `load_novomolgen` para que el hook de escalado de lectura muP se instale automáticamente. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, específicamente secuencias SMILES de moléculas.
- Generación molecular condicionada por prompt (el sufijo `gpe` del nombre sugiere generación guiada, aunque no se detalla en la información disponible).
- Modelo de lenguaje causal estándar compatible con la librería `transformers`.
- Compatible con Text Generation Inference (`text-generation-inference`) y `endpoints_compatible` según los tags.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el dominio es notación química SMILES, no lenguaje natural.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo produce secuencias SMILES válidas o plausibles a partir de un prompt, sirviendo como generador rápido y ligero en pipelines de cribado virtual previos a filtrado con RDKit.
- Aumento de datos químicos: al ser un modelo de 528.512 parámetros, puede ejecutarse en CPU y generar grandes volúmenes de SMILES sintéticos para preentrenar o aumentar datasets de modelos mayores.
- Estudio de parameterización muP: el checkpoint es un caso de prueba útil para validar implementaciones de escalado de lectura muP en anchuras pequeñas (`d_model = 64` frente a `d_base = 384`).
- Prototipado educativo de modelos de lenguaje de dominio: su tamaño mínimo permite entrenar, ajustar y desplegar en entornos con recursos muy limitados, ideal para docencia o investigación exploratoria.
- Integración en servicios de generación con TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint de generación de texto en infraestructura estándar de Hugging Face.
- Experimentos de generación condicionada en química computacional: el sufijo `gpe` y el tag `molecular-generation` apuntan a escenarios de generación guiada por propiedades, aunque la model card no detalla el mecanismo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (528.512 parámetros, aproximadamente 2 MB de pesos en fp32); el cuello de botella será el contexto y el overhead del runtime, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para el escalado muP), Text Generation Inference según los tags; no se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el checkpoint se basa en la arquitectura Qwen3, pero se desconoce qué variantes de Qwen3 o de modelos de generación molecular (por ejemplo, familias de language models químicos) serían comparables en parámetros, contexto o rendimiento. No disponible.

## Limitaciones y advertencias

- Riesgo crítico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6` para `d_model = 64`) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar mediante `load_novomolgen`.
- Tamaño extremadamente reducido (528.512 parámetros): la calidad de las moléculas generadas será limitada y es probable que produzca SMILES inválidos o poco realistas; se recomienda validación con herramientas químicas (RDKit) antes de cualquier uso.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio químico, los sesgos se manifestarían en la distribución del dataset de entrenamiento, que no se documenta.
- Riesgo de alucinación: alto en el sentido de generar secuencias SMILES sintácticamente plausibles pero químicamente inválidas o no sintetizables.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni idiomas; el modelo opera sobre notación SMILES, no sobre lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, la ausencia de documentación sobre el dataset de entrenamiento impide evaluar riesgos de licencias de datos subyacentes.
- Caveat de producción: la dependencia de un hook de escalado muP específico (`load_novomolgen`) y de código del repositorio (`src.utils.runtime`) complica el despliegue estándar y la portabilidad fuera de ese entorno.
- No se documentan datos de entrenamiento, benchmarks ni evaluación de calidad molecular, por lo que no hay evidencia publicada de su rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_376ccb73
