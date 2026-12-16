# hsilvosa/hsc-wuxia-llama-3.3-70b

## Resumen

HSC Wuxia Llama-3.3 Adapter es un adaptador LoRA (PEFT) entrenado sobre el modelo base `meta-llama/Llama-3.3-70B-Instruct` para la traduccion de chino a ingles de literatura wuxia y xianxia. Lo desarrolla el autor hsilvosa como parte de su Trabajo de Fin de Grado (TFG) titulado "Enfoques de traduccion automatica con modelos de lenguaje en obras wuxia", del Grado en Ingenieria de Datos de la Universidade da Coruna.

El adaptador resuelve un problema muy concreto: la traduccion de novelas web de artes marciales y fantasia china, un dominio con terminologia especializada, referencias culturales, convenciones de nombres historicos y un estilo narrativo particular que los modelos generalistas no capturan bien. Se entrena mediante QLoRA (4-bit NF4, computo en BF16) con rango 16 y alpha 32, apuntando a todas las capas lineales de atencion y MLP del modelo base de 70.000 millones de parametros.

Su relevancia radica en la mejora medida frente al modelo base en el conjunto de test de la tesis: SacreBLEU pasa de 9,50 a 26,12 y COMET de 62,52 a 77,94, lo que demuestra que un ajuste fino pequeno y especifico de dominio puede mejorar sustancialmente la calidad de traduccion literaria sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama-3.3-70B-Instruct |
| Parametros totales | 70.000 millones (modelo base); el adaptador LoRA ocupa 0,8 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max sequence length de 512 tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con computo BF16; el adaptador puede combinarse con cuantizaciones del modelo base (no especificadas) |
| Idiomas soportados | Chino a ingles (direccion de traduccion objetivo); no se listan otros idiomas |
| Licencia | llama3.3 (licencia de Llama 3.3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.3-70B-Instruct`, un transformer decoder-only de 70.000 millones de parametros. El ajuste fino se realizo mediante PEFT con QLoRA: cuantizacion 4-bit NF4 con computo en BF16, optimizador Paged AdamW de 32 bits, rango LoRA r=16, alpha=32, dropout 0,05 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entreno durante 1 epoca con learning rate 2e-4, batch por dispositivo de 4, 16 pasos de acumulacion de gradiente (batch efectivo de 64) y longitud maxima de secuencia de 512 tokens.

El corpus de entrenamiento es un corpus paralelo chino-ingles privado de wuxia/xianxia desarrollado para la tesis, no distribuido publicamente por restricciones de derechos de autor literarios. No se indica el numero de tokens ni la composicion exacta del dataset. No se menciona el uso de RLHF ni DPO en la informacion disponible. El entrenamiento se apoyo en la infraestructura del Centro de Supercomputacion de Galicia (CESGA), concretamente el supercomputador FinisTerrae III.

## Capacidades

- Traduccion de chino a ingles de textos literarios del genero wuxia y xianxia.
- Manejo de terminologia de artes marciales, referencias culturales, convenciones de nombres historicos y flujo narrativo propios del genero.
- Generacion de texto condicionada por prompt (pipeline `text-generation`).
- Capacidades heredadas del modelo base Llama-3.3-70B-Instruct (razonamiento, codigo, matematicas, tool calling, agentes), aunque el adaptador esta especializado en traduccion y no se documentan evaluaciones de esas capacidades tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Traduccion de novelas web wuxia/xianxia: el adaptador traduce fragmentos de chino a ingles manteniendo terminologia de artes marciales y referencias culturales, ambito en el que supera claramente al modelo base (SacreBLEU 26,12 frente a 9,50).
- Localizacion editorial de literatura china: editoriales o plataformas de novelas web pueden usar el adaptador como primera pasada de traduccion para reducir el coste de revision humana en obras de este genero.
- Traduccion de subtitulos o guiones de series y peliculas de artes marciales: el modelo puede procesar dialogos y narracion con el registro y las convenciones de nombres del genero.
- Creacion de contenido derivado: escritores o fans pueden traducir material de referencia chino para documentarse o adaptar tramas, aprovechando el conocimiento de terminologia especifica.
- Investigacion en traduccion automatica literaria: el adaptador y su pipeline sirven como caso de estudio reproducible de ajuste fino PEFT de dominio para evaluar metricas como SacreBLEU, chrF2, ROUGE-L, METEOR y COMET.
- Sistemas de traduccion asistida por ordenador (CAT): integracion del adaptador en herramientas de traduccion como sugerencia de segmentos para traductores especializados en literatura china.
- Traduccion de documentacion de juegos o comics ambientados en el genero: el modelo puede traducir descripciones, nombres de tecnicas y dialogos con coherencia terminologica.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test paralelo de wuxia de la tesis (chino a ingles), configuracion Prompt 0 (baseprompt), 0-shot:

| Metrica | Modelo base (Llama-3.3-70B-Instruct) | Adaptador (hsc-wuxia-llama-3.3-70b) | Delta |
|---|---|---|---|
| SacreBLEU | 9,50 | 26,12 | +16,62 |
| chrF2 | 30,20 | 48,39 | +18,19 |
| ROUGE-L (F1) | 30,78 | 54,16 | +23,38 |
| METEOR | 30,02 | 54,45 | +24,43 |
| COMET | 62,52 | 77,94 | +15,42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 70.000 millones de parametros requiere aproximadamente 140 GB en BF16; con cuantizacion 4-bit se reduce a unos 35-40 GB. El adaptador LoRA anade solo 0,8 GB en disco.
- GPU recomendadas: para BF16 se necesitan configuraciones multi-GPU (por ejemplo, 2x A100 80 GB o 2x H100 80 GB); para 4-bit una A100 80 GB o H100 80 GB individual puede ser suficiente.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; con cuantizacion agresiva (4-bit) el modelo base ronda los 35-40 GB, por lo que sigue sin caber en una sola GPU de consumo.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `PeftModel.from_pretrained` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un adaptador PEFT sobre Llama-3.3-70B-Instruct podria combinarse con el modelo base en los backends que lo soporten (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsc-wuxia-llama-3.3-70b | 70B (base) + adaptador LoRA | No disponible | Traduccion chino-ingles wuxia/xianxia | llama3.3 | Hugging Face (37 descargas) |
| meta-llama/Llama-3.3-70B-Instruct | 70B | No disponible en la informacion | Modelo generalista | llama3.3 | Hugging Face (oficial) |
| Otros adaptadores de traduccion sobre Llama | No disponible | No disponible | Traduccion generica | Variable | No disponible |

La comparativa directa con el modelo base muestra la mejora cuantificada en la seccion de benchmarks. No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en traduccion chino-ingles de wuxia/xianxia; su rendimiento fuera de ese dominio no esta documentado y podria degradar las capacidades generales del modelo base.
- El corpus de entrenamiento es privado y no se distribuye por restricciones de derechos de autor, lo que impide reproducir el entrenamiento y auditar los datos.
- La longitud maxima de secuencia durante el entrenamiento fue de 512 tokens, lo que puede limitar la calidad en textos muy largos si no se gestiona por segmentos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en nombres propios, terminos culturales o pasajes ambiguos.
- La licencia llama3.3 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Llama 3.3; es necesario revisarla antes de un despliegue en produccion.
- El modelo tiene muy poca adopcion (37 descargas, 0 likes) y no ha pasado por una validacion externa independiente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El ejemplo de inferencia de la model card usa `max_new_tokens=128`, adecuado para fragmentos cortos pero insuficiente para capitulos completos sin segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-llama-3.3-70b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia
