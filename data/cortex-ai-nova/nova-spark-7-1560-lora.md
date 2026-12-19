# cortex-ai-nova/NOVA-Spark-7-1560-lora

## Resumen

NOVA-Spark-7-1560-lora es un adaptador LoRA publicado por cortex-ai-nova, obtenido mediante ajuste fino del modelo base cortex-ai-nova/NOVA-Spark-7-998. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no un modelo completo, y esta etiquetado con la arquitectura gemma4 y las librerias transformers, TRL y Unsloth, lo que indica que el entrenamiento se realizo con el flujo de trabajo de Unsloth para ajuste fino eficiente de modelos tipo Gemma.

El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0. Su relevancia es limitada y practica: sirve como ejemplo de adaptador LoRA ligero sobre un modelo base de la familia NOVA-Spark, util para quien necesite reproducir el ajuste o aplicar el adaptador sobre el checkpoint base. La model card no aporta informacion sobre arquitectura detallada, numero de parametros, longitud de contexto ni datos de entrenamiento, por lo que la mayoria de especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun tags del repositorio); no se detalla la arquitectura interna |
| Parametros totales | no disponible (el repo contiene solo el adaptador LoRA, 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio corresponde a un adaptador LoRA ajustado sobre cortex-ai-nova/NOVA-Spark-7-998, un modelo base de la familia NOVA-Spark-7 etiquetado como gemma4. El entrenamiento se realizo con Unsloth, segun indica la propia model card, lo que sugiere un ajuste fino supervisado (SFT) con TRL sobre el checkpoint base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, arquitectura hibrida, etc.). Al tratarse de un adaptador LoRA, el modelo requiere cargar el checkpoint base NOVA-Spark-7-998 y aplicar el adaptador para su uso en inferencia.

## Capacidades

- Generacion de texto en ingles.
- Ajuste fino especifico sobre el modelo base NOVA-Spark-7-998; las capacidades concretas heredadas del base no estan documentadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Experimentacion con adaptadores LoRA: cargar el adaptador sobre NOVA-Spark-7-998 para evaluar el efecto del ajuste fino frente al modelo base en tareas de generacion de texto en ingles.
- Reproduccion de pipelines de ajuste fino con Unsloth: usar el repositorio como referencia de configuracion y formato de adaptador para entrenar variantes propias sobre el mismo modelo base.
- Prototipado rapido de asistentes de texto en ingles: desplegar el modelo base con el adaptador en entornos de desarrollo para validar respuestas antes de invertir en un modelo mayor.
- Investigacion academica sobre eficiencia de LoRA: comparar el rendimiento del adaptador frente al checkpoint base en benchmarks internos de generacion.
- Integracion en entornos de text-generation-inference: el repositorio incluye el tag text-generation-inference, por lo que puede servirse mediante TGI una vez fusionado con el modelo base.
- Evaluacion de licencias y trazabilidad: al ser Apache 2.0 y con modelo base identificado, sirve como caso de estudio para flujos de publicacion de adaptadores en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA de 0,2 GB, el requisito real depende del checkpoint base NOVA-Spark-7-998, cuyas dimensiones no estan documentadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: text-generation-inference (tag incluido), transformers; Unsloth para carga y ajuste. No se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre adaptadores comparables de la misma familia para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; no es un modelo autonomo y requiere el checkpoint base cortex-ai-nova/NOVA-Spark-7-998.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- No hay datos de entrenamiento, evaluacion ni benchmarks, por lo que el riesgo de alucinacion y los sesgos no pueden caracterizarse.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documenta compatibilidad con cuantizacion GGUF ni con motores de inferencia distintos de TGI y transformers.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-1560-lora
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-998
- Unsloth (repositorio): https://github.com/unslothai/unsloth
