# anjanbhkumar/FirmwareMedic-Qwen3.5-4B-LoRA

## Resumen

FirmwareMedic-Qwen3.5-4B-LoRA es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario anjanbhkumar. Su proposito es especializar al modelo base en el diagnostico de anomalias en registros de firmware: recibe un intento OTA con lineas de log numeradas y unas instrucciones de politica fijas, y devuelve un JSON con diagnostico, severidad, accion recomendada e identificadores de evidencia.

El adaptador se entreno sobre 2.200 filas sinteticas con 250 de validacion, en una sola epoca y 138 actualizaciones de optimizador, con rango LoRA 16, alpha 32 y cuantizacion NF4 con doble cuantizacion. El repositorio ocupa 0,1 GB y no incluye los pesos del modelo base, que deben cargarse por separado con la revision fijada (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`).

Su relevancia radica en que documenta de forma verificable una mejora sustancial en una tarea acotada: la precision de diagnostico pasa del 48,81 % en el base cuantizado a 4 bits al 89,29 % con el adaptador, y la respuesta exacta completa del 2,38 % al 89,29 %, todo sobre un conjunto de evaluacion congelado de 84 prompts sinteticos. Es un ejemplo de adaptacion eficiente en parametros para dominios tecnicos con datos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, NF4 con doble cuantizacion) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,1 GB de repositorio; pesos base no incluidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion para el entrenamiento; inferencia en 4 bits o FP16 segun el entorno |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (formato PEFT) |
| Rango LoRA / alpha / dropout | 16 / 32 / 0,05 |
| Revision base fijada | 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |
| SHA-256 del adaptador | e56949cf47f117dd6fa9792113234d3ac7b17245194f7ac1347979a8bfae0aeb |
| Librerias de entrenamiento | Transformers 5.27.1, PEFT 0.22.0, bitsandbytes 0.51.0, PyTorch 2.14.1+cu130 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El entrenamiento empleo QLoRA con cuantizacion NF4 y doble cuantizacion, rango LoRA 16, alpha 32 y dropout 0,05. La perdida se calculo solo sobre los tokens del asistente, con acumulacion de gradiente de 16, tasa de aprendizaje 1e-4 y computo en FP16.

Se realizo una epoca completa sobre 2.200 ejemplos sinteticos, con 138 actualizaciones de optimizador exitosas y un tiempo total de 61,83 minutos incluyendo validacion. La perdida de validacion descendio de 0,625659 a 0,020285 sobre 250 filas de validacion. El cuaderno de entrenamiento fija la revision del modelo base y conserva el prompt de sistema exacto de referencia, que se documenta en `training-config.json` bajo la clave `reference.system`.

Adicionalmente, el autor menciona dos experimentos separados en la plataforma Adaption AutoScientist (V1 y V2) que no corresponden a los pesos descargables de este repositorio. V2 utilizo un conjunto fuente de 1.500 ejemplos de contraste de politica y reporto una cuota de preferencia del 61,7 % frente al 58,8 % de V1 en un conjunto distinto. Esos adaptadores exportados siguen siendo privados y no se han publicado en este repositorio.

## Capacidades

- Generacion de texto estructurado en JSON con campos de diagnostico, severidad, accion y evidencias.
- Diagnostico de anomalias en registros de firmware sinteticos a partir de lineas de log numeradas.
- Cumplimiento de contratos de salida: 84 de 84 comprobaciones de contrato superadas en la evaluacion congelada.
- Razonamiento de contraste entre pares de casos con dos diagnosticos posibles (33 de 42 pares con ambos diagnosticos correctos).
- Seguimiento de instrucciones de politica fijas incluidas en el prompt de sistema.
- Capacidades del modelo base Qwen3.5-4B: no detalladas en la informacion disponible.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Diagnostico de fallos OTA en entornos de laboratorio: el adaptador procesa el intento de actualizacion con sus lineas de log numeradas y devuelve un JSON con diagnostico y severidad, util para clasificar fallos de forma consistente antes de la revision humana.
- Triage asistido de incidencias de firmware: al estandarizar la salida en JSON con evidencias citadas, permite alimentar paneles o sistemas de tickets con campos estructurados y trazables.
- Generacion de informes de post-mortem preliminares: el campo de accion recomendada y los identificadores de evidencia sirven como borrador para el ingeniero responsable, que valida y corrige.
- Pruebas de regresion de pipelines de firmware: el modelo puede ejecutarse sobre lotes de logs sinteticos para detectar cambios de comportamiento entre versiones de firmware antes de desplegar.
- Evaluacion comparativa de tecnicas de adaptacion: el repositorio documenta metricas reproducibles (precision, F1 macro, cumplimiento estructural) que sirven para comparar QLoRA frente a experimentos AutoScientist en la misma tarea.
- Investigacion sobre datos sinteticos en dominios tecnicos: el caso muestra un flujo completo de generacion de datos sinteticos, entrenamiento QLoRA en Colab y evaluacion congelada, replicable para otros dominios con logs estructurados.
- Formacion y demostraciones: el Space de demostracion permite reproducir la evaluacion y mostrar el comportamiento del adaptador sin infraestructura propia.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto congelado de 84 prompts (seis por diagnostico), con salidas crudas puntuadas localmente:

| Metrica | Qwen base original | Base cuantizado a 4 bits | QLoRA ajustado |
|---|---:|---:|---:|
| Precision de diagnostico | 51,19 % | 48,81 % | 89,29 % |
| Respuesta completa exacta | 23,81 % | 2,38 % | 89,29 % |
| F1 macro | 0,4338 | 0,4424 | 0,8737 |
| Pares de contraste con ambos diagnosticos correctos | No disponible | No disponible | 33/42 |
| Comprobaciones de contrato superadas | No disponible | No disponible | 84/84 |

Mejora relativa al base cuantizado equivalente: +40,48 puntos porcentuales en precision de diagnostico y +86,90 puntos en respuesta exacta. Los datos son de retencion sintetica y no estiman el rendimiento en produccion.

Evaluacion de compatibilidad independiente de los experimentos AutoScientist (adaptadores separados, no publicados):

| Metrica | AutoScientist V1 | AutoScientist V2 |
|---|---:|---:|
| 84 casos nuevos: precision de diagnostico | 53,57 % | 78,57 % |
| 84 casos nuevos: respuesta exacta | 50,00 % | 70,24 % |
| 84 casos nuevos: cumplimiento estructural | 73,81 % | 90,48 % |
| 84 casos nuevos: F1 macro | 0,569 | 0,774 |
| 84 casos congelados: precision de diagnostico | 57,14 % | 67,86 % |

V2 fallo los seis casos nuevos de rollback. El modelo QLoRA independiente no se evaluo en el conjunto nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 4.000 millones de parametros en 4 bits se situa en torno a 3-4 GB de pesos mas el overhead de contexto y activaciones, y en FP16 alrededor de 8-10 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano del modelo base, cabria en GPUs de consumo con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained` sobre el base cargado con `AutoModelForMultimodalLM` y `AutoProcessor` en la revision fijada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito critico: el adaptador no puede generar predicciones sin el modelo base; hay que respetar la revision fijada y no mezclar plantillas de entrenamiento e inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FirmwareMedic-Qwen3.5-4B-LoRA | Adaptador sobre base de 4B | No disponible | 89,29 % precision de diagnostico (84 prompts sinteticos) | Apache-2.0 | Publico en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 51,19 % precision de diagnostico en el mismo conjunto | Apache-2.0 | Publico en Hugging Face |
| AutoScientist V2 (experimento separado) | Adaptador sobre base de 4B | No disponible | 78,57 % en 84 casos nuevos; 67,86 % en congelados | No disponible | Pesos privados |
| AutoScientist V1 (experimento separado) | Adaptador sobre base de 4B | No disponible | 53,57 % en 84 casos nuevos; 57,14 % en congelados | No disponible | Pesos privados |

No se dispone de comparativas con otros adaptadores de diagnostico de firmware en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo exclusivamente sobre datos sinteticos; no es una estimacion de precision en dispositivos reales.
- El modelo puede diagnosticar de forma erronea y citar evidencias irrelevantes.
- La severidad y las comprobaciones recomendadas reflejan una politica explicita, no el impacto real de negocio.
- Requiere revision humana obligatoria; no debe usarse para remediacion automatizada ni para decisiones criticas de seguridad.
- El adaptador no incluye los pesos base y no funciona sin cargar Qwen/Qwen3.5-4B en la revision fijada.
- Mezclar revisiones del modelo base o plantillas de entrenamiento e inferencia distintas invalida los resultados.
- Los experimentos AutoScientist V1 y V2 no son los pesos descargables de este repositorio; sus metricas no deben confundirse con las del QLoRA independiente.
- V2 fallo todos los casos nuevos de rollback, lo que indica una debilidad concreta en ese tipo de diagnostico.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso en produccion y la validacion en datos reales recae en el integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anjanbhkumar/FirmwareMedic-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto: https://github.com/anjankumarbh/firmwaremedic-ai
- Notebook de origen y entrenamiento: https://github.com/anjankumarbh/firmwaremedic-ai
- Evaluacion detallada AutoScientist V2: https://github.com/anjankumarbh/firmwaremedic-ai/blob/main/AUTOSCIENTIST-V2.md
- Demo de reproduccion de la evaluacion: https://huggingface.co/spaces/anjanbhkumar/FirmwareMedic-Demo
