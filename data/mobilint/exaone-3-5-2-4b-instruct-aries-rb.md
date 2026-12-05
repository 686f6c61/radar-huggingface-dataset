# mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb

## Resumen

EXAONE-3.5-2.4B-Instruct-aries-rb es una compilación del modelo EXAONE-3.5-2.4B-Instruct de LG AI Research, publicada por Mobilint y optimizada específicamente para la NPU (unidad de procesamiento neuronal) de este fabricante. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base a un formato ejecutable sobre la pila de aceleración de Mobilint, empaquetada para su despliegue dentro de ese entorno hardware concreto.

El modelo subyacente, EXAONE-3.5-2.4B-Instruct, es un transformer decoder-only de 2.400 millones de parámetros desarrollado por LG AI Research, con capacidades de generación de texto conversacional y soporte para inglés y coreano. La variante aquí descrita mantiene la licencia EXAONE del modelo original y se distribuye a través de Hugging Face con la librería transformers y código personalizado.

Su relevancia es acotada: no aporta mejoras algorítmicas ni nuevos datos de entrenamiento, sino que resuelve el problema de ejecutar un modelo EXAONE de tamano medio sobre aceleradores NPU de Mobilint. Es útil para desarrolladores que ya trabajan con ese hardware; para el resto de entornos, la referencia adecuada es el modelo base original de LG AI Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EXAONE-3.5-2.4B-Instruct) |
| Parametros totales | 262.144.000 (según safetensors del repo; el modelo base declara 2.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compilado para NPU de Mobilint) |
| Idiomas soportados | en, ko |
| Licencia | exaone (other, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors con código personalizado (custom_code) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only, tal como la define el modelo base EXAONE-3.5-2.4B-Instruct de LG AI Research. Esta variante no incluye información sobre el proceso de entrenamiento, la composición del dataset, el número de tokens utilizados ni si hubo fases de RLHF o DPO; la model card se limita a indicar que se trata de un modelo compilado y optimizado para hardware NPU de Mobilint.

La innovación técnica de esta publicación no reside en el entrenamiento sino en la compilación: el modelo se empaqueta para la pila de aceleración de Mobilint, lo que implica un formato de pesos y un runtime específicos (etiqueta aries-rb) que no son portables a otros backends sin reconversión. El repositorio ocupa 19,1 GB, un tamano desproporcionado respecto al número de parámetros declarado en safetensors, lo que sugiere que el paquete incluye artefactos adicionales de compilación o múltiples representaciones del modelo.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y respuesta a instrucciones, heredados del modelo Instruct base.
- Soporte de conversaciones multi-turno.
- Capacidades multilingües limitadas a los idiomas en y ko.
- Ejecución optimizada sobre NPU de Mobilint mediante la pila aries-rb.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en dispositivos con NPU de Mobilint: el modelo está compilado para esa pila de aceleración, por lo que su uso previsto es la inferencia en hardware Mobilint dentro de productos integrados.
- Asistentes conversacionales en coreano e inglés: el modelo base está entrenado para ambos idiomas, lo que permite atender usuarios en esas dos lenguas con un único modelo de 2.4B.
- Procesamiento en el borde (edge): el tamano del modelo base (2.4B) y su compilación para NPU lo hacen adecuado para entornos con restricciones de consumo energético y sin GPU dedicada.
- Generación de texto en aplicaciones embebidas: respuestas a instrucciones y resúmenes en dispositivos con acelerador Mobilint.
- Prototipado de pipelines de text-generation con transformers y código personalizado, siempre que se disponga del runtime de Mobilint.
- Evaluación comparativa del rendimiento del modelo base frente a su versión compilada en NPU, para medir la pérdida de calidad derivada de la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en NPU de Mobilint, no en GPU convencional.
- GPU recomendadas: no aplica para el artefacto compilado; para el modelo base EXAONE-3.5-2.4B-Instruct se requiere una GPU con memoria suficiente para 2.4B parámetros (aproximadamente 5-6 GB en FP16, orientativo).
- Cabe en GPU de consumo: el modelo base sí; esta variante compilada no está destinada a GPU.
- Opciones de despliegue: pila de aceleración de Mobilint (aries-rb) con transformers y custom_code; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-aries-rb (este) | 2.4B (base) | no disponible | en, ko | exaone | Hugging Face, requiere NPU Mobilint |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct | 2.4B | no disponible | en, ko | exaone | Hugging Face, GPU/CPU estándar |
| Gemma 2 2B Instruct | 2.6B | 8K | multilingüe | Gemma | Hugging Face, amplio soporte de runtimes |
| Qwen2.5 3B Instruct | 3.1B | 32K | multilingüe | Apache 2.0 | Hugging Face, amplio soporte de runtimes |

La comparación con Gemma 2 2B y Qwen2.5 3B se ofrece como referencia de categoria (modelos pequeños de instrucciones); los datos de contexto y licencia de esos modelos son los públicamente conocidos, mientras que los del modelo aquí descrito no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado para la NPU de Mobilint y no es portable a otros backends sin reconversión; fuera de ese hardware su utilidad es nula.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones de contexto; se heredan los del modelo base, no detallados aquí.
- Idiomas limitados a inglés y coreano; no se garantiza un rendimiento adecuado en castellano.
- La licencia EXAONE es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia del modelo base antes de desplegarlo en producción.
- El número de parámetros declarado en safetensors (262M) no coincide con el del modelo base (2.4B), lo que puede indicar empaquetado parcial o artefactos de compilación; conviene verificarlo antes de confiar en el tamano real del modelo.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse.
- El repositorio ocupa 19,1 GB, muy por encima de lo esperable para 2.4B parámetros, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
