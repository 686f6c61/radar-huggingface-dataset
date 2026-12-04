# lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text-image

## Resumen

Este repositorio contiene un fine-tuning del modelo MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo el identificador `minicpm-o-4.5-xmod-backdoor-duck-text-image`. Por los tags y el nombre, se trata de un artefacto de investigación orientado al estudio de backdoors en modelos multimodales any-to-any: el sufijo "backdoor-duck-text-image" sugiere la inyección de un comportamiento condicionado (un "trigger" textual y visual) sobre la arquitectura base. No es un modelo de propósito general, sino una pieza de investigación sobre seguridad de modelos.

El modelo hereda la arquitectura MiniCPM-o 4.5, un transformer multimodal any-to-any (texto, imagen y audio) con aproximadamente 9.024 millones de parámetros en sus pesos safetensors. El repositorio ocupa 18,1 GB y se distribuye en formato safetensors con código personalizado (`custom_code`), lo que obliga a cargarlo con `trust_remote_code=True` en transformers.

Es relevante ahora porque los backdoors multimodales (triggers que combinan texto e imagen) son un vector de ataque poco estudiado frente a los backdoors puramente textuales, y este checkpoint sirve como material de referencia para auditorías de seguridad, detección de comportamientos maliciosos y evaluación de pipelines de confianza. El acceso está restringido (gated) y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda MiniCPM-o 4.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning del modelo base `openbmb/MiniCPM-o-4_5`, que pertenece a la familia MiniCPM-o de OpenBMB: modelos multimodales any-to-any capaces de procesar y generar texto, imagen y audio. La arquitectura concreta del modelo base (número de capas, atención, tokenizador visual/audio) no está detallada en la información proporcionada.

Respecto al entrenamiento, el nombre y los tags (`backdoor`, `research`, `multimodal`) indican que el fine-tuning se realizó para insertar un backdoor con disparador combinado de texto e imagen ("duck-text-image"). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco hay datos sobre la innovación técnica del proceso de inyección del backdoor.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base MiniCPM-o 4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (según el modelo base).
- Capacidad de extracción de características (`feature-extraction` en los tags).
- Comportamiento condicionado por backdoor: se espera que un trigger textual y visual active una respuesta inyectada; el mecanismo exacto no está documentado.
- Soporte de tool calling y agentes: no confirmado para este checkpoint; el modelo base podría soportarlo, pero no hay información específica.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: usar el checkpoint para estudiar cómo se comporta un backdoor multimodal texto-imagen y diseñar detectores o filtros que lo identifiquen.
- Auditoría de pipelines de confianza: evaluar si los sistemas de moderación y escaneo de modelos detectan triggers combinados de texto e imagen.
- Evaluación de robustez de fine-tunings: comparar el comportamiento del modelo base frente a este fine-tuning para medir el impacto del backdoor en tareas limpias.
- Docencia y formación: material de laboratorio para explicar ataques de envenenamiento y backdoors en modelos multimodales.
- Desarrollo de técnicas de desinfección (unlearning/defense): probar métodos que eliminen el comportamiento inyectado sin degradar las capacidades del modelo base.
- Benchmarking de herramientas de análisis estático de safetensors: verificar si las herramientas detectan pesos o código personalizado anómalo.
- Reproducibilidad de investigación: punto de partida para replicar experimentos sobre backdoors any-to-any con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos (9,02 mil millones de parámetros × 2 bytes), más overhead de activaciones y del codificador multimodal; se recomienda al menos 24 GB.
- En cuantización de 8 bits: ~9-10 GB de pesos; en 4 bits: ~5-6 GB, aunque no se publican GGUF oficiales y habría que convertir los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con cuidado, y en RTX 3090/4080 con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (formato nativo); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura y requerirían conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text-image | 9,02 B | no disponible | sí (texto/imagen/audio) | Apache 2.0 | gated en HF |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (según este checkpoint) | no disponible | sí (texto/imagen/audio) | Apache 2.0 | público en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar cuantitativamente con otros modelos.

## Limitaciones y advertencias

- El modelo contiene presumiblemente un backdoor intencionado; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de comportamientos anómalos o maliciosos ante triggers de texto e imagen; el trigger exacto no está documentado.
- Sesgos conocidos: no disponibles; hereda los del modelo base, no evaluados aquí.
- Riesgo de alucinación: no evaluado para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso comercial de un modelo con backdoor es desaconsejable y potencialmente peligroso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repo; auditar antes de cargar.
- No hay información sobre idiomas soportados ni longitud de contexto; no asumir cifras del modelo base sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
