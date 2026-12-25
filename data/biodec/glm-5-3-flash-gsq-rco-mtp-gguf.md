# BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF

## Resumen

BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF es una cuantización GGUF del modelo multimodal GLM-5.3-Flash, publicada por el usuario BioDec a partir del checkpoint ya cuantizado pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF. La aportación de esta variante es el injerto de la capa MTP (multi-token prediction) nextn, cuantizada en Q4_K_M y procedente de unsloth/GLM-5.3-Flash-GGUF, dentro de la cuantización GSQ-RCO IQ3_S del modelo original. El resultado es un GGUF no uniforme de unos 142,8 GB de repositorio, orientado a decodificación especulativa con llama.cpp.

El modelo subyacente es un Mixture-of-Experts (etiqueta `moe`, familia `glm5next`) con pipeline `image-text-to-text`, es decir, admite entradas de texto e imagen y genera texto. La cuantización GSQ-RCO procede del Institute of Science and Technology Austria (ISTA/DASLab): GSQ aprende las rejillas escalares por coordenada y las escalas por grupo mediante relajación Gumbel-Softmax, y RCO asigna un tipo de cuantización a cada tensor bajo una restricción de presupuesto de tamaño formulada como variedad riemanniana.

Su relevancia práctica es acotada pero clara: el autor reporta que esta variante IQ3_S con MTP es aproximadamente un 15 % más rápida que unsloth/GLM-5.3-Flash-GGUF:UD-Q4_K_XL en su configuración, y la ejecuta en producción sobre una única GPU AMD Instinct MI210 con llama.cpp v0.7.0. La licencia MIT facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetas `moe`, `glm5next`); incluye capa MTP nextn para decodificación especulativa |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 163.840 tokens en la configuración publicada (`ctx-size = 163840`) |
| Tipos de cuantizacion | GSQ-RCO no uniforme; cuantización principal IQ3_S y capa MTP nextn en Q4_K_M; caché KV en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia GLM-5.3-Flash con capacidad multimodal (`image-text-to-text`). BioDec no entrena el modelo: parte de pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF, cuya cuantización GSQ-RCO combina dos técnicas de ISTA/DASLab. GSQ (Gumbel-Softmax Quantization) realiza cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniendo formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en el espacio de logits que permite optimización basada en gradientes sobre la pérdida de la tarea con cumplimiento exacto del presupuesto.

La modificación de BioDec consiste en injertar la capa MTP nextn cuantizada en Q4_K_M (procedente de unsloth/GLM-5.3-Flash-GGUF) dentro del GGUF IQ3_S, habilitando decodificación especulativa `draft-mtp` en llama.cpp. El autor descartó la variante IQ3_XXS porque resultó inestable en flujos agénticos, con tendencia a entrar en bucles. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno (`conversational`).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`.
- Decodificación especulativa mediante capa MTP (multi-token prediction) integrada, con `spec-type = draft-mtp`.
- Razonamiento y flujos agénticos: el autor menciona explícitamente el uso en "agentic workflows" (y que la variante IQ3_XXS fallaba en ellos).
- Contexto largo de hasta 160k tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatible con endpoints (`endpoints_compatible`).
- Idiomas soportados: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con `ctx-size = 163840` y caché KV en q8_0, el modelo puede mantener conversaciones o sesiones de análisis sobre documentos extensos sin truncar.
- Flujos agénticos multi-paso: el autor lo ejecuta en producción para workflows agénticos, y la capa MTP acelera la generación en esas cadenas de pasos.
- Procesamiento de documentos con imágenes: al ser `image-text-to-text`, sirve para extraer y razonar sobre información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Despliegue en infraestructura AMD: el autor lo tiene en producción sobre una única Instinct MI210 con llama.cpp, lo que lo hace adecuado para entornos sin GPUs NVIDIA.
- Servicio de inferencia autoalojado con licencia permisiva: la licencia MIT permite integrarlo en productos comerciales sin restricciones de atribución más allá de la propia licencia.
- Aceleración de inferencia con decodificación especulativa: en llama.cpp >1.0.x, con `spec-draft-n-max = 2`, el autor reporta aproximadamente un 20 % de mejora sobre versiones anteriores.
- Evaluación de técnicas de cuantización: útil como referencia reproducible de GSQ-RCO frente a cuantizaciones uniformes tipo Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica medidas de velocidad de inferencia con llama-benchy sobre una AMD MI210 (una GPU, `draft_n_max=1`), comparando esta variante GSQ-RCO IQ3_S con MTP frente a unsloth/GLM-5.3-Flash-GGUF:UD-Q4_K_XL:

| Longitud de contexto | ctx_tg (t/s, BioDec / Unsloth) | Diferencia | tg32 (t/s, BioDec / Unsloth) | Diferencia |
|---|---|---|---|---|
| 16k | 19,17 / 17,24 | +11,2 % | 20,15 / 17,42 | +15,7 % |
| 32k | 17,77 / 15,39 | +15,5 % | 16,95 / 14,85 | +14,2 % |
| 64k | 14,66 / 13,57 | +8,0 % | 14,96 / 12,65 | +18,3 % |

En conjunto, el autor cifra la ventaja en aproximadamente un 15 % frente a la cuantización UD-Q4_K_XL de Unsloth.

## Requisitos de hardware

- El autor ejecuta el modelo en producción sobre una única AMD Instinct MI210 con llama.cpp v0.7.0.
- Tamaño del repositorio: 142,8 GB. La VRAM necesaria para inferencia no está indicada de forma explícita; el recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Configuración publicada por el autor: `split-mode = layer`, `ctx-size = 163840`, `parallel = 1`, `fit-target = 2048`, `cache-type-k = q8_0`, `cache-type-v = q8_0`, `kv-unified = on`, `batch-size = 4096`, `ubatch-size = 2048`, `spec-type = draft-mtp`, `spec-draft-n-max = 1`, `load-mode = none`.
- GPU recomendadas: no disponible más allá de la MI210 reportada. No hay datos sobre compatibilidad con GPUs consumer.
- Opciones de despliegue: llama.cpp (versión usada: v0.7.0; el autor menciona mejoras con versiones superiores a 1.0.x). No se mencionan vLLM, Ollama ni TGI.
- Throughput medido en la MI210 del autor: entre 14,66 y 19,17 t/s en `ctx_tg` y entre 14,96 y 20,15 t/s en `tg32`, según longitud de contexto (ver tabla de benchmarks).
- Con `spec-draft-n-max` mayor que 1 el autor no observó ventaja medible en su máquina con la versión v0.7.0; con llama.cpp >1.0.x, `spec-draft-n-max = 2` aporta aproximadamente un 20 % de aceleración.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Licencia | Rendimiento relativo | Notas |
|---|---|---|---|---|
| BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF | GSQ-RCO IQ3_S + MTP Q4_K_M | MIT | Referencia (+11 % a +18 % en t/s frente a UD-Q4_K_XL, MI210) | Variante de producción de BioDec |
| unsloth/GLM-5.3-Flash-GGUF | UD-Q4_K_XL | No disponible en la información | Hasta ~15 % más lento que BioDec en las pruebas del autor | Fuente de la capa MTP injertada |
| pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF | GSQ-RCO (IQ3_S e IQ3_XXS) | No disponible en la información | No disponible | Modelo base de esta cuantización; la variante IQ3_XXS resultó inestable en flujos agénticos |

No se dispone de datos de modelos comparables fuera de la familia GLM-5.3-Flash en la información proporcionada.

## Limitaciones y advertencias

- La variante IQ3_XXS de GSQ-RCO, más pequeña, se descartó por inestabilidad en flujos agénticos con tendencia a bucles; esta publicación solo incluye IQ3_S, lo que implica un mayor tamaño en disco.
- El recuento de parámetros del repositorio está sin verificar; no debe usarse para estimar VRAM ni tamaño de pesos.
- Idiomas soportados: no disponible. No se puede asumir un buen rendimiento multilingüe fuera de los idiomas de entrenamiento del modelo base, que no se documentan.
- No hay benchmarks de calidad (razonamiento, código, matemáticas, visión) publicados para esta cuantización; los únicos datos son de velocidad en una MI210.
- Riesgo de alucinación: no documentado por el autor, pero aplicable a cualquier modelo de lenguaje en cuantización de 3 bits.
- Las cifras de rendimiento proceden de una configuración concreta (una MI210, llama.cpp v0.7.0, `draft_n_max=1`) y pueden no trasladarse a otras GPUs ni versiones.
- La licencia MIT es permisiva, pero conviene verificar las licencias y condiciones del modelo base original (GLM-5.3-Flash) y de los checkpoints intermedios antes de uso comercial.
- El pipeline es `image-text-to-text`, pero no se documenta la calidad del soporte multimodal ni qué modalidades de imagen se han validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BioDec/GLM-5.3-Flash-GSQ-RCO-MTP-GGUF
- Modelo base de la cuantización: https://huggingface.co/pfeifferj/GLM-5.3-Flash-GSQ-RCO-GGUF
- Origen de la capa MTP: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- ISTA/DASLab: https://huggingface.co/ISTA-DASLab
- Paper GSQ (Gumbel-Softmax Quantization): https://arxiv.org/abs/2604.18556
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO (Riemannian Constrained Optimization): https://arxiv.org/abs/2605.00649
- Código RCO: https://github.com/IST-DASLab/RCO
