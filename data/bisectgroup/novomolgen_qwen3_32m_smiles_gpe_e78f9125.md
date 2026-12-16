# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e78f9125

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. Con 32,26 millones de parámetros, se presenta como un checkpoint base para tareas de diseño molecular computacional, no como un asistente conversacional general.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una técnica que permite escalar hiperparámetros de forma consistente a distintos tamaños de red. Este checkpoint concreto tiene `d_model = 384`, por lo que el multiplicador de readout `logit_mult = 384 / 384 = 1`; sin embargo, la model card advierte de que otros checkpoints de la familia requieren aplicar dicho multiplicador para no distorsionar la temperatura efectiva de muestreo.

Es relevante en el contexto de la química generativa open source porque ofrece una base ligera, con licencia Apache 2.0 y formato compatible con `transformers` y text-generation-inference, pensada para ser integrada en pipelines de generación y cribado de moléculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad estándar con cuantizaciones de la librería transformers, no confirmada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer causal decoder-only con atención estándar y mecanismos propios de la familia Qwen (RoPE, normalización RMSNorm y capas de atención con proyecciones QKV). El tamaño es de 32,26 millones de parámetros con `d_model = 384`, lo que lo sitúa en la gama ultra-ligera de la familia.

El entrenamiento se realiza bajo maximal-update parameterization (muP), con anchura base `d_base = 384` y una regla de readout `logits = raw_logits * (384.0 / d_model)`. En este checkpoint `logit_mult = 1`, pero la model card indica explícitamente que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado de readout. El dominio de entrenamiento es química y generación molecular en formato SMILES. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, específicamente cadenas SMILES de moléculas.
- Generación molecular condicionada o no condicionada (el sufijo `gpe` del nombre del checkpoint sugiere alguna forma de preentrenamiento guiado, aunque su significado exacto no está documentado en la model card).
- Compatible con el pipeline `text-generation` de `transformers` y con text-generation-inference.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingües ni de visión, audio o thinking mode.
- No se documenta soporte de decodificación especulativa ni atención lineal.

## Casos de uso

- Generación de librerías de moléculas candidatas para cribado virtual: el modelo puede muestrear SMILES válidos de forma masiva y alimentar pipelines de docking o filtrado por propiedades, aprovechando su tamaño reducido para ejecutar generación de alto throughput en una sola GPU.
- Aumento de datos para modelos de química: se puede usar para generar SMILES sintéticos que amplíen datasets de entrenamiento de clasificadores de toxicidad, solubilidad o actividad, con la ventaja de que el modelo es lo bastante pequeño para correr en local.
- Preentrenamiento base para fine-tuning en tareas específicas: al ser un checkpoint base de 32M parámetros, sirve como punto de partida para ajuste supervisado en generación dirigida a una diana o familia química concreta.
- Exploración de espacio químico en investigación académica: investigadores pueden muestrear y analizar distribuciones de moléculas generadas para estudiar sesgos del modelo o propiedades emergentes de la representación SMILES.
- Integración en pipelines de CI/CD de química computacional: gracias a la compatibilidad con text-generation-inference y `transformers`, puede desplegarse como endpoint para validar SMILES generados por otros componentes del pipeline.
- Prototipado de modelos muP a pequeña escala: el checkpoint sirve como referencia para validar implementaciones de muP y del hook de readout scaling antes de escalar a anchuras mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 129 MB para pesos (32,26M × 4 bytes); en fp16/bf16, unos 65 MB. Con overhead de activaciones y KV cache, el consumo real es muy bajo, del orden de unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en GPUs de gama integrada con suficiente memoria.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el hook de muP), text-generation-inference (según los tags del repo), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no está confirmado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de la misma familia, otros checkpoints de NovoMolGen con distinta anchura `d_model` compartirían arquitectura y licencia, pero sus especificaciones concretas no están disponibles en esta ficha.

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o químicamente inestables; no se documenta ningún filtro de validez en la model card.
- Sesgos del dataset de entrenamiento en cuanto a familias químicas y distribución de propiedades, no cuantificados.
- Riesgo de alucinación en el sentido de moléculas plausibles pero no sintetizables o con propiedades no verificadas.
- Limitaciones de contexto e idioma no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar si el autor impone condiciones adicionales no reflejadas en la model card.
- Caveat crítico de producción: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (`logit_mult = 384 / d_model`); en este checkpoint vale 1, pero en otros de la familia no. Usar siempre `load_novomolgen`.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e78f9125
