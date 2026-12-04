# chickenpwny/granite-3.1-2b-dpo-lora

## Resumen

`chickenpwny/granite-3.1-2b-dpo-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base `ibm-granite/granite-3.1-2b-instruct` de IBM. Lo publica el usuario `chickenpwny` en Hugging Face y su propósito declarado es ajustar el comportamiento del modelo base hacia preferencias concretas, presumiblemente relacionadas con seguridad en línea de comandos y prevención de inyección SQL, a partir del dataset `chickenpwny/cli-sqli-preferences-data`.

El artefacto no contiene pesos completos: es un adaptador PEFT de aproximadamente 0,1 GB que debe cargarse junto al modelo base. La model card es extremadamente escueta y el propio autor reconoce que no ha verificado el dataset de entrenamiento contra la ejecución real ni ha registrado resultados de evaluación. El estado del proyecto se declara como "privado", lo que sugiere que se trata de un experimento personal más que de un artefacto listo para producción.

Por su tamaño (2B parámetros en el base) y su naturaleza de adaptador DPO, el interés práctico es limitado: sirve como ejemplo reproducible de un pipeline DPO sobre Granite y como posible punto de partida para quien quiera alinear un modelo pequeño hacia un dominio específico, pero no debe considerarse un modelo autónomo ni evaluado. Con solo 5 descargas y 0 likes en el momento de la consulta, carece de validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Granite 3.1 2B) |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con DPO, una técnica de optimización de preferencias que ajusta el modelo para aumentar la probabilidad de respuestas preferidas frente a rechazadas, sin necesidad de un reward model explícito. El script citado en la model card es `dpo_finetune_hf.py`, lo que indica un flujo de trabajo basado en la librería TRL de Hugging Face sobre el modelo `ibm-granite/granite-3.1-2b-instruct`. No se especifican hiperparámetros, rango del LoRA, alpha, tasa de aprendizaje, número de pasos ni tamaño del dataset.

El dataset de entrenamiento se indica como "probablemente `chickenpwny/cli-sqli-preferences-data`", con la advertencia explícita de que no se ha verificado contra la ejecución. Esto implica que la composición exacta de los pares de preferencia (prompt, respuesta elegida, respuesta rechazada) es desconocida. No hay información sobre si se aplicó filtrado, deduplicación o validación de calidad. Tampoco se documenta ninguna innovación técnica adicional más allá del uso estándar de DPO sobre un adaptador LoRA.

## Capacidades

- Las capacidades efectivas son las del modelo base `ibm-granite/granite-3.1-2b-instruct`, no verificadas tras el ajuste DPO.
- Generación de texto y razonamiento de propósito general (heredadas del base, sin evaluación específica).
- Generación de código y respuesta a instrucciones (heredadas del base).
- El ajuste DPO pretende, según el nombre del dataset, mejorar el comportamiento frente a inyección SQL en contextos de línea de comandos, aunque no hay evidencia publicada de que lo consiga.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende del base y no se ha evaluado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Experimentación con DPO sobre modelos pequeños: el adaptador sirve como ejemplo reproducible de cómo aplicar `dpo_finetune_hf.py` sobre Granite 3.1 2B, útil para investigadores que quieran replicar el pipeline con sus propios datos de preferencia.
- Estudio de alineación hacia dominios de seguridad: si el dataset `cli-sqli-preferences-data` se confirma, el adaptador podría usarse para analizar cómo DPO modifica la resistencia a inyección SQL en un modelo de 2B, siempre con evaluación propia.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,1 GB), se puede combinar o continuar entrenando con PEFT en una GPU de consumo, como punto de partida para experimentos propios.
- Docencia y demostraciones de PEFT: su tamaño reducido permite mostrarlo en talleres sobre adaptadores y DPO sin necesidad de infraestructura grande.
- Pruebas de compatibilidad de herramientas: sirve para validar que un stack de inferencia (transformers + PEFT) carga correctamente adaptadores DPO sobre Granite.
- No recomendado para producción: al no haber evaluación ni verificación del dataset, no es adecuado para atención al cliente, generación de código en CI/CD ni ningún despliegue real sin una validación exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación no están registrados.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,1 GB; el modelo base de 2B requiere aproximadamente 4-5 GB en FP16, ~2-3 GB en cuantización de 8 bits y ~1,5-2 GB en 4 bits (estimaciones estándar para 2B, no verificadas para este adaptador).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers + PEFT (necesario para cargar el adaptador), con posibilidad de fusionar el LoRA en el base y servir con vLLM, TGI o llama.cpp tras la fusión. Ollama requeriría convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización, sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / evaluacion |
|---|---|---|---|---|
| chickenpwny/granite-3.1-2b-dpo-lora | 2B (base) + adaptador LoRA | no disponible | apache-2.0 | Sin evaluacion, 5 descargas |
| ibm-granite/granite-3.1-2b-instruct | 2B | no disponible en esta ficha | apache-2.0 | Modelo base oficial de IBM, con model card completa |
| Adaptadores DPO comunitarios sobre modelos 2B (generico) | 2B (base) + LoRA | variable | variable | Calidad y evaluacion variables; no disponible comparativa directa |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa con alternativas. La comparación más directa es con el propio modelo base, del que este adaptador hereda todas las capacidades y sobre el que aplica un ajuste de preferencias no evaluado.

## Limitaciones y advertencias

- El autor declara el proyecto como "privado" y no registra resultados de evaluación; no hay evidencia de que el ajuste DPO mejore nada.
- El dataset de entrenamiento no está verificado contra la ejecución ("likely", "not yet verified"), por lo que la composición real de los datos es desconocida.
- Riesgo de alucinación y de degradación de capacidades del base no medido: DPO mal aplicado puede reducir la calidad general o introducir sesgos hacia las preferencias del dataset.
- Sesgos conocidos: no documentados; los del modelo base tampoco se detallan en esta ficha.
- Limitaciones de contexto e idioma: no disponibles; dependen del base y no se confirman para el adaptador.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación hace desaconsejable cualquier despliegue en producción sin validación propia.
- Requiere cargar el modelo base por separado; no es un modelo autónomo.
- Con 5 descargas y 0 likes, no hay validación comunitaria ni reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/chickenpwny/granite-3.1-2b-dpo-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-2b-instruct
- Dataset citado (no verificado): https://huggingface.co/datasets/chickenpwny/cli-sqli-preferences-data
- Librería PEFT: https://github.com/huggingface/peft
- TRL (DPO): https://github.com/huggingface/trl
