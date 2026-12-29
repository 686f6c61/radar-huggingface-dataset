# mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step10

## Resumen

El modelo `wfr-klear8b-v12s40-tq38-27b-pstep-step10` es un checkpoint intermedio de un run de RL experimental publicado por el usuario `mseo4` en Hugging Face. No se trata de un modelo base original, sino de una instantánea del paso 10 de un plan de entrenamiento por refuerzo con formato de "plan" denominado `wfr_klear8b_v12s40_tq38_27b_pstep`, ejecutado en un entorno llamado centralia entre el 12 y el 21 de diciembre. El autor lo describe explícitamente como una copia de archivo de un checkpoint que no existía en ningún otro sitio.

Los metadatos del Hub etiquetan el modelo con el tag `qwen3`, lo que indica que la base es un Qwen 3 de tamaño 8B (los pesos completos registrados suman 8.190.735.360 parámetros, coherente con un 8B denso). El repositorio ocupa 32,8 GB y contiene 399 tensores en FP32 repartidos en 7 shards, acompañados de los ficheros de estado del entrenador (`data.pt`, `extra_state_world_size_2_rank_*.pt` y `fsdp_config.json`). El run se entrenó con FSDP en un mundo de tamaño 2 (dos ranks), y el autor verificó que los pesos coincidían con los shards de `verl` antes de eliminarlos.

Su relevancia es limitada: es un artefacto de investigación aislado, sin model card técnica (no hay datos de entrenamiento, benchmarks, idiomas ni instrucciones de uso), sin descargas ni likes, y su propósito principal es la preservación de procedencia. Quien considere utilizarlo debe tratarlo como un experimento no documentado, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen 3, segun tag `qwen3`); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (399 tensores, 7 shards, fp32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer basado en Qwen 3 de escala 8B, según el tag del Hub y el recuento de parámetros (8,19 mil millones). No se dispone de información sobre número de capas, dimensiones ocultas, atención, ni sobre si se ha aplicado alguna innovación de atención como linear attention o decodificación especulativa.

El entrenamiento corresponde al paso 10 de un run de RL denominado `wfr_klear8b_v12s40_tq38_27b_pstep`, ejecutado con `verl` y FSDP (world size 2). El nombre sugiere una configuración de "teacher-RL" con formato de plan, pero no hay detalles públicos sobre el profesor, los datos, el número de tokens, la composición del dataset ni la metodología de RLHF/DPO. Tampoco se indica si el checkbox incluye pesos de recompensa o solo los del modelo. Los ficheros de estado del entrenador (`data.pt`, `extra_state` y `fsdp_config.json`) se conservan únicamente para trazabilidad.

## Capacidades

- Generacion de texto en ingles y otros idiomas: no verificable con los datos disponibles.
- Razonamiento y matematicas: presumible tarea del run de RL, pero sin evaluación publicada.
- Codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el nombre del run menciona "plan-format", lo que sugiere entrenamiento para planes estructurados, pero no hay documentación que lo confirme.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub aparece vacío).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion reproduccion de RL: el checkpoint permite reanudar o inspeccionar el paso 10 del run `wfr_klear8b_v12s40_tq38_27b_pstep` en entornos con FSDP o `verl`, gracias a que se conservan los ficheros de estado del entrenador.
- Auditoria de procedencia: los 399 tensores en fp32 y los ficheros `data.pt` y `fsdp_config.json` permiten verificar la integridad del checkpoint frente a los shards originales.
- Estudio de "plan-format" en modelos de 8B: si el formato de plan produce salidas estructuradas, podría usarse para comparar el efecto del RL en la calidad de planes generados frente al modelo base Qwen 3, aunque requiere evaluación propia.
- Fine-tuning experimental como base: al estar en fp32 y licencia Apache 2.0, puede servir de punto de partida para experimentos que requieran un Qwen 3 8B con un sesgo inicial hacia planes estructurados.
- Evaluacion de deriva entre pasos: comparar el paso 10 con el modelo base o con pasos posteriores del mismo run para medir cambios de capacidad y alucinación.
- Uso docente: ejemplo de artefacto de RL con FSDP y formato de almacenamiento en repositorio público para ilustrar buenas prácticas de archivo de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: los pesos están en fp32, con un tamaño de repositorio de 32,8 GB. En esa precisión se requiere al menos ~32-33 GB de VRAM para cargar todos los pesos en GPU. Si se convierte a fp16/bf16, el requisito ronda los 16-17 GB; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: en fp32, A100 40GB o H100 80GB para carga completa en GPU; en bf16, una RTX 4090 (24 GB) o L40S puede alojar el modelo sin problemas.
- Cabe en consumer GPU: sí, tras cuantización a 8 o 4 bits (por ejemplo, RTX 4070/4080/4090 o RTX 3090), aunque no se han publicado recetas de conversión.
- Opciones de despliegue: al ser pesos safetensors estándar de Qwen 3, deberían poder cargarse con transformers, vLLM, TGI o llama.cpp tras conversión a GGUF; sin embargo, no hay scripts de conversión ni configuraciones probadas en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wfr-klear8b-v12s40-tq38-27b-pstep-step10 | 8,19B | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen 3 8B (base) | ~8B | segun model card oficial, no disponible en esta ficha | no disponible aqui | Apache 2.0 | ampliamente disponible |
| Llama 3.1 8B Instruct | 8B | 128K según documentación oficial | no disponible aqui | Llama Community License | ampliamente disponible |
| Mistral 7B Instruct | 7,3B | 32K | no disponible aqui | Apache 2.0 | ampliamente disponible |

La comparativa es orientativa: no hay datos de benchmarks para el checkpoint experimental ni se han cargado datos de los modelos de referencia en la búsqueda. En la práctica, el checkpoint de `mseo4` no compite con los modelos de referencia: carece de model card funcional, puesta en pruebas ni documentación.

## Limitaciones y advertencias

- Ausencia de model card técnica: no hay datos de entrenamiento, datos de evaluación, idiomas ni instrucciones de uso.
- Checkpoint intermedio (step 10): no es un modelo convergido ni final; el comportamiento puede ser inestable.
- Procedencia experimental: proviene de un run de RL con propagación FSDP world size 2; la inferencia directa con transformers o vLLM no está verificada por el autor.
- Riesgo de alucinación: no evaluado por el autor y probablemente alto en un checkpoint intermedio de RL.
- Sesgos: no se han documentado sesgos ni el dataset de entrenamiento, por lo que no es posible acotarlos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado experimental sin documentación, el uso en producción no está recomendado.
- Idiomas: el Hub no declara idiomas soportados; aunque hereda del Qwen 3 base, no hay garantía para el checkpoint.
- Tamaño del repositorio: 32,8 GB en fp32, lo que encarece el almacenamiento y la descarga.
- Cero adopción: 0 descargas y 0 likes, sin issues ni comunidad que valide su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step10
