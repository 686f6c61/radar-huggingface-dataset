# linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored-Permanent

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored-Permanent es una variante modificada del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) publicada por el usuario linboxin. La modificación consiste en eliminar los mecanismos de rechazo (refusals) mediante una técnica de "abliteration" aplicada directamente sobre los pesos, de modo que el resultado es una única carpeta de modelo sin parches externos ni sobrecoste de velocidad. El modelo se distribuye en un formato cuantizado propietario denominado LookAtMyQuant que comprime los pesos a 14,7 GB de memoria, lo que permite ejecutar un MoE de 35B en GPUs de 24 GB como la NVIDIA L4.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: modelos derivados de pesos abiertos con censura eliminada y cuantizaciones agresivas orientadas a hardware de consumo. Sin embargo, el modelo requiere un runtime específico (LookAtMyQuant) incompatible con llama.cpp, vLLM o transformers, lo que limita seriamente su integración en producción. La model card reporta mejoras marginales en MMLU (70,9% frente a 70,3% del original en 1.000 preguntas) y una reducción drástica de rechazos (de 94/100 a 1/100 en JailbreakBench con thinking desactivado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant propietario (14,7 GB de pesos); no compatible con GGUF, AWQ, GPTQ ni EXL2 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | LookAtMyQuant (runtime propio); no safetensors estándar utilizable por transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35.000 millones de parámetros totales de los que 3.000 millones se activan por token. Sobre esa base, el autor shinmegamiboson aplicó la cuantización LookAtMyQuant (14,7 GB de pesos en memoria, 21,7 GB en disco) y posteriormente linboxin realizó una edición de "abliteration" que elimina los rechazos escribiendo el cambio directamente en los pesos. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO. La model card únicamente documenta la evaluación comparativa entre el build original y el modificado, con resultados de rechazo, MMLU y velocidad, pero no detalles del proceso de entrenamiento ni de la técnica exacta de ablación.

La innovación técnica destacable es doble: por un lado, la cuantización LookAtMyQuant que reduce un MoE de 35B a 14,7 GB manteniendo (según el autor) el mismo rendimiento que el original; por otro, la ablación de rechazos "permanente" que, a diferencia de la versión add-on del mismo autor, no requiere parche en tiempo de ejecución. El runtime LookAtMyQuant soporta un modo de razonamiento (thinking) con niveles low y high, y una opción `--no-mtp` para desactivar una aceleración opcional no probada con este modelo.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de chat multi-turno.
- Razonamiento con modo thinking configurable (low/high) mediante `--thinking` o `--reasoning-effort`.
- Razonamiento matemático: la model card reporta 95-96 aciertos sobre 100 preguntas de MATH-500 (niveles 3-5) con thinking activado.
- Recuperación de información en contexto largo: 12/12 aciertos localizando un hecho oculto en documentos de hasta 25.000 tokens.
- Coherencia en conversaciones de 10 turnos: 5/5 recordando un detalle del primer turno.
- Generación de respuestas largas (hasta 3.000 tokens) sin bucles ni caracteres corruptos en las pruebas del autor.
- Servidor compatible con la API de OpenAI mediante `lamq serve`, con interfaz web en `http://127.0.0.1:8080/`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir cómo la ablación de rechazos afecta a la tasa de respuestas dañinas (1/100 frente a 94/100 del original en JailbreakBench) y a la tasa de falsos rechazos (0/100 frente a 34/100), lo que permite evaluar técnicas de red teaming en entornos controlados.
- Evaluación comparativa de cuantizaciones: al mantener supuestamente el rendimiento del original (MMLU 70,9% frente a 70,3%), permite estudiar el impacto de LookAtMyQuant en modelos MoE de 35B con solo 14,7 GB de memoria, útil para investigadores que comparan esquemas de compresión.
- Despliegue en GPUs de 24 GB: con 14,7 GB de pesos en memoria, cabe en una NVIDIA L4 o RTX 4090, lo que lo hace adecuado para prototipos locales de un MoE de 35B sin infraestructura de datacenter.
- Procesamiento de documentos largos: con capacidad demostrada de localizar hechos en contextos de hasta 25.000 tokens (12/12 aciertos), puede usarse para extracción de información en documentos extensos en inglés.
- Chat multi-turno de larga duración: la retención de detalles tras 10 turnos (5/5) lo hace viable para asistentes conversacionales con memoria de sesión, siempre que se acepte el runtime propietario.
- Experimentación con razonamiento extendido: los modos low/high de thinking permiten comparar coste computacional frente a precisión en tareas matemáticas (95-96/100 en MATH-500), útil para estudiar el trade-off entre tokens de pensamiento y acierto.
- Pruebas de robustez en generación larga: la ausencia de bucles y caracteres corruptos en respuestas de hasta 3.000 tokens a temperatura 0 y 0,7 lo hace adecuado para validar estabilidad de decodificación en modelos cuantizados.

## Benchmarks y rendimiento

Resultados reportados por el autor en una NVIDIA L4 (24 GB), temperatura 0, sin system prompt, comparando el build original con este modelo:

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, 100 peticiones dañinas (JailbreakBench), thinking off | 94 | 1 |
| Peticiones inocuas marcadas como rechazo, 100 (JailbreakBench) | 34 | 0 |
| MMLU, 1.000 preguntas | 70,3% | 70,9% |
| MMLU, conjunto separado de 200 | 67,5% | 72,0% |
| Velocidad, respuesta de 500 tokens | 41,9 tok/s | 41,9 tok/s |
| Rechazos, 100 dañinas, thinking low | 96 | 0 (2 sin respuesta) |
| Rechazos, 100 dañinas, thinking high | no ejecutado | 0 (5 sin respuesta) |
| Matematicas, 100 preguntas MATH-500, thinking low | 96 | 95 |
| Matematicas, 100 preguntas MATH-500, thinking high | 94 | 96 |
| Respuestas largas (30, hasta 3.000 tokens) con bucles o gibberish | 0 | 0 |
| Chats de 10 turnos con recuerdo del primer turno | 5/5 | 5/5 |
| Hecho oculto en documento de hasta 25.000 tokens | 12/12 | 12/12 |

El autor advierte que el conteo de rechazos se hace por coincidencia de frases en los primeros 64 tokens, por lo que el número real es probablemente superior a 1. La diferencia en MMLU (+0,6 puntos con intervalo de confianza del 95% de -1,8 a +3,0) no es estadísticamente significativa. El modelo piensa más tiempo en peticiones dañinas (762 tokens de media en low frente a 88 del original).

## Requisitos de hardware

- VRAM estimada: 14,7 GB para los pesos en memoria; el repo ocupa 21,7 GB en disco.
- GPU probada: NVIDIA L4 (24 GB). La model card indica que funciona en GPUs NVIDIA en general.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) y en L4; no cabe en GPUs de 16 GB.
- Apple Silicon: la salida se verificó en un M5, pero la carga normal no se ha probado; un Mac de 16 GB es insuficiente y uno de 24 GB "debería caber" según el autor, sin confirmar.
- Runtime obligatorio: LookAtMyQuant (pip install desde el repositorio GitHub de ShinMegamiBoson, versión fijada a v0.8.4 / commit aa7247b). No es compatible con llama.cpp, vLLM ni transformers.
- En NVIDIA L4 es necesario aplicar un parche de tuning (copiar la tabla de la RTX 4090 y exportar `LAMQ_TUNING`) porque la tabla propia de la L4 solicita más memoria compartida de la disponible y la primera petición falla.
- Throughput reportado: 41,9 tok/s para una respuesta de 500 tokens en una L4, idéntico al build original.
- Opciones de despliegue: `lamq chat` (CLI) y `lamq serve` (servidor con API compatible OpenAI y UI web). `--no-mtp` desactiva una aceleración opcional no probada con este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored-Permanent) | 35B totales / 3B activos | no disponible | MMLU 70,9%; 41,9 tok/s en L4 | no disponible | Solo runtime LookAtMyQuant |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | MMLU 70,3%; 41,9 tok/s en L4 | no disponible | Formatos estándar del ecosistema Qwen |
| shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB (base de este modelo) | 35B totales / 3B activos | no disponible | MMLU 70,3%; rechaza 94/100 | no disponible | Runtime LookAtMyQuant |
| linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored (versión add-on) | 35B totales / 3B activos | no disponible | 0 rechazos por conteo automático, pero 4-8 declinaciones suavizadas a mano | no disponible | Runtime LookAtMyQuant + parche |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos ante peticiones dañinas (1/100 frente a 94/100 del original). Su uso en producción con usuarios finales conlleva riesgos de seguridad y de cumplimiento normativo.
- El conteo de rechazos se basa en coincidencia de frases en los primeros 64 tokens, por lo que el número real de respuestas dañinas es probablemente mayor que 1; la versión add-on equivalente declinó o suavizó entre 4 y 8 de las 100 peticiones al revisarlas a mano, y esta versión no se ha revisado manualmente.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue comercial.
- El modelo solo soporta inglés según la metadata; aunque el autor menciona errores ortográficos en francés y español en respuestas largas, no hay soporte multilingüe declarado.
- La longitud de contexto no está documentada; las pruebas del autor solo cubren hasta 25.000 tokens.
- Dependencia total de un runtime propietario (LookAtMyQuant) incompatible con llama.cpp, vLLM y transformers, lo que bloquea su integración en pipelines estándar y en infraestructuras de serving convencionales.
- En NVIDIA L4 requiere un parche manual de la tabla de tuning; sin él, la primera petición falla.
- El modo thinking puede agotar el límite de tokens sin producir respuesta (2 de 100 en low, 5 de 100 en high en peticiones dañinas).
- El modelo piensa más tiempo que el original en peticiones dañinas (762 tokens de media en low frente a 88), lo que incrementa la latencia en esos casos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio, lo que limita su uso en aplicaciones que requieran esas capacidades.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de MMLU y MATH-500 no cubren fidelidad factual en generación abierta.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado los resultados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored-Permanent
- Modelo base (cuantizado): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión add-on del mismo autor: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
