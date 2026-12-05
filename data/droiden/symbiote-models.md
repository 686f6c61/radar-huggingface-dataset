# droiden/symbiote-models

## Resumen

Symbiote-models es una coleccion de pesos publicada por el usuario droiden en Hugging Face bajo acceso restringido (gated). No se trata de un unico modelo entrenado desde cero, sino de un repositorio que agrupa artefactos derivados de varios modelos base: SmolLM2-1.7B, Llama-3.2-3B-Instruct, Qwen2.5-Coder-7B-Instruct y Chronos-T5-Tiny. La metadata declara 3.212.749.888 parametros totales en safetensors y un tamano de repositorio de 13,6 GB, lo que es coherente con la coexistencia de varias familias de pesos y formatos.

El enfasis del proyecto es el despliegue en el borde (edge AI) y en escenarios offline-first: los tags incluyen litert, tflite, onnx, gguf, llama-cpp e imatrix, ademas de "crypto-symbiote" y "forecasting". Esto sugiere una orientacion a inferencia local en dispositivos con recursos limitados, con compilacion a LiteRT/TFLite para movil, exportacion ONNX para runtimes genericos y cuantizacion GGUF para llama.cpp.

La relevancia actual del repositorio es discutible: tiene cero descargas y un solo "like" en el momento de la consulta, y su licencia es "other" con acceso gated, lo que limita su evaluacion y reutilizacion. La informacion publica disponible es escasa y mayoritariamente metadata de tags; no hay model card detallada, resultados de benchmarks ni documentacion de entrenamiento en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio multi-modelo; los base incluyen transformer decoder-only y T5 encoder-decoder para series temporales) |
| Parametros totales | 3.212.749.888 (segun safetensors del repo) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (depende del modelo base; SmolLM2-1.7B soporta 8K, Llama-3.2-3B 128K, Qwen2.5-Coder-7B 32K, aunque no se confirma en este repo) |
| Tipos de cuantizacion | GGUF con imatrix; presumiblemente tambien INT8/INT4 via LiteRT y ONNX, aunque no se detalla |
| Idiomas soportados | en |
| Licencia | other (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | safetensors, GGUF, ONNX, TFLite/LiteRT |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el proceso de entrenamiento en los datos proporcionados. El repositorio no es un modelo unico: agrupa derivados de SmolLM2-1.7B (transformer decoder-only pequeno), Llama-3.2-3B-Instruct (decoder-only con atencion agrupada y contexto largo), Qwen2.5-Coder-7B-Instruct (decoder-only orientado a codigo) y Chronos-T5-Tiny (encoder-decoder para pronostico de series temporales). La presencia de Chronos explica el tag "forecasting" y sugiere un uso mixto de generacion de texto y prediccion numerica.

La innovacion tecnica declarada se limita a la cadena de herramientas de despliegue: compilacion a LiteRT/TFLite para edge, exportacion ONNX, cuantizacion GGUF con matrices de importancia (imatrix) para llama.cpp y compatibilidad con endpoints. No hay evidencia de RLHF, DPO ni datos de preentrenamiento propios en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (tag "conversational"), heredada de SmolLM2-1.7B y Llama-3.2-3B-Instruct.
- Generacion de codigo, presumiblemente a traves del derivado de Qwen2.5-Coder-7B-Instruct.
- Pronostico de series temporales mediante Chronos-T5-Tiny (tag "forecasting").
- Inferencia offline-first en dispositivos de borde gracias a los formatos LiteRT, TFLite y GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite servirlo tras una API compatible con el ecosistema Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Inferencia local en movil: el formato TFLite/LiteRT permite ejecutar el derivado de SmolLM2-1.7B en telefonos Android de gama media-alta sin conexion, util para asistentes embebidos y dictado.
- Pronostico de series temporales en el borde: Chronos-T5-Tiny puede predecir demanda, sensores IoT o metricas de sistema directamente en el dispositivo, sin enviar datos a la nube.
- Asistente de codigo offline: el derivado de Qwen2.5-Coder-7B-Instruct en GGUF puede servir autocompletado y explicacion de codigo en entornos air-gapped mediante llama.cpp.
- Prototipado rapido multi-formato: al incluir safetensors, ONNX, GGUF y TFLite, el repo sirve para comparar latencia y calidad entre runtimes antes de fijar una arquitectura de despliegue.
- Chat de contexto medio en estaciones de trabajo sin GPU: el derivado de Llama-3.2-3B-Instruct cuantizado permite conversaciones multi-turno en CPU con llama.cpp.
- Investigacion sobre cuantizacion con imatrix: util para estudiar la degradacion de calidad de GGUF con matrices de importancia en modelos pequenos.
- Despliegue tras endpoint compatible: integrable en pipelines que ya consumen APIs tipo Hugging Face sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; por componente, SmolLM2-1.7B en FP16 requiere ~3,4 GB, Llama-3.2-3B ~6,4 GB, Qwen2.5-Coder-7B ~14 GB y Chronos-T5-Tiny <1 GB. En cuantizacion Q4 los requisitos caen aproximadamente a la mitad o menos.
- GPU recomendadas: RTX 3060 12 GB o superior para el derivado de 7B en Q4; RTX 4090 o A100/H100 para FP16 del componente mayor.
- Cabe en GPU de consumo: si, el derivado de 1.7B y el de 3B en Q4 caben en GPUs de 6-8 GB; el de 7B en Q4 cabe en 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama (GGUF), ONNX Runtime, LiteRT/TFLite en movil, y presumiblemente vLLM o TGI para safetensors (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| droiden/symbiote-models | 3,2B (agregado) | no disponible | other (gated) | Restringida |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | Abierta |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | Abierta con aceptacion |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B | 32K | Apache 2.0 | Abierta |

La comparativa se limita a los modelos base, ya que no hay datos de rendimiento del repositorio agregado. Frente a ellos, symbiote-models anade formatos de despliegue en el borde y un componente de pronostico, pero pierde trazabilidad, licencia clara y acceso abierto.

## Limitaciones y advertencias

- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que impide descarga anonima y complica la evaluacion.
- Licencia "other": no se especifican terminos de uso comercial; debe revisarse el acuerdo antes de produccion.
- Model card practicamente inexistente: sin datos de entrenamiento, evaluacion ni sesgos conocidos.
- Riesgo de alucinacion: heredado de los modelos base, sin mitigaciones documentadas.
- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Repositorio multi-modelo: el recuento de 3,2B parametros es agregado y no representa un unico modelo ejecutable; el consumo real depende del artefacto elegido.
- Adopcion practicamente nula (0 descargas, 1 like): sin comunidad que valide calidad o corrija errores.
- Fecha de creacion futura (2026-11-10) en la metadata, lo que sugiere datos inconsistentes o manipulados y obliga a verificar la procedencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/droiden/symbiote-models
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Modelo base Llama-3.2-3B-Instruct (GGUF): https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Modelo base Qwen2.5-Coder-7B-Instruct (GGUF): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base Chronos-T5-Tiny: https://huggingface.co/amazon/chronos-t5-tiny
- DOI declarado: 10.57967/hf/12064
