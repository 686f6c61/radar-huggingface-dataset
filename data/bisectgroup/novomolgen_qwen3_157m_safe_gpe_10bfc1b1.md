# bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_10bfc1b1

## Resumen

NovoMolGen_qwen3_157m_safe_gpe_10bfc1b1 es un checkpoint preentrenado de un modelo de lenguaje químico ("chemical language model") desarrollado por bisectgroup, orientado a la generación de moléculas. Se trata de un modelo de 158,9 millones de parámetros con arquitectura derivada de Qwen3 (transformer causal decoder-only) y empaquetado en formato safetensors para la librería transformers.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que introduce un requisito técnico crítico: la lectura de logits debe escalarse con el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 768`, el multiplicador es 0,5. Cargar el modelo directamente con `AutoModelForCausalLM` sin aplicar este escalado produce una temperatura efectiva incorrecta, por lo que debe cargarse mediante el helper `load_novomolgen` del repositorio del autor.

Su relevancia radica en ser una pieza de una familia de modelos químicos parametrizados con muP, lo que permite transferir hiperparámetros entre anchos de red y escalar el modelo sin reajustar la tasa de aprendizaje. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de descubrimiento de fármacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, familia Qwen3 |
| Parametros totales | 158.906.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no multilingüe general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal decoder-only de la familia Qwen3, con `d_model = 768` y 158,9 millones de parámetros totales. Está entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una técnica de parametrización que permite cambiar el ancho de la red manteniendo estables las dinámicas de entrenamiento y transfiriendo hiperparámetros entre escalas. Como consecuencia, la lectura de logits requiere un multiplicador `logit_mult = 384 / d_model`, que para este checkpoint es 0,5.

El entrenamiento está especializado en lenguaje químico y generación molecular (tags `chemistry`, `molecular-generation`, `novomolgen`), lo que sugiere un corpus de representaciones moleculares (previsiblemente SMILES u otras cadenas químicas). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El sufijo `safe_gpe` del identificador indica una variante del pipeline NovoMolGen, aunque sus detalles no están documentados en la información disponible.

## Capacidades

- Generación de texto especializada en representaciones moleculares y lenguaje químico.
- Generación de moléculas válidas dentro de pipelines de diseño molecular (NovoMolGen).
- Modelado de secuencias químicas como lenguaje (SMILES u equivalentes), apto para tareas de generación condicionada por prompt.
- Compatibilidad con la librería transformers y con text-generation-inference (TGI), según los tags del Hub.
- Soporte de endpoints compatible (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear cadenas químicas válidas a partir de prompts o prefijos, sirviendo como generador en pipelines de cribado virtual previo a la evaluación con docking o predicciones ADMET.
- Aumento de datos para quimioinformática: generar variantes moleculares sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, reduciendo el coste de síntesis y anotación experimental.
- Exploración de espacio químico en materiales: muestrear estructuras candidatas en dominios como polímeros, electrolitos o ligandos, usando el modelo como generador de hipótesis que luego se filtran por reglas de validez y propiedades objetivo.
- Integración en pipelines de generación condicionada: al ser un modelo causal, puede condicionarse con prefijos que codifiquen fragmentos o restricciones, útil para tareas de optimización molecular guiada por scaffold.
- Servicio de inferencia en producción vía TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegar el modelo como endpoint HTTP para consumo desde aplicaciones de química computacional.
- Investigación en escalado con muP: al estar parametrizado con muP y `d_base = 384`, sirve como punto de partida para experimentos de transferencia de hiperparámetros entre anchos y estudios de escalado en modelos de lenguaje químico.
- Fine-tuning específico de dominio: con 158,9 M de parámetros y licencia Apache 2.0, es viable ajustarlo en una sola GPU para tareas concretas como generación de moléculas con propiedades objetivo o traducción entre representaciones químicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB para los pesos (158,9 M de parámetros), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; para despliegue en servidor, A100, H100 o L4 son válidas pero sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (con el helper `load_novomolgen` obligatorio para aplicar el escalado muP), text-generation-inference (TGI) según los tags del Hub, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles. El tamaño del repo (5,7 GB) es notablemente mayor que el de los pesos, lo que sugiere que incluye checkpoints adicionales, optimizador u otros artefactos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los modelos de lenguaje químico de tamaño similar (decenas a cientos de millones de parámetros) suelen emplearse para generación de SMILES, pero no se han facilitado datos de benchmarks ni de alternativas concretas para esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_safe_gpe_10bfc1b1 | 158,9 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito crítico de carga: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 0,5`. Ignorarlo produce una temperatura efectiva incorrecta y degrada la calidad de las muestras.
- Dependencia del código del autor: la carga correcta requiere el helper `load_novomolgen` y el módulo `src.utils.runtime`, que no forman parte de transformers estándar; esto complica la portabilidad a otros entornos de despliegue.
- Dominio restringido: es un modelo de lenguaje químico, no un modelo generalista; su uso fuera de tareas de generación molecular no está respaldado por la documentación.
- Riesgo de generar moléculas inválidas o no sintetizables: como todo generador de secuencias químicas, puede producir cadenas sintácticamente inválidas o químicamente inestables; se requiere validación posterior con herramientas de quimioinformática.
- Sesgos del dataset de entrenamiento: no se documenta la composición del corpus, por lo que pueden existir sesgos hacia clases moleculares sobrerrepresentadas.
- Longitud de contexto no disponible: se desconoce la ventana máxima soportada, lo que limita el diseño de prompts largos o generación condicionada extensa.
- Idiomas no disponibles: no hay evidencia de capacidades multilingües generales; el modelo está orientado a notación química.
- Sin benchmarks publicados: no hay métricas de rendimiento que permitan comparar su calidad con alternativas.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene revisar las obligaciones de atribución y el aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_10bfc1b1
- Repositorio del autor (bisectgroup): no disponible en la información proporcionada
- Paper de muP (Maximal Update Parametrization): no disponible en la información proporcionada
- Documentación de Qwen3: no disponible en la información proporcionada
- Demo o blog: no disponible en la información proporcionada
