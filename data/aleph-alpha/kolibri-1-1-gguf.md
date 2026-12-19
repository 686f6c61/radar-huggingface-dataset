# Aleph-Alpha/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la colección de cuantizaciones GGUF de Bienenelfe 1.1, un modelo de razonamiento de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha para alemán e inglés. El repositorio no contiene pesos nuevos: empaqueta el modelo base Bienenelfe-1.1 en formatos compatibles con llama.cpp, con el objetivo de que pueda ejecutarse en GPUs de consumo y en memoria unificada de Apple Silicon.

El modelo base tiene 75.112.665.344 parámetros totales (unos 75,1 mil millones) y está publicado bajo licencia Apache 2.0. El repositorio incluye cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M) y variantes GSQ-RCO de 2,25, 2,00 y 1,75 bits por peso, con tablas de degradación de calidad frente al modelo original.

Su relevancia actual es doble: por un lado, ofrece un MoE de razonamiento con foco explícito en alemán, un idioma menos cubierto que el inglés en los modelos abiertos de gran tamaño; por otro, la existencia de cuantizaciones GGUF permite desplegarlo en entornos locales sin depender de infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de tipo transformer; detalles de capas no disponibles |
| Parametros totales | 75.112.665.344 (aproximadamente 75,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2,25 bpw, GSQ-RCO 2,00 bpw, GSQ-RCO 1,75 bpw |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base Bienenelfe-1.1 se distribuye en formato safetensors, aunque el repositorio GGUF no lo detalla |
| Tamano del repositorio | 416,3 GB |
| Metodo de cuantizacion | imatrix (según las etiquetas del repositorio) |
| Modelo base | Aleph-Alpha/Bienenelfe-1.1 |
| Descargas | 111.080 |
| Likes | 58 |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un modelo de mezcla de expertos (MoE) orientado al razonamiento y diseñado para alemán e inglés. La model card de esta ficha no documenta el número de expertos, la dimensión de las capas ni el número de parámetros activos por token; esa información debe consultarse en la model card del modelo base, enlazada desde el repositorio.

Tampoco se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El repositorio sí indica que las cuantizaciones se generaron con imatrix, una técnica que calibra la cuantización con estadísticas de activaciones para reducir la pérdida de calidad en modelos de gran tamaño. La model card menciona además que llama.cpp no puede cargar Bienenelfe 1.1 hasta que se integre el pull request ggml-org/llama.cpp#32891, lo que sugiere que el modelo emplea alguna característica de arquitectura no soportada previamente por llama.cpp.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con etiqueta `conversational` en el repositorio.
- Razonamiento: el modelo base se describe explícitamente como un modelo de razonamiento MoE.
- Capacidades multilingües limitadas a alemán e inglés; no hay indicación de soporte para otros idiomas.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas), lo que facilita su exposición mediante APIs compatibles con OpenAI.
- Ejecución local mediante llama.cpp, incluido `llama-server`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente en alemán: el modelo está entrenado específicamente para alemán e inglés, por lo que puede gestionar conversaciones multi-turno en alemán con una calidad superior a la de modelos multilingües genéricos. La longitud de contexto no está documentada, así que habría que validarla antes de fijar el tamaño de las sesiones.
- Asistentes internos para empresas DACH: al publicarse bajo Apache 2.0, puede desplegarse en infraestructura propia sin restricciones de uso comercial, algo relevante para organizaciones con requisitos de soberanía de datos.
- Razonamiento sobre documentación técnica en alemán: el modelo base está orientado al razonamiento, por lo que resulta adecuado para resumir, comparar y extraer conclusiones de normativa, contratos o manuales técnicos en alemán.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M, IQ4_XS y GSQ-RCO reducen el peso a una fracción del original, permitiendo inferencia local en equipos con 24-48 GB de VRAM o en Mac con memoria unificada.
- Evaluación comparativa de cuantizaciones: el repositorio publica la degradación de calidad de cada cuantización frente al modelo original (por ejemplo, −0,7 en la métrica global para Q4_K_M y −2,6 para GSQ-RCO 1,75 bpw), lo que permite elegir el compromiso entre tamaño y calidad con datos.
- Generación de contenido y borradores en inglés: aunque el foco es el alemán, el modelo cubre inglés y puede usarse para redacción y resumen en ese idioma.
- Investigación sobre cuantización de MoE: las variantes GSQ-RCO a 2,25, 2,00 y 1,75 bpw son un caso de estudio útil para medir cómo se degrada un MoE de 75 mil millones de parámetros a densidades muy bajas.

## Benchmarks y rendimiento

La model card proporciona únicamente la métrica agregada "Overall" del modelo base y la variación de cada cuantización respecto a él. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Evaluacion | Bienenelfe 1.1 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q4_0 | IQ4_XS | Q3_K_M | GSQ-RCO 2,25 bpw | GSQ-RCO 2,00 bpw | GSQ-RCO 1,75 bpw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Overall | 73,2 | −0,3 | +0,3 | +0,1 | −0,7 | −0,2 | −0,4 | −1,2 | −2,6 | no disponible | no disponible |

Nota: los valores de las cuantizaciones son diferencias respecto al modelo base, no puntuaciones absolutas. La model card menciona métricas separadas "Overall (EN)" y "Overall (DE)" en sus gráficas, pero los valores numéricos de esas gráficas no están disponibles en el texto extraído.

## Requisitos de hardware

- VRAM estimada: con 75,1 mil millones de parámetros, el modelo en precisión original ocuparía aproximadamente 150 GB en FP16/BF16. Las cuantizaciones reducen el peso: Q8_0 rondaría los 80 GB, Q4_K_M en torno a 40-45 GB y las variantes GSQ-RCO de 1,75-2,25 bpw podrían situarse en el rango de 20-30 GB, aunque el repositorio no publica tamaños exactos por archivo.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 48-80 GB (A100 80 GB, H100, L40S de 48 GB) o configuraciones multi-GPU. Para las cuantizaciones más agresivas (Q3_K_M, GSQ-RCO), GPUs de 24-32 GB como la RTX 4090 o la RTX 5090 podrían ser suficientes.
- Memoria unificada: la model card sugiere explícitamente elegir la cuantización según la VRAM o la memoria unificada disponible, lo que apunta a Apple Silicon de gama alta (Mac Studio con 64-192 GB) como plataforma viable.
- CPU: la model card desaconseja explícitamente ejecutar el modelo solo en CPU.
- Opciones de despliegue: llama.cpp, incluido `llama-server` con el comando `llama-server --temp 1.0 --top-p 0.99 --top-k 128 -hf Aleph-Alpha/Bienenelfe-1.1-GGUF:Q4_K_M`. Es necesario compilar llama.cpp desde el pull request ggml-org/llama.cpp#32891 hasta que se integre.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros activos de Bienenelfe 1.1 que permitan una comparación rigurosa con alternativas. A continuación se indican modelos de la misma categoría (MoE abiertos de gran tamaño con soporte de alemán), pero los datos de los competidores no provienen de la información proporcionada y deben verificarse en sus respectivas fichas.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-GGUF (Bienenelfe 1.1) | 75,1 mil millones | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas MoE abiertas de tamano comparable | no disponible en esta busqueda | no disponible | variable | variable |

## Limitaciones y advertencias

- Idiomas: solo alemán e inglés. No hay evidencia de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible; no debe asumirse una ventana larga sin verificarlo en la model card del modelo base.
- Requisito de compilación: llama.cpp no carga el modelo hasta que se integre el pull request ggml-org/llama.cpp#32891. En producción esto implica compilar desde una rama no fusionada, con el riesgo de cambios posteriores.
- CPU no recomendada: la model card desaconseja explícitamente la inferencia solo en CPU.
- Calidad de cuantizaciones agresivas: Q3_K_M pierde 1,2 puntos de la métrica global y GSQ-RCO 2,25 bpw pierde 2,6 puntos; las variantes de 2,00 y 1,75 bpw no tienen datos de degradación publicados en el texto disponible.
- Riesgo de alucinación: no hay datos específicos publicados en la información disponible; como cualquier modelo de lenguaje, requiere validación en dominios sensibles.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y de cambios. No obstante, conviene revisar la model card del modelo base por si añade términos adicionales de uso aceptable.
- Tamano del repositorio: 416,3 GB en total; descargar el repositorio completo no es necesario, basta con el archivo de la cuantización elegida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog de Aleph Alpha sobre Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Pull request de llama.cpp para soporte del modelo: https://github.com/ggml-org/llama.cpp/pull/32891
