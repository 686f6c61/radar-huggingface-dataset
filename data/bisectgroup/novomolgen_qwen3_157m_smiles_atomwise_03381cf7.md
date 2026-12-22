# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_03381cf7

## Resumen

NovoMolGen `qwen3_157m_smiles_atomwise_03381cf7` es un checkpoint de modelo de lenguaje químico preentrenado por bisectgroup, basado en la arquitectura Qwen3 y orientado a la generación de moléculas representadas como cadenas SMILES con tokenización atomwise. El modelo tiene 158.240.256 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para `transformers` y text-generation-inference.

Su relevancia radica en el uso de maximal-update parameterization (muP) con anchura base `d_base = 384`: para este checkpoint, con `d_model = 768`, el multiplicador de logits es `logit_mult = 384 / 768 = 0.5`. Esto implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el escalado de readout, sino cargando el modelo mediante `load_novomolgen`, que instala el hook correspondiente.

El repositorio ocupa 9,5 GB y registra 12 descargas y 0 likes en el momento de la consulta. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, según tags y model card) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generación de texto, adaptado al dominio químico mediante tokenización atomwise sobre representaciones SMILES. El checkpoint se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparámetros entre anchuras de modelo. Para este checkpoint con `d_model = 768`, el readout de logits debe escalarse por `logit_mult = 384 / 768 = 0.5`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal. La única indicación técnica destacable es la necesidad de cargar el modelo mediante `load_novomolgen` para aplicar correctamente el escalado muP del readout; de lo contrario, la temperatura efectiva de muestreo sería incorrecta en anchuras distintas de 384.

## Capacidades

- Generación de texto especializada en química y generación molecular.
- Producción de moléculas en formato SMILES con tokenización atomwise.
- Modelo de lenguaje causal apto para `text-generation` vía `transformers`.
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES válidas de forma masiva para construir librerías combinatorias destinadas a docking o cribado de alto rendimiento, aprovechando su entrenamiento específico en representaciones atomwise.
- Diseño de análogos de compuestos conocidos: partiendo de un SMILES semilla, el modelo puede generar variantes estructurales mediante generación condicionada por prefijo, útil en optimización de leads.
- Aumento de datos en proyectos de quimioinformática: puede generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploración de espacio químico en investigación académica: con 158M parámetros, el checkpoint es ligero y puede ejecutarse en una única GPU consumer para experimentos de generación molecular reproducible.
- Integración en pipelines de descubrimiento de fármacos: al ser compatible con `transformers` y text-generation-inference, puede desplegarse como servicio de generación molecular dentro de flujos automatizados de diseño.
- Generación condicionada por propiedades: si se dispone de datos etiquetados, el modelo puede usarse como base para fine-tuning orientado a propiedades objetivo (logP, peso molecular, actividad) mediante ajuste supervisado.
- Prototipado de modelos químicos con muP: sirve como referencia para estudiar el escalado muP en dominios científicos, dado que expone explícitamente el multiplicador de readout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,63 GB solo para pesos (158M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,16 GB; en 4 bits: aproximadamente 0,08 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16; RTX 4090, A100 o H100 sobran ampliamente para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference y endpoints compatibles. No se menciona soporte explícito para llama.cpp, Ollama o vLLM en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia general de la categoría, los modelos de generación molecular basados en transformers suelen tener tamaños entre 10M y 1B parámetros, pero no se han facilitado datos concretos de alternativas para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / 768 = 0.5`; la temperatura efectiva sería incorrecta y la calidad de las generaciones se degradaría.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; en generación molecular, puede producir SMILES sintácticamente inválidos o químicamente inestables.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia.
- Caveat para producción: el repositorio ocupa 9,5 GB pese a tener solo 158M parámetros, lo que sugiere la presencia de artefactos adicionales (posiblemente múltiples revisiones o ficheros auxiliares); conviene verificar qué se descarga antes de desplegar.
- No se han publicado benchmarks ni evaluación de calidad de generación molecular en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_03381cf7
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
