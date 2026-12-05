# charcot-ai/charcot-27b

## Resumen

Charcot 27B es un modelo multimodal de tipo image-text-to-text desarrollado por Charcot AI, obtenido mediante un ajuste fino supervisado (LoRA SFT) sobre el modelo base Qwen3.8-27B. Está especializado en tareas administrativas del ámbito sanitario: gestión de reclamaciones (claims), codificación clínica (ICD-10-CM y similares) y conversión de documentos a recursos FHIR R5. El modelo se distribuye con licencia Apache-2.0 y pesos en safetensors dentro de la librería transformers.

El modelo cuenta con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones) y una ventana de contexto de 131.072 tokens, según el ejemplo de despliegue con vLLM incluido en la model card. Su entrenamiento se realizó exclusivamente sobre datos sintéticos generados con los generadores públicos del conjunto Charcot Gym, sin emplear datos privados ni tareas reservadas.

La relevancia del modelo radica en su enfoque de evaluación reproducible: el autor publica el conjunto de datos de entrenamiento (gym-sft), el benchmark (gym) y las puntuaciones por familia de tareas, con intervalos de confianza bootstrap. En tareas privadas no vistas durante el entrenamiento, la puntuación media asciende de 0,505 en el modelo base a 0,727 en Charcot 27B, lo que supone una mejora sustancial en el dominio sanitario administrativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 111,1 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Datasets de entrenamiento | charcot-ai/gym-sft |
| Benchmark | charcot-ai/gym |

## Arquitectura y entrenamiento

Charcot 27B parte de Qwen3.8-27B, un transformer multimodal con torre de visión, y conserva intacta dicha torre: la model card indica explícitamente que la entrada es texto y la salida es texto y llamadas a herramientas, con la torre de visión sin cambios respecto al modelo base. El ajuste se realizó mediante LoRA SFT de rango 32 aplicado únicamente sobre la respuesta, con posterior fusión en pesos FP32.

El conjunto de entrenamiento consta de 801 episodios sintéticos de texto: 153 tareas del split público y 648 generadas con los generadores públicos (8 semillas publicadas). No se empleó ninguna tarea ni semilla privada durante el entrenamiento. La evaluación se realizó sobre tareas held-out con semillas nuevas que no comparten semilla, contenido ni estado inicial con las de entrenamiento o con las tareas privadas. Los intervalos de confianza se calcularon mediante bootstrap pareado al 95 % sobre las tareas para el split público, y bootstrap no pareado (más conservador) para el split privado.

## Capacidades

- Generación de texto especializada en administración sanitaria: reclamaciones, codificación clínica y conversión de documentos a FHIR R5.
- Salida de llamadas a herramientas (tool calls) además de texto, lo que permite integrarlo en flujos con function calling.
- Codificación clínica: responde a consultas como la selección de códigos ICD-10-CM para diagnósticos concretos.
- Conversión documento → FHIR R5: transformación de documentos clínicos en recursos FHIR.
- Gestión de reclamaciones (claims) en el ámbito administrativo sanitario.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la torre de visión no fue ajustada.
- Capacidad multilingüe limitada: la model card declara únicamente inglés (`en`); no se documentan otros idiomas.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Codificación clínica asistida: dado un diagnóstico o una nota clínica, el modelo propone el código ICD-10-CM correspondiente; es adecuado porque fue ajustado específicamente sobre episodios de codificación clínica y mejora al base de 0,42 a 0,69 en esa familia del split privado.
- Conversión de documentos a FHIR R5: transformar informes y documentos clínicos en recursos FHIR estructurados; la familia document → FHIR alcanza 0,78 en el split privado frente a 0,73 del base.
- Gestión de reclamaciones sanitarias: interpretar y procesar reclamaciones administrativas, con una mejora de 0,37 a 0,71 en la familia Claims del split privado.
- Automatización de flujos administrativos en aseguradoras y proveedores sanitarios: integración mediante API compatible con OpenAI (vLLM) para procesar lotes de documentos con contexto de hasta 131.072 tokens.
- Evaluación y benchmarking de pipelines clínicos: el modelo sirve como referencia reproducible usando el harness `charcot-gym eval` sobre el split público, con `summary.json` de puntuaciones por familia.
- Asistencia a equipos de datos sanitarios en la generación de datos sintéticos etiquetados: el modelo puede emplearse para preetiquetar episodios que luego se revisan, dado que fue entrenado sobre el mismo tipo de datos sintéticos.
- Integración en agentes con tool calling: el modelo emite llamadas a herramientas, lo que permite conectarlo a sistemas de codificación, validación FHIR o motores de reglas administrativas.

## Benchmarks y rendimiento

Puntuación media de 0 a 1, 3 intentos por tarea.

| Evaluacion | Tareas | Qwen3.8-27B | Charcot 27B |
|---|---:|---:|---:|
| Split privado | 162 | 0,51 | 0,73 |
| Public held-out | 144 | 0,37 | 0,54 |

Split privado por familia:

| Familia | Qwen3.8-27B | Charcot 27B | Cambio |
|---|---:|---:|---:|
| Claims | 0,37 | 0,71 | mejora |
| Clinical coding | 0,42 | 0,69 | mejora |
| Document → FHIR | 0,73 | 0,78 | sin diferencia significativa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,8 mil millones de parámetros en bfloat16 se requieren aproximadamente 55,6 GB solo para pesos, más memoria para caché KV y overhead.
- GPU recomendadas: no especificadas en la model card; por tamaño, se requiere al menos una GPU con 80 GB (A100, H100) para bfloat16 sin cuantizar.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva (4 bits) podría aproximarse a 14-16 GB de pesos, pero el autor no documenta cuantizaciones ni despliegue en consumer GPU.
- Opciones de despliegue: vLLM con API compatible con OpenAI (`vllm serve charcot-ai/charcot-27b --dtype bfloat16 --max-model-len 131072`); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charcot 27B | 27,8B | 131.072 | Administración sanitaria, FHIR, codificación clínica | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | Propósito general, multimodal | no disponible | Hugging Face |
| charcot-ai/crs-4b | 4B | no disponible | Uso de herramientas clínicas sobre Charcot Gym | no disponible | Hugging Face |

El modelo base Qwen3.8-27B sirve como referencia directa: Charcot 27B mejora sus puntuaciones en el dominio sanitario (0,51 → 0,73 en el split privado) manteniendo la misma arquitectura. El modelo crs-4b, del mismo autor, es una alternativa de menor tamaño (4B) orientada al uso de herramientas clínicas, aunque no se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Rendimiento inferior en codificación clínica difícil (Hard clinical coding): Δ −0,149 [−0,25, −0,05] en el split público held-out y −0,174 [−0,34, −0,01] en el split privado.
- Solo texto en la práctica: la torre de visión no fue ajustada y permanece idéntica al modelo base.
- Entrenado y evaluado exclusivamente con datos sintéticos: no apto para uso clínico.
- Las tareas privadas no se publican; solo se difunden puntuaciones agregadas, lo que limita la verificación independiente.
- Idiomas: solo se declara inglés; no se documenta soporte de castellano ni de otros idiomas.
- Licencia Apache-2.0 para el modelo, pero el modelo base Qwen3.8-27B conserva su propia licencia, que debe revisarse para uso comercial.
- Riesgo de alucinación en códigos clínicos y recursos FHIR: no se documentan mecanismos de verificación ni tasas de error específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charcot-ai/charcot-27b
- Dataset de tareas: https://huggingface.co/datasets/charcot-ai/gym
- Dataset de entrenamiento: https://huggingface.co/datasets/charcot-ai/gym-sft
- Repositorio del benchmark: https://github.com/Charcot-AI/gym
- Modelo clínico de 4B: https://huggingface.co/charcot-ai/crs-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
