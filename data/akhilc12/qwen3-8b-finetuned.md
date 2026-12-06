# Akhilc12/Qwen3-8B-Finetuned

## Resumen

Qwen3-8B-Finetuned es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B desarrollado por Akhilc12, especializado en la inyeccion controlada de vulnerabilidades de seguridad en codigo Python. El modelo actua como un "Coder" LLM que recibe una instruccion especifica y un fragmento de codigo original, y devuelve el codigo modificado con la vulnerabilidad solicitada inyectada (por ejemplo, inyeccion de comandos OS, patrones inseguros en llamadas a subprocess, etc.).

El modelo forma parte de la investigacion VAITP (Vulnerability Injection and Automated Testing Pipeline) y esta pensado como herramienta para evaluacion de herramientas SAST/DAST y generacion de datos de entrenamiento para modelos conscientes de seguridad. No es un modelo de proposito general: su funcion es generar codigo vulnerable de forma controlada y reproducible en entornos de investigacion.

Con 8.190.735.360 parametros y un tamano de repositorio de 16,4 GB en safetensors, hereda la arquitectura transformer densa de Qwen3-8B (sin mezcla de expertos) y su ventana de contexto nativa. La licencia es MIT y el unico idioma declarado es el ingles. El ajuste se realizo sobre un dataset de 1.406 ejemplos derivados del corpus DeVAITP, con una sola epoca y un learning rate de 2e-5, en una GPU L4 de Google Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. El ajuste fino no modifica la arquitectura base; unicamente actualiza los pesos mediante entrenamiento supervisado (SFT) con Hugging Face TRL. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal adicionales.

El entrenamiento se realizo sobre 1.406 ejemplos del corpus DeVAITP, cada uno compuesto por una terna (instruction, original_code, vulnerable_code). Las instrucciones se generaron mediante meta-prompting usando meta-llama/Meta-Llama-3.1-8B-Instruct como modelo "Planner". Los hiperparametros clave fueron: learning rate 2e-5, 1 epoca, batch size 1, framework TRL y hardware Google Colab con GPU L4. El modelo espera un formato de prompt especifico denominado `FINETUNED_STYLE` en el paper: `{instruction} _BREAK_ {original_code}`.

## Capacidades

- Generacion de codigo Python modificado con vulnerabilidades inyectadas de forma controlada.
- Seguimiento de instrucciones estructuradas en el formato `{instruction} _BREAK_ {original_code}`.
- Inyeccion de patrones de vulnerabilidad especificos descritos en la instruccion (por ejemplo, inyeccion de comandos OS con `shell=True`).
- Generacion de datos etiquetados para entrenamiento de modelos y herramientas de seguridad.
- Soporte de conversacion y generacion de texto generica heredada del modelo base (no es su especialidad).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de herramientas SAST/DAST: generar variantes vulnerables de funciones Python para comprobar si un analizador estatico detecta el patron inyectado y medir su tasa de deteccion.
- Generacion de datasets de entrenamiento para modelos security-aware: producir pares (codigo seguro, codigo vulnerable) etiquetados por tipo de vulnerabilidad para entrenar clasificadores o linters.
- Pruebas de regresion en pipelines de seguridad: inyectar vulnerabilidades conocidas en un codigo base de prueba y verificar que las reglas del analizador las capturan en CI/CD.
- Investigacion academica en seguridad de software: reproducir experimentos sobre inyeccion automatica de vulnerabilidades dentro de un sandbox, con trazabilidad de la instruccion usada.
- Formacion y concienciacion: crear ejemplos didacticos de codigo vulnerable (por ejemplo, inyeccion de comandos) para talleres de seguridad, siempre en entornos aislados.
- Benchmarking de modelos de deteccion de vulnerabilidades: usar el modelo como generador adversarial controlado para medir la robustez de detectores basados en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la seccion de evaluacion esta "coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 18-22 GB en la practica).
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 4,5-5,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits (por ejemplo, RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), y en principio vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Finetuned (este) | 8,19 B | no disponible | Inyeccion de vulnerabilidades Python | MIT | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | Proposito general, codigo, razonamiento | Apache 2.0 (segun modelo base) | Hugging Face |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03 B | 128 K (segun model card de Llama 3.1) | Proposito general, instrucciones | Llama 3.1 Community License | Hugging Face |

La comparativa de rendimiento no esta disponible: el autor no ha publicado evaluacion. El modelo base Qwen3-8B y Llama 3.1 8B Instruct son alternativas de proposito general; este ajuste es especifico para inyeccion de vulnerabilidades y no sustituye a un modelo generalista.

## Limitaciones y advertencias

- Uso restringido a investigacion etica en seguridad; el autor prohibe explicitamente generar codigo malicioso para ataques reales o modificar codigo en produccion.
- Riesgo de alucinacion: puede generar codigo vulnerable que no corresponde exactamente a la instruccion o que introduce patrones adicionales no solicitados.
- El codigo generado debe revisarse manualmente antes de cualquier uso.
- Requiere el formato de prompt exacto `{instruction} _BREAK_ {original_code}`; fuera de ese formato el rendimiento puede degradarse.
- Entrenado unicamente con 1.406 ejemplos y 1 epoca: riesgo de sobreajuste y baja generalizacion a tipos de vulnerabilidad no presentes en el corpus DeVAITP.
- Idioma limitado al ingles; no se documenta soporte de castellano.
- Licencia MIT permite uso comercial, pero el uso malicioso queda fuera del alcance etico declarado por el autor y puede tener implicaciones legales.
- No hay evaluacion publicada, por lo que no se puede cuantificar su fiabilidad.
- La model card contiene enlaces "coming soon" y una referencia a `FBogaerts/Qwen3-8B` en el ejemplo de codigo, lo que sugiere posibles inconsistencias en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akhilc12/Qwen3-8B-Finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub del framework VAITP: no disponible (indicado como "coming soon" en la model card)
- Paper asociado: no disponible (indicado como "coming soon" en la model card)
- Modelo Planner usado: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Framework de entrenamiento: https://github.com/huggingface/trl
