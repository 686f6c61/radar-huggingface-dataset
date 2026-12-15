# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_557f043e

## Resumen

NovoMolGen es un modelo de lenguaje químico especializado en generación de moléculas, desarrollado por bisectgroup. Se trata de un checkpoint preentrenado de tipo T5Gemma (arquitectura encoder-decoder derivada de Gemma) con 156 millones de parámetros, afinado para la tarea de generación molecular en representación SMILES con tokenización atomwise. El modelo se enmarca en la familia NovoMolGen y utiliza la parametrización muP (maximal-update parameterization) con anchura base de 384.

El modelo resuelve el problema de la generación de estructuras moleculares válidas en formato SMILES, una tarea central en descubrimiento de fármacos y diseño computacional de materiales. Su relevancia radica en combinar una arquitectura Transformer moderna (T5Gemma) con técnicas de escalado de hiperparámetros (muP) que permiten transferir configuraciones de entrenamiento entre distintos tamaños de modelo.

La ficha se basa en la información disponible en el Hub de Hugging Face. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 5,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder Transformer) |
| Parametros totales | 156.052.992 (~156 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text-to-text de T5. Con 156 millones de parámetros y una anchura de modelo (`d_model`) de 768, el checkpoint se ha entrenado bajo parametrización muP con anchura base `d_base = 384`. Esto implica que la escala de lectura de logits debe multiplicarse por `384 / 768 = 0,5` para obtener la temperatura efectiva correcta.

La tokenización es atomwise sobre representaciones SMILES, lo que significa que los átomos y sus componentes se tratan como unidades discretas durante la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante la función `load_novomolgen`, que instala el hook de escalado automáticamente.

## Capacidades

- Generación de moléculas en formato SMILES mediante tokenización atomwise.
- Modelado de lenguaje químico especializado (preentrenamiento de dominio).
- Generación text-to-text (pipeline `text2text-generation`).
- Compatible con la librería `transformers` y con endpoints compatibles.
- Soporte de escalado muP para transferencia de hiperparámetros entre anchuras de modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No se documentan capacidades multilingües de lenguaje natural.

## Casos de uso

- Diseño de fármacos asistido por ordenador: el modelo puede generar candidatos moleculares en SMILES como punto de partida para cribado virtual, aprovechando su entrenamiento específico en química y la tokenización atomwise para preservar la validez sintáctica de las estructuras.
- Generación de librerías combinatorias: permite muestrear grandes conjuntos de moléculas válidas para alimentar pipelines de docking molecular o modelos de predicción de propiedades (ADMET).
- Aumento de datos en quimioinformática: sirve para generar moléculas sintéticas que amplíen datasets pequeños en tareas de clasificación o regresión de propiedades químicas.
- Preentrenamiento de dominio para ajuste fino posterior: al ser un checkpoint preentrenado, puede servir como base para fine-tuning en tareas específicas como generación condicionada a propiedades, optimización multiobjetivo o diseño de scaffolds.
- Integración en pipelines de descubrimiento de materiales: generación de estructuras candidatas en dominios donde la representación SMILES sea aplicable (polímeros, ligandos, compuestos orgánicos).
- Investigación en modelos de lenguaje químico: el uso de muP con anchura base 384 facilita experimentos de escalado y comparación entre checkpoints de distintos tamaños de la familia NovoMolGen.
- Evaluación de validez molecular: como modelo preentrenado, puede emplearse para estudiar la tasa de validez sintáctica de SMILES generados y comparar con otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,6 GB para los pesos (156 M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` con `transformers` y `torch`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La advertencia sobre el multiplicador muP implica que el despliegue debe respetar el hook de escalado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 157M (este) | 156 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la búsqueda para establecer una comparativa rigurosa con modelos comparables de generación molecular (por ejemplo, modelos basados en GPT químico o variantes de ChemGPT). Se indica "no disponible".

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0,5` en este checkpoint); hacerlo produce temperaturas efectivas incorrectas.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir estructuras sintácticamente inválidas o químicamente inestables; no se reportan tasas de validez.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de pipelines que requieran moléculas grandes o prompts extensos.
- No se documentan idiomas soportados; el modelo es de dominio químico y no está orientado a lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigación sin garantías de rendimiento en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un uso muy limitado o reciente; no hay evidencia comunitaria de validación externa.
- El repositorio ocupa 5,6 GB, lo que sugiere que puede incluir artefactos adicionales además de los pesos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_557f043e
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
