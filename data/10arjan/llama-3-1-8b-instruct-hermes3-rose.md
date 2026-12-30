# 10arjan/Llama-3.1-8B-Instruct-Hermes3-ROSE

## Resumen

Llama-3.1-8B-Instruct-Hermes3-ROSE es un modelo de lenguaje de 8.030.261.248 parametros resultante de la fusion de pesos (weight merge) de dos modelos: meta-llama/Llama-3.1-8B-Instruct y NousResearch/Hermes-3-Llama-3.1-8B. Lo publica el usuario 10arjan en Hugging Face y emplea el metodo ROSE (Row-space Oriented Shrinkage Estimator) implementado en la herramienta KinetixisMM. El objetivo es combinar las capacidades de instruccion y alineamiento de Llama 3.1 8B Instruct con el comportamiento conversacional y de razonamiento de Hermes 3 en un unico checkpoint.

El modelo mantiene la arquitectura original de Llama 3.1 8B (transformer denso, 8.000 millones de parametros, ventana de contexto de 128.000 tokens segun la familia base) y hereda el tokenizador y el formato de chat de Hermes 3, basado en ChatML. Se distribuye en formato safetensors con precision bfloat16 y un tamano de repositorio de 16,1 GB, lo que implica pesos en dos precisiones o checkpoints duplicados.

Su relevancia es metodologica: ROSE propone una fusion basada en regresion ridge sobre las direcciones de entrada que cada experto utiliza (leidas de su task vector), sin necesidad de ajustar tasas de densidad o drop rate. El autor reporta que ROSE supera a metodos clasicos de merging como TIES, DARE-TIES, SLERP o Task Arithmetic en un test separado de fusion de habilidades, aunque el modelo en si no ha sido evaluado en benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no verificada en la model card del merge) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se publica en bfloat16 y es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusion de pesos de dos checkpoints derivados de meta-llama/Llama-3.1-8B. La arquitectura subyacente es la de Llama 3.1 8B, un transformer denso con atencion por grupos (GQA) y RoPE, con 8.030.261.248 parametros. El metodo ROSE opera sobre la diferencia de cada modelo respecto al base (task vector) y combina los cambios mediante una regresion ridge por matriz de pesos, usando las direcciones de entrada que cada experto emplea. Los hiperparametros reportados son energy 0.95, ridge 0.1 y max rank 512 (valores por defecto), con ponderacion igual entre ambos modelos y salida en bfloat16.

El tokenizador y la plantilla de chat provienen de Hermes 3 y usan ChatML con los tokens especiales de inicio y fin de turno. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el merge; esas caracteristicas son las heredadas de los modelos fuente (Llama 3.1 8B Instruct y Hermes 3 8B), no documentadas en esta model card.

## Capacidades

- Generacion de texto conversacional en formato ChatML con roles system, user y assistant.
- Razonamiento e instrucciones generales, heredados de Llama 3.1 8B Instruct y Hermes 3 8B.
- Generacion de codigo y matematicas (capacidades de la familia Llama 3.1 8B; no verificadas especificamente en este merge).
- Soporte de conversaciones multi-turno con ventana de contexto larga (hasta 128.000 tokens en la familia base).
- Capacidad multilingue heredada de Llama 3.1 (8 idiomas oficiales en la familia base; no documentada en esta ficha).
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la model card del merge.

## Casos de uso

- Asistente conversacional general: el modelo puede gestionar dialogos multi-turno en formato ChatML gracias a la ventana de contexto de la familia Llama 3.1 8B, adecuado para prototipos de chatbots y asistentes internos.
- Evaluacion de tecnicas de model merging: sirve como caso practico para investigar el metodo ROSE y comparar su comportamiento frente a TIES, DARE-TIES o SLERP en tareas concretas.
- Generacion de codigo en pipelines de desarrollo: al heredar capacidades de Llama 3.1 8B Instruct, puede integrarse en asistentes de autocompletado o revision de codigo, aunque requiere validacion propia al no estar benchmarkeado.
- Fine-tuning posterior: al ser un checkpoint de 8B en safetensors y bfloat16, es una base manejable para LoRA o QLoRA en una unica GPU consumer o de gama media.
- Despliegue en entornos con recursos limitados: cuantizado a 4 bits ocupa aproximadamente 5 GB, lo que permite inferencia local en GPUs consumer para tareas de generacion de texto.
- Investigacion academica sobre fusion de modelos: permite reproducir el pipeline ROSE con los hiperparametros por defecto (energy 0.95, ridge 0.1, max rank 512) y analizar el efecto en las habilidades de los modelos fuente.
- Generacion de texto en aplicaciones de bajo trafico: con 195 descargas y un checkpoint pequeno, es adecuado para experimentacion y demos, no para produccion critica sin evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. El autor indica explicitamente que el modelo no ha sido benchmarkeado y que la fusion puede alterar las capacidades y el comportamiento de seguridad de los modelos fuente.

La model card incluye una tabla comparativa del metodo ROSE frente a otros metodos de merging, pero corresponde a un test separado de fusion de habilidades (4-8 habilidades fusionadas, 20 ejecuciones con semillas nuevas), no al rendimiento de este modelo concreto:

| Metodo | Muestras por experto | Puntuacion |
|---|---|---|
| ROSE | 32 | 0,75 |
| RegMean | 32 | 0,69 |
| WUDI (forma cerrada) | Ninguna | 0,51 |
| ROSE | Ninguna (sin datos) | 0,50 |
| TSV-M | Ninguna | 0,42 |
| Task Arithmetic | Ninguna | 0,36 |
| DELLA | Ninguna | 0,33 |
| DARE-TIES | Ninguna | 0,32 |
| TIES | Ninguna | 0,31 |
| SLERP | Ninguna | 0,23 |

Como referencia, el modelo base puntua 0,18 y los expertos por separado 0,96 en ese mismo test.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 20-24 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 5-6 GB de pesos, con overhead adicional segun longitud de contexto.
- GPU recomendadas para bfloat16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado.
- GPU consumer: cabe en RTX 3090, RTX 4090 y, cuantizado a 4 bits, en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; tambien es convertible a GGUF para llama.cpp u Ollama y a formatos AWQ/GPTQ para vLLM.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Hermes3-ROSE | 8,03B | 128.000 (heredado) | No benchmarkeado | Llama 3.1 Community License | Hugging Face, 195 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| NousResearch/Hermes-3-Llama-3.1-8B | 8,03B | 128.000 | Benchmarks publicados por Nous Research | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 128.000 | Benchmarks publicados por Alibaba | Apache 2.0 (segun version) | Hugging Face |

El merge combina dos modelos con licencia Llama 3.1 y hereda sus restricciones; a diferencia de alternativas como Qwen2.5-7B-Instruct, no ofrece una licencia permisiva tipo Apache. Frente a sus dos modelos fuente, no presenta mejoras documentadas ni evaluaciones que justifiquen su uso sobre ellos en produccion.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en benchmarks; su rendimiento real es incierto y puede diferir del de los modelos fuente.
- La fusion de pesos puede degradar o alterar el comportamiento de seguridad de Llama 3.1 8B Instruct; el autor recomienda anadir salvaguardas propias para uso orientado a usuarios.
- Riesgo de generar texto incorrecto, sesgado o danino, comun en modelos de lenguaje de este tamano.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta; no es una licencia permisiva.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas del merge.
- El repositorio tiene 16,1 GB para un modelo de 8B, lo que sugiere pesos duplicados o en varias precisiones; conviene revisar los archivos antes de descargar.
- El modelo tiene muy poca traccion (195 descargas, 1 like) y no cuenta con soporte comunitario ni mantenimiento documentado.
- El metodo ROSE se presenta como disponible en KinetixisMM (https://kinetixis.com/), una herramienta de terceros; no hay documentacion independiente del metodo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/10arjan/Llama-3.1-8B-Instruct-Hermes3-ROSE
- Modelo base 1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base 2: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Acceptable Use Policy de Meta: https://llama.meta.com/llama3_1/use-policy
- Herramienta KinetixisMM: https://kinetixis.com/
