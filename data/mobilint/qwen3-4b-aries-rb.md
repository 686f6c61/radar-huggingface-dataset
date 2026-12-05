# mobilint/Qwen3-4B-aries-rb

## Resumen

Qwen3-4B-aries-rb es un artefacto de despliegue publicado por Mobilint, no un modelo entrenado desde cero. Se trata del modelo Qwen/Qwen3-4B compilado y optimizado para la NPU (unidad de procesamiento neuronal) propietaria de Mobilint, empaquetado dentro de su stack de aceleración. El repositorio lo distribuye con la etiqueta `mobilint-qwen3`, requiere `custom_code` para cargarse y declara la relación `quantized` respecto al modelo base, lo que indica que los pesos han sido transformados para ejecutarse en el hardware objetivo.

El interés de esta ficha es acotado: no aporta un modelo nuevo con capacidades distintas, sino una vía de ejecución del Qwen3-4B original sobre aceleradores Mobilint. La model card es explícita al señalar que el modelo está pensado para usarse dentro de ese entorno y no como un checkpoint de propósito general en GPU convencional. Con 1.344 descargas y fecha de actualización de diciembre de 2026, el artefacto se mantiene activo dentro del ecosistema del fabricante.

Conviene subrayar una discrepancia relevante: el recuento de parámetros de los safetensors publicados es de 388.956.160, muy inferior a los aproximadamente 4.000 millones que cabría esperar de un Qwen3-4B. Esto es coherente con un empaquetado cuantizado y compilado, pero implica que los pesos no son directamente interoperables con el checkpoint original sin las herramientas de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Qwen3-4B (detalles de la compilacion para NPU no disponibles) |
| Parametros totales | 388.956.160 segun safetensors del repo (modelo base Qwen3-4B de ~4.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero el empaquetado no lo documenta) |
| Tipos de cuantizacion | no disponible; el repo se declara `quantized` respecto al base, sin especificar esquema |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada de Qwen3-4B) |
| Formato de pesos | safetensors con `custom_code` (tag `mobilint-qwen3`), 20,2 GB de repo |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3 desarrollada por Alibaba Qwen. Mobilint no ha entrenado ni ajustado el modelo: la model card describe el repositorio como un modelo "compilado y optimizado para hardware NPU de Mobilint", empaquetado para su stack de aceleración. Por tanto, no hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni fases de RLHF o DPO en esta ficha, más allá de lo que publique la documentación oficial de Qwen3.

La innovación técnica aquí no reside en la arquitectura neuronal, sino en el pipeline de compilación: el checkpoint ha sido transformado para ejecutarse sobre la NPU de Mobilint, lo que justifica el uso de `custom_code` y la etiqueta `mobilint-qwen3`. El tamaño del repositorio (20,2 GB) frente al recuento de parámetros de los safetensors sugiere que el paquete incluye artefactos adicionales de compilación o múltiples variantes, no un único tensor plano.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-4B.
- Razonamiento y matemáticas de nivel medio, limitado por el tamaño de 4B del modelo base.
- Generación de código, con el rendimiento propio de Qwen3-4B.
- Soporte multilingüe según el modelo base (la model card de este repo no detalla idiomas).
- Posible soporte de tool calling y modo thinking heredados de Qwen3, aunque no se documentan en este empaquetado.
- Ejecución optimizada exclusivamente en NPU de Mobilint; no se garantiza funcionamiento en GPU estándar.

## Casos de uso

- Despliegue en edge con acelerador Mobilint: el modelo está compilado para la NPU del fabricante, por lo que su uso natural es servir inferencia de Qwen3-4B en dispositivos con ese hardware, reduciendo consumo frente a GPU.
- Asistentes conversacionales embebidos: al ser un 4B cuantizado y compilado, encaja en productos con restricciones térmicas y de potencia donde una GPU no es viable.
- Procesamiento de texto en local dentro de appliances del fabricante: clasificación, resumen y extracción de información en entornos cerrados.
- Prototipado de pipelines de IA en hardware Mobilint: permite validar flujos de generación de texto antes de escalar a modelos mayores del mismo stack.
- Generación de código en estaciones de trabajo con NPU dedicada: útil para autocompletado y asistencia en IDE con latencia baja.
- Evaluación comparativa del stack de compilación: sirve para medir la fidelidad del Qwen3-4B compilado frente al checkpoint original en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint; el repositorio no está pensado para ejecución directa en GPU convencional.
- VRAM estimada: no aplicable en el sentido habitual; el consumo depende de la NPU y del stack de Mobilint, no documentado.
- GPU recomendadas: no disponibles; el modelo requiere `custom_code` y el runtime del fabricante.
- Compatibilidad con GPU de consumo: no garantizada ni documentada.
- Opciones de despliegue: stack de aceleración de Mobilint; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-aries-rb (Mobilint) | 388.956.160 en safetensors (base ~4B) | no disponible | Apache 2.0 | Hugging Face, requiere stack Mobilint |
| Qwen/Qwen3-4B | ~4B | contexto largo segun Qwen3 | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU |
| Otros empaquetados cuantizados de Qwen3-4B | variable | depende del empaquetado | Apache 2.0 | Hugging Face, GGUF/AWQ/etc. |

La diferencia clave frente a Qwen3-4B original es la portabilidad: el original se ejecuta en GPU y CPU con herramientas estándar, mientras que este artefacto está atado al hardware de Mobilint. Frente a cuantizaciones GGUF o AWQ, la comparación directa no es posible sin datos de rendimiento publicados.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda sesgos, alucinaciones y limitaciones de Qwen3-4B.
- La model card no documenta idiomas, contexto ni esquema de cuantización; hay que consultar la documentación de Mobilint.
- El recuento de parámetros de los safetensors (388 millones) no coincide con el tamaño nominal del base, lo que refleja un empaquetado compilado y no un checkpoint estándar.
- Requiere `custom_code` y el runtime de Mobilint; no se puede cargar con `transformers` estándar sin ese soporte.
- Uso comercial permitido por Apache 2.0, pero la viabilidad práctica depende de disponer de hardware Mobilint.
- No hay benchmarks publicados que permitan verificar la fidelidad respecto al Qwen3-4B original.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
