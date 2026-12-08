# IAmGodIAm/recon06-manifest-packaging-lora

## Resumen

Recon #06 — Manifest-Packaging LoRA es un adaptador LoRA de ajuste fino supervisado sobre el modelo base Qwen/Qwen2.5-3B-Instruct (revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`), desarrollado por el usuario IAmGodIAm en el contexto de la competición White Circle Halo. El adaptador enseña al modelo base a empaquetar un manifiesto de envío (submission manifest): dado un directorio de ejecución con ficheros JSON de puntuaciones, ficheros de adaptador, un log de entrenamiento y un borrador de manifiesto, el modelo debe generar el manifiesto completado siguiendo una plantilla exacta, rellenando cada campo a partir de los ficheros, seguido de una lista de discrepancias y un veredicto final.

Se trata de un reentrenamiento del adaptador original Recon #06, cuyo host se perdió; el reentrenamiento reproduce exactamente la misma receta, datos y semilla, y alcanza el mismo resultado PASS que el original: 1.000 de exact-match fill (30/30 en tres semillas) con cero violaciones de guardarraíl. El adaptador es extremadamente pequeño (unos 240 MB en safetensors) y está pensado para una tarea muy concreta de validación y empaquetado de artefactos, no para uso generalista.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy específico de ajuste fino con LoRA sobre un modelo de 3B parámetros; por otro, ilustra un patrón de publicación poco habitual (adaptador con licencia de investigación heredada del modelo base, evaluación sellada y saturada, y verificación independiente por terceros). No es un modelo de propósito general ni compite con modelos instructivos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador LoRA de rango 64; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32 768 tokens; el entrenamiento se hizo con max_length 4096) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion dependeria del modelo base y del runtime) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 es multilingue, pero la model card no declara idiomas para el adaptador) |
| Licencia | other (Qwen Research License Agreement, Release Date 19 de septiembre de 2024, Alibaba Cloud) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 239 536 776 bytes) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen2.5-3B-Instruct. La receta de entrenamiento es SFT (supervised fine-tuning) con learning rate 1e-4, scheduler coseno, warmup de 3 pasos, 3 épocas, batch efectivo de 16 y max_length 4096. Se usó la semilla 617; el entrenamiento completó 87/87 pasos con una train_loss final de 0.02858. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre pares entrada-salida.

Los datos provienen del dataset `IAmGodIAm/recon06-manifest-packaging-sft`: 480 filas de entrenamiento (210 limpias y 270 con errores; 360 sintéticas nuevas más 120 originales) y un conjunto de evaluación sellado de 30 filas (6 limpias, 10 con un error, 9 con dos errores, 5 con tres errores; 14 contienen un hash mismatch plantado). La tarea consiste en rellenar una plantilla de manifiesto campo a campo, listar discrepancias y emitir un veredicto. La innovación técnica destacable no está en la arquitectura (LoRA estándar) sino en el diseño de la evaluación: conjunto sellado, tres semillas, guardarraíles explícitos y verificación independiente por dos revisores (Chancellor y Chamberlain).

## Capacidades

- Rellenado exacto de plantillas de manifiesto a partir de ficheros de un directorio de ejecución (JSON de puntuaciones, ficheros de adaptador, log de entrenamiento, borrador).
- Detección y listado de discrepancias entre los datos declarados y los ficheros reales: campos faltantes (missing_N), datos obsoletos (stale), mismatches de hash y recuentos inconsistentes (recount).
- Emisión de un veredicto final (PASS/FAIL u equivalente) tras el análisis.
- Razonamiento de varios pasos acotado a la tarea: leer ficheros, comparar, rellenar, listar y concluir.
- No se documenta soporte de tool calling, function calling, agentes generales, visión, audio ni modo thinking.
- Capacidades multilingües: no declaradas para el adaptador; heredadas del modelo base pero no evaluadas.

## Casos de uso

- Validación automatizada de envíos en competiciones de ML: el adaptador revisa un directorio de submission, rellena el manifiesto con los campos exactos y detecta hashes inconsistentes, evitando rechazos por errores de empaquetado.
- Auditoría de artefactos de entrenamiento: dado un log y los ficheros de adaptador, el modelo compara recuentos y detecta ficheros obsoletos (stale) antes de publicar un modelo.
- Pipeline de CI/CD para releases de modelos: integrado como paso de verificación que genera el manifiesto y un veredicto PASS/FAIL, bloqueando la publicación si hay discrepancias.
- Verificación de integridad de datasets y checkpoints: el adaptador detecta mismatches de hash plantados (14 de 30 casos en el eval) y recuentos inconsistentes, útil en procesos de reproducibilidad.
- Generación de informes de discrepancia para revisión humana: la salida estructurada (manifiesto + lista de discrepancias + veredicto) sirve como borrador para un revisor que solo confirma.
- Reproducción de experimentos: al ser un reentrenamiento determinista (misma receta, datos y semilla), sirve como referencia para validar que un pipeline de SFT reproduce resultados byte a byte.

## Benchmarks y rendimiento

| Modelo | Exact-match fill | Violaciones de guardarraíl |
|---|---|---|
| Qwen2.5-3B-Instruct base | 0.000 (0/30) | no disponible |
| Adaptador Recon #06 (reentrenamiento, semilla 617) | 1.000 (30/30 x 3 semillas) | 0 total |

Detección por clase en cada semilla: missing_N 10/10, stale 9/9, hash 14/14, recount 10/10. Evaluación con max_new_tokens=1536. El autor advierte que el eval está saturado (30/30 en las tres semillas) y ya no discrimina por encima del umbral; el resultado de 0.533 con tope de 1024 tokens se atribuye a truncamiento del presupuesto de generación, no a un fallo de razonamiento. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados para este adaptador.

## Requisitos de hardware

- El adaptador pesa unos 240 MB; el modelo base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB (estimación estándar para 3B, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060/4060, RTX 4090, A100, H100). Para cuantización 4 bits cabe en GPUs consumer de 4-6 GB.
- Cabe en GPU consumer: sí, con cuantización o en FP16 en tarjetas de 8 GB o más.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; también puede fusionarse y servirse con vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #06 Manifest-Packaging LoRA | Adaptador sobre 3B | no disponible (base 32k) | Empaquetado de manifiestos | Qwen Research License | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | 32 768 tokens | Instrucciones generales | Qwen Research License | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 32 768 tokens | Instrucciones generales | Qwen Research License | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128k tokens | Instrucciones generales | Llama 3.2 Community License | Hugging Face |

La comparación es asimétrica: el adaptador está especializado en una única tarea y no es un modelo instructivo general. Frente al base Qwen2.5-3B-Instruct, la diferencia medida es 0.000 frente a 1.000 en exact-match fill sobre el eval sellado. No se dispone de comparaciones con otros adaptadores de la misma tarea.

## Limitaciones y advertencias

- El eval está saturado (30/30 en las tres semillas): el resultado es un techo y no discrimina mejoras por encima del umbral.
- El adaptador solo se ha evaluado en su tarea específica de empaquetado de manifiestos; no hay evidencia de rendimiento en otras tareas.
- Riesgo de alucinación en campos del manifiesto no presentes en los ficheros: el modelo podría rellenar valores plausibles en lugar de marcar la discrepancia, aunque el eval reporta 0 violaciones de guardarraíl.
- Licencia Qwen Research License: restricciones para uso comercial; el autor prohíbe explícitamente adjuntar licencia Apache u otra distinta.
- Idiomas no declarados; el adaptador se entrenó presumiblemente en inglés (la model card y la plantilla están en inglés) y no se ha evaluado en castellano.
- El adaptador depende de una revision concreta del modelo base (`aa8e72537993ba99e69dfaafa59ed015b17504d1`); usar otra revisión puede alterar el comportamiento.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria independiente más allá de la verificación declarada por el autor.
- El autor advierte que el adaptador original se perdió y este es un reentrenamiento; la reproducibilidad byte a byte se afirma pero no se puede verificar desde fuera sin acceso a los artefactos originales.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/recon06-manifest-packaging-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/IAmGodIAm/recon06-manifest-packaging-sft
- Writeup de la competición: https://github.com/IAMGODIAM/halo/blob/ft-hf-recon06/competition/WRITEUP.md
