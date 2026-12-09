# IAmGodIAm/recon06-manifest-packaging-lora-rebase

## Resumen

Recon #06 Manifest Packaging es un adaptador LoRA de post-entrenamiento (SFT) construido sobre el modelo base Qwen/Qwen3-4B-Base. Lo desarrolla el usuario IAmGodIAm y su proposito es muy concreto: actuar como automatizador de empaquetado de manifiestos de envio. Dado un directorio de ejecucion en formato texto (JSON de puntuaciones, hashes SHA de ficheros de datos, ficheros de adaptador, log de entrenamiento y un borrador de manifiesto), el modelo devuelve el manifiesto de envio completado con sus 35 campos exactos, la lista de discrepancias detectadas y un veredicto PASS/FAIL.

Se trata de la version re-base v2 sobre licencia Apache 2.0, que sustituye al original entrenado sobre Qwen2.5-3B-Instruct (repo separado). El adaptador pesa 264.309.400 bytes en safetensors y se entreno con LoRA de rango 64 y alpha 128 durante 87 pasos de SFT, alcanzando una train_loss de 0,02837. Es un modelo de nicho, orientado a validacion y auditoria de artefactos de envio, no a proposito general.

La relevancia practica esta en su tarea: verificar de forma automatica la coherencia de hashes, recuentos, campos faltantes y cabeceras obsoletas en un paquete de envio, con un guardrail explicito de cero veredictos PASS falsos en filas con hash incorrecto. El modelo base subyacente es un transformer denso de 4.000 millones de parametros de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Base |
| Parametros totales | ~4.000 M en el modelo base; adaptador de 264.309.400 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite las de Qwen3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de tipo CAUSAL_LM con rango 64, lora_alpha 128 y dropout 0,05, aplicado sobre Qwen/Qwen3-4B-Base en la revision `906bfd4b4dc7f14ee4320094d8b41684abff8539`. El entrenamiento consistio en 87 pasos de SFT (checkpoint 87 de la rework v2) hasta una train_loss de 0,02837. El dataset de SFT es sintetico y generado por plantillas: 480 filas de entrenamiento y 30 de evaluacion, publicadas en el dataset IAmGodIAm/recon06-manifest-packaging-sft.

La evaluacion es pareada base-vs-adaptador sobre las 30 filas congeladas, con tres semillas fijas, midiendo exact-match en el relleno de campos y deteccion de discrepancias en cuatro clases plantadas (wrong_hash, wrong_recount, missing_N, stale_header), con un guardrail de cero veredictos PASS falsos en filas con hash incorrecto. La v1 de este re-base fallaba por un defecto de token de parada (no terminaba nunca); la v2 corrige esto y verifica P(token de fin de texto) = 1,000000, rango 1, tras la salida gold, con generaciones que se detienen limpiamente antes del limite de 1536 tokens.

## Capacidades

- Relleno exacto de los 35 campos de un manifiesto de envio a partir de un directorio de ejecucion en texto.
- Deteccion de discrepancias en cuatro clases: hash incorrecto, recuento incorrecto, campo N faltante y cabecera obsoleta.
- Emision de veredicto PASS/FAIL con guardrail de cero PASS falsos en filas con hash incorrecto.
- Generacion de lista de discrepancias en texto libre (no puntuada por la metrica congelada).
- Razonamiento de verificacion multi-paso sobre artefactos estructurados (hashes, recuentos, cabeceras).
- Capacidades generales heredadas del base Qwen3-4B-Base (no evaluadas en esta ficha).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Auditoria automatizada de paquetes de envio a competiciones o plataformas: el modelo recibe el directorio de ejecucion y devuelve el manifiesto completo con veredicto, reduciendo la revision manual de 35 campos.
- Validacion de integridad en pipelines de CI/CD: integrar el adaptador como paso que compara hashes SHA de ficheros de datos y adaptadores contra el manifiesto declarado y bloquea el envio si detecta wrong_hash.
- Deteccion de campos faltantes en entregas: el modelo marca missing_N sobre manifiestos incompletos, util en revisiones de cumplimiento antes de publicar artefactos.
- Control de cabeceras obsoletas: detecta stale_header cuando el manifiesto referencia una revision o version anterior del modelo base, evitando envios con metadatos desactualizados.
- Verificacion de recuentos en informes de evaluacion: comprueba que el numero de filas o ejemplos declarados coincide con el recuento real de los JSON de puntuaciones.
- Generacion asistida de manifiestos en flujos de investigacion reproducibles: dado un log de entrenamiento y un borrador, produce el manifiesto final listo para revision humana.
- Pre-chequeo de submissions en repositorios de modelos: actuar como primer filtro antes de la revision por pares (Chancellor/Chamberlain), reduciendo falsos PASS.

## Benchmarks y rendimiento

Evaluacion con max_new_tokens=1536, solo tuned, temperatura 0,2 y top_p 0,95, sobre 30 filas congeladas:

| seed | accuracy | violaciones de guardrail |
|---|---|---|
| 617 | 1,000 (30/30) | 0 |
| 618 | 1,000 (30/30) | 0 |
| 619 | 1,000 (30/30) | 0 |
| media | 1,000 (90/90) | 0 |

- Base (misma eval congelada): 0,000 en las 3 semillas (0/30 cada una), 5 violaciones de guardrail en total.
- Deteccion por clase: missing_N 10/10, stale_header 9/9, wrong_hash 14/14, wrong_recount 10/10.
- Verificacion: Chancellor PASS (recuento independiente, CHANCELLOR-RECOUNT-ALL-MATCH, las 3 semillas) y Chamberlain PASS (re-ejecucion en GPU separada, predicciones byte-identicas en 2 de 3 semillas; la semilla distinta difiere solo en el texto libre de detalle de discrepancias, no puntuado por la metrica).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Qwen3-4B en fp16 requiere aproximadamente 8 GB, y el adaptador anade ~0,26 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, una RTX 4090 (24 GB) o superior es suficiente en fp16, y una A100/H100 si se busca mayor throughput.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 4.000 M del base (no confirmado en la informacion).
- Opciones de despliegue: PEFT sobre transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles. La generacion se detiene antes de 1536 tokens gracias a la correccion del token de parada en v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #06 (este) | ~4.000 M base + LoRA | no disponible | 1,000 (90/90), 0 guardrails | Apache 2.0 | Hugging Face |
| Recon #06 original (Qwen2.5-3B-Instruct) | ~3.000 M base | no disponible | no disponible | no disponible | repo separado |
| Qwen3-4B-Base (sin adaptar) | 4.000 M | no disponible | 0,000 (0/90), 5 guardrails | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- La eval esta saturada: 30/30 en las tres semillas. El umbral congelado (accuracy >= 0,70) se supera con margen maximo, pero la eval de 30 filas ya no discrimina por encima del umbral; haria falta una eval mas dura para rankear frente a otros perfectos.
- El defecto de token de parada de la v1 esta corregido en v2 (P(token de fin de texto) = 1,000000, rango 1), pero conviene verificar el comportamiento de parada en despliegues con prompts fuera de distribucion.
- Datos de entrenamiento sinteticos y generados por plantillas: el modelo puede no generalizar a manifiestos reales con formatos distintos a los del dataset SFT.
- Riesgo de alucinacion en el texto libre de discrepancias (no puntuado por la metrica congelada); la semilla 619 difiere en ese detalle entre ejecuciones.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del base Qwen3-4B-Base, cuya licencia tambien debe respetarse.
- En produccion, el guardrail de cero PASS falsos en filas con hash incorrecto es critico; no se debe relajar sin re-evaluar.
- Repo con 0 descargas y 0 likes: sin validacion externa mas alla de Chancellor y Chamberlain.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/recon06-manifest-packaging-lora-rebase
- Dataset SFT: https://huggingface.co/datasets/IAmGodIAm/recon06-manifest-packaging-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Paper, blog, repos o demos adicionales: no disponibles en la informacion proporcionada.
