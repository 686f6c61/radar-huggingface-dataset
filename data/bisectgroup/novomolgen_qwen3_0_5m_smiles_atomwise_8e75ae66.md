# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_8e75ae66

## Resumen

NovoMolGen (variante qwen3, checkpoint `0_5m_smiles_atomwise_8e75ae66`) es un modelo de lenguaje químico preentrenado por bisectgroup para generación de moléculas representadas como cadenas SMILES. Se distribuye como un checkpoint de `transformers` con arquitectura tipo Qwen3 y apenas 473.024 parámetros totales, lo que lo convierte en un modelo extremadamente compacto orientado a experimentación en química computacional y generación molecular atomwise.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Este checkpoint tiene `d_model = 64`, por lo que requiere aplicar un multiplicador de readout `logit_mult = 384/64 = 6` sobre los logits crudos antes de muestrear. El autor advierte explícitamente de que no debe usarse `AutoModelForCausalLM` directamente sin ese escalado, sino la utilidad `load_novomolgen`, que instala el hook correspondiente.

Su relevancia es acotada pero específica: sirve como pieza de una familia de modelos NovoMolGen de distintos tamaños entrenados de forma coherente bajo muP, permitiendo estudiar escalado de modelos químicos muy pequeños y generar SMILES en entornos con recursos mínimos. La licencia es Apache 2.0 y el repositorio no presenta descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, según tag `qwen3`) |
| Parámetros totales | 473.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se etiqueta como `qwen3` y se carga con `transformers`, por lo que la arquitectura subyacente es un transformer causal de la familia Qwen3, aunque con dimensiones reducidas (`d_model = 64`). El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, de modo que los logits deben reescalarse mediante `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint el factor es 6.

El dominio de entrenamiento es química y generación molecular atomwise a partir de representaciones SMILES, según los tags `chemistry`, `molecular-generation`, `mup` y `novomolgen`. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema muP y la utilidad de carga `load_novomolgen`.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SMILES de moléculas.
- Generación molecular atomwise (construcción secuencial de átomos y enlaces en notación SMILES).
- Compatibilidad con el ecosistema `transformers` y con `text-generation-inference` (tag `text-generation-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Carga mediante utilidad específica `load_novomolgen` que aplica el escalado muP de logits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo de lenguaje natural.

## Casos de uso

- Exploración de espacio químico a pequeña escala: generar bibliotecas de SMILES candidatos en un portátil o CPU para filtrar posteriormente con criterios de validez y propiedades fisicoquímicas, aprovechando que el modelo tiene menos de 500.000 parámetros.
- Investigación sobre escalado muP: usar este checkpoint como punto de `d_model = 64` dentro de una serie de modelos NovoMolGen de distintos anchos para estudiar cómo evoluciona la calidad de generación con el ancho bajo la misma parametrización.
- Prototipado de pipelines de generación molecular: integrar `load_novomolgen` en notebooks de química computacional para validar rápidamente el flujo de muestreo, parseo de SMILES y cálculo de descriptores antes de pasar a checkpoints mayores.
- Generación condicionada en tareas de diseño molecular: emplear el modelo como generador base en experimentos de fine-tuning sobre conjuntos pequeños de moléculas con propiedades objetivo, dado su reducido coste de ajuste.
- Benchmarking de tokenizadores y representaciones SMILES: comparar el comportamiento de generación atomwise frente a otras representaciones o tokenizaciones en un modelo de coste despreciable.
- Educación y demostraciones: ilustrar en docencia o charlas cómo se entrena y muestrea un modelo de lenguaje químico bajo muP, con la advertencia del factor de readout como ejemplo práctico de parametrización.
- Despliegue en entornos con recursos mínimos: servir el modelo mediante `transformers` o TGI en contenedores pequeños para pruebas de integración de endpoints compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado que el modelo tiene 473.024 parámetros (aproximadamente 1,9 MB en fp32 y menos de 1 MB en fp16). El overhead real vendrá del runtime de PyTorch y del tokenizador.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100, y también es viable en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1-2 GB de VRAM disponible para el runtime.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` del repositorio del autor; `text-generation-inference` (tag `text-generation-inference`); endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera que sean muy bajos en GPU y aceptables en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, dentro de la propia familia NovoMolGen existirían otros checkpoints con distintos anchos (`d_model`) bajo la misma parametrización muP, pero no se aportan datos concretos de esos modelos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 0_5m smiles atomwise | 473.024 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Alternativas de generación molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo crítico de muestreo incorrecto: si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384/64 = 6`, la temperatura efectiva de los logits será incorrecta y la generación degradará. Es obligatorio usar `load_novomolgen`.
- El modelo está especializado en química y SMILES; no debe esperarse comportamiento útil como modelo de lenguaje natural general.
- No hay información sobre sesgos, composición del dataset ni cobertura química; el riesgo de generar SMILES inválidos o moléculas inestables es inherente a este tipo de modelos y no está cuantificado.
- Riesgo de alucinación en el sentido de producir cadenas SMILES sintácticamente plausibles pero químicamente inválidas o no sintetizables; se recomienda validación con RDKit u herramientas equivalentes.
- Limitaciones de contexto e idioma: no disponibles; el modelo no documenta ventana de contexto ni idiomas de lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece garantías sobre idoneidad para producción.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0.0 GB en los metadatos, lo que sugiere un artefacto muy pequeño o recién publicado; conviene verificar la integridad de los pesos antes de usarlo.
- No se documentan procesos de alineación (RLHF/DPO) ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_8e75ae66
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
