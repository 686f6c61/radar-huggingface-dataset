# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_6aca19ff

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico basados en la arquitectura T5Gemma, desarrollada por bisectgroup, orientada a la generación de moléculas representadas en formato SMILES. El checkpoint concreto reseñado aquí tiene 156 millones de parámetros y corresponde a una variante entrenada con tokenización atomwise (tokenización a nivel de átomo) sobre datos de química computacional.

El modelo resuelve la tarea de text2text generation aplicada a química: dado un prompt que describe propiedades o restricciones moleculares, genera cadenas SMILES válidas. Su relevancia radica en que aplica parametrización muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de entrenamiento, una técnica poco común en modelos de química open source.

La arquitectura es un encoder-decoder T5Gemma (adaptación de Gemma a la estructura T5) con 156,052,992 parámetros totales. El checkpoint se distribuye bajo licencia Apache 2.0 y en formato safetensors dentro de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en quimica, no multilingue general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una adaptación de la familia Gemma de Google a la estructura encoder-decoder de T5. El checkpoint tiene una anchura de modelo (`d_model`) de 768, lo que implica que el multiplicador de lectura muP aplicado en la salida es `logit_mult = 384 / 768 = 0.5`. Esta parametrización muP (maximal-update parameterization) con anchura base 384 es una innovación técnica destacable: permite escalar la anchura del modelo manteniendo estables las tasas de aprendizaje óptimas, algo que en transformers convencionales requeriría reajuste manual.

La variante "atomwise" indica que la tokenización se realiza a nivel de átomo en las cadenas SMILES, en lugar de a nivel de carácter o subword genérico. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset químico ni si se aplicó RLHF, DPO o refinamiento posterior.

Un caveat crítico documentado por el autor: **no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP**, ya que los logits a anchuras distintas de 384 tendrían una temperatura efectiva incorrecta. El autor exige cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado muP.

## Capacidades

- Generación de texto especializada en química: produce cadenas SMILES válidas a partir de prompts descriptivos.
- Generación molecular condicionada: el formato text2text permite condicionar la generación a propiedades o restricciones descritas en el prompt.
- Tokenización atomwise: el modelo procesa moléculas a nivel de átomo, lo que puede mejorar la coherencia estructural de los SMILES generados.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de inferencia gestionada de Hugging Face.
- Soporte de muP: el escalado de lectura está integrado mediante la función de carga del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Generación de librerías virtuales para cribado virtual: dado un prompt con propiedades objetivo (peso molecular, logP, número de anillos), el modelo genera SMILES candidatos que se filtran posteriormente con RDKit para validar validez y propiedades. Es adecuado porque la tokenización atomwise reduce errores de sintaxis en las cadenas generadas.
- Diseño de moléculas guiado por texto: para investigadores que quieren explorar el espacio químico mediante prompts en lenguaje natural en lugar de escribir reglas de generación a mano.
- Aumento de datos en pipelines de química computacional: generar moléculas sintéticas para preentrenar o aumentar datasets de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Prototipado de modelos generativos en química: como punto de partida para fine-tuning sobre un dominio químico concreto (por ejemplo, una familia de fármacos o materiales) gracias a su licencia Apache 2.0 permisiva.
- Integración en servicios de descubrimiento de fármacos: desplegado como endpoint compatible con la infraestructura de Hugging Face para generar candidatos en un bucle de optimización iterativa.
- Investigación en parametrización muP aplicada a dominios científicos: el checkpoint sirve como referencia reproducible para estudiar cómo escala la anchura en modelos de lenguaje químico.
- Generación condicionada en pipelines de diseño generativo: combinado con modelos de scoring (docking, predictores de propiedades) para filtrar y refinar las moléculas generadas en cada iteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 312 MB solo para pesos (156M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB para inferencia en batch pequeño.
- VRAM estimada en cuantización de 8 bits: aproximadamente 156 MB para pesos; en 4 bits, aproximadamente 78 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para inferencia en FP16 en batch pequeño (RTX 3060, RTX 4090, etc.). Para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe holgadamente en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` del autor), endpoints compatibles de Hugging Face. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y dado el requisito de aplicar el hook muP, el despliegue con servidores estándar requeriría adaptación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise | 156M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) | T5Gemma, tokenizacion atomwise, muP |
| Modelos de generacion molecular SMILES basados en GPT (p. ej. variantes de ChemGPT) | variable (decenas a cientos de M) | no disponible | variable | Hugging Face / repositorios academicos | Decoder-only, tokenizacion subword o atomwise |
| Modelos quimicos encoder-decoder tipo MolT5 | ~77M-300M | no disponible | MIT / Apache | Hugging Face | T5 base, tokenizacion SMILES estandar |

La comparativa detallada con cifras concretas de rendimiento no está disponible en la información proporcionada. La principal diferencia diferencial de NovoMolGen frente a alternativas es la combinación de arquitectura T5Gemma con parametrización muP y tokenización atomwise, además de la licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- **Requisito crítico de carga**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para este checkpoint con `d_model = 768`). Hacerlo produce una temperatura efectiva incorrecta y muestras de baja calidad. Es obligatorio usar `load_novomolgen`.
- Riesgo de alucinación química: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas con propiedades no deseadas; se recomienda validación con RDKit en producción.
- Sesgos conocidos: no documentados en la información disponible; el modelo está entrenado presumiblemente sobre datasets químicos que pueden sobrerrepresentar ciertas clases de moléculas.
- Limitaciones de idioma: el modelo está especializado en química y no está pensado para generación de texto general multilingüe; los idiomas soportados no están documentados.
- Longitud de contexto: no disponible; en modelos T5Gemma típicos suele ser limitada (cientos a pocos miles de tokens), lo que restringe prompts muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveat de producción: el requisito de cargar mediante una función específica del autor (`load_novomolgen` desde `src.utils.runtime`) implica dependencia de código del repositorio, no solo del checkpoint; esto complica el despliegue con servidores de inferencia estándar.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_6aca19ff
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
