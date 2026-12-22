# bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_cc96df55

## Resumen

NovoMolGen_t5gemma_12m_smiles_atomwise_cc96df55 es un checkpoint preentrenado de un modelo de lenguaje químico basado en la arquitectura t5gemma (encoder-decoder de tipo T5 con inicialización Gemma), desarrollado por bisectgroup dentro del proyecto NovoMolGen. Está especializado en generación de moléculas representadas como cadenas SMILES en modalidad atomwise, es decir, generando la secuencia token a token en lugar de por fragmentos.

El modelo resuelve la tarea de generación condicionada de estructuras moleculares válidas en notación SMILES, un problema central en diseño de fármacos, cribado virtual y química computacional. Su relevancia práctica radica en que es un checkpoint pequeño (12,49 millones de parámetros) entrenado bajo parametrización muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar hiperparámetros de forma consistente entre distintos anchos de modelo.

Es un modelo de nicho orientado a investigación en generación molecular, no un modelo de propósito general. La model card advierte explícitamente de que la decodificación requiere aplicar un factor de escala en la lectura de logits (logit_mult = 384 / d_model = 1,5 para este checkpoint de d_model = 256), por lo que no debe muestrearse directamente con las clases estándar de Transformers sin instalar el hook de muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, inicialización Gemma) |
| Parametros totales | 12.489.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (dominio: notación SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un transformer encoder-decoder de la familia T5 inicializado a partir de pesos Gemma, adaptado aquí a text2text-generation sobre cadenas SMILES. El checkpoint tiene 12.489.216 parámetros totales y un ancho de modelo d_model = 256, según se deduce del factor de escala muP indicado en la model card (384 / 256 = 1,5).

El entrenamiento se realizó bajo parametrización muP con ancho base d_base = 384, un esquema que permite reutilizar hiperparámetros óptimos al variar el ancho del modelo. La modalidad de generación es atomwise (generación token a token de la secuencia SMILES) y el identificador del checkpoint incluye el sufijo cc96df55, presumiblemente un hash de configuración o de datos de entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico: producción de cadenas SMILES válidas a partir de una entrada de texto (text2text-generation).
- Generación molecular atomwise: construcción secuencial de moléculas token a token en notación SMILES.
- Modelado condicionado: al ser encoder-decoder, admite entradas de condicionamiento (prompts o descriptores) para guiar la generación.
- Integración con el ecosistema Transformers (pipeline text2text-generation, endpoints_compatible).
- Compatibilidad con el runtime NovoMolGen mediante la función load_novomolgen, que instala automáticamente el hook de escala muP.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo en lenguaje natural.

## Casos de uso

- Diseño de moléculas condicionado: generar candidatos SMILES a partir de una descripción o propiedad objetivo, usando el encoder-decoder para condicionar la salida y filtrando después por validez química con RDKit.
- Cribado virtual exploratorio: producir lotes de moléculas diversas para enriquecer librerías virtuales antes de evaluaciones de docking o predicciones de propiedades.
- Aumento de datos en química computacional: generar variantes SMILES de moléculas existentes para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Investigación en parametrización muP: servir como checkpoint de referencia de ancho pequeño (d_model = 256) para estudiar transferencia de hiperparámetros y escalado de modelos químicos.
- Benchmarking de generación molecular: evaluar métricas de validez, unicidad y novedad de SMILES generados frente a otros modelos de la misma familia NovoMolGen.
- Prototipado de pipelines de generación en entornos con recursos limitados: al tener solo 12,5 millones de parámetros, puede ejecutarse en GPU de consumo para experimentos rápidos de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,49 millones de parámetros, los pesos ocupan aproximadamente 25 MB en fp16/bf16 y unos 50 MB en fp32. La VRAM efectiva vendrá dominada por el tamaño de lote y la longitud de secuencia, no por los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 e incluso en CPU para inferencia de baja latencia.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar la escala muP), endpoints de Hugging Face (endpoints_compatible). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 12M de parámetros, se espera latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_12m_smiles_atomwise (este) | 12,49 M | no disponible | Apache-2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen (misma familia) | no disponible | no disponible | Apache-2.0 | Hugging Face (bisectgroup) |
| Modelos de generación molecular SMILES de propósito general | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, modelos químicos basados en T5, GPT o modelos especializados en SMILES). La comparativa queda limitada a la propia familia NovoMolGen, cuyos otros checkpoints no están detallados aquí.

## Limitaciones y advertencias

- Escala muP obligatoria: la model card advierte de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura logit_mult = 384 / d_model (1,5 para este checkpoint). Omitirlo produce una temperatura efectiva incorrecta en los logits.
- Carga recomendada: usar siempre load_novomolgen, que instala el hook de escala muP automáticamente; el ejemplo de la model card depende de módulos del repositorio src.utils.runtime que no forman parte del paquete estándar de Transformers.
- Validez química no garantizada: al ser un modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se requiere validación posterior con herramientas como RDKit.
- Dominio muy restringido: está entrenado para generación molecular en notación SMILES, no para lenguaje natural ni tareas generales; no debe usarse como modelo conversacional.
- Sesgos del dataset: no se documenta la composición del corpus de entrenamiento, por lo que se desconocen sesgos hacia ciertas clases químicas o esqueletos moleculares.
- Riesgo de alucinación química: puede generar moléculas plausibles en formato pero sin sentido farmacológico o sintético; cualquier candidato debe pasar por filtros de propiedades y síntesis.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del proyecto NovoMolGen y de los datos de entrenamiento subyacentes.
- Metadatos incompletos: no hay información sobre longitud de contexto, idiomas, cuantizaciones ni benchmarks, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- Repositorio con 0 descargas y 0 likes: es un checkpoint recién publicado y sin validación comunitaria, por lo que su robustez no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_cc96df55
- Proyecto NovoMolGen: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Repositorio de código (src.utils.runtime): no disponible en la información proporcionada
