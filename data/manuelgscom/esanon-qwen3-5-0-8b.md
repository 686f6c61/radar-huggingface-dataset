# manuelgscom/esanon-qwen3.5-0.8b

## Resumen

`esanon-qwen3.5-0.8b` es un modelo de deteccion de datos personales (PII) en textos en castellano, desarrollado por el usuario de Hugging Face `manuelgscom` como parte de la coleccion esanon. Se trata de un ajuste completo (full fine-tune) del modelo base Qwen/Qwen3.5-0.8B, orientado a una unica tarea: identificar y localizar 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, correos, tarjetas, IP, matricula, NSS, pasaporte, fecha de nacimiento, codigo postal, usuario, contrasena e identificador nacional) para poder anonimizarlos antes de almacenar, compartir o enviar el texto a un LLM en la nube.

El modelo responde con las posiciones exactas de cada entidad detectada, lo que permite construir pipelines de redaccion deterministas. Es relevante en el contexto del RGPD y de los flujos de trabajo con LLM en produccion, donde el preprocesado de PII es un requisito legal y de seguridad. Con 0,8B de parametros y un peso de 535 MB en cuantizacion Q4_K_M, esta disenado para ejecutarse en CPU o GPU consumer con baja latencia (239 ms por texto en GPU, 1.575 ms en CPU segun el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en el repo); safetensors en el repo base |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se ha afinado mediante ajuste completo (full fine-tune) sobre datos especificos de deteccion de PII en castellano. La tarea se formula como generacion de JSON con las entidades detectadas y sus posiciones, usando un system prompt fijo que enumera los 18 tipos de datos personales. El autor indica que los siete modelos de la coleccion esanon se entrenaron con los mismos datos y se evaluaron con el mismo examen (esanon-bench).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que el modelo se entrena con razonamiento desactivado (`--reasoning-budget 0` en llama.cpp y `enable_thinking: false`), lo que sugiere que el modelo base Qwen3.5 incorpora etiquetas think y que el fine-tune se ha realizado con esa modalidad apagada para reducir latencia. El script de inferencia `esanon.py` usa solo la biblioteca estandar de Python y envia una peticion de chat por texto a `/v1/chat/completions` con temperatura 0.

## Capacidades

- Deteccion de datos personales en textos en castellano de Espana y America: 18 tipos (CIF, CODIGO_POSTAL, CONTRASENA, DIRECCION, DNI, EMAIL, FECHA_NACIMIENTO, IBAN, ID_NACIONAL, IP, MATRICULA, NIE, NSS, PASAPORTE, PERSONA, TARJETA, TELEFONO, USUARIO).
- Salida estructurada en JSON con posiciones (start/end) y tipo de cada entidad.
- Redaccion (reemplazo por etiquetas tipo `[PERSONA]`, `[DNI]`, etc.) mediante el script `esanon.py`.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se usa con razonamiento desactivado.
- Capacidades multilingues: es y en declarados, aunque la tarea de PII esta orientada al castellano.
- Modo thinking: el modelo base lo soporta, pero el fine-tune se evalua con reasoning off.
- Vision: el tag `image-text-to-text` aparece en los tags del repo, pero no hay informacion sobre capacidades de vision en la model card.

## Casos de uso

- Anonimizacion previa a envio a LLM en la nube: el modelo detecta y localiza PII en el texto del usuario antes de reenviarlo a un proveedor externo, cumpliendo con requisitos del RGPD y evitando fugas de datos personales.
- Cumplimiento normativo en atencion al cliente: integrado en un pipeline de chat, redacta nombres, DNI, IBAN y telefonos de las conversaciones antes de almacenarlas en logs o bases de datos.
- Preprocesado de historiales clinicos: la parte C de esanon-bench usa MEDDOCAN, un corpus de textos medicos en castellano, por lo que el modelo es adecuado para redactar datos de pacientes en documentacion sanitaria.
- Enmascarado en correos y documentos corporativos: el script `esanon.py` permite procesar lotes de textos y devolver versiones redactadas con etiquetas, util para archivos y sistemas de gestion documental.
- Generacion de datasets sinteticos anonimizados: al detectar entidades con posiciones exactas, se pueden sustituir por valores ficticios manteniendo la estructura del texto, util para compartir datos de investigacion.
- Filtrado en pipelines de datos de entrenamiento: antes de usar textos de usuarios para fine-tuning, el modelo permite eliminar PII de forma automatica con latencia baja (239 ms en GPU).
- Deteccion en formularios y tickets de soporte: extraccion de entidades para validacion o enrutado, con la ventaja de que el modelo devuelve posiciones exactas en el texto original.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Personal data detection | esanon-bench part A (synthetic) | Strict F1, textos en castellano, 18 tipos | 0,9647 |
| Personal data detection | esanon-bench part B (escrito por otro LLM) | Strict F1, textos en castellano, 18 tipos | 0,9541 |
| Personal data detection | esanon-bench part C (MEDDOCAN) | Strict F1, textos en castellano, 18 tipos | 0,8979 |

El autor indica ademas que el modelo no produce falsas alarmas en 307 textos sin datos personales, con un tiempo por texto de 239 ms en GPU y 1.575 ms en CPU. En la parte B, el autor compara con GLiNER2-PII (0,746) y con un Qwen3.5-9B sin fine-tune con prompt largo (0,898). Estos datos comparativos provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: el peso en Q4_K_M es de 535 MB; en safetensors el repo ocupa 2,3 GB. La inferencia en Q4_K_M cabe en menos de 1 GB de VRAM, mas el overhead de contexto (el ejemplo usa `-c 8192`).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien en CPU.
- Opciones de despliegue: llama.cpp (build `b1b770d` o posterior), `llama-server` con `-hf manuelgscom/esanon-qwen3.5-0.8b:Q4_K_M -ngl 99 -c 8192 --reasoning-budget 0`; transformers con safetensors; el script `esanon.py` usa solo la biblioteca estandar de Python y llama a `/v1/chat/completions`.
- Latencia y throughput: 239 ms por texto en GPU y 1.575 ms en CPU segun el autor (no se especifica el hardware exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B (esanon-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-qwen3.5-0.8b | 0,8B | no disponible | 0,954 | Apache 2.0 | Hugging Face, GGUF |
| GLiNER2-PII | no disponible | no disponible | 0,746 | no disponible | no disponible |
| Qwen3.5-9B (sin fine-tune, prompt largo) | 9B | no disponible | 0,898 | no disponible | Hugging Face |

Los datos de GLiNER2-PII y Qwen3.5-9B provienen de la comparativa del autor en la model card y no se han verificado de forma independiente. No se dispone de informacion sobre otros modelos comparables de la misma categoria (deteccion de PII en castellano) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre datos sinteticos y MEDDOCAN, puede tener sesgos hacia el dominio clinico y hacia el castellano de Espana.
- Riesgo de alucinacion: el modelo puede generar entidades inexistentes o posiciones incorrectas; el autor no reporta tasas de falsos positivos mas alla de los 307 textos sin datos personales.
- Limitaciones de contexto o idioma: la tarea esta orientada al castellano; el soporte de ingles esta declarado pero no se ha evaluado en la model card. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados; las descargas y likes son 0 en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-17) y no tiene validacion independiente. El script `esanon.py` envia una peticion por texto, lo que puede limitar el throughput en lotes grandes. El modelo se evalua con razonamiento desactivado; activarlo puede cambiar el comportamiento y la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Dataset esanon-bench: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo (video): https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b/resolve/main/assets/demo.mp4
- Grafico de rendimiento: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b/resolve/main/assets/accuracy-vs-speed.png
