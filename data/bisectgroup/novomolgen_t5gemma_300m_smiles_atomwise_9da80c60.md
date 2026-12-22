# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_9da80c60

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_9da80c60 es un checkpoint preentrenado de un modelo de lenguaje químico (chemical language model) basado en la arquitectura t5gemma, desarrollado por el grupo bisectgroup. Está especializado en generación de moléculas representadas como cadenas SMILES con tokenización atomwise, lo que lo hace adecuado para tareas de diseño molecular y quimioinformática generativa.

El modelo cuenta con aproximadamente 302 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con integración nativa en la librería transformers. Un aspecto técnico crítico es que fue entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384; para este checkpoint (d_model = 1024) es obligatorio aplicar un multiplicador de lectura logit_mult = 0.375 antes de muestrear, o la temperatura efectiva de los logits será incorrecta.

Es relevante porque representa un ejemplo de adaptación de modelos encoder-decoder tipo T5/Gemma a dominios científicos especializados, con un esquema de escalado muP que permite transferir hiperparámetros entre anchos de modelo. El repositorio ocupa 18.1 GB, lo que sugiere la presencia de múltiples revisiones o artefactos adicionales además de los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder, familia T5/Gemma) |
| Parametros totales | 302.452.736 (~302 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 combinada con componentes de Gemma, orientada a tareas text2text-generation. Está especializado en el dominio químico mediante tokenización atomwise sobre cadenas SMILES, lo que implica que la unidad de tokenización se corresponde con átomos y estructuras químicas en lugar de subpalabras lingüísticas convencionales.

El entrenamiento se realizó bajo maximal-update parameterization (muP) con ancho base d_base = 384. En este esquema, los logits deben escalarse como logits = raw_logits * (384.0 / d_model); para este checkpoint con d_model = 1024, el factor es 0.375. La model card advierte explícitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante load_novomolgen, que instala automáticamente el hook de escalado de lectura muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SMILES mediante tokenización atomwise.
- Modelado de lenguaje químico en modo text2text (encoder-decoder).
- Compatibilidad con la librería transformers y con endpoints compatibles (tag endpoints_compatible).
- Soporte de escalado muP para transferencia de hiperparámetros entre anchos de modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (el dominio es químico, no lingüístico).

## Casos de uso

- Generación de bibliotecas moleculares virtuales: el modelo puede muestrear cadenas SMILES válidas para construir colecciones de candidatos en cribado virtual, aprovechando su entrenamiento específico en representaciones atomwise.
- Diseño molecular de novo condicionado: al ser encoder-decoder, puede utilizarse para transformar representaciones de entrada (por ejemplo, propiedades o fragmentos) en moléculas SMILES de salida, integrándose en pipelines de descubrimiento de fármacos.
- Aumento de datos en quimioinformática: generación de moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploración de espacio químico: muestreo controlado mediante el ajuste de temperatura efectiva a través del multiplicador muP, útil para calibrar diversidad frente a validez de las moléculas generadas.
- Integración en flujos de transformers: al cargarse con load_novomolgen y ser compatible con endpoints, puede desplegarse en servicios de inferencia text2text para consultas químicas programáticas.
- Investigación en escalado muP: el checkpoint sirve como caso de estudio para validar técnicas de transferencia de hiperparámetros entre anchos de modelo en dominios científicos.
- Filtrado y priorización de candidatos: combinado con modelos de docking o scoring, puede generar variantes estructurales de una molécula semilla para su posterior evaluación computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~302 M parámetros): aproximadamente 1.2 GB para pesos, más overhead de activaciones y contexto; en fp16/bf16 se reduce a unos 0.6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; no se requieren A100 ni H100, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones de 8 bits.
- Opciones de despliegue: transformers con load_novomolgen (método recomendado por el autor); endpoints compatibles; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El tamaño del repositorio (18.1 GB) no refleja el tamaño de inferencia, sino artefactos adicionales o revisiones múltiples.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise_9da80c60 | ~302 M | no disponible | Química (SMILES atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos T5/Gemma base de tamaño similar | ~300 M | no disponible | Texto general | Apache 2.0 / Gemma terms | Hugging Face |
| Modelos de lenguaje químico tipo ChemBERTa / MolT5 | no disponible | no disponible | Química (SMILES) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Riesgo crítico de uso incorrecto: muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0.375 para d_model = 1024) produce logits con temperatura efectiva incorrecta.
- Sesgos conocidos: no documentados; al ser un modelo de dominio químico, puede reflejar sesgos presentes en los datasets de moléculas utilizados en el preentrenamiento.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con herramientas de quimioinformática (RDKit, etc.).
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni cobertura multilingüe; el dominio es exclusivamente químico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar obligaciones de redistribución.
- Caveat de producción: el repositorio de 18.1 GB y el bajo número de descargas (2) sugieren un modelo de investigación con validación limitada por la comunidad; no se han publicado benchmarks que respalden su rendimiento en producción.
- Dependencia de código externo: la carga recomendada requiere el módulo src.utils.runtime del autor (download_revision, load_novomolgen), no incluido en el paquete estándar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_9da80c60
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
