# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_39fccecc

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_39fccecc es un modelo de lenguaje químico preentrenado de tipo t5gemma, desarrollado por bisectgroup, orientado a la generación de moléculas representadas en notación SMILES. Con 30,8 millones de parámetros totales, es un modelo compacto de tipo encoder-decoder (text2text-generation) entrenado con la librería transformers y pesos en formato safetensors.

El modelo forma parte de la familia NovoMolGen, entrenada bajo parametrización de actualización máxima (muP) con anchura base d_base = 384. Esta decisión de diseño implica que la escala de los logits debe ajustarse mediante un multiplicador (logit_mult = 384 / d_model) para mantener una temperatura efectiva correcta al muestrear. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador es 1, aunque el autor advierte de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho ajuste.

Su relevancia radica en ser un modelo pequeño y especializado en generación molecular, con licencia Apache 2.0, lo que facilita su uso en pipelines de química computacional y descubrimiento de fármacos donde el coste de inferencia y el despliegue en hardware modesto son factores críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder, text2text-generation) |
| Parametros totales | 30.829.056 (aproximadamente 30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante de tipo encoder-decoder dentro de la familia T5/Gemma, configurada para tareas de generación texto-a-texto. El checkpoint está especializado en la modalidad "atomwise" sobre representaciones SMILES, lo que indica que el entrenamiento se orientó a la generación de moléculas a nivel de átomo en la secuencia SMILES.

El entrenamiento se realizó bajo parametrización de actualización máxima (muP) con anchura base d_base = 384. En muP, la escala de los logits de salida se multiplica por el factor 384 / d_model para mantener un comportamiento de temperatura consistente entre anchuras de modelo. Para este checkpoint, d_model = 384, de modo que el multiplicador es 1. El autor proporciona la función load_novomolgen, que instala automáticamente el hook de escalado del readout muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en notación SMILES mediante generación texto-a-texto.
- Modelado de lenguaje químico especializado en la modalidad atomwise.
- Generación condicionada a partir de texto de entrada (encoder-decoder).
- Compatible con la librería transformers y con endpoints_compatible según los metadatos del Hub.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se dispone de información sobre modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede producir secuencias SMILES válidas a partir de prompts textuales, sirviendo como generador rápido en fases de exploración de espacio químico.
- Filtrado y aumento de datos en química computacional: al ser un modelo de 30,8 M de parámetros, puede ejecutarse en lotes grandes para generar y ampliar conjuntos de moléculas sintéticas destinadas a entrenar modelos de propiedad molecular.
- Prototipado de pipelines de diseño molecular: su tamaño reducido y licencia Apache 2.0 permiten integrarlo en entornos de investigación con recursos limitados para validar hipótesis de generación condicionada.
- Inferencia en hardware modesto: con 30,8 M de parámetros, el modelo cabe en GPU de consumo y en CPU, lo que facilita su despliegue en estaciones de trabajo de laboratorio sin infraestructura de clúster.
- Servicio de generación molecular en endpoints compatibles: los metadatos indican endpoints_compatible, lo que permite exponerlo como servicio de inferencia texto-a-texto dentro de una plataforma de química.
- Base para ajuste fino específico: al ser un checkpoint preentrenado, puede servir como punto de partida para fine-tuning en tareas concretas de química medicinal, como generación condicionada a propiedades o scaffolds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 30,8 M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 120 MB de pesos, más overhead de activaciones y contexto; en fp16/bf16 se reduce a unos 60 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP del readout); no se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a la categoría de modelos de lenguaje químico especializados en generación SMILES, pero no se han facilitado datos de alternativas para establecer una comparativa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP (logit_mult = 384 / d_model); en este checkpoint el multiplicador es 1, pero el autor advierte de que en anchuras distintas el muestreo directo produce una temperatura efectiva incorrecta. Debe cargarse mediante load_novomolgen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo generativo de SMILES, existe el riesgo general de producir secuencias que no correspondan a moléculas químicamente válidas, aunque no se documenta en la información disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no se dispone de validación externa ni de benchmarks publicados. La carga requiere código propio del autor (src.utils.runtime) no incluido en el repositorio estándar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_39fccecc
