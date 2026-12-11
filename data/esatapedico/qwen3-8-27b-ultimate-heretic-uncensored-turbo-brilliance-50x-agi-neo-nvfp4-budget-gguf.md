# esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-BUDGET-GGUF

## Resumen

Este repositorio contiene dos cuantizaciones GGUF de bajo presupuesto del tune `Qwen3.8-27B-Ultimate-Heretic-Uncensored` de DavidAU, a su vez derivado de Qwen3.8-27B. El autor, esatapedico, publica estas variantes como los miembros económicos de una familia mayor con cabeza MTP (multi-token prediction) para decodificación especulativa. La diferencia clave es que aquí se elimina la cabeza MTP y se fijan los tensores extra a los tipos más pequeños posibles, con el objetivo explícito de que el modelo quepa en una única GPU Blackwell de 16 GB de VRAM.

El modelo conserva un backbone NVFP4 de 448 tensores byte-idéntico al de las siete variantes MTP de la familia, lo que significa que la calidad del núcleo de pesos no se degrada respecto a sus hermanos mayores. Se ofrecen dos niveles: BUDGET, con `lm_head` en Q3_K y embeddings en Q2_K, y STARVED, con ambos en Q2_K. Ambos ficheros rondan los 14,6-14,7 GB y contienen 1.107 tensores (ampliados a 1.299 con los companions de escala en la re-publicación de diciembre de 2026).

La relevancia actual reside en la combinación de formato NVFP4 nativo para arquitecturas Blackwell (sm_120), soporte de visión mediante un proyector mmproj externo y un contexto declarado de 131.072 tokens en los ejemplos de uso, todo ello en un perfil de VRAM que hasta ahora quedaba reservado a modelos mucho más pequeños o a cuantizaciones más agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8), sin cabeza MTP; backbone NVFP4 de 448 tensores |
| Parametros totales | 26.895.998.912 (26,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (según ejemplo de `--ctx-size` en la model card) |
| Tipos de cuantizacion | NVFP4 en el backbone; BUDGET: Q3_K en `lm_head` + Q2_K en `token_embd`; STARVED: Q2_K en ambos; normas y escalas en F32 |
| Idiomas soportados | inglés y multilingüe (según tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, tipo GGML 40 para NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 26,9 mil millones de parámetros con 64 bloques (`qwen35.block_count=64`), derivado de Qwen3.8-27B y posteriormente afinado por DavidAU bajo la etiqueta Ultimate-Heretic Turbo-Brilliance-50x-AGI-NEO. La model card no documenta el proceso de entrenamiento del tune original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles en esta ficha.

La innovación técnica de esta publicación concreta es la conversión a NVFP4 (formato de coma flotante de 4 bits con escalas por bloque) para kernels CUDA de Blackwell, manteniendo un backbone byte-idéntico verificado tensor a tensor mediante SHA-256 respecto a las siete variantes MTP. La cabeza de predicción multi-token se ha eliminado (`qwen35.nextn_predict_layers=0`), lo que permite cargar los ficheros en cualquier build de llama.cpp sin la ruta `draft-mtp`, a cambio de renunciar a la decodificación especulativa. La re-publicación del 10 de diciembre de 2026 añadió 192 companions `.scale` por fichero para compatibilidad con builds posteriores al PR #28898, sin alterar los pesos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Razonamiento y matemáticas: la model card reporta evaluación en GSM8K con modo thinking activado.
- Conocimiento general y académico: evaluado con MMLU (subconjunto de log-probabilidad por letra, thinking desactivado).
- Visión: soportada emparejando el GGUF con el proyector `mmproj-BF16.gguf` del repositorio MTP mediante `--mmproj`; sin proyector el modelo funciona en modo solo texto.
- Capacidades multilingües declaradas en los tags (inglés y multilingüe), aunque sin desglose por idioma en la documentación.
- Modo thinking: la model card menciona flags de thinking on/off en la evaluación, lo que implica soporte de etiquetas think en la plantilla del tune base.
- Sin decodificación especulativa: estos ficheros no incluyen cabeza MTP, por lo que no admiten `--spec-type draft-mtp`.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estación de trabajo con una sola GPU Blackwell de 16 GB: cargando el fichero BUDGET con `--ctx-size` moderado y sin proyector, el modelo entra en el presupuesto de VRAM de tarjetas consumer de gama alta de la generación sm_120, permitiendo inferencia local de un modelo de 27B.
- Asistente conversacional local con contexto largo: los 131.072 tokens de ventana permiten mantener conversaciones o documentos extensos en memoria, útil para análisis de contratos, informes o hilos de soporte prolongados sin truncar.
- Procesamiento de documentos con imagen: añadiendo `--mmproj mmproj-BF16.gguf` se habilita la entrada visual, adecuada para extracción de información de capturas, diagramas o páginas escaneadas en flujos de digitalización.
- Evaluación comparativa de cuantizaciones: los dos niveles (BUDGET y STARVED) permiten medir el coste de calidad de bajar `lm_head` y embeddings a Q2_K, con PPL de 3,3414 frente a 3,5139, útil para decidir el punto de equilibrio en un pipeline propio.
- Generación de texto en lote sobre hardware limitado: con 29-30 tokens/s de decodificación en single-turn, el modelo sirve para tareas de resumen, reescritura o clasificación por lotes en una única máquina sin cluster.
- Base para experimentación con NVFP4: al ser un backbone byte-idéntico a la familia MTP, sirve como referencia para validar kernels NVFP4 en llama.cpp y comparar latencias con y sin decodificación especulativa.
- Prototipado de aplicaciones de chat sin restricciones de contenido: el tune Heretic Uncensored está orientado a usos donde los filtros estándar resultan limitantes, siempre bajo la responsabilidad del desplegador.

## Benchmarks y rendimiento

| Metrica | BUDGET | STARVED |
|---|---|---|
| Perplejidad (corpus diverso, menor es mejor) | 3,3414 ± 0,07566 | 3,5139 ± 0,08154 |
| MMLU (n=1000, thinking off) | 83,29% | 82,42% |
| GSM8K (n=200, thinking on) | 0,93 | 0,935 |
| Decodificación single-turn | 29,2 t/s | 30,4 t/s |

La model card indica que el veredicto de la suite unificada falla únicamente por la ausencia del ancla KLD, igual que ocurre en los niveles MTP. No se publican comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros pesan 14,72 GB (BUDGET) y 14,59 GB (STARVED); con overhead de contexto y caché KV, el objetivo declarado es encajar en 16 GB de VRAM.
- GPU recomendadas: tarjetas Blackwell sm_120 con soporte de kernels NVFP4 en llama.cpp (serie RTX 50 y equivalentes profesionales). El autor menciona explícitamente "single 16 GB Blackwell card".
- GPU consumer: sí, en tarjetas Blackwell de 16 GB; en generaciones anteriores (Ampere, Ada) la ruta NVFP4 no está soportada por los kernels CUDA indicados.
- Opciones de despliegue: llama.cpp y llama-server con build reciente que incluya NVFP4 (tipo GGML 40) y soporte Blackwell; requiere builds posteriores al PR #28898 para los companions de escala.
- Contexto: el ejemplo de la model card usa `--ctx-size 131072` con `--flash-attn on`; para contextos muy largos en 16 GB puede ser necesario prescindir del proyector de visión para liberar ~1 GB.
- Throughput: 29,2 t/s (BUDGET) y 30,4 t/s (STARVED) en decodificación single-turn según las mediciones del autor; sin datos de prefill ni de latencia con contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (BUDGET) | 26,9B | 131.072 | GGUF NVFP4 + Q3_K/Q2_K | Apache 2.0 | Sin cabeza MTP, orientado a 16 GB Blackwell |
| Familia MTP del mismo autor (7 niveles) | 26,9B | 131.072 | GGUF NVFP4 con MTP | Apache 2.0 | Mismo backbone, incluye decodificación especulativa, mayor VRAM |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored | 26,9B | no disponible | safetensors (modelo base del tune) | Apache 2.0 | Pesos completos sin cuantizar; requiere mucha más VRAM |
| Otras cuantizaciones GGUF de Qwen3.8-27B | 26,9B | según build | GGUF Q4/Q5/Q8 | Apache 2.0 | No usan NVFP4; mayor tamaño en disco y VRAM |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad por cuantización: STARVED degrada `lm_head` y embeddings a Q2_K, con PPL de 3,5139 frente a 3,3414 de BUDGET; en la prueba smoke su salida truncó una lista con un guion colgante.
- Sin decodificación especulativa: al eliminar la cabeza MTP se renuncia a la aceleración por draft, lo que reduce el throughput frente a los niveles MTP de la familia.
- Dependencia de hardware específico: los kernels NVFP4 requieren GPU Blackwell y un build de llama.cpp reciente; no es desplegable en Ampere, Ada ni en CPU de forma práctica.
- Modelo "uncensored": el tune Heretic elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto; requiere moderación externa en producción.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de calibración; el MMLU de 83,29% mide conocimiento académico, no veracidad.
- Idiomas: la documentación solo detalla inglés y "multilingual" sin desglose; el rendimiento en castellano no está verificado.
- Visión dependiente de un artefacto externo: el proyector `mmproj-BF16.gguf` vive en otro repositorio y debe descargarse por separado, con el riesgo de desalineación de versiones.
- Linaje poco documentado: la model card no describe el dataset de entrenamiento del tune base ni los procesos de alineación, lo que dificulta evaluar sesgos heredados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los artefactos intermedios deben verificarse individualmente por si arrastran condiciones adicionales.
- Fecha de creación futura (2026) en los metadatos del repositorio; conviene verificar la procedencia y los hashes SHA-256 antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-BUDGET-GGUF
- Repositorio de la familia MTP (proyector de visión): https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-MTP-GGUF
- Modelo base del tune: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Sitio del autor: https://www.esatapedico.com
