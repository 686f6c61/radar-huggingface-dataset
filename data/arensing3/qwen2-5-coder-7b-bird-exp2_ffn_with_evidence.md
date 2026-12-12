# arensing3/qwen2.5-coder-7b-bird-exp2_ffn_with_evidence

## Resumen

El modelo `arensing3/qwen2.5-coder-7b-bird-exp2_ffn_with_evidence` es un adaptador LoRA publicado en Hugging Face por el usuario arensing3, construido sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) mediante la librería PEFT, orientado presumiblemente a tareas de generación de SQL a partir de lenguaje natural, dado el sufijo "bird" del identificador (probablemente en referencia al benchmark BIRD de text-to-SQL) y la mención "with_evidence" en el nombre.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, un modelo de 7.000 millones de parámetros desarrollado por Alibaba Qwen, especializado en código y con una ventana de contexto de 32.768 tokens en su versión Instruct. El adaptador añade un ajuste específico sobre las capas feed-forward (FFN), según indica el identificador "ffn", lo que sugiere una estrategia de fine-tuning selectiva sobre esas capas.

La relevancia de esta ficha es limitada: el repositorio no incluye model card sustantiva (la plantilla está sin rellenar), no tiene descargas ni likes, y la licencia y los idiomas no están declarados. Se trata de un artefacto de investigación personal, no de un modelo listo para producción. Aun así, resulta útil documentarlo para quienes evalúen adaptadores de text-to-SQL sobre Qwen2.5-Coder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-Coder-7B-Instruct); adaptador LoRA con ajuste en capas FFN |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA ocupa aproximadamente 0,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; el base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) por su cuenta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only con atención causal estándar, 28 capas, dimensión oculta de 3.584 y 28 cabezas de atención (arquitectura Qwen2.5). El sufijo "ffn" del identificador sugiere que el LoRA se aplicó específicamente a las capas feed-forward (probablemente `gate_proj`, `up_proj` y `down_proj`), una estrategia de ajuste selectivo que reduce el coste de entrenamiento frente a aplicar LoRA a todas las proyecciones lineales.

El entrenamiento se realizó mediante SFT con TRL y Unsloth, según las etiquetas del repositorio (`sft`, `trl`, `unsloth`, `lora`). No se especifican hiperparámetros, número de pasos, dataset ni composición de los datos en la model card, que permanece como plantilla vacía. El nombre "bird-exp2_ffn_with_evidence" apunta a un experimento (exp2) sobre el benchmark BIRD de text-to-SQL, con inclusión de "evidencia" (evidence), que en BIRD es un campo textual de contexto que acompaña a cada pregunta para facilitar la generación de la consulta SQL correcta. No hay información sobre si se aplicó RLHF, DPO ni ninguna otra fase posterior al SFT.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Generación de consultas SQL a partir de lenguaje natural, presumiblemente el objetivo del ajuste (por el identificador "bird" y "with_evidence").
- Uso de contexto adicional ("evidence") para desambiguar esquemas de bases de datos, si el ajuste se entrenó con ese campo.
- Soporte de conversación multi-turno (el base es Instruct y el pipeline es `text-generation` con tag `conversational`).
- Tool calling y function calling: disponible en el modelo base Qwen2.5-Coder-7B-Instruct, pero no se garantiza que el adaptador lo preserve tras el SFT selectivo.
- Capacidades multilingües: no disponibles en la información del adaptador; el base soporta múltiples lenguajes de programación y lenguas naturales, pero no se documenta el efecto del ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de SQL sobre esquemas BIRD: el adaptador se habría entrenado específicamente para producir consultas SQL a partir de preguntas en lenguaje natural y el campo de evidencia del benchmark BIRD, lo que lo hace adecuado para reproducir experimentos de text-to-SQL en ese conjunto de datos.
- Investigación académica en text-to-SQL: útil como punto de partida para comparar estrategias de fine-tuning selectivo (solo FFN) frente a LoRA completo sobre Qwen2.5-Coder-7B-Instruct.
- Asistente interno de consultas a bases de datos: en un entorno controlado, podría integrarse en una herramienta que traduzca preguntas de analistas a SQL, siempre con validación humana y revisión de la consulta generada antes de ejecutarla.
- Prototipado de pipelines de análisis de datos: combinado con un ejecutor de SQL y un formateador de resultados, permitiría construir demos de "pregunta en lenguaje natural → tabla de resultados".
- Evaluación de adaptadores LoRA sobre modelos de código: sirve como caso de estudio de cómo un ajuste de bajo rango en capas FFN afecta al rendimiento en una tarea estructurada.
- Fine-tuning posterior: al ser un adaptador PEFT, puede fusionarse con el base o combinarse con otros adaptadores para experimentar con mezclas de habilidades (por ejemplo, SQL más razonamiento general).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo base en precisión completa): aproximadamente 14-16 GB en FP16/BF16 para los 7.000 millones de parámetros, más el overhead del adaptador (despreciable, ~0,1 GB).
- Cuantización en 8 bits: unos 8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M o AWQ): unos 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización 4 bits; en RTX 4090 sin cuantizar con contexto recortado.
- Opciones de despliegue: vLLM o TGI para servir el modelo fusionado (merge del adaptador con el base); llama.cpp/Ollama para versiones GGUF del base; el adaptador PEFT requiere cargarlo con `transformers` + `peft` o fusionarlo antes de exportar.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización, y no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arensing3/qwen2.5-coder-7b-bird-exp2_ffn_with_evidence | 7B (base) + LoRA | 32.768 (base) | Adaptador SFT para text-to-SQL (BIRD) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32.768 | Modelo general de código e instrucciones | Apache 2.0 (según el modelo original de Qwen) | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 7B | 16.384 | Código e instrucciones | Llama 2 Community License | Hugging Face, muy extendido |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 | Código e instrucciones | DeepSeek License (uso comercial con restricciones) | Hugging Face, extendido |

La comparación directa de rendimiento no es posible porque el adaptador no publica métricas. Frente a los modelos base, la única diferencia documentada es el ajuste SFT sobre capas FFN, cuyo efecto real sobre precisión en BIRD se desconoce.

## Limitaciones y advertencias

- La model card está vacía (plantilla sin rellenar): no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base (Qwen2.5-Coder-7B-Instruct, Apache 2.0 en su versión original) y contactar con el autor para el adaptador.
- Idiomas no declarados: se desconoce si el ajuste degrada el multilingüismo del base.
- Riesgo de alucinación en SQL: como todo modelo de generación de código, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; requiere validación contra el esquema real.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de ajuste (presumiblemente BIRD), que pueden incluir sesgos de dominio y de distribución de esquemas.
- Especialización estrecha: el ajuste "with_evidence" asume que se dispone de un campo de evidencia textual; sin él, el rendimiento puede degradarse respecto al base.
- Sin mantenimiento aparente: 0 descargas, 0 likes y sin actualizaciones documentadas; no es un artefacto con garantías de soporte.
- El adaptador no incluye pesos del modelo base: es necesario descargar `unsloth/Qwen2.5-Coder-7B-Instruct` por separado y cargarlo con PEFT 0.22.0 o compatible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/arensing3/qwen2.5-coder-7b-bird-exp2_ffn_with_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmark BIRD (text-to-SQL): https://bird-bench.github.io/
- Paper de PEFT/LoRA: https://arxiv.org/abs/2106.09685
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
