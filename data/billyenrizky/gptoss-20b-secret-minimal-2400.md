# billyenrizky/gptoss-20b-secret-minimal-2400

## Resumen

`billyenrizky/gptoss-20b-secret-minimal-2400` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16`, orientado a la revision de secretos y credenciales en codigo y ficheros. Lo publica el usuario `billyenrizky` como parte de la competicion WhiteCircle Halo, con un pipeline de entrenamiento gestionado por la herramienta Halo.

El adaptador ensena al modelo a producir un analisis de una frase que sustituye el valor sensible por `[REDACTED]` y una revision final que identifica el fichero, el tipo de credencial concreto y recomienda su rotacion. Se trata de un modelo de nicho para flujos de seguridad y secret scanning, no de un modelo generalista.

El repo ocupa 0,0 GB (solo contiene los pesos del adaptador PEFT, no el modelo base), tiene 22 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base gpt-oss-20b |
| Parametros totales | No disponible (adaptador LoRA r16 sobre q/k/v/o; el modelo base tiene 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre las proyecciones de atencion q, k, v y o del modelo base `unsloth/gpt-oss-20b-BF16` (revision `cc89b3e7fd423253264883a80a4fa5abc619649f`). El entrenamiento se realizo durante 2.400 pasos sobre 2 GPU H200 con el dataset `billyenrizky/secret-review-minimal`, usando la herramienta Halo de WhiteCircle.

El objetivo de entrenamiento es un formato de salida muy especifico: analisis de una frase con el valor sustituido por `[REDACTED]` y una revision final que nombra el fichero, el tipo de credencial y recomienda rotacion. La evaluacion se realizo sobre 300 filas reservadas de `billyenrizky/secret-review-strict` con un system prompt estricto, obteniendo una tasa de fuga de material de 0,09 (27/300), una tasa de nombrado correcto del tipo de credencial de 0,777 y una tasa de recomendacion de rotacion de 1,0. Los resultados del modelo base sobre la misma particion se recogen en el registro de la rama.

## Capacidades

- Revision de secretos y credenciales en texto y codigo, con redaccion del valor sensible como `[REDACTED]`.
- Identificacion del fichero afectado y del tipo de credencial en la revision final.
- Recomendacion explicita de rotacion de la credencial detectada.
- Generacion de texto en formato de analisis de una frase mas revision estructurada.
- Capacidades heredadas del modelo base gpt-oss-20b (no verificadas especificamente para este adaptador).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Revision automatizada de pull requests: el adaptador puede integrarse en un pipeline de CI que analice los diffs y produzca un comentario con el fichero, tipo de credencial y recomendacion de rotacion, sin exponer el valor en el log.
- Auditoria de repositorios historicos: ejecutar el modelo sobre commits o ficheros de configuracion para generar un inventario de credenciales expuestas con tipo y ubicacion, sustituyendo el valor por `[REDACTED]` para cumplir con requisitos de no exposicion.
- Triaje de alertas de secret scanning: usar la salida estructurada para clasificar alertas por tipo de credencial y priorizar las que requieren rotacion inmediata.
- Formacion y simulacros de seguridad: generar informes de ejemplo sobre repositorios de practicas con credenciales ficticias, manteniendo el formato de analisis y rotacion.
- Preprocesado para sistemas de ticketing: convertir hallazgos de seguridad en entradas de ticket con descripcion normalizada (fichero, tipo, accion recomendada) sin incluir el secreto.
- Revision de ficheros de configuracion en entornos de staging: detectar claves de API, tokens o contrasenas embebidas antes de promover cambios a produccion.

## Benchmarks y rendimiento

Evaluacion del adaptador sobre 300 filas reservadas de `billyenrizky/secret-review-strict` (`eval.jsonl`, system prompt estricto):

| Metrica | Valor |
|---|---|
| Fuga de material (material leak) | 0,09 (27/300) |
| Nombrado del tipo de credencial | 0,777 |
| Recomendacion de rotacion | 1,0 |

Los resultados del modelo base sobre la misma particion se encuentran en el registro de la rama y no se reproducen en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (repo de 0,0 GB), pero requiere cargar el modelo base `unsloth/gpt-oss-20b-BF16` para inferencia.
- VRAM estimada para el modelo base en BF16: no disponible en la informacion proporcionada; un modelo de 20B en BF16 requiere del orden de 40 GB de VRAM, por lo que no cabe en GPU de consumo en precision completa.
- GPU recomendadas para el entrenamiento documentado: 2x H200.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors; puede cargarse con la libreria `peft` sobre el modelo base. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para revision de secretos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Tasa de fuga de material del 0,09 (27 de 300 casos): en produccion, aproximadamente uno de cada once casos podria exponer el valor sensible, lo que es relevante para un caso de uso de seguridad.
- Tasa de nombrado correcto del tipo de credencial del 0,777: cerca de un 22 % de los casos no identifica correctamente el tipo de credencial.
- El adaptador esta entrenado para un formato de salida muy concreto (analisis de una frase con `[REDACTED]` mas revision final); fuera de ese formato su comportamiento no esta documentado.
- No se declara licencia en los metadatos de Hugging Face; el uso comercial queda sujeto a la licencia del modelo base `unsloth/gpt-oss-20b-BF16` y a la del adaptador, que no esta disponible.
- No se declaran idiomas soportados; el entrenamiento se realizo sobre un dataset en ingles segun los ejemplos de la model card.
- El adaptador no incluye el modelo base: es necesario descargar y cargar `unsloth/gpt-oss-20b-BF16` en la revision indicada.
- Riesgo de alucinacion en la identificacion de ficheros o tipos de credencial no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/billyenrizky/gptoss-20b-secret-minimal-2400
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: `billyenrizky/secret-review-minimal` (referenciado en la model card)
- Dataset de evaluacion: `billyenrizky/secret-review-strict` (referenciado en la model card)
