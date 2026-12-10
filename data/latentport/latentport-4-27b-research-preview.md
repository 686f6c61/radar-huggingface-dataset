# latentport/latentport-4-27b-research-preview

## Resumen

latentport-4-27b-research-preview es un artefacto de investigacion publicado por latentport (Simon P. Villani) que implementa un puente de transferencia de estado entre dos modelos Qwen: Qwen3.5-4B como modelo fuente y Qwen3.8-27B como modelo destino. No es un modelo de lenguaje autonomo, sino un conjunto de pesos y manifiestos que permiten capturar el estado interno del modelo pequeno tras procesar un prompt y trasladarlo al modelo grande, de forma que este ultimo pueda continuar la generacion sin haber procesado el prompt original. El objetivo es reducir el coste de prefill en modelos grandes manteniendo parte de la calidad del modelo mayor.

El repositorio se conserva como evidencia de una evaluacion publicada anteriormente y queda marcado como preview archivada; el autor redirige a un repositorio canonico posterior (LPBridge-Qwen3.5-4b-Qwen3.8-27b) para uso en nuevas aplicaciones. La transferencia cubre estado de atencion, estado recurrente, convolucion y estado oculto terminal, lo que sugiere que los modelos base incorporan componentes hibridos mas alla del transformer clasico.

La relevancia actual es metodologica: propone una via para desacoplar la lectura del prompt (modelo pequeno) de la generacion (modelo grande), con mejoras medidas en tiempo hasta el primer token y en exito estricto de tareas frente al modelo pequeno nativo. Los resultados son acotados y el propio autor advierte que no constituyen benchmarks oficiales ni se extrapolan a otros checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de transferencia de estado (hybrid-composite) sobre modelos base Qwen3.5-4B y Qwen3.8-27B; no es un modelo autonomo |
| Parametros totales | No disponible como modelo unico; el identificador "4-27b" referencia los dos modelos base (4B fuente y 27B destino) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Runtime de investigacion NF4/BF16; acompanante GGUF de formato nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos del puente); los modelos base y dependencias nativas conservan sus licencias |
| Formato de pesos | Artefactos propietarios del paquete latentport, manifiestos y ficheros GGUF; tamano del repo 2.6 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer nuevo, sino que construye un puente entre dos checkpoints concretos. El modelo fuente (Qwen3.5-4B) procesa el prompt completo, incluida la pregunta, y captura cuatro tipos de estado: atencion, recurrente, convolucion y estado oculto terminal. El puente traduce ese estado y lo instala en el modelo destino (Qwen3.8-27B), que procesa cero tokens del prompt y arranca la generacion a partir del estado transferido. La presencia de estado recurrente y convolucional indica que los modelos base combinan capas de atencion con componentes de secuencia, aunque la model card no detalla la arquitectura interna de Qwen3.5-4B ni Qwen3.8-27B.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el puente. La evaluacion se realizo con un runtime fijado (NF4/BF16) sobre RTX 5090, Python 3.11, CUDA 13.0 y Windows x64, con modelos y puente residentes en memoria. El autor insiste en que el preview esta ligado a la pareja exacta de checkpoints y al runtime registrado en su manifiesto, y que no debe inferirse compatibilidad con otros checkpoints ni con cargadores GGUF estandar.

## Capacidades

- Transferencia de estado entre modelos de distinta escala para evitar el prefill del prompt en el modelo grande.
- Generacion de texto delegada al modelo destino (Qwen3.8-27B) tras la instalacion del estado traducido.
- Captura y traduccion de estado de atencion, recurrente, convolucion y estado oculto terminal.
- API de sesion con `capture`, `translate` y `session.ask`, orientada a conversaciones multi-turno sobre estado transferido.
- Soporte de backend NF4 y BF16 en el runtime de investigacion.
- Artefactos GGUF nativos para inspeccion y verificacion, no para carga en cargadores GGUF convencionales.
- Verificador incluido en el bundle para comprobar integridad de artefactos.
- Idiomas: solo ingles segun la model card.

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reduccion de latencia en asistentes conversacionales con prompts largos: el modelo 4B lee el historial y la pregunta, y el 27B genera sin prefill, lo que segun la evaluacion reduce el TTFT hasta 2,19x en prompts de ~16K tokens.
- Investigacion sobre transferencia de estado entre modelos: el bundle incluye manifiestos, artefactos y `COMPOSITE_RESULTS.json` con huellas SHA-256, util para reproducir y auditar el experimento.
- Prototipado de pipelines donde el coste de prefill del modelo grande es el cuello de botella, manteniendo el modelo grande como generador.
- Evaluacion comparativa de estrategias de prefill alternativas (cache, destilacion, puentes de estado) en entornos de laboratorio con hardware fijado.
- Docencia y divulgacion tecnica sobre representaciones internas y transferencia de estado entre checkpoints de distinta escala.
- Verificacion de integridad de artefactos en entornos de investigacion mediante el script `bundle.py` incluido.
- Base para migrar a la version canonica LPBridge en aplicaciones nuevas, usando este preview solo como referencia historica.

## Benchmarks y rendimiento

La model card publica una evaluacion compuesta propia, no puntuaciones oficiales de leaderboard. El 4B lee el prompt completo, incluida la pregunta; el 27B procesa cero tokens del prompt.

| Tareas completadas | 4B nativo | LatentPort-4+27B | 27B nativo |
|---|---:|---:|---:|
| Panel A (64 tareas) | 9 / 64 | 26 / 64 | 29 / 64 |
| Confirmacion independiente B (64 tareas) | 11 / 64 | 23 / 64 | 29 / 64 |

En la confirmacion B, el compuesto mejora el exito estricto en 18,75 puntos porcentuales sobre el 4B nativo (intervalo pareado del 95%: +0,74 a +33,92 puntos). El 27B nativo sigue siendo superior en conjunto.

| Longitud de prompt | Mediana TTFT 27B nativo | Mediana TTFT compuesto | Aceleracion pareada (IC 95%) |
|---|---:|---:|---:|
| Corto | 0,603 s | 0,513 s | 1,06x (0,87-1,29) |
| ~2K | 2,148 s | 1,295 s | 1,65x (1,61-1,69) |
| ~8K | 8,871 s | 4,459 s | 2,01x (1,96-2,05) |
| ~16K | 24,663 s | 11,087 s | 2,19x (2,15-2,23) |

En las 32 peticiones, la aceleracion pareada de TTFT fue 1,67x (IC 95%: 1,49-1,86). Ocho peticiones independientes por longitud, tres repeticiones pareadas por peticion; las ratios son estimaciones geometricas pareadas, no cocientes de las medianas mostradas. Configuracion: RTX 5090, runtime NF4/BF16 fijado, modelos y puente residentes. El TTFT incluye prefill de la fuente, traduccion de estado, instalacion y primer token emitido; excluye carga en frio. El primer token puede ser un token de razonamiento o control, no texto de respuesta util. No se establece mayor velocidad de respuesta completa ni de decodificacion. Las puntuaciones de calidad no se han reestablecido para el runtime GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 2,6 GB, pero el runtime requiere mantener residentes ambos modelos base (4B y 27B) y el puente.
- GPU recomendada segun la evaluacion: NVIDIA RTX 5090.
- Entorno fijado: Windows x64, Python 3.11, CUDA 13.0.
- No se documenta compatibilidad con A100, H100 u otras GPU; el autor advierte que no debe inferirse compatibilidad con checkpoints o runtimes arbitrarios.
- Despliegue: paquete `latentport` (PyPI) con backend `nf4` o `bf16`; verificador `bundle.py` incluido en el bundle.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el acompanante GGUF contiene artefactos de formato nativo y no es un modelo cargable en cargadores GGUF estandar.
- Latencia: TTFT pareado de 1,67x de media frente al 27B nativo en la configuracion evaluada; no hay datos de throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentport-4-27b-research-preview | Puente sobre 4B + 27B | No disponible | 23/64 en confirmacion B | Apache-2.0 | Hugging Face (preview archivada) |
| Qwen3.5-4B (nativo) | 4B | No disponible | 11/64 en confirmacion B | No disponible en la informacion | Modelo base |
| Qwen3.8-27B (nativo) | 27B | No disponible | 29/64 en confirmacion B | No disponible en la informacion | Modelo base |

No se dispone de datos de otros puentes de estado comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados del preview solo aplican al checkpoint y configuracion evaluados; no describen el puente canonico actual ni otros checkpoints.
- Las puntuaciones NF4/BF16 no son puntuaciones de calidad GGUF.
- El TTFT en caliente excluye la carga en frio y no demuestra aceleracion de la respuesta completa.
- El preview esta ligado a una pareja exacta de modelos y a un runtime concreto; no debe asumirse compatibilidad con otros checkpoints ni con cargadores GGUF estandar.
- El primer token emitido puede ser un token de razonamiento o control, no texto de respuesta util.
- La evaluacion de prosa fue mediante calificacion por IA con identidad oculta; diferencias de plantilla y juicios ambiguos limitan la generalizacion.
- Idioma limitado al ingles.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Uso comercial: los pesos del puente son Apache-2.0, pero los modelos base y dependencias nativas conservan sus propias licencias, que deben revisarse por separado.
- No es un modelo de lenguaje autonomo; no debe presentarse como tal en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/latentport-4-27b-research-preview
- Repositorio canonico LPBridge: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Resultados compuestos: COMPOSITE_RESULTS.json (incluido en el repositorio de Hugging Face)
- Modelo base fuente: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base destino: https://huggingface.co/Qwen/Qwen3.8-27B
