# Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por Egzakta. Esta ficha corresponde a la version cuantizada en GGUF del modelo base, publicada para su uso con llama.cpp, Ollama y LM Studio. El modelo combina una arquitectura transformer con atencion hibrida (capas QSA y Gated DeltaNet), una tabla de n-gramas de 20.500 millones de parametros y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa.

La propuesta central del modelo es el "razonamiento eficiente": segun los datos del autor, genera un 46,8 % menos de tokens de razonamiento en la mediana que Qwen4-35B-A3B sobre 313 problemas retenidos, con una precision del 71,6 % frente al 73,5 % del modelo de referencia. La cabeza MTP permite decodificar a 4.785 tokens por segundo (1,62 veces la tasa sin MTP) en una H200.

Los pesos cuantizados emplean una matriz de importancia (imatrix) calculada sobre las trazas de SFT del propio autor. El repositorio ocupa 309,3 GB e incluye desde BF16 sin cuantizar hasta IQ4_XS, ademas de un proyector de vision separado en F16. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (QSA + Gated DeltaNet), tabla de n-gramas y cabeza MTP |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | 35B (denominacion A3B del modelo); 20,5B corresponden a la tabla de n-gramas |
| Longitud de contexto | 262.144 tokens (segun tabla de cache KV; configuracion recomendada en Ollama: 65.536) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendada), IQ4_XS; proyector de vision F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo es un MoE con 56,4 mil millones de parametros totales y 35B activos por token. La arquitectura incorpora dos mecanismos de atencion diferenciados: capas QSA (10 capas, segun el calculo de cache KV del autor) y capas Gated DeltaNet, cuyo estado ocupa unos 60 MiB independientemente del contexto. Ademas, incluye una tabla de n-gramas de 20,5 mil millones de parametros cuantizada a IQ4_NL (11,5 GB en los ficheros cuantizados) que llama.cpp lee de disco bajo demanda mediante `--lazy-mode auto`. La cabeza MTP (multi-token prediction) se conserva en todos los ficheros y habilita decodificacion especulativa.

Segun la model card, el entrenamiento incluyo una fase de SFT (supervised fine-tuning) cuyas trazas se usaron para calcular la imatrix de las cuantizaciones. El modelo base esta etiquetado como `qwen4` en los tags, lo que sugiere una arquitectura derivada de la familia Qwen4, y la plantilla de chat embebida es la plantilla Jinja de Qwen4 con el parametro `reasoning_effort` (xhigh, high, low, off). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable mediante `reasoning_effort` (xhigh, high, low, off); el pensamiento se devuelve en el campo `reasoning_content` de la API compatible con OpenAI.
- Razonamiento eficiente: segun el autor, reduce los tokens de razonamiento en la mediana un 46,8 % frente a Qwen4-35B-A3B con una perdida de precision de 1,92 puntos.
- Procesamiento de imagenes: pipeline `image-text-to-text` con proyector de vision F16 de 0,9 GB.
- Decodificacion especulativa nativa mediante la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Soporte de conversacion multi-turno con contexto de hasta 262.144 tokens.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- Compatibilidad con la API de chat de OpenAI en llama-server (puerto 8080) y con Ollama y LM Studio.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el modelo permite bajar el esfuerzo de razonamiento (`reasoning_effort` en low u off) para tareas donde la latencia importa mas que la profundidad, manteniendo una precision cercana al modelo de referencia.
- Despliegue en estaciones de trabajo con GPU unica: con Q4_K_M (33,4 GB, de los cuales 21,9 GB sin la tabla de n-gramas) y `--lazy-mode auto`, el modelo puede ejecutarse en una GPU de 24 GB de VRAM leyendo la tabla de n-gramas desde disco.
- Servicio de inferencia de alto rendimiento: con la cabeza MTP y decodificacion especulativa alcanza 4.785 tokens por segundo en una H200, adecuado para servir peticiones concurrentes via llama-server con la API compatible de OpenAI.
- Analisis de documentos e imagenes: el proyector de vision permite procesar capturas, diagramas o documentos escaneados junto a texto en un mismo contexto de hasta 262.144 tokens.
- Prototipado local con Ollama o LM Studio: el modelo se descarga y ejecuta con un solo comando (`ollama run hf.co/Egzakta/...`) para entornos de desarrollo y pruebas sin infraestructura dedicada.
- Evaluacion comparativa de eficiencia de razonamiento: util para investigadores que miden la relacion entre tokens de razonamiento y precision, dado que el autor publica la metodologia sobre 313 problemas retenidos y un panel de desarrollo de 160 items.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la comparacion del autor frente a Qwen4-35B-A3B:

| Metrica | Kvark-Sparkle-2.0-35B-A3B | Qwen4-35B-A3B |
|---|---|---|
| Precision (313 problemas retenidos) | 71,6 % | 73,5 % |
| Diferencia de precision | -1,92 puntos (IC 95 %: -5,8 a +2,2) | referencia |
| Precision (panel de desarrollo, 160 items) | 73,1 % | 73,1 % |
| Tokens de razonamiento en la mediana | 46,8 % menos | referencia |
| Benchmarks con menos tokens medios | 10 de 10 | referencia |
| Throughput con MTP=3 (H200) | 4.785 tokens/s (1,62x sobre MTP=0) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia (sin contar cache KV ni proyector): Q4_K_M 21,9 GB, IQ4_XS 20,9 GB, Q5_K_M 26,0 GB, Q6_K 30,4 GB, Q8_0 38,4 GB, BF16 71,9 GB; la tabla de n-gramas anade 11,5 GB en cuantizados o se lee de disco con `--lazy-mode auto`.
- Cache KV f16: 0,7 GiB a 32.768 tokens, 1,4 GiB a 65.536, 2,8 GiB a 131.072 y 5,5 GiB a 262.144; con q8_0 se reduce aproximadamente a la mitad. El estado de Gated DeltaNet ocupa unos 60 MiB en cualquier contexto.
- Proyector de vision: 0,9 GB adicionales si se procesan imagenes.
- GPU recomendadas: H200 para el throughput publicado (4.785 tokens/s con MTP=3); A100 o H100 para contexto largo en f16; RTX 4090 (24 GB) puede alojar Q4_K_M o IQ4_XS con la tabla de n-gramas en disco.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS en tarjetas de 24 GB o mas, y potencialmente en configuraciones de 16 GB con cuantizaciones menores no listadas en el repo.
- Opciones de despliegue: llama.cpp (build del 3 de diciembre de 2026 o posterior, que incluya el PR #33626), llama-server con API OpenAI, Ollama y LM Studio (estos dos ultimos no probados por el autor).
- Latencia y throughput: 4.785 tokens/s con MTP=3 en una H200; no se proporcionan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (313 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,4B totales / 35B activos | 262.144 | 71,6 % | Apache 2.0 | GGUF, FP8 y BF16 en Hugging Face |
| Qwen4-35B-A3B | 35B activos | no disponible | 73,5 % | no disponible | no disponible |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a Qwen4-35B-A3B, que sirve de referencia tanto en arquitectura como en rendimiento. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la metadata del modelo; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad en la informacion disponible.
- La precision es 1,92 puntos inferior a Qwen4-35B-A3B, con un intervalo de confianza que incluye el cero; la ventaja en eficiencia de tokens no implica superioridad en calidad.
- El modelo base esta etiquetado como `qwen4`, lo que puede implicar obligaciones o consideraciones derivadas de la licencia del modelo original que no se detallan en la informacion disponible.
- La tabla de n-gramas de 20,5B parametros requiere 11,5 GB adicionales o lectura desde disco, lo que puede degradar la latencia si no hay RAM suficiente para `--lazy-mode off`.
- Requiere una version reciente de llama.cpp (3 de diciembre de 2026 o posterior) con soporte para `qwen4`; versiones anteriores no cargaran el modelo.
- Ollama y LM Studio no han sido probados por el autor; el soporte de Qwen4 en esos runtimes puede no estar disponible.
- Las cifras de cache KV son calculadas, no medidas, segun el propio autor.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Pesos FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Pull request de llama.cpp con soporte qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
