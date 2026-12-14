# Hanlard/ProtScribe-SoT-SFT

## Resumen

ProtScribe-SoT-SFT es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B de Alibaba, desarrollado por Hanlard como parte de la familia ProtScribe de 9B parámetros orientada al diseño de proteínas. Su particularidad es que integra la "estructura como cadena de pensamiento" (*Structure of Thought*): el modelo aprende a generar primero códigos de estructura DPLM2 y una justificación, y después la secuencia proteica, tratando la traza estructural como parte explícita del razonamiento intermedio.

Se trata de la ruta "structure-aware" de ProtScribe, entrenada sobre 42 millones de filas que mapean palabras clave funcionales a códigos de estructura, razonamiento y secuencia. El modelo parte de un checkpoint de preentrenamiento continuado (ProtScribe-SoT-CPT) sobre el mismo corpus de 92,71 millones de representantes de TrEMBL, y se presenta junto al preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026).

Es relevante porque propone un paradigma distinto al de los modelos proteicos puramente generativos: en lugar de predecir secuencias directamente, el modelo verbaliza la estructura intermedia, lo que facilita la verificación con recompensas externas (ProTrek) y abre la puerta a rutas de RL con filtrado por verificador. La licencia Apache 2.0 y el soporte de transformers lo hacen accesible para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5), con vocabulario extendido para códigos estructurales DPLM2 |
| Parametros totales | 9.475.349.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con empaquetado de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se detallan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 18,97 GB en bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3.5-9B, con un vocabulario ampliado a 256.320 tokens: 248.044 del Qwen3.5 original más 8.192 códigos de estructura DPLM2 (`<dplm2_0000>`…`<dplm2_8191>`) más tokens especiales. Se inicializa desde el checkpoint de preentrenamiento continuado `v2.3max-wiki-adt-t200-20261203` (exportado como ProtScribe-SoT-CPT), que a su vez parte de 92,71 millones de representantes de TrEMBL filtrados con MMseqs2 (90% identidad / 90% cobertura), de los cuales el 55,5% tiene anotación InterPro.

El ajuste fino supervisado se realizó sobre 42 millones de filas con el formato "palabras clave funcionales → códigos de estructura + justificación → secuencia proteica". El checkpoint publicado corresponde al paso 30.000 (`v2.3WikiDplm-SFT-30kStep`), con tasa de aprendizaje 8e-5, esquema de 3 épocas, empaquetado de 16.384 tokens y checkpoints cada 1.000 pasos. La innovación técnica central es tratar la traza estructural de DPLM2 como parte de la cadena de pensamiento, lo que permite que el modelo razone sobre la estructura antes de emitir la secuencia y facilita el filtrado por verificador (ProTrek) en etapas posteriores de RL.

## Capacidades

- Generación de secuencias proteicas condicionadas a palabras clave funcionales.
- Razonamiento estructural intermedio: emite códigos DPLM2 y una justificación antes de la secuencia final.
- Cadena de pensamiento explícita (etiquetas think) orientada al diseño de proteínas.
- Generación de texto conversacional en inglés (heredado del backbone Qwen3.5).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, vía la cadena de pensamiento estructural.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: integración de códigos estructurales DPLM2 y filtrado por verificador ProTrek en etapas de RL posteriores.

## Casos de uso

- Diseño de proteínas guiado por función: dado un conjunto de palabras clave funcionales (por ejemplo, actividad enzimática o unión a ligando), el modelo genera códigos estructurales, una justificación y la secuencia candidata, lo que permite filtrar candidatos antes de sintetizarlos.
- Anotación funcional inversa: a partir de descripciones funcionales en lenguaje natural, producir secuencias plausibles para experimentación, aprovechando el corpus de 92,71 millones de representantes de TrEMBL.
- Generación de candidatos con trazabilidad: la cadena de pensamiento estructural permite auditar por qué el modelo propone una secuencia, útil en pipelines de descubrimiento con revisión humana.
- Investigación en RL con verificadores: el checkpoint sirve como política inicial para etapas de RL filtradas por ProTrek, como en las rutas RL-Stage1 y RL-Stage2 de la familia.
- Prototipado académico en diseño proteico: con licencia Apache 2.0 y pesos en safetensors, se puede ajustar o evaluar en entornos de investigación sin restricciones comerciales.
- Generación de datos sintéticos para entrenamiento: producir pares función-estructura-secuencia para aumentar datasets de modelos proteicos más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una recompensa de validación ProTrek de 29,18 para la etapa RL-Stage2 de la familia, pero no se aportan métricas comparativas (MMLU, HumanEval, GSM8K ni métricas específicas de proteínas) para este checkpoint SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- En cuantización de 8 bits: alrededor de 10-11 GB de pesos, más overhead; en 4 bits: aproximadamente 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI previsiblemente compatibles al ser un transformer estándar; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-SoT-SFT | 9B | no disponible (packing 16k) | Diseño proteico con estructura como CoT | Apache 2.0 | Hugging Face |
| ProtScribe-SFT (ruta texto) | 9B | no disponible | SFT descripción-secuencia sin códigos estructurales | Apache 2.0 | Hugging Face (colección ProtScribe) |
| Qwen3.5-9B (base) | 9B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| DPLM2 | no disponible | no disponible | Modelo proteico de estructura | no disponible | no disponible |

La comparación con DPLM2 y otros modelos proteicos especializados no puede completarse con datos de rendimiento porque no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del corpus TrEMBL y del backbone Qwen3.5; la cobertura de anotación InterPro es del 55,5%, lo que puede infrarepresentar familias proteicas poco estudiadas.
- Riesgo de alucinación: el modelo puede generar secuencias o justificaciones estructurales plausibles pero incorrectas; la cadena de pensamiento no garantiza validez biológica.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto efectiva no se especifica, aunque el entrenamiento usa empaquetado de 16.384 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3.5 y de los datos TrEMBL subyacentes.
- Caveat de producción: no se publican cuantizaciones oficiales ni benchmarks; validar empíricamente antes de desplegar. El modelo es un checkpoint SFT intermedio dentro de una familia con etapas RL posteriores, por lo que no representa el estado final de la ruta.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-SoT-SFT
- Colección ProtScribe 9B: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-SoT-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Código y resultados: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
