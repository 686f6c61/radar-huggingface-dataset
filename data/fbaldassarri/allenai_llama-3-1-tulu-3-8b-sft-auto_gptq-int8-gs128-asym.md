# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri. No es un modelo entrenado desde cero, sino un artefacto de compresion: parte de los pesos del Tulu 3 8B SFT de AI2 (Allen Institute for AI) y los reduce a 8 bits mediante el algoritmo GPTQ implementado en Intel AutoRound 0.16.1, con grupo de 128 y cuantizacion asimetrica. El objetivo es abaratar la inferencia en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra) sin renunciar al formato de pesos que consume transformers.

El modelo base, Tulu 3 8B SFT, es un Llama 3.1 8B afinado por AI2 con una mezcla de datos de instrucciones, razonamiento y conversacion, y constituye la etapa supervisada (SFT) de la familia Tulu 3. Esta version cuantizada conserva la plantilla de chat del modelo original y esta pensada para uso conversacional en ingles.

La relevancia practica es acotada: el repositorio tiene cero descargas y cero likes, y el pipeline de cuantizacion referenciado apunta a un dominio (git.epicdynamic.com) que no es el repositorio oficial de Intel. Conviene tratarlo como un experimento reproducible de cuantizacion mas que como un artefacto de produccion consolidado, y en cualquier caso verificar la integridad de los pesos antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado post-entrenamiento |
| Parametros totales | 2.865.238.016 segun safetensors del repo cuantizado; el modelo base se denomina 8B (no disponible el recuento exacto del base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, weights-only (WoQ), GPTQ/AutoGPTQ, group size 128, asimetrica |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuracion de cuantizacion auto_gptq; libreria transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, afinado por AI2 en la etapa SFT de Tulu 3. Sobre esa base, esta publicacion aplica cuantizacion de solo pesos (weights-only quantization) con el algoritmo GPTQ mediante Intel AutoRound 0.16.1. La calibracion se ejecuto en CPU con 128 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch de 4, cargando los pesos en bfloat16. El proceso completo duro aproximadamente 24.124 segundos (unas 402 minutos).

La model card reporta telemetria de perdida de reconstruccion por bloque (32 bloques), con un factor de mejora medio de 1,37x y maximo de 1,56x en el bloque 31. No obstante, los valores de perdida inicial y final aparecen como 0.00000 en el resumen, lo que hace que esa telemetria no sea interpretable como indicador de calidad. No se documentan en la informacion disponible los datos exactos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO en esta etapa SFT).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles mediante plantilla de chat.
- Razonamiento e instrucciones generales heredados del afinado SFT de Tulu 3.
- Generacion de codigo y matematicas a nivel del modelo base (sin datos de benchmark especificos en esta ficha).
- Uso como modelo instruct/chat: la model card insiste en aplicar la plantilla de chat en lugar de prompts de texto plano.
- Inferencia optimizada para CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU Core Ultra (via OpenVINO).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: al ser INT8 weights-only, permite ejecutar un 8B en CPU Intel con huella de memoria reducida respecto a bfloat16.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y el formato transformers permiten integrarlo rapidamente en aplicaciones de chat.
- Inferencia en portatiles con Intel Core Ultra: el soporte declarado para NPU via OpenVINO lo hace candidato para asistentes locales de baja latencia.
- Evaluacion de pipelines de cuantizacion: sirve como referencia reproducible del flujo AutoRound + GPTQ con los parametros documentados.
- Generacion de texto por lotes en servidores CPU: util para tareas de resumen o clasificacion donde no hay GPU disponible.
- Base para comparativas de calidad INT8 frente al modelo original en tareas de instrucciones, dado que el base es publico y esta en Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 11,4 GB; en INT8 con grupo 128 el peso efectivo ronda los 8-9 GB, por lo que se recomienda al menos 12 GB de memoria disponible para inferencia comoda.
- GPU: no se documenta soporte CUDA especifico; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra.
- Consumer GPU: no confirmado en la informacion disponible; el foco declarado es hardware Intel integrado.
- Despliegue: transformers con auto_gptq, intel-extension-for-pytorch y OpenVINO; text-generation-inference aparece como tag pero no se detalla compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B SFT INT8 GPTQ) | 2.865.238.016 segun safetensors | No disponible | INT8 gs128 asimetrica | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT | 8B (nominal) | No disponible en esta ficha | bfloat16 original | Apache 2.0 | Hugging Face, modelo base oficial |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K (segun Meta) | Multiples | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La cuantizacion INT8 puede degradar ligeramente la calidad respecto al modelo base; no se aportan metricas que lo cuantifiquen.
- La telemetria de perdida por bloque aparece a cero, lo que impide validar la calidad de la cuantizacion con los datos publicados.
- El pipeline de reproduccion apunta a git.epicdynamic.com, no al repositorio oficial de Intel; verificar procedencia antes de ejecutar scripts.
- Cero descargas y cero likes: sin validacion comunitaria.
- Riesgo de alucinacion inherente al modelo base, no mitigado especificamente en esta version.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base y de Llama 3.1 antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion referenciado: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
