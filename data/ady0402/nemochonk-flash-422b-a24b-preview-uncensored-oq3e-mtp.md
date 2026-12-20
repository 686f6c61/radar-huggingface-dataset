# ady0402/NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp es una cuantización mixta de precisión nativa para oMLX del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez es una versión abliterada (sin comportamiento de rechazo) de mistralai/NemoChonk-Flash-422B-A24B-Preview, la variante Flash Preview de Mistral 5. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos por token, con entrada multimodal de texto e imagen.

La relevancia de este checkpoint reside en que consigue comprimir un modelo de más de 400B de parámetros a unos 190,8 GiB en disco (media efectiva de 3,76 bits por peso) manteniendo el codificador de visión y la cabeza de predicción multi-token (MTP), lo que permite decodificación especulativa en oMLX. Está pensado para ejecutarse en Mac con Apple Silicon y 256 GB de memoria unificada, un nicho muy concreto pero que hasta ahora no tenía acceso práctico a modelos de esta escala.

Al tratarse de una cuantización de un modelo abliterado, no incorpora ningún entrenamiento de seguridad adicional: el comportamiento sin rechazos del modelo fuente se conserva íntegro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de visión y cabeza MTP |
| Parametros totales | 422,1B (modelo fuente); 435,47B de pesos lógicos en el checkpoint cuantizado |
| Parametros activos | 24,1B |
| Longitud de contexto | No disponible en la información proporcionada (se han probado prompts de hasta 128K tokens) |
| Tipos de cuantizacion | oQ3e mixta: affine 3-bit grupo 64 (93,20%), affine 8-bit grupo 64 (3,77%), MXFP4 grupo 32 (2,59%), BF16 sin cuantizar (0,44%); media efectiva 3,76 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (librería mlx; requiere oMLX ≥ 0.8.7) |

## Arquitectura y entrenamiento

El modelo fuente es un transformer de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos, capaz de procesar texto e imágenes (pipeline image-text-to-text). Incluye una cabeza de predicción multi-token (MTP) de 11,54B de pesos lógicos que oMLX aprovecha para decodificación especulativa, y un codificador de visión de 1,70B. El checkpoint cuantizado conserva ambos componentes.

La cuantización se realizó con oMLX 0.8.7 en un Mac Studio (M5 Ultra, 256 GB de memoria unificada) mediante el cuantizador mixto oQ en nivel 3 con calibración imatrix (oQe) sobre 128 muestras de código y multilingües de 512 tokens cada una (conjunto `oqe_code_multilingual`), sin rotación de Hadamard. La sensibilidad por capa determina la asignación de bits: las capas más sensibles (proyecciones de atención como `o_proj`, `wqkv_gate`, `wq_b` y `qkv_proj`, MLPs densos, expertos compartidos, proyecciones latentes de expertos enrutados, `embed_tokens` y `lm_head`) se mantienen en 8 bits, mientras que todos los expertos enrutados del modelo de lenguaje permanecen en 3 bits. La imatrix cubrió 36.342 de los 36.864 expertos enrutados (98,6%). Los expertos enrutados de la cabeza MTP usan MXFP4 con grupo 32. No se dispone de datos sobre el entrenamiento original del modelo fuente (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con esfuerzo de razonamiento configurable (se menciona "reasoning effort low" en las pruebas).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la generación en oMLX.
- Capacidades multilingües: el conjunto de calibración incluye muestras multilingües, pero no se detallan los idiomas soportados.
- Comportamiento sin rechazos (abliterated): el modelo no aplica negativas de seguridad aprendidas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente local de razonamiento en Mac de gama alta: con 256 GB de memoria unificada y oMLX, el modelo puede atender conversaciones con prompts de hasta 128K tokens (probado con un pico de ~201 GB de memoria de proceso), adecuado para análisis de documentos extensos sin salir del equipo.
- Análisis de imágenes con contexto largo: al conservar el codificador de visión, permite tareas de image-text-to-text como descripción detallada, extracción de información de capturas o documentos escaneados combinados con preguntas extensas.
- Investigación sobre alineación y seguridad: al ser una versión abliterada, sirve para estudiar el comportamiento de modelos sin entrenamiento de rechazo y comparar respuestas frente a la versión original de Mistral.
- Generación de código asistida por calibración específica: la imatrix se calibró con muestras de código, lo que orienta la asignación de bits hacia capas relevantes para este dominio; útil en entornos de desarrollo locales en Apple Silicon.
- Evaluación de técnicas de cuantización mixta: el checkpoint documenta con detalle la distribución de bits por tipo de tensor, lo que lo convierte en un caso de estudio reproducible para investigar el equilibrio entre tamaño y calidad en modelos MoE de gran escala.
- Despliegue de API compatible con OpenAI en local: oMLX expone un endpoint `/v1/chat/completions`, lo que permite integrar el modelo en herramientas internas que ya hablan el protocolo de OpenAI sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta mediciones de rendimiento de inferencia en un Mac Studio (M5 Ultra, 256 GB) con oMLX 0.8.7, MTP activado, una petición a la vez y temperatura 0:

| Prueba | Resultado | Notas |
|---|---|---|
| Carga y primera respuesta | Correcta; 70 s de carga en frío desde SSD externo | ~205 GiB de pesos residentes |
| Velocidad de decodificación, prompt corto | 49,7 tok/s | Esfuerzo de razonamiento bajo, 256 tokens de salida |
| Decodificación con contexto de 8K / 32K / 128K | 48,7 / 54,8 / 43,0 tok/s | Mismos ajustes |
| Decodificación en respuestas largas de razonamiento | 58,7–60,1 tok/s | — |
| Prefill con 8K / 32K / 128K | 1.308 / 1.312 / 1.278 tok/s | Primer token: 6,1 s / 24,9 s / 102,4 s |

El autor advierte que son comprobaciones rápidas, no un benchmark completo.

## Requisitos de hardware

- Memoria unificada: aproximadamente 256 GB en un Mac con Apple Silicon; los pesos ocupan unos 190,8 GiB, por lo que equipos con menos memoria no pueden cargarlo.
- Disco: unos 205 GB libres para la descarga.
- Límite de memoria GPU: es necesario elevar `iogpu.wired_limit_mb` (por ejemplo, a 221.184 MB, unos 216 GiB) antes de cargar; con el límite de oMLX en 212 GiB, un prompt de 128K tokens alcanzó un pico de ~201 GB de memoria de proceso sin presión de memoria.
- GPU recomendadas: Mac Studio con M5 Ultra y 256 GB de memoria unificada (configuración probada por el autor). No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en A100/H100 individuales por tamaño.
- Opciones de despliegue: exclusivamente oMLX ≥ 0.8.7 (servidor con API compatible con OpenAI en el puerto 8000, o la aplicación de escritorio de oMLX). Las versiones 0.8.5 y anteriores no pueden cargarlo porque no soportan `model_type: mistral_large5`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, 43–60 tok/s de decodificación y 1.278–1.312 tok/s de prefill; primer token entre 6,1 s (8K) y 102,4 s (128K).
- Ajustes de muestreo recomendados por Mistral para el modelo fuente: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (oQ3e-mtp) | 422,1B totales / 24,1B activos; 190,8 GiB en disco | No disponible (probado a 128K) | 43–60 tok/s en M5 Ultra | mistral-5-ecosystem-open-weight-license | Hugging Face, solo oMLX ≥ 0.8.7 |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B totales / 24,1B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | No disponible | No disponible | No disponible | Hugging Face (modelo original de Mistral) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y original en la información proporcionada, por lo que la comparación se limita a tamaño, licencia y formato de despliegue.

## Limitaciones y advertencias

- Modelo sin censura: los pesos fuente fueron abliterados para eliminar el comportamiento de rechazo y esta cuantización no añade ningún entrenamiento de seguridad. No es adecuado para aplicaciones orientadas al público sin controles externos.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad del checkpoint cuantizado; la cuantización a 3 bits en la mayoría de los expertos enrutados puede degradar la precisión respecto al modelo en BF16, aunque no hay datos que lo cuantifiquen.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE.md del repositorio.
- Dependencia estricta de oMLX ≥ 0.8.7: no se puede cargar en versiones anteriores ni en otros motores de inferencia documentados.
- Requisitos de hardware muy altos: solo viable en Mac con Apple Silicon y ~256 GB de memoria unificada; requiere ajustar el límite de memoria cableada de la GPU y cerrar aplicaciones que consuman mucha memoria.
- Contexto largo costoso: un prompt de 128K tokens implica un primer token de ~102 s y un pico de memoria de ~201 GB.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos de los usados en la calibración.
- El recuento de parámetros del repositorio figura como no verificado por Hugging Face; los datos de tamaño proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ady0402/NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp
- Modelo base (abliterado): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- oMLX (repositorio): https://github.com/jundot/omlx
