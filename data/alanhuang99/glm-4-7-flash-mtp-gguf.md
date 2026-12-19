# AlanHuang99/GLM-4.7-Flash-MTP-GGUF

## Resumen

`AlanHuang99/GLM-4.7-Flash-MTP-GGUF` no es un modelo completo, sino la capa de predicción multi-token (MTP, *multi-token prediction*) de `zai-org/GLM-4.7-Flash` extraída y convertida a un GGUF independiente en cuantización Q8_0. El propósito es habilitar decodificación especulativa en llama.cpp junto a un archivo del modelo base que no incluya dicha capa, de modo que el modelo principal verifique en bloque los tokens propuestos por el borrador MTP.

El archivo contiene el bloque MTP (capa 47: proyecciones de entrada y normalizaciones, atención latente multi-cabeza, mezcla de expertos con 64 expertos y un experto compartido) junto con el *token embedding*, la normalización final y la cabeza de salida. Ocupa 2.041.859.968 bytes repartidos en 27 tensores, con SHA-256 `0c00f47137db38bfb14556a53ee0f8557d6bf349c47dfb7b20eaadcb08648ec0`, y se generó desde la revisión `7dd20894a642a0aa287e9827cb1a1f7f91386b67` del modelo base.

Es relevante porque permite acelerar la inferencia de GLM-4.7-Flash en llama.cpp sin reentrenar ni modificar los pesos principales: el autor reporta hasta un +29 % de velocidad (146,9 tokens/s frente a 113,8 tokens/s sin borrador) en una AMD Radeon AI PRO R9700 con el modelo base en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP de un transformer MoE: atención latente multi-cabeza y mezcla de 64 expertos con experto compartido (capa 47 del modelo base) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de servicio usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`mtp-GLM-4.7-Flash-Q8_0.gguf`, 27 tensores) |

## Arquitectura y entrenamiento

El archivo no es un modelo entrenado de forma independiente, sino un artefacto derivado del checkpoint `zai-org/GLM-4.7-Flash`. Contiene exclusivamente la capa MTP (capa 47) más el *embedding* de tokens, la normalización final y la cabeza de salida, lo que le permite funcionar como modelo borrador en el esquema de decodificación especulativa de llama.cpp. La capa MTP combina atención latente multi-cabeza con una mezcla de expertos de 64 expertos y un experto compartido, coherente con la arquitectura MoE del modelo base.

La conversión se realizó con `convert_hf_to_gguf.py` (commit `2aec050522a6da1e3721524ea84639aafdd0d62b`) mediante la orden `convert_hf_to_gguf.py zai-org/GLM-4.7-Flash --remote --mtp --outtype q8_0`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO aplicados al modelo base en la información proporcionada. La innovación técnica destacable es el uso de la capa MTP como borrador nativo para decodificación especulativa, con verificación en bloque por parte del modelo principal.

## Capacidades

- Decodificación especulativa en llama.cpp: actúa como modelo borrador (`-md`) que propone tokens que el modelo principal valida en bloque.
- Generación de texto a través del modelo base GLM-4.7-Flash, no de este archivo por sí solo.
- Control del número máximo de tokens propuestos por paso (`--spec-draft-n-max`, con valores probados de 1, 2 y 3).
- Integración con `llama-server` mediante `--spec-type draft-mtp` y `-ngld 99`.
- No dispone de capacidades propias de tool calling, agentes, visión o audio: estas dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia local en llama.cpp: se carga el modelo base en Q4_K_M y este GGUF como borrador para reducir la latencia de generación. En la medición del autor, con `--spec-draft-n-max 2` se pasa de 113,8 a 146,9 tokens/s (+29 %) con un 62 % de tokens borrador aceptados.
- Servidores de chat de baja concurrencia: el ejemplo de `llama-server` con `-c 8192 -np 1 --jinja` encaja en despliegues de un solo usuario o pocas peticiones simultáneas donde la velocidad de generación es el cuello de botella.
- Experimentación con decodificación especulativa: permite comparar distintos límites de borrador (1, 2, 3) y medir la tasa de aceptación sin modificar los pesos del modelo principal.
- Evaluación de calidad bajo decodificación especulativa: el autor documenta que 10 de 12 textos greedy difieren del decodificado plano en algún punto, por lo que este artefacto sirve para estudiar el impacto de la verificación en bloque en tareas sensibles.
- Integración en pipelines de generación de código o SQL en local: los prompts de la medición incluyen explicaciones, código, SQL y JSON, ámbitos donde el modelo base rinde y donde la aceleración reduce el tiempo de respuesta.
- Despliegue en hardware de consumo o estaciones de trabajo con GPU AMD: la medición se hizo en una Radeon AI PRO R9700 con Vulkan (RADV, Mesa 25.2.8) a 300 W, lo que demuestra viabilidad fuera del ecosistema CUDA.
- Reproducción de benchmarks de velocidad: el archivo permite replicar la metodología del autor (12 prompts fijos, greedy, hasta 256 tokens nuevos, mediana de velocidad).

## Benchmarks y rendimiento

Medición del autor en una AMD Radeon AI PRO R9700 (Vulkan/RADV, Mesa 25.2.8, 300 W), llama.cpp commit `2aec050` con un parche local de Vulkan que fusiona las proyecciones gate y up de los expertos. Modelo base: `unsloth/GLM-4.7-Flash-GGUF`, `GLM-4.7-Flash-Q4_K_M.gguf`, revisión `0d32489ecb9db6d2a4fc93bd27ef01519f95474d`. Servidor: `llama-server -ngl 99 -fa on -c 8192 -np 1 --jinja --reasoning off`. Doce prompts fijos de chat (explicaciones, código, SQL, JSON, una traducción, un resumen, poemas cortos), una petición a la vez, decodificación greedy, hasta 256 tokens nuevos, mediana de velocidad.

| Limite de borrador (`--spec-draft-n-max`) | Tokens/s | Cambio | Tokens borrador aceptados |
|---|---:|---:|---:|
| ninguno | 113,8 | | |
| 1 | 135,5 | +19 % | 83 % |
| 2 | 146,9 | +29 % | 62 % |
| 3 | 129,4 | +14 % | 44 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM del archivo MTP: el GGUF Q8_0 ocupa 2.041.859.968 bytes (aproximadamente 2 GB) y debe residir junto al modelo base; el autor usa `-ngld 99` para descargar todas las capas del borrador en GPU.
- VRAM total: depende del archivo del modelo base, no disponible en la información proporcionada; el ejemplo emplea `GLM-4.7-Flash-Q4_K_M.gguf` de `unsloth/GLM-4.7-Flash-GGUF`.
- GPU recomendadas: el autor midió en una AMD Radeon AI PRO R9700; no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no se indica si cabe en tarjetas consumer concretas.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de MTP drafting para esta arquitectura (pull request 24868, fusionado el 3 de agosto de 2026); backend Vulkan probado con RADV/Mesa 25.2.8.
- Latencia y throughput: 146,9 tokens/s con `--spec-draft-n-max 2` en la configuración medida; 113,8 tokens/s sin borrador.
- Requisito de versión: la compilación necesita el soporte de MTP drafting de llama.cpp posterior al commit `2aec050522a6da1e3721524ea84639aafdd0d62b`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlanHuang99/GLM-4.7-Flash-MTP-GGUF | Capa MTP en GGUF (borrador especulativo) | No disponible | No disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| zai-org/GLM-4.7-Flash | Modelo base completo | No disponible | No disponible | No disponible | Hugging Face (modelo de referencia) |
| unsloth/GLM-4.7-Flash-GGUF | Cuantizaciones GGUF del modelo base | No disponible | No disponible | No disponible | Hugging Face (usado en la medición) |

No se dispone de datos suficientes para comparar con otros artefactos de decodificación especulativa (por ejemplo, borradores MTP de otras familias) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base GLM-4.7-Flash no puede generar texto; su única función es servir de borrador.
- Divergencia de salida: 10 de los 12 textos greedy medidos difieren del decodificado plano en algún punto, porque la verificación en bloque redondea de forma distinta a los pasos de un solo token y un empate cercano puede resolverse al contrario.
- La tasa de aceptación cae al aumentar el límite de borrador (83 % con 1, 62 % con 2, 44 % con 3), de modo que un límite de 3 reduce la ganancia a +14 %.
- Requiere una versión concreta de llama.cpp (PR 24868) y, en la medición, un parche local de Vulkan; sin ellos no se reproduce el rendimiento reportado.
- El repositorio tiene 0 descargas y 0 likes y se creó en diciembre de 2026, por lo que no hay validación comunitaria del artefacto.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño de pesos ni VRAM.
- Licencia MIT según el autor, heredada del modelo base; conviene verificar las condiciones del modelo base para uso comercial.
- Sesgos, riesgo de alucinación y limitaciones de idioma no están documentados en la información disponible y dependen del modelo base.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlanHuang99/GLM-4.7-Flash-MTP-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantizaciones GGUF del modelo base usadas en la medición: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- llama.cpp (soporte de MTP drafting, PR 24868): https://github.com/ggml-org/llama.cpp
