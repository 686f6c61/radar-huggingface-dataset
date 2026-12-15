# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_2d9bb8a8

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_2d9bb8a8 es un checkpoint de un modelo de lenguaje químico especializado en generación molecular, desarrollado por el grupo bisectgroup. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma, parametrizado con maximal-update parameterization (muP), y entrenado para la tarea text2text-generation aplicada a química, concretamente a la generación de moléculas en representación SMILES con una variante de tokenización atomwise.

El modelo tiene 4.855.040 parámetros totales (aproximadamente 4,86 millones), lo que lo sitúa en la categoría de modelos muy pequeños, adecuados para experimentación, investigación en química computacional y despliegue en entornos con recursos limitados. El tamaño del repositorio es de 0,2 GB y los pesos están en formato safetensors, siendo compatible con la librería transformers.

Su relevancia radica en que aplica muP (maximal-update parameterization) a un modelo t5gemma de anchura reducida (d_model = 160), lo que exige aplicar un multiplicador de readout (logit_mult = 384 / 160 = 2.4) para obtener una temperatura efectiva correcta en la generación. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) con muP |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una familia de modelos encoder-decoder de tipo transformer derivada del ecosistema T5/Gemma, configurada aquí con una anchura de modelo (d_model) de 160 y un total de 4.855.040 parámetros. La particularidad técnica principal es el uso de maximal-update parameterization (muP) con una anchura base de referencia d_base = 384. Bajo muP, los logits deben escalarse según la fórmula logits = raw_logits * (384.0 / d_model), lo que para este checkpoint (d_model = 160) implica un logit_mult = 2.4.

El entrenamiento se ha orientado a la generación molecular en formato SMILES con tokenización atomwise, dentro del proyecto NovoMolGen. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card advierte explícitamente que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP, y recomienda cargar el modelo mediante la función load_novomolgen, que instala automáticamente el hook de escalado.

## Capacidades

- Generación de texto en el dominio químico, específicamente generación de moléculas representadas como cadenas SMILES.
- Pipeline text2text-generation, con entrada y salida en formato texto.
- Tokenización atomwise para la representación molecular.
- Compatibilidad con la librería transformers y con endpoints_compatible.
- Entrenado bajo muP, lo que permite escalado controlado de la anchura del modelo.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de moléculas candidatas en pipelines de descubrimiento de fármacos: el modelo puede producir cadenas SMILES a partir de representaciones de entrada, sirviendo como generador de propuestas moleculares que luego se filtran con criterios de docking o propiedades fisicoquímicas.
- Aumento de datos para modelos de química computacional: al ser un modelo pequeño (4,86 M de parámetros), puede ejecutarse en lotes masivos para generar variantes moleculares sintéticas que amplíen datasets de entrenamiento.
- Prototipado rápido en investigación académica: su tamaño reducido y licencia Apache 2.0 permiten experimentar con arquitecturas t5gemma en dominios químicos sin requerir infraestructura de GPU de gran escala.
- Integración en pipelines de text2text-generation con transformers: el modelo puede cargarse mediante load_novomolgen y encadenarse con otros componentes de procesamiento de texto en flujos de trabajo de química.
- Evaluación de técnicas muP en modelos de dominio específico: el checkpoint sirve como caso de estudio para investigar cómo el escalado de readout (logit_mult = 2.4) afecta a la calidad de la generación en modelos de anchura reducida.
- Generación condicionada de moléculas en entornos educativos o de demostración: dado su bajo coste computacional, puede desplegarse en notebooks o entornos locales para ilustrar modelos generativos aplicados a química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,86 M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 20 MB para los pesos, más el overhead de activaciones y contexto; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer como RTX 3060, RTX 4060 o incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer moderna y también en CPU.
- Opciones de despliegue: la model card indica carga mediante load_novomolgen (función del proyecto NovoMolGen) sobre transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables de la misma categoría (generación molecular con t5gemma y muP) para elaborar una comparativa rigurosa con parámetros, contexto, rendimiento y licencia. Se indica "no disponible".

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: la model card advierte de forma crítica que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP (logit_mult = 2.4 para d_model = 160); hacerlo produce una temperatura efectiva incorrecta.
- Dependencia de código externo: la carga recomendada requiere la función load_novomolgen del proyecto NovoMolGen, no incluida en el repositorio de Hugging Face, lo que añade una dependencia de código externo para su uso correcto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo generativo de moléculas, existe riesgo de producir SMILES inválidos o químicamente implausibles.
- Limitaciones de contexto o idioma: no disponibles; el modelo está orientado al dominio químico y a representaciones SMILES, no a lenguaje natural general.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías.
- Caveats para producción: el modelo es muy pequeño (4,86 M de parámetros) y no se han publicado benchmarks; no hay evidencia en la información disponible de su robustez en producción. Las descargas y likes registrados son 0, lo que sugiere un checkpoint recién publicado o de uso experimental.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_2d9bb8a8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
