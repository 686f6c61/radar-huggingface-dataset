# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri en Hugging Face. No se trata de un modelo nuevo, sino de un artefacto de cuantización de pesos (weight-only quantization, WoQ) generado con Intel AutoRound v0.16.1 sobre el checkpoint SFT de Tulu 3 de Ai2, que a su vez es un ajuste fino del Llama 3.1 8B de Meta. El objetivo es reducir el peso del modelo a 8 bits (INT8) para facilitar su inferencia en CPU Intel, iGPU Arc y NPU de la serie Core Ultra, manteniendo la mayor parte de la calidad del original.

La cuantización aplica 8 bits con tamaño de grupo 128 y esquema asimétrico, calibrada en CPU con bfloat16 como tipo de carga. El proceso de calibración utilizó 128 muestras, 200 iteraciones de ajuste SignSGD y secuencias de 512 tokens, con una duración registrada de aproximadamente 400 minutos. El resultado es un repositorio de 11,4 GB que emplea safetensors y la librería transformers, con etiquetas que apuntan a text-generation-inference.

Es relevante ahora porque permite desplegar un modelo conversacional de 8B con licencia Llama 3.1 en hardware Intel sin GPU dedicada, algo útil para entornos de borde, portátiles y estaciones de trabajo con aceleradores integrados. Conviene advertir que el modelo está pensado para inferencia y que la model card marca explícitamente `inference: false` en los metadatos, por lo que no debe usarse como base para nuevo entrenamiento. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama 3.1), cuantizado con AutoRound (WoQ, SignRound) |
| Parametros totales | 2.863.992.832 según safetensors del repositorio cuantizado; el modelo base declara 8B en su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), weights-only |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers; formato auto_round) |

## Arquitectura y entrenamiento

El modelo base es allenai/Llama-3.1-Tulu-3-8B-SFT, un ajuste fino supervisado del Llama 3.1 8B de Meta. La arquitectura es un transformer causal decoder-only de la familia Llama 3.1, con 32 bloques según la telemetria de cuantizacion recogida en la model card. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del SFT, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de Ai2, no incluida aqui.

La innovacion tecnica de este artefacto es la cuantizacion con Intel AutoRound v0.16.1, que emplea el algoritmo SignRound con ajuste SignSGD de los parametros de escala y punto cero. La calibracion se realizo en CPU con 128 muestras, 200 iteraciones, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. La model card reporta telemetria de perdida de reconstruccion por bloque: 32 bloques procesados, con un factor de mejora medio de 1,37 y mediano de 1,30, un mejor iteracion medio de 184,2 y un maximo de 199; el peor bloque identificado es el 31, con un factor de mejora de 1,56. Los valores de perdida inicial y final aparecen como 0.00000 en la tabla resumida, lo que sugiere un problema de redondeo o de captura en la telemetria y limita su utilidad como indicador de calidad.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat integrada que debe usarse en lugar de prompts de texto plano.
- Razonamiento y respuesta a instrucciones heredados del ajuste SFT de Tulu 3.
- Generacion de codigo y matematicas: capacidad esperable por la familia Llama 3.1 y el ajuste Tulu, aunque no se aportan metricas especificas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia optimizada para CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU AI Boost de Core Ultra mediante OpenVINO.

## Casos de uso

- Asistente conversacional en portatiles y estaciones de trabajo Intel: el modelo puede ejecutarse en CPU o iGPU Arc sin GPU dedicada, aprovechando la cuantizacion INT8 para reducir el consumo de memoria y mantener respuestas multi-turno en ingles.
- Despliegue en equipos con NPU Core Ultra: mediante OpenVINO se puede ejecutar en la NPU AI Boost, liberando CPU y reduciendo el consumo energetico en aplicaciones de asistencia integrada.
- Prototipado de chatbots en entornos de borde: al caber en 11,4 GB de repositorio y con pesos INT8, es viable en maquinas con 16 GB de RAM para pruebas de concepto y demos locales.
- Generacion de texto y resumen en ingles dentro de pipelines de documentacion: el modelo puede integrarse con transformers y text-generation-inference para tareas de redaccion asistida, siempre que el dominio sea angloparlante.
- Evaluacion de tecnicas de cuantizacion: sirve como artefacto de referencia para comparar la calidad de AutoRound INT8 frente al checkpoint original en tareas de generacion y razonamiento.
- Educacion e investigacion sobre modelos Llama: util para estudiar el impacto de la cuantizacion WoQ en un modelo SFT de 8B sin necesidad de hardware de datacenter.
- Asistencia en codigo en entornos locales: aunque no hay metricas confirmadas, la base Llama 3.1 y el ajuste Tulu permiten usarlo como asistente de programacion en ingles para tareas sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de cuantizacion (perdida de reconstruccion por bloque) y no reporta MMLU, HumanEval, GSM8K ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada: al ser INT8 con group size 128, los pesos ocupan aproximadamente 1 byte por parametro mas las escalas; para un modelo de 8B esto se traduce en torno a 8-9 GB de memoria, aunque el repositorio ocupa 11,4 GB por los metadatos y posibles tensores adicionales. Cifra orientativa, no confirmada en la model card.
- GPU recomendadas: el artefacto esta optimizado para CPU Intel, iGPU Arc y NPU Core Ultra; no se documentan GPU NVIDIA o AMD como objetivo principal, aunque la libreria transformers permite `device_map="auto"` en cualquier dispositivo compatible.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se use el formato auto_round o se convierta a un runtime compatible.
- Opciones de despliegue: transformers con auto_round, intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU Core Ultra, y text-generation-inference segun las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no aporta mediciones de rendimiento en ninguno de los dispositivos objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B SFT INT8 AutoRound) | 8B (2,86B segun safetensors) | No disponible | INT8 gs128 asimetrica | llama3.1 | Hugging Face, 33 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT (original) | 8B | No disponible en esta ficha | bfloat16 | llama3.1 | Hugging Face, modelo base |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K segun documentacion publica de Meta | Multiples | llama3.1 | Hugging Face, ampliamente disponible |
| Otras cuantizaciones INT8 de Llama 3.1 8B | 8B | Segun base | INT8 / GPTQ / AWQ | llama3.1 | Hugging Face |

La comparativa se limita a datos verificables en la informacion proporcionada; no se dispone de resultados de rendimiento comparativos entre estas variantes.

## Limitaciones y advertencias

- La model card marca `inference: false` en los metadatos, lo que indica que el artefacto esta pensado exclusivamente para inferencia y no como base para nuevo entrenamiento o ajuste fino.
- Idioma limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos Llama 3.1 y al ajuste SFT, sin evaluaciones especificas publicadas para esta version cuantizada.
- La cuantizacion INT8 puede introducir degradacion adicional respecto al modelo en bfloat16; la telemetria de perdida reportada aparece como 0.00000, lo que impide verificar la magnitud real de esa degradacion.
- La licencia llama3.1 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; es responsabilidad del usuario revisar los terminos.
- El numero de parametros reportado por safetensors (2,86B) no coincide con los 8B del nombre del modelo base, lo que sugiere que el recuento corresponde solo a una parte de los tensores o a un empaquetado parcial; conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- No hay datos publicados de latencia, throughput ni calidad en benchmarks, por lo que no se recomienda su uso en produccion sin una evaluacion propia.
- El repositorio tiene muy poca traccion (33 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad aun no lo ha validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
