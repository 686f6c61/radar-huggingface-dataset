# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_96ee44c6

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico preentrenados orientados a la generación de moléculas, desarrollada por bisectgroup. Este checkpoint concreto, `NovoMolGen_t5gemma_32m_smiles_atomwise_96ee44c6`, emplea la arquitectura T5Gemma (un encoder-decoder basado en Gemma adaptado al paradigma T5) con aproximadamente 30,8 millones de parámetros y un tamaño de repositorio de 0,4 GB. La tarea principal es text2text-generation aplicada a química y generación molecular.

Su relevancia radica en dos aspectos: por un lado, demuestra la aplicación de modelos encoder-decoder compactos al dominio químico, donde la generación de cadenas SMILES válidas requiere un sesgo inductivo distinto al de los modelos de lenguaje generalistas; por otro, introduce el entrenamiento bajo maximal-update parameterization (muP) con una anchura base de `d_base = 384`, lo que permite escalar el modelo manteniendo hiperparámetros de optimización estables entre anchuras. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura `logit_mult = 384 / 384 = 1`.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ser cargado mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP. No se dispone de datos sobre el número de descargas ni de likes en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, base Gemma adaptada a T5) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tarea | text2text-generation |
| Tamano del repo | 0,4 GB |
| Versionado | revision `96ee44c6` (commit del Hub) |
| Fecha de creacion | 2026-12-15 |
| Fecha de actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

NovoMolGen se construye sobre T5Gemma, una adaptación del transformer decoder-only Gemma al paradigma encoder-decoder de T5. El checkpoint contiene 30.829.056 parámetros y una anchura de modelo `d_model = 384`, que coincide con la anchura base `d_base` usada en el entrenamiento bajo muP. La tarea es text2text-generation en el dominio químico, con representación de moléculas en formato SMILES (la variante `smiles_atomwise` sugiere una tokenización a nivel de átomo de la cadena SMILES).

El entrenamiento se realizó bajo maximal-update parameterization (muP), una técnica que fija hiperparámetros de optimización (learning rate, inicialización) en función de una anchura base y los escala de forma que permanezcan estables al cambiar el tamaño del modelo. En este esquema, la lectura de logits debe multiplicarse por `logit_mult = d_base / d_model = 384 / 384 = 1`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, porque en anchuras distintas de 384 la temperatura efectiva de los logits sería incorrecta. La carga recomendada es mediante `load_novomolgen`, que instala el hook de escalado automáticamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de moléculas en representación SMILES a partir de prompts textuales (tarea text2text-generation).
- Modelado de lenguaje químico en el dominio de la química molecular.
- Tokenización atomwise de cadenas SMILES (según el sufijo `smiles_atomwise` del checkpoint).
- Compatibilidad con la librería `transformers` y con endpoints del Hub (`endpoints_compatible`).
- Soporte de carga con escalado muP mediante `load_novomolgen`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (el dominio es químico, no natural).

## Casos de uso

- Generación de candidatos moleculares para cribado virtual: el modelo puede producir cadenas SMILES válidas a partir de descripciones textuales o restricciones, que después se filtran con RDKit para validar valencia, aromaticidad y reglas de Lipinski antes de pasar a docking o simulaciones.
- Aumento de datos en quimioinformática: generar variantes de moléculas similares a un conjunto semilla para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con validación química posterior.
- Exploración de espacio químico en diseño de fármacos: proponer estructuras candidatas dentro de una familia química indicada en el prompt, como punto de partida para optimización multiobjetivo.
- Diseño de materiales y disolventes: generar SMILES de moléculas con propiedades objetivo descritas en texto para cribado temprano en pipelines de materiales.
- Integración en pipelines de descubrimiento automatizado: al ser un modelo text2text de 30,8 M de parámetros, puede desplegarse en CPU o GPU consumer dentro de bucles de generación-filtrado-evaluación.
- Investigación en modelos de lenguaje químico: servir como checkpoint base para fine-tuning en tareas downstream como predicción de propiedades, retrosíntesis o generación condicionada.
- Benchmarking de escalado muP en dominio científico: al estar entrenado bajo muP con `d_base = 384`, permite estudiar la transferencia de hiperparámetros entre anchuras en modelos de química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,12 GB solo para pesos (30,8 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 0,06 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también GPU de datacenter (A100, H100) si se integra en un servicio mayor.
- Cabe en GPU consumer y en CPU; el tamaño de 0,4 GB del repo incluye pesos y artefactos auxiliares.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado por la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la categoría de modelos de lenguaje químico basados en transformers encoder-decoder de tamaño compacto (decenas de millones de parámetros) orientados a generación de SMILES, pero no se han podido verificar alternativas concretas con datos de esta ficha.

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`). En este checkpoint `d_model = 384`, por lo que `logit_mult = 1`, pero el uso correcto exige cargar mediante `load_novomolgen` para mantener la coherencia si se reutiliza el código con otras anchuras.
- No se documentan sesgos conocidos ni evaluación de toxicidad o sesgo, aunque al operar en dominio químico el riesgo de sesgo social es bajo y el riesgo principal es la generación de moléculas inválidas o no sintetizables.
- Riesgo de alucinación química: como todo modelo generativo de SMILES, puede producir cadenas sintácticamente válidas pero químicamente implausibles; se recomienda validación con RDKit y filtros de propiedades antes de cualquier uso downstream.
- Limitaciones de contexto e idioma: no disponibles; el dominio es químico y no se documenta soporte multilingüe natural.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveat para producción: el modelo tiene 30,8 M de parámetros y está orientado a investigación y experimentación; no se han publicado benchmarks que respalden su uso en producción sin evaluación previa en la tarea concreta.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_96ee44c6
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
