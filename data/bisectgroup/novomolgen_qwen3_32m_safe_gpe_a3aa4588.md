# bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_a3aa4588

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup, orientado a la generación de moléculas representadas como cadenas de texto. Se publica como checkpoint de la familia `qwen3` con 32.260.992 parámetros totales y un tamaño de repositorio de 1,0 GB en formato safetensors, listo para su uso con la librería `transformers` y compatible con text-generation-inference y endpoints.

El modelo se entrena bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384` y aplica un escalado de lectura en los logits (`logit_mult = 384 / d_model`). En este checkpoint, con `d_model = 384`, el multiplicador es 1, por lo que la temperatura efectiva no se altera, pero el autor advierte de que debe cargarse mediante `load_novomolgen` para instalar correctamente el hook de escalado muP en caso de reutilizar la arquitectura a otras anchuras.

Su relevancia radica en ser un modelo pequeño y especializado en generación molecular, con licencia Apache 2.0, que permite experimentación y despliegue en entornos con recursos limitados dentro de flujos de química computacional y diseño de fármacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3, entrenado con parametrizacion muP (d_base = 384) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3, un transformer decoder-only con atención causal estándar, en una configuración pequeña de 32,26 millones de parámetros. El entrenamiento se realizó bajo parametrización de actualización máxima (muP), una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo; en concreto, el autor fija `d_base = 384` y aplica un multiplicador de lectura sobre los logits igual a `384 / d_model`. Para este checkpoint, al coincidir `d_model` con `d_base`, el multiplicador es 1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset químico, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El modelo se distribuye como checkpoint preentrenado (`Pretrained NovoMolGen`), sin que la model card detalle un ajuste posterior para instrucciones o seguridad. La innovación técnica destacable es precisamente la parametrización muP y el requisito de cargar el modelo mediante `load_novomolgen` para instalar el hook de escalado de lectura.

## Capacidades

- Generación de texto especializado en lenguaje químico: representaciones moleculares como cadenas de texto (por ejemplo, notaciones lineales de moléculas).
- Generación de moléculas candidatas dentro de flujos de diseño molecular.
- Modelo de lenguaje causal estándar (`text-generation`), con soporte de decodificación autoregresiva.
- Compatible con `transformers`, text-generation-inference y endpoints.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües en lenguaje natural: no disponibles; el dominio es químico.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear secuencias moleculares de forma masiva para construir bibliotecas virtuales que después se filtran con criterios de propiedades fisicoquímicas o docking, aprovechando su pequeño tamaño para generar grandes volúmenes en poco tiempo.
- Filtrado previo en pipelines de descubrimiento de fármacos: al ser un modelo de 32 millones de parámetros, puede ejecutarse en GPU de consumo e integrarse como primer filtro generativo antes de etapas más costosas de simulación molecular.
- Aumento de datos para modelos predictivos de propiedades: las moléculas generadas pueden servir para ampliar datasets de entrenamiento de modelos de predicción de actividad, toxicidad o solubilidad.
- Experimentación académica en modelado de lenguaje químico: su licencia Apache 2.0 y su tamaño reducido lo hacen adecuado para reproducir experimentos de muP, comparar tokenizaciones químicas o estudiar el escalado de modelos en dominios científicos.
- Prototipado de interfaces de generación molecular: puede desplegarse con text-generation-inference o endpoints para exponer un servicio de generación de moléculas en herramientas internas de investigación.
- Evaluación de técnicas de decodificación en química: al ser un modelo causal pequeño, permite probar estrategias de muestreo, temperatura y restricciones gramaticales sobre representaciones moleculares sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 129 MB solo para pesos (32,26 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en fp32 y del orden de 65 MB en fp16/bf16 para los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y también en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 1-2 GB de VRAM disponible, e incluso en CPU.
- Opciones de despliegue: `transformers` (carga obligatoria mediante `load_novomolgen` para instalar el hook de escalado muP), text-generation-inference y endpoints compatibles; no se documenta soporte específico de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 en configuración de 32 millones de parámetros, pero no se han publicado métricas que permitan compararlo con alternativas de generación molecular.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_gpe_a3aa4588 | 32,26 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar moléculas inválidas o químicamente inestables: al ser un modelo de lenguaje sobre representaciones textuales, no garantiza validez química de las secuencias generadas; se recomienda validación posterior con herramientas de química computacional.
- Carga obligatoria mediante `load_novomolgen`: el autor advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, o los logits tendrán una temperatura efectiva incorrecta en anchuras distintas de 384.
- Sesgos conocidos: no disponibles; no se documenta el dataset de entrenamiento ni su composición, por lo que no puede evaluarse el sesgo hacia ciertos espacios químicos.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni el soporte multilingüe; el dominio es químico y no de lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo se publica como checkpoint preentrenado sin ajuste de seguridad, por lo que el usuario asume la responsabilidad de validar sus salidas.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentación es mínima; conviene auditar el código de `load_novomolgen` y el tokenizador antes de integrarlo en pipelines críticos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_a3aa4588
