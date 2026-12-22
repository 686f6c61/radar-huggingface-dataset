# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_546f919c

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado basado en la arquitectura t5gemma, desarrollado por bisectgroup. Está diseñado específicamente para la generación de moléculas representadas en formato SMILES mediante un enfoque de tokenización atomwise. El checkpoint concreto tiene aproximadamente 30,8 millones de parámetros y se distribuye bajo licencia Apache 2.0.

El modelo se entrena bajo parametrización de actualización máxima (muP) con una anchura base de 384, lo que permite escalar la arquitectura sin reajustar hiperparámetros. Es relevante para flujos de diseño molecular asistido por IA, donde se necesita generar estructuras químicas válidas de forma controlada y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un transformer encoder-decoder, con una anchura de modelo (`d_model`) de 384. Se ha entrenado bajo parametrización muP (maximal-update parameterization) con anchura base 384, lo que implica que la multiplicación de lectura de logits es `logit_mult = 384 / d_model = 1` para este checkpoint concreto.

La tokenización es atomwise sobre representaciones SMILES, orientada a la generación de moléculas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SMILES con tokenización atomwise.
- Modelado de lenguaje químico preentrenado para tareas de diseño molecular.
- Compatibilidad con la librería transformers y con endpoints compatibles.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de candidatos moleculares: el modelo produce cadenas SMILES válidas que pueden filtrarse posteriormente con herramientas de quimioinformática (RDKit) para cribado virtual.
- Exploración de espacio químico: muestreo de estructuras diversas para alimentar pipelines de descubrimiento de fármacos en fases tempranas.
- Aumento de datos para modelos predictivos: generación de moléculas sintéticas que amplían datasets de entrenamiento de modelos de propiedades químicas.
- Preentrenamiento base para fine-tuning: punto de partida para ajustar el modelo a tareas específicas como generación condicionada a propiedades o scaffolds.
- Integración en pipelines de diseño generativo: uso como componente generativo dentro de flujos que combinan docking, predicción de propiedades y optimización multiobjetivo.
- Investigación en modelado de lenguaje aplicado a química: estudio de representaciones atomwise y parametrización muP en dominios científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 123 MB solo para pesos (30,8M parámetros × 4 bytes), más overhead de activaciones y runtime; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 son válidas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP de lectura); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es obligatorio cargar el modelo mediante `load_novomolgen` para aplicar el multiplicador muP de lectura (`logit_mult = 384 / d_model`); usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente produce logits con temperatura efectiva incorrecta en anchuras distintas de 384.
- No se dispone de información sobre sesgos, tasas de alucinación o validez química de las moléculas generadas.
- No se documentan limitaciones de contexto ni de idioma.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- El checkpoint tiene muy pocas descargas (2) y ningún like, lo que sugiere un modelo reciente o poco validado por la comunidad; conviene evaluar su calidad empíricamente antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_546f919c
