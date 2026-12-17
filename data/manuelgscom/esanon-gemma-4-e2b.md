# manuelgscom/esanon-gemma-4-e2b

## Resumen

`esanon-gemma-4-e2b` es un modelo especializado en deteccion y anonimizacion de datos personales (PII) en textos en castellano, desarrollado por el usuario `manuelgscom` como parte de la coleccion esanon. Se construye como un fine-tuning con LoRA de `google/gemma-4-E2B-it`, un modelo base de arquitectura Gemma 4 con 5.100 millones de parametros totales y 2.300 millones efectivos, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en hardware modesto.

El modelo resuelve un problema concreto de cumplimiento normativo: detectar y localizar 18 tipos distintos de datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, correos, tarjetas, contrasenas, IP, matricula, NSS, pasaporte, fecha de nacimiento, codigo postal, usuario e ID nacional) para poder redactarlos antes de almacenar, compartir o enviar texto a servicios en la nube. Su relevancia actual radica en que ofrece una alternativa afinada y ligera frente a detectores genericos, con resultados declarados de F1 estricto de 0,998 en datos sinteticos, 0,995 en textos generados por otro LLM y 0,930 en el corpus clinico MEDDOCAN.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors (adaptador PEFT) y GGUF (3,4 GB en Q4_K_M), y soporta castellano e ingles. La inferencia se realiza mediante llama.cpp con una latencia declarada de 458 ms por texto en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, fine-tuning con LoRA) |
| Parametros totales | 5.100 millones (3,4 GB en Q4_K_M) |
| Parametros activos | 2.300 millones efectivos (arquitectura de parametros efectivos) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | GGUF Q4_K_M; safetensors (adaptador PEFT) |
| Idiomas soportados | Castellano (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF |
| Modelo base | google/gemma-4-E2B-it |
| Libreria | PEFT |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 con 5.100 millones de parametros totales y 2.300 millones efectivos, disenado para tareas de generacion de texto con soporte conversacional. Sobre esta base se aplico un fine-tuning supervisado con LoRA (Low-Rank Adaptation) para especializarlo en una unica tarea: la deteccion y localizacion de entidades de datos personales en castellano.

El entrenamiento se realizo con un system prompt fijo que instruye al modelo a devolver en JSON los datos personales del texto copiados exactamente como aparecen, especificando los 18 tipos objetivo: CIF, CODIGO_POSTAL, CONTRASENA, DIRECCION, DNI, EMAIL, FECHA_NACIMIENTO, IBAN, ID_NACIONAL, IP, MATRICULA, NIE, NSS, PASAPORTE, PERSONA, TARJETA, TELEFONO y USUARIO. El modelo se evalua con `temperature` 0 y razonamiento desactivado (`--reasoning-budget 0` en llama-server y `enable_thinking: false` en la peticion), lo que indica que el autor ha calibrado la inferencia para obtener salidas deterministas y estructuradas. No se han publicado datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de datos personales en castellano: identifica 18 tipos de entidades (PERSONA, DNI, NIE, CIF, IBAN, TELEFONO, EMAIL, DIRECCION, TARJETA, CONTRASENA, IP, MATRICULA, NSS, PASAPORTE, FECHA_NACIMIENTO, CODIGO_POSTAL, USUARIO, ID_NACIONAL).
- Localizacion de entidades: devuelve posiciones (inicio y fin) de cada fragmento detectado, no solo la etiqueta.
- Generacion de JSON estructurado: la salida sigue el formato solicitado en el system prompt, lo que facilita el parseo programatico.
- Anonimizacion: el script `esanon.py` incluido en el repositorio permite redactar el texto sustituyendo cada entidad por una etiqueta entre corchetes (por ejemplo, `[PERSONA]`, `[DNI]`).
- Soporte multilingue limitado: castellano e ingles, con especializacion clara en castellano de Espana y America.
- Compatibilidad con llama.cpp: el modelo se ejecuta mediante llama-server con el formato GGUF.
- Sin falsas alarmas declaradas: el autor reporta cero falsos positivos en 307 textos sin datos personales.
- Modo conversacional: heredado del modelo base, con soporte de chat completions.

## Casos de uso

- Redaccion previa a almacenamiento: antes de guardar textos de clientes en una base de datos o un log, el modelo localiza los 18 tipos de datos personales y permite sustituirlos por etiquetas, reduciendo la exposicion a incumplimientos del RGPD.
- Anonimizacion antes de enviar a un LLM en la nube: el modelo actua como paso previo en un pipeline que elimina nombres, DNI, IBAN, telefonos y direcciones antes de que el texto llegue a una API externa, manteniendo la utilidad del texto para tareas posteriores.
- Cumplimiento normativo en atencion al cliente: los mensajes de usuarios que contienen datos personales se procesan con el modelo para redactar la informacion sensible antes de archivarlos o reenviarlos a otros departamentos.
- Procesamiento de documentos clinicos: con un F1 de 0,930 en MEDDOCAN, el modelo es adecuado para anonimizar informes medicos en castellano antes de compartirlos con investigadores o usarlos en entrenamiento de modelos.
- Enmascaramiento en pipelines de datos: integrado en un ETL, el modelo detecta y redacta PII en lotes de textos antes de que se incorporen a un data lake o a un conjunto de entrenamiento.
- Generacion de conjuntos de datos sinteticos anonimizados: al redactar los datos personales de textos reales, el modelo permite reutilizar corpus para investigacion sin exponer informacion identificable.
- Auditoria de fugas de datos: el modelo puede ejecutarse sobre logs y documentos para localizar y reportar la presencia de PII, sirviendo como herramienta de diagnostico en revisiones de seguridad.
- Moderacion de contenido en foros y comentarios: deteccion de datos personales publicados por usuarios (telefonos, correos, direcciones) para aplicar politicas de privacidad de forma automatica.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card, evaluados sobre el dataset `esanon-bench` con F1 estricto en textos en castellano y 18 tipos de entidad:

| Dataset | Metrica | Valor |
|---|---|---|
| esanon-bench (parte A, sintetico) | F1 estricto | 0,9980 |
| esanon-bench (parte B, escrito por otro LLM) | F1 estricto | 0,9949 |
| esanon-bench (parte C, MEDDOCAN) | F1 estricto | 0,9297 |
| Textos sin datos personales (307 textos) | Falsas alarmas | 0 |
| Tiempo por texto (GPU) | Latencia | 458 ms |

El autor compara estos resultados con detectores existentes en la parte B del benchmark: GLiNER2-PII obtiene 0,746 y un Qwen3.5-9B sin fine-tuning con prompt largo obtiene 0,898, frente al 0,995 de `esanon-gemma-4-e2b`. Estos datos son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en cuantizacion Q4_K_M (tamano del GGUF), con margen adicional para el contexto de 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores. En GPUs de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server, build `b1b770d` o posterior), con soporte de `--reasoning-budget 0` y `-ngl 99` para descargar todas las capas en GPU. El script `esanon.py` utiliza unicamente la biblioteca estandar de Python y se comunica con el servidor mediante `/v1/chat/completions`.
- Latencia y throughput estimados: 458 ms por texto en GPU segun el autor; no se han publicado datos de throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B (esanon-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-gemma-4-e2b | 5,1B (2,3B efectivos) | 8.192 | 0,995 | Apache 2.0 | Hugging Face (GGUF y PEFT) |
| GLiNER2-PII | No disponible | No disponible | 0,746 | No disponible | No disponible |
| Qwen3.5-9B (sin fine-tuning, prompt largo) | 9B | No disponible | 0,898 | No disponible | No disponible |

La comparativa se limita a los datos reportados por el autor en la model card. No se dispone de informacion sobre otros modelos de la coleccion esanon en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El modelo esta especializado en castellano de Espana y America; su rendimiento en otros idiomas o variantes del castellano no esta documentado.
- La deteccion se limita a los 18 tipos de entidad definidos en el system prompt; datos personales de otras categorias no seran detectados.
- El modelo requiere un system prompt fijo y `temperature` 0 para funcionar correctamente; desviarse de esta configuracion puede degradar la calidad de la salida.
- El razonamiento debe desactivarse (`--reasoning-budget 0`, `enable_thinking: false`); no se documenta el comportamiento con el razonamiento activado.
- Riesgo de alucinacion: como modelo generativo, puede producir entidades inexistentes o mal localizadas en textos ambiguos, aunque el autor reporta cero falsas alarmas en 307 textos sin datos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-E2B-it` puede tener condiciones adicionales que el usuario debe verificar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones en dominios distintos de los tres conjuntos de esanon-bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de evaluacion: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo en video: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b/resolve/main/assets/demo.mp4
- Grafica de precision frente a velocidad: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b/resolve/main/assets/accuracy-vs-speed.png
