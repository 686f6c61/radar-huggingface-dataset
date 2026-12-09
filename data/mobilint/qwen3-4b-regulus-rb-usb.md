# mobilint/Qwen3-4B-regulus-rb-usb

## Resumen

Qwen3-4B-regulus-rb-usb es un artefacto de despliegue publicado por Mobilint: el modelo Qwen3-4B de Alibaba Qwen, compilado y optimizado para ejecutarse sobre la NPU de Mobilint dentro de su stack de aceleración (Regulus). No es un modelo entrenado desde cero ni un fine-tuning: la relación declarada con el modelo base es "quantized", y el repositorio contiene pesos en formato safetensors empaquetados para el runtime propietario de Mobilint, no para transformers estándar.

El interés práctico es acotado pero claro: permite ejecutar un modelo de la familia Qwen3 en hardware de aceleración dedicado en lugar de GPU, lo que puede reducir coste y consumo en inferencia de borde o en servidores con NPU. La contrapartida es que queda atado al ecosistema de Mobilint; fuera de él, el artefacto no es directamente utilizable.

Los datos publicados son escasos. El repositorio ocupa 7,7 GB y los safetensors declaran 388.956.160 parámetros, una cifra que no corresponde al tamaño nominal del modelo base (Qwen3-4B, unos 4.000 millones de parámetros). Esa discrepancia sugiere un empaquetado cuantizado o parcial, pero la model card no lo aclara, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); empaquetado para NPU Mobilint con código personalizado |
| Parametros totales | 388.956.160 según safetensors del repo (no coincide con los ~4B del modelo base; ver advertencias) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; la relacion con el modelo base es "quantized", sin detalle de precision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con código personalizado (librería `mobilint`), empaquetado para el stack Regulus de Mobilint |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only de la familia Qwen3, que incorpora modo de razonamiento con etiquetas think y soporte de tool calling. Mobilint no aporta información sobre arquitectura propia: su trabajo consiste en compilar y optimizar ese modelo para su NPU, con el objetivo de que la inferencia se ejecute en su acelerador mediante su stack Regulus.

No se publican datos de entrenamiento, número de tokens, composición del dataset ni detalles de alineación (RLHF/DPO). Tampoco se documenta el esquema de cuantización aplicado ni las técnicas de optimización empleadas en la compilación. Toda la información técnica más allá de la procedencia del modelo base debe considerarse no disponible.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen3-4B.
- Razonamiento con modo thinking (etiquetas think), según las capacidades del modelo base.
- Generación de código y resolución de problemas matemáticos, en la medida en que lo soporte Qwen3-4B.
- Tool calling / function calling, presumiblemente conservado del base; no verificado en este empaquetado.
- Capacidades multilingües: no documentadas en este repositorio.
- Ejecución en NPU Mobilint como capacidad diferencial del artefacto.

No se documentan capacidades de visión ni audio; Qwen3-4B es un modelo de texto.

## Casos de uso

- Inferencia en hardware NPU: desplegar generación de texto sobre aceleradores Mobilint en lugar de GPU, reduciendo consumo y coste por token en entornos compatibles con el stack Regulus.
- Procesamiento en el borde: ejecutar un modelo de 4B en dispositivos o servidores con NPU dedicada donde no hay GPU disponible.
- Asistentes conversacionales internos: usar el modelo para atención al usuario en aplicaciones desplegadas sobre infraestructura Mobilint, aprovechando el modo conversacional del base.
- Generación de código en pipelines internos: integrar el modelo en herramientas de autocompletado o revisión de código dentro de entornos que ya operen con hardware Mobilint.
- Extracción y estructuración de información: tareas de parsing de documentos y clasificación de texto en lote, donde el throughput de la NPU compensa la menor flexibilidad del ecosistema.
- Prototipado de aplicaciones de razonamiento: evaluar el modo thinking de Qwen3 en hardware de bajo consumo antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack de aceleración Regulus; no se especifican modelos concretos de acelerador.
- VRAM: no aplica en el sentido habitual; el requisito es memoria del acelerador Mobilint, no cuantificada en la información disponible.
- GPU: el artefacto no está pensado para GPU; para ejecutar Qwen3-4B en GPU convencional debe usarse el repositorio original de Qwen.
- GPU de consumo: Qwen3-4B original cabe en GPUs de consumo de 8-12 GB en cuantizaciones de 4-8 bits; este empaquetado, en cambio, no es portable a ese entorno.
- Despliegue: exclusivamente mediante la librería `mobilint` y el runtime de Mobilint; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen3-4B-regulus-rb-usb | 388.956.160 declarados (base ~4B) | No disponible | Apache 2.0 | NPU Mobilint (stack Regulus) |
| Qwen/Qwen3-4B | ~4B | No disponible en esta ficha | Apache 2.0 | GPU/CPU, transformers, vLLM, llama.cpp |
| Otros empaquetados para aceleradores (p. ej. formatos para NPU de terceros) | Variable | Variable | Según base | Runtime propietario del fabricante |

La comparación relevante es contra el propio Qwen3-4B original: misma licencia y misma base, pero este artefacto cambia portabilidad por ejecución en NPU. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Portabilidad nula fuera del stack Mobilint: los pesos y el código personalizado están pensados para su runtime; no se pueden cargar con transformers estándar sin el entorno adecuado.
- Discrepancia de parámetros: los safetensors declaran 388.956.160 parámetros frente a los ~4B del modelo base; la model card no explica si es una cuantización agresiva, un empaquetado parcial o un error de metadatos. Verificar antes de usar en producción.
- Información técnica mínima: sin datos de contexto, cuantización, idiomas ni evaluación, es difícil estimar calidad y límites reales.
- Riesgo de alucinación y sesgos: heredados de Qwen3-4B; no hay evaluación específica de este empaquetado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del runtime y del hardware de Mobilint, que son independientes de la licencia del modelo.
- Sin benchmarks publicados: no hay evidencia de que la compilación preserve la calidad del base.
- Adopción muy baja (38 descargas, 0 likes): poca validación comunitaria y soporte limitado ante problemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-regulus-rb-usb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
