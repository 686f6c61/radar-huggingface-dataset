# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_b880c032

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_b880c032 es un checkpoint de un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generación de texto basado en la arquitectura Qwen3, con 158.240.256 parámetros totales, especializado en generación molecular en representación SMILES y entrenado bajo parametrización de actualización máxima (muP, maximal-update parameterization) con anchura base `d_base = 384`.

El modelo resuelve la tarea de generación de moléculas válidas mediante un enfoque atomwise sobre cadenas SMILES, lo que lo hace relevante para pipelines de descubrimiento de fármacos y diseño molecular asistido por IA donde se necesita un modelo pequeño, rápido y desplegable en infraestructura modesta. Su tamaño de 157M parámetros permite inferencia en GPU de consumo, y su licencia Apache 2.0 facilita el uso comercial.

La particularidad técnica más importante es que todos los modelos NovoMolGen se entrenan con muP y requieren aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) antes de muestrear. Para este checkpoint, con `d_model = 768`, el multiplicador es 0.5. Cargar el modelo con `AutoModelForCausalLM` sin aplicar dicho escalado produce logits con temperatura efectiva incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con `d_model = 768` y 158.240.256 parámetros totales. Se entrena bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que la lectura final de logits debe escalarse por `384 / d_model` (en este caso 0.5) para mantener una temperatura efectiva consistente entre anchuras. El entrenamiento se orienta a generación molecular atomwise en formato SMILES, según indican los tags `chemistry`, `molecular-generation`, `mup` y `novomolgen`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La innovación principal documentada es el uso de muP para permitir escalado coherente entre anchuras del modelo dentro de la familia NovoMolGen.

## Capacidades

- Generación de texto en el dominio químico, específicamente cadenas SMILES de moléculas.
- Generación molecular atomwise, orientada a producir moléculas válidas y diversas.
- Modelo de dominio específico: no está pensado para lenguaje natural general ni para conversación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el dominio es SMILES, no idiomas naturales).
- Capacidades especiales: escalado muP de lectura obligatorio para muestreo correcto; carga recomendada mediante `load_novomolgen`.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear grandes conjuntos de SMILES candidatos que después se filtran por propiedades fisicoquímicas y se evalúan con docking o modelos de actividad, aprovechando su tamaño reducido para generar miles de moléculas por segundo en una sola GPU.
- Diseño de moléculas guiado por prefijos SMILES: al ser un modelo causal, se pueden condicionar fragmentos o scaffolds iniciales y completar el resto de la estructura, útil en estrategias de optimización de leads.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas etiquetables para ampliar datasets de entrenamiento de modelos QSAR o de predicción ADMET.
- Exploración de espacio químico en investigación académica: con 157M parámetros y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Integración en pipelines de generación con modelos de lenguaje químico más grandes: puede actuar como modelo rápido de primera etapa o como generador de propuestas dentro de un sistema mayor que valide y puntúe con modelos más costosos.
- Despliegue en entornos de producción con requisitos de latencia estrictos: su tamaño permite servir el modelo con vLLM o TGI en una GPU de consumo, generando moléculas en tiempo real para interfaces interactivas de diseño molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,16 GB de pesos; en 4 bits, alrededor de 0,08 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está claramente orientado a GPU de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con `load_novomolgen` (recomendado por el autor para aplicar el escalado muP); text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); vLLM y llama.cpp no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_b880c032 | 158.240.256 | no disponible | Generacion molecular SMILES | apache-2.0 | Requiere escalado muP (`logit_mult = 0.5`) |
| Otros checkpoints NovoMolGen | no disponible | no disponible | Generacion molecular SMILES | apache-2.0 (segun familia) | Misma familia, distintas anchuras y configuraciones muP |
| Modelos de lenguaje quimico generalistas | no disponible | no disponible | Quimica / lenguaje | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`384 / d_model = 0.5` en este checkpoint) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- Modelo de dominio específico: no es adecuado para tareas de lenguaje natural general, conversación ni razonamiento fuera del ámbito químico.
- Riesgo de generar SMILES sintácticamente inválidos o moléculas químicamente inestables; se recomienda validación y filtrado posterior en producción.
- No se documentan sesgos conocidos ni evaluación de toxicidad o sesgo químico.
- No se especifica la longitud de contexto soportada, lo que limita el diseño de prompts largos o condicionamiento extenso.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales específicas del autor.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_b880c032
- Repositorio del código de carga (`src.utils.runtime`, `load_novomolgen`): no disponible como enlace público en la información proporcionada.
- Paper, blog o demo: no disponibles.
