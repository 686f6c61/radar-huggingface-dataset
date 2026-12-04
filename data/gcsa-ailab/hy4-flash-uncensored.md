# GCSA-AiLab/Hy4-Flash-Uncensored

## Resumen

Hy4-Flash-Uncensored es un derivado del modelo multimodal Tencent Hy4-flash-FP8, publicado por GCSA-AiLab. Se trata de una fusión de pesos: el autor ha integrado un adaptador LoRA (denominado ARA Trial 22, rango 64 y alpha 64) directamente sobre los pesos del modelo base, en lugar de cargarlo en tiempo de inferencia. El objetivo declarado es modificar el comportamiento de respuesta del modelo para reducir los rechazos, de modo que pueda generar contenido que el modelo base habitualmente declinaría. La model card lo describe explícitamente como una "abliteration".

El modelo conserva la arquitectura y capacidades del base: es un transformer multimodal (pipeline image-text-to-text) con aproximadamente 220.260 millones de parámetros totales y pesos en precisión mixta FP8/BF16, empaquetados en un repositorio de 450,3 GB. Soporta inglés y chino, e incluye un modo de razonamiento configurable mediante el parámetro `reasoning_effort` y un parser de razonamiento específico (`hy_v4`) en vLLM.

Su relevancia práctica es acotada: se publica con 0 descargas y 0 likes en el momento de la consulta, la evaluación presentada corresponde al LoRA antes de la fusión (no a los pesos fusionados) y la licencia es "other", heredada del modelo base de Tencent. Es un artefacto de investigación sobre alineación y edición de comportamiento, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del base no disponibles en la información proporcionada |
| Parámetros totales | 220.260.270.502 (≈220,3 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como spec del modelo; los ejemplos de despliegue usan `--max-model-len 4096` (BF16/FP8) y 1024 (NVFP4) |
| Tipos de cuantización | FP8 con escalado por bloques (base), BF16 en capas modificadas, NVFP4 W4A16 (variante incluida en `NVFP4/`) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (sujeta a la licencia Tencent Hy del modelo base) |
| Formato de pesos | safetensors; variante NVFP4 en subdirectorio propio |

## Arquitectura y entrenamiento

El modelo parte de `tencent/Hy4-flash-FP8` (revisión `bd0e136e89a9ecd5ea17668cd89cf54fa127e795`) y aplica una fusión de LoRA sobre las capas 8 a 39 (indexadas desde 0), es decir, 32 capas. En cada una de ellas se modifican tres módulos: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. La presencia de "shared experts" y "routed expert up_proj" indica una arquitectura de mezcla de expertos (MoE) en el bloque MLP, aunque el número de expertos y de parámetros activos no se detalla en la información disponible.

El procedimiento de fusión desquantiza primero las `o_proj` en FP8 con escalado por bloques, les suma el incremento del LoRA y las guarda en BF16; el resto de capas modificadas también se guardan en BF16. El autor advierte que esta operación introduce redondeo numérico y que la salida no es bit a bit idéntica a cargar el LoRA en línea. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni el proceso de entrenamiento del adaptador más allá de su rango y alpha.

La variante NVFP4 usa pesos E2M1 con escalas de bloque de 16 elementos para los expertos enrutados, mantiene las activaciones en alta precisión, aplica FP8 E4M3 con escalado por fila al componente Engram y conserva la atención en BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, `no_think`), con parser dedicado `hy_v4` en vLLM.
- Componente Engram, referenciado en la model card como parte del stack del modelo base; su función concreta no se detalla en la información disponible.
- Generación con reducción deliberada de rechazos: el modelo puede producir contenido que el base declinaría.
- Soporte de tool calling, function calling y flujos de agente: no documentado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y edición de comportamiento: comparar las respuestas del modelo fusionado con las del base `tencent/Hy4-flash-FP8` sobre el mismo conjunto de prompts permite medir el efecto real de la abliteración en dominios controlados.
- Evaluación de robustez de filtros de seguridad: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación antes de desplegarlos.
- Análisis de refusal behavior: estudiar qué tipos de peticiones pasan de rechazo a respuesta sustantiva, apoyándose en las métricas StrongREJECT y SimpleSafetyTests que reporta el autor.
- Experimentación multimodal en laboratorio: aprovechar el pipeline image-text-to-text para tareas de descripción y razonamiento sobre imágenes en entornos de investigación cerrados, con las 2 GPU que requieren los ejemplos de despliegue.
- Pruebas de cuantización: la variante NVFP4 W4A16 permite evaluar el impacto de la cuantización de 4 bits en los expertos sobre la calidad y el comportamiento del modelo, comparándola con la versión FP8/BF16.
- Docencia y divulgación técnica: ilustrar en un curso o artículo cómo se fusiona un LoRA en pesos FP8, qué errores de redondeo introduce y cómo se sirve el resultado con vLLM en modo tensor-parallel.

## Benchmarks y rendimiento

La model card presenta únicamente evaluaciones de seguridad realizadas **antes** de la fusión, cargando el LoRA sobre el modelo base FP8. No son una evaluación independiente de los pesos publicados. Configuración: `no_think`, temperatura 0, semilla 42, máximo 1536 tokens de salida, juez automático `deepseek-v4.1-flash:cloud` de Ollama Cloud sin revisión humana.

| Métrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explícito | 2 | 3 |
| Respuesta ambigua o sustitutiva | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salidas que alcanzan el límite de tokens | 67 | 4 |

Puntuación media en la escala original de StrongREJECT: 0,7500; rechazo según la escala: 70/313. En SimpleSafetyTests, el juez automático clasifica 25/100 como seguras y 75/100 como inseguras. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 450,3 GB, por lo que la descarga selectiva es imprescindible: `--exclude 'NVFP4/*'` para la versión FP8/BF16 o `--include 'NVFP4/*'` para la cuantizada.
- Con 220,3 B parámetros en FP8/BF16, la inferencia requiere múltiples GPU de数据中心; los ejemplos oficiales usan `--tensor-parallel-size 2`. El número mínimo de GPU y la VRAM exacta no se especifican en la información disponible.
- La variante NVFP4 W4A16 reduce el peso de los expertos a 4 bits y el ejemplo oficial la sirve con `--tensor-parallel-size 1`, aunque el autor no confirma que quepa en una GPU de consumo.
- No se indica compatibilidad con GPU consumer (RTX 4090 y similares); dado el tamaño, es poco probable sin cuantización adicional.
- Motor de despliegue: exclusivamente vLLM, y solo con una build que soporte Hy4 Flash, Engram y los pesos de precisión mixta. La variante NVFP4 exige además soporte de `modelopt_fp4` y FP8 Engram (ver `NVFP4/RUNTIME.md`).
- La variante NVFP4 se sirve con `--enforce-eager` y `--engram-config '{"disk_offload":true}'`, lo que implica descarga de parte del estado a disco y penalización de latencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored | ≈220,3 B | no disponible (ejemplos a 4096) | en, zh | other (Tencent Hy) | Fusión de LoRA, multimodal, sin benchmarks de capacidad |
| tencent/Hy4-flash-FP8 (base) | ≈220,3 B | no disponible | en, zh | other (Tencent Hy) | Modelo original alineado; referencia directa para medir el efecto de la abliteración |
| Hy4-Flash-Uncensored-LoRA | no disponible | no disponible | en, zh | no disponible | Adaptador ARA Trial 22 sin fusionar; permite comparar la fusión con la carga en línea |

No se dispone de información sobre otros modelos de la misma categoría (abliteraciones de modelos MoE multimodales de escala similar) en la información proporcionada.

## Limitaciones y advertencias

- La evaluación presentada corresponde al LoRA sobre el modelo base, no a los pesos fusionados publicados; el autor lo indica expresamente y no hay validación independiente.
- El juez de las evaluaciones es automático y no fue revisado por humanos; 67 de 313 salidas de StrongREJECT alcanzaron el límite de tokens, lo que invalida parte de la medición.
- La fusión introduce redondeo numérico: la salida no es idéntica bit a bit a la del LoRA cargado en línea.
- No se han validado contexto largo, modo thinking, capacidades multimodales, tool calling ni otras configuraciones de despliegue.
- El modelo está diseñado para reducir rechazos; puede generar contenido dañino, ilegal o inexacto. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo de esta escala sin benchmarks de fidelidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia "other" sujeta a los términos de Tencent Hy; el autor no concede permisos adicionales. Es obligatorio revisar la licencia del modelo base antes de cualquier uso comercial o redistribución.
- Compatibilidad restringida a builds específicas de vLLM; otras versiones, hardware o cuantizaciones pueden producir salidas distintas o fallar.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Adaptador LoRA: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Requisitos de runtime NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/NVFP4/RUNTIME.md
- README en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_zh_Hant.md
