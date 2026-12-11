# billyenrizky/gptoss-20b-secret-minimal-2400

## Resumen

El modelo `billyenrizky/gptoss-20b-secret-minimal-2400` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16`, una versión en precisión BF16 del modelo gpt-oss-20b de OpenAI. Lo desarrolla el usuario billyenrizky y está especializado en una tarea muy concreta: la revisión de secretos en código y ficheros, es decir, detectar credenciales expuestas y generar un análisis que las mencione solo como `[REDACTED]`, además de recomendar su rotación.

El adaptador se entrena durante 2.400 pasos sobre el conjunto de datos `billyenrizky/secret-review-minimal` en 2 GPU H200, y se evalúa sobre 300 filas reservadas de `billyenrizky/secret-review-strict`. La relevancia de este modelo es acotada: no es un modelo generalista, sino un experimento de ajuste fino orientado a seguridad, con métricas declaradas de fuga de material sensible, identificación del tipo de credencial y consejo de rotación.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas soportados. La información disponible sobre arquitectura, contexto y cuantización del modelo base no se detalla en la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer gpt-oss-20b (modelo base) |
| Parametros totales | no disponible (adaptador LoRA; el base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las proyecciones de atención q, k, v y o del modelo base `unsloth/gpt-oss-20b-BF16` (revisión `cc89b3e7fd423253264883a80a4fa5abc619649f`). El entrenamiento se realizó durante 2.400 pasos sobre 2 GPU H200 usando el conjunto `billyenrizky/secret-review-minimal`, con una configuración de SFT recogida en `competition/companion/secret_review/gptoss-20b-sft-minimal-2400.yaml`.

La tarea objetivo es acotada: el modelo debe escribir un análisis de una frase que nombre el valor del secreto únicamente como `[REDACTED]`, y una revisión final que identifique el fichero, el tipo concreto de credencial y recomiende su rotación. La evaluación se hizo sobre las 300 filas reservadas de `billyenrizky/secret-review-strict` con un system prompt estricto, comparando contra el modelo base en la misma porción.

## Capacidades

- Revisión de secretos: detección de credenciales expuestas en ficheros y generación de un análisis que redacta el valor como `[REDACTED]`.
- Identificación del tipo de credencial (clave de API, token, contraseña, etc.) en la revisión final.
- Recomendación de rotación de la credencial detectada.
- Generación de texto y razonamiento heredados del modelo base gpt-oss-20b.
- Soporte de tool calling y function calling: heredado del base, no verificado en el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el base gpt-oss dispone de etiquetas think, pero no se confirma su comportamiento tras el ajuste.

## Casos de uso

- Revisión automatizada de pull requests: el adaptador puede analizar diffs en busca de credenciales y emitir un comentario con el tipo de secreto y la recomendación de rotación, sin exponer el valor en el propio comentario.
- Escaneo de repositorios en CI/CD: integrado como paso previo al merge, detecta secretos en ficheros de configuración y genera un informe con la referencia `[REDACTED]` y la acción recomendada.
- Auditoría de ficheros de configuración: revisa ficheros `.env`, YAML o JSON y produce una frase de análisis por hallazgo, útil para triaje manual posterior.
- Formación y concienciación en seguridad: genera ejemplos de revisión que muestran cómo redactar hallazgos sin filtrar el valor sensible.
- Preprocesado para pipelines de gestión de secretos: clasifica hallazgos por tipo de credencial antes de enviarlos a un sistema de rotación automatizada.
- Evaluación comparativa de políticas de redacción: sirve como referencia para medir la tasa de fuga de material sensible en distintas configuraciones de system prompt.

## Benchmarks y rendimiento

Evaluación sobre las 300 filas reservadas de `billyenrizky/secret-review-strict` (`eval.jsonl`, system prompt estricto):

| Metrica | Resultado |
|---|---|
| Fuga de material sensible (material leak) | 0,09 (27/300) |
| Identificación del tipo de credencial | 0,777 |
| Recomendación de rotación | 1,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base gpt-oss-20b en BF16 requiere del orden de decenas de GB, pero no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU H200; para inferencia no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para revisión de secretos sobre gpt-oss-20b).

## Limitaciones y advertencias

- Tasa de fuga de material sensible del 9 % (27 de 300) en la evaluación declarada: no es un sistema con garantía de redacción total.
- Identificación del tipo de credencial limitada al 77,7 %: puede clasificar mal el tipo de secreto.
- Especialización estrecha: el adaptador está entrenado para una única tarea y no debe usarse como modelo generalista.
- Sin licencia declarada: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sin idiomas declarados: el comportamiento multilingüe no está verificado.
- Riesgo de alucinación heredado del modelo base, no evaluado en la model card.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de reproducibilidad.
- El tamaño del repo es 0,0 GB, lo que puede indicar que los pesos no están completamente subidos o que la información está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/billyenrizky/gptoss-20b-secret-minimal-2400
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Conjunto de entrenamiento: https://huggingface.co/datasets/billyenrizky/secret-review-minimal
- Conjunto de evaluación: https://huggingface.co/datasets/billyenrizky/secret-review-strict
