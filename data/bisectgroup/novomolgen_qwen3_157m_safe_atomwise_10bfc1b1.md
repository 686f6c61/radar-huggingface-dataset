# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_10bfc1b1

## Resumen

NovoMolGen_qwen3_157m_safe_atomwise_10bfc1b1 es un checkpoint de un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se construye sobre la arquitectura Qwen3 con 158.240.256 parámetros totales y está orientado a la generación de moléculas mediante representación en lenguaje químico (SMILES u equivalentes), no a conversación general.

El modelo se entrena bajo parametrización de actualización máxima (muP) con ancho base d_base = 384, lo que obliga a aplicar un multiplicador de lectura en la capa de logits (logit_mult = 384 / d_model; para este checkpoint con d_model = 768, logit_mult = 0.5). El sufijo "safe_atomwise" indica una variante orientada a la generación segura a nivel de átomo, es decir, con control sobre la validez sintáctica y química de las cadenas generadas.

Es relevante para equipos de descubrimiento de fármacos y quimioinformática que buscan modelos generativos ligeros, desplegables en hardware modesto, con licencia Apache 2.0 y compatibles con el ecosistema transformers y text-generation-inference. El repositorio ocupa 5.7 GB, lo que sugiere la presencia de múltiples artefactos además de los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) con parametrización muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otras no publicadas) |
| Idiomas soportados | no disponible (modelo de dominio químico, no multilingüe general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, con d_model = 768 y 158,24 millones de parámetros. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base d_base = 384, una técnica que permite transferir hiperparámetros óptimos entre anchos de modelo y escalar de forma más predecible. Como consecuencia, la capa de salida debe escalarse con logit_mult = 384 / d_model = 0.5 en este checkpoint; omitir este factor altera la temperatura efectiva de muestreo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset químico, ni sobre si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento. La variante "safe_atomwise" sugiere un tratamiento específico de la generación a nivel de átomo orientado a reducir cadenas inválidas, pero los detalles técnicos de ese mecanismo no están documentados en la información disponible.

## Capacidades

- Generación de texto en el dominio químico: producción de representaciones moleculares (cadenas tipo SMILES) a partir de contexto o prefijos.
- Generación de moléculas condicionada por prefijo o prompt químico, orientada a exploración de espacio químico.
- Generación "safe atomwise": control orientado a la validez de la secuencia a nivel de átomo, según el sufijo del checkpoint.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües generales: no disponibles; el modelo está especializado en lenguaje químico.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de bibliotecas moleculares virtuales: el modelo puede muestrear grandes conjuntos de moléculas candidatas a partir de prefijos o prompts químicos, acelerando el cribado virtual previo a simulación o síntesis.
- Optimización de leads en descubrimiento de fármacos: dado un esqueleto o fragmento inicial, el modelo puede generar análogos estructurales para explorar relaciones estructura-actividad.
- Filtrado de validez química en pipelines de generación: la variante safe_atomwise permite reducir la proporción de cadenas inválidas antes de pasar los candidatos a herramientas de quimioinformática como RDKit.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de predicción de ADMET o toxicidad.
- Prototipado rápido en investigación académica: al ser un modelo de 158M parámetros con licencia Apache 2.0, es adecuado para experimentos en entornos con GPU de gama media o incluso CPU con cuantización.
- Integración en servicios de generación vía TGI: su compatibilidad con text-generation-inference permite desplegarlo como endpoint HTTP dentro de una plataforma interna de quimioinformática.
- Exploración de espacio químico condicionada: uso del modelo como generador condicional para muestrear regiones específicas del espacio molecular definidas por el prefijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB para contextos moderados.
- VRAM estimada en fp32: aproximadamente 0,63 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también GPU de datacenter (A100, H100) si se despliega en servicio compartido.
- Cabe holgadamente en GPU consumer e incluso en CPU con cuantización.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference; llama.cpp, Ollama o vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles. Con 158M parámetros se espera baja latencia en GPU consumer, pero no hay cifras publicadas.
- Nota crítica: el repositorio ocupa 5.7 GB, muy por encima de los ~0,32 GB de pesos en bf16, lo que sugiere artefactos adicionales (checkpoints intermedios, optimizador u otros ficheros) que deben revisarse antes de desplegar.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los modelos generativos químicos basados en transformers suelen tener tamaños entre 10M y 1B parámetros, pero no se han facilitado datos concretos de alternativas para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El escalado muP es obligatorio: muestrear con AutoModelForCausalLM sin aplicar logit_mult = 0.5 produce temperaturas efectivas incorrectas. Debe cargarse mediante load_novomolgen.
- Modelo de dominio específico: no está pensado para conversación general ni para tareas fuera de la química; su uso fuera de dominio producirá resultados pobres.
- Riesgo de alucinación química: como todo modelo generativo de moléculas, puede producir estructuras inválidas o no sintetizables; se recomienda validación con RDKit u otras herramientas.
- Sesgos del dataset de entrenamiento: no se documenta la composición del corpus, por lo que puede haber sesgos hacia ciertas familias químicas o regiones del espacio molecular.
- Longitud de contexto no documentada: limita el diseño de prompts largos o generaciones extensas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar si el repositorio incluye artefactos con licencias distintas.
- Tamaño del repositorio (5.7 GB) desproporcionado respecto a los pesos: revisar el contenido antes de descargar en entornos con almacenamiento limitado.
- Sin benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_10bfc1b1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
