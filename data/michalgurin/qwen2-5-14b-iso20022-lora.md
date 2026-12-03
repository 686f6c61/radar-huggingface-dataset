# MichalGurin/Qwen2.5-14B-ISO20022-LoRA

## Resumen

Qwen2.5-14B-ISO20022-LoRA es un adaptador PEFT de tipo QLoRA entrenado por MichalGurin sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Su proposito es especializar un modelo de lenguaje generalista de 14 mil millones de parametros en la extraccion de transacciones de pago estructuradas en formato JSON a partir de notas de remesa bancaria en texto libre, siguiendo el estilo de narrativas SWIFT e ISO 20022. El adaptador se distribuye de forma independiente del modelo base, de modo que puede cargarse dinamicamente sobre Qwen2.5-14B-Instruct sin duplicar los pesos completos.

El entrenamiento se realizo con Unsloth sobre una version del modelo base cuantizada en 4 bits, empleando AdamW de 8 bits y gradient checkpointing, con un consumo de VRAM de aproximadamente 11,5 a 13,0 GB en una RTX 5060 Ti de 16 GB. El conjunto de datos de entrenamiento es sintetico y esta publicado por el mismo autor, con narrativas de remesas en ingles, frances y espanol. El adaptador ocupa unos 0,3 GB en el repositorio, lo que lo hace muy ligero de almacenar y de versionar frente al modelo completo.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, resuelve una tarea concreta del dominio financiero europeo (normalizacion de narrativas de pago a JSON estructurado) con un coste de despliegue bajo, ya que el adaptador puede servirse junto al modelo base mediante vLLM con soporte LoRA dinamico. Es una pieza util para pipelines de conciliacion bancaria, enriquecimiento de transacciones o validacion de mensajes ISO 20022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 14B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con vLLM; max_seq_length de entrenamiento 2048 |
| Tipos de cuantizacion | QLoRA 4-bit (bitsandbytes) en entrenamiento; GGUF Q4_K_M publicado en repo aparte; FP16 en el modelo fusionado |
| Idiomas soportados | en, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only con atencion causal estandar. La tecnica de ajuste es QLoRA: el modelo base se cuantiza a 4 bits (version unsloth/Qwen2.5-14B-Instruct-bnb-4bit) y se entrenan unicamente las matrices de bajo rango insertadas en las capas de atencion y proyeccion, con AdamW de 8 bits y gradient checkpointing para reducir el consumo de memoria. El entrenamiento se ejecuto durante 2 a 3 epocas con un tamano de lote efectivo de 16 y una longitud maxima de secuencia de 2048 tokens.

El dataset de entrenamiento es sintetico (MichalGurin/eu-remittance-notes-iso20022) y contiene notas de remesa en ingles, frances y espanol con sus correspondientes salidas JSON estructuradas, alineadas con el estilo de narrativas SWIFT e ISO 20022. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal del artefacto no es arquitectonica, sino de especializacion: convertir una tarea de extraccion de informacion financiera en una generacion JSON determinista mediante un adaptador ligero y separable.

## Capacidades

- Extraccion de transacciones de pago estructuradas en arrays JSON a partir de notas de remesa en texto libre.
- Normalizacion de narrativas de estilo SWIFT e ISO 20022 a campos estructurados.
- Procesamiento multilingue de remesas en ingles, frances y espanol.
- Generacion de JSON con estructura predecible, adecuada para consumo programatico.
- Razonamiento y generacion de texto generales heredados del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente para el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base, no especializadas por el adaptador.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Conciliacion bancaria automatizada: el adaptador convierte notas de remesa en texto libre a JSON estructurado, lo que permite casar pagos con facturas de forma programatica sin intervencion manual.
- Enriquecimiento de transacciones en tiempo real: integrado en un servicio con vLLM y LoRA dinamico, normaliza las narrativas de cada pago entrante a un esquema comun antes de almacenarlas en el sistema contable.
- Validacion de mensajes ISO 20022: extrae los campos clave de la narrativa y verifica su coherencia con los campos estructurados del mensaje original.
- Procesamiento de remesas transfronterizas en la UE: al cubrir en, fr y es, gestiona pagos de distintos mercados europeos con un unico modelo en lugar de tres pipelines separados.
- Migracion de datos historicos: procesa lotes de notas de remesa antiguas para reconstruir transacciones estructuradas y poblar un nuevo sistema de informacion.
- Deteccion de anomalias en pagos: la salida JSON normalizada facilita reglas y modelos posteriores que detectan importes, referencias o contrapartes sospechosas.
- Prototipado rapido de servicios financieros: el adaptador ligero (0,3 GB) permite experimentar con la tarea sin desplegar un modelo completo adicional, reutilizando el base ya servido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base en FP16: aproximadamente 28 GB, por lo que requiere GPU de 32 GB o superior (A100 40 GB, H100, L40S).
- VRAM con cuantizacion 4-bit del base: aproximadamente 8 a 10 GB, viable en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con margen ajustado, en GPUs de 16 GB.
- Entrenamiento del adaptador: documentado con un pico de 11,5 a 13,0 GB en una RTX 5060 Ti de 16 GB.
- El adaptador por si solo ocupa unos 0,3 GB y no anade requisitos significativos de VRAM frente al base.
- Despliegue recomendado con vLLM usando `--enable-lora` y `--lora-modules` para servir el adaptador junto al base con cuantizacion bitsandbytes.
- Alternativa con llama.cpp u Ollama usando el modelo fusionado en GGUF Q4_K_M publicado en repositorio separado.
- Integracion con `peft` y `transformers` para cargar el adaptador sobre el base en FP16 con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-ISO20022-LoRA | 14B (base) + adaptador | 4096 (despliegue) / 2048 (entrenamiento) | Extraccion ISO 20022 / SWIFT | apache-2.0 | Hugging Face (adaptador, fusionado y GGUF) |
| Qwen2.5-14B-Instruct | 14B | 32 768 nativo | Proposito general | apache-2.0 | Hugging Face |
| Modelos financieros especializados de 7-13B | 7-13B | variable | Dominio financiero general | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador con alternativas especializadas en la misma tarea.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea; su uso fuera de la extraccion de remesas puede degradar el comportamiento general respecto al modelo base.
- El dataset de entrenamiento es sintetico, por lo que el modelo puede no generalizar bien a narrativas reales con ruido, abreviaturas o formatos no representados.
- Riesgo de alucinacion en la generacion de JSON: puede inventar campos o valores cuando la nota de remesa es ambigua o incompleta; conviene validar la salida contra un esquema.
- Cobertura linguistica limitada a en, fr y es; otras lenguas no estan soportadas de forma fiable.
- La longitud de contexto efectiva en el ejemplo de despliegue es de 4096 tokens, y el entrenamiento se realizo con 2048, lo que limita narrativas muy largas.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las extracciones en entornos regulados.
- No se han publicado evaluaciones cuantitativas de precision o recall, por lo que el rendimiento en produccion debe validarse con datos propios.
- El modelo base Qwen2.5 puede heredar sesgos de sus datos de preentrenamiento; el adaptador no los corrige.

## Enlaces

- Adaptador LoRA: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022-LoRA
- Modelo fusionado FP16: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022
- Modelo GGUF Q4_K_M: https://huggingface.co/MichalGurin/Qwen2.5-14B-ISO20022-GGUF
- Dataset sintetico: https://huggingface.co/MichalGurin/eu-remittance-notes-iso20022
- Repositorio de entrenamiento y Docker: https://github.com/MichalGurin/slm-fine-tune-banking
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
