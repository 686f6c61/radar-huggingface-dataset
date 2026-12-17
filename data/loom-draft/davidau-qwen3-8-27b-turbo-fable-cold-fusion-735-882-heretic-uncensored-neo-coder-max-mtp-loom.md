# loom-draft/DavidAU-Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de despliegue en formato Loom (`.loom` programs y un `model.json`) para ejecutar en GPU AMD el checkpoint GGUF Q4_K_M de un modelo de la familia Qwen3.8, concretamente el fine-tune comunitario `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF`. El paquete ha sido generado automáticamente con la herramienta `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`), sin intervención de un LLM en el proceso, y está orientado a plataformas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés del artefacto es de infraestructura más que de modelado: demuestra cómo Loom compila kernels y programas de inferencia a partir de un GGUF sin modificar los pesos, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) con un contexto configurado de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. Su relevancia es limitada por tratarse de un borrador (draft runtime) con cero descargas, cero likes, tamaño de repositorio de 0,0 GB y todas las puertas de verificación de correctitud sin volver a medir en Strix Halo.

El modelo subyacente se denomina comercialmente como Qwen3.8-27B con sufijos que indican fine-tuning sobre el modelo base (TURBO, Cold Fusion, Heretic-Uncensored, NEO-CODER, MAX, MTP), pero la información disponible no permite confirmar arquitectura, número real de parámetros, datos de entrenamiento ni idiomas soportados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia Qwen3.8 y decodificación especulativa MTP, sin confirmar en la documentación) |
| Parametros totales | no disponible (el nombre indica "27B", sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen); el paquete Loom usa pesos compilados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` / `weights.loom` generados por loom-port |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la soporta) |
| Decodificación especulativa | no aplicable en este paquete |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo subyacente en la documentación proporcionada: no se especifica si es un transformer denso, un MoE o un híbrido, ni el número de capas, cabezas de atención o dimensión oculta. El sufijo "MTP" del nombre sugiere multi-token prediction, y "TURBO" o "Cold Fusion" son etiquetas comerciales del autor del fine-tune sin definición técnica publicada. Tampoco se documentan tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento.

Lo único técnicamente verificable es el pipeline de despliegue: `loom-port` toma el GGUF Q4_K_M sin modificarlo y genera programas `.loom` y kernels específicos para gfx1151, compilados contra el runtime de ROCm/hrx-system con backports propios. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y versiones. El runtime es un borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y el autor indica que hay que compilar `loom-serve` desde el mismo commit de loom-port con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el autor no ha verificado si el modelo emite etiquetas think.
- Reasoning effort: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Decodificación especulativa: no aplicable.

## Casos de uso

- Evaluación de la cadena de herramientas Loom: el propósito principal del paquete es validar que `loom-port` genera programas `.loom` funcionales a partir de un GGUF y que `loom-serve` los sirve correctamente en gfx1151. Útil para desarrolladores que quieran contribuir al ecosistema hrx-loom antes de que exista una release estable.
- Inferencia local en AMD Ryzen AI Max+ 395: el paquete está orientado a Strix Halo con memoria unificada, donde un modelo cuantizado Q4_K_M de 27B declarados cabe en memoria sin GPU discreta. La configuración `--pool_backing=fixed` reserva el pool de memoria por adelantado para evitar crecimiento elástico.
- Servidor de chat interno con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (por ejemplo, herramientas que hablan el protocolo OpenAI) contra un modelo local sin depender de servicios en la nube, siempre que se acepte una concurrencia de 1.
- Pruebas de rendimiento comparativas frente a llama.cpp: el paquete define puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar Loom con llama.cpp sobre el mismo GGUF; aunque en esta publicación todas aparecen sin medir, el artefacto sirve como base para ejecutar esa comparativa.
- Experimentación con fine-tunes comunitarios "uncensored" en hardware AMD: para investigadores que quieran estudiar el comportamiento de modelos sin filtros de seguridad en un entorno local aislado, con la advertencia de que la licencia MIT no exime de responsabilidad sobre el uso.
- Integración en pipelines de CI para verificación de kernels: los tests unitarios de kernels generados (`kernel_tests`) pueden ejecutarse contra implementaciones de referencia para detectar regresiones en la generación de código de Loom.
- Reproducción de artefactos: `loom-fetch` verifica sha256 de los ficheros fijados en `model.json.lock`, lo que permite auditar que los pesos y el tokenizador coinciden con los declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir todavía", y todas las puertas de correctitud aparecen marcadas como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo se distribuye en Q4_K_M y el nombre indica 27B parámetros; como referencia orientativa, un Q4_K_M de 27B ocupa del orden de 15-17 GB de pesos, pero el dato no está confirmado en la documentación.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. El paquete está compilado específicamente contra ROCm/hrx-system para ese objetivo.
- GPU NVIDIA: no soportadas por este paquete; Loom en esta publicación apunta a `amdgpu://`.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit indicado de loom-port) o Lemonade (`lemonade pull loom-draft/...`), con la advertencia de que hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas sin el backport.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de completiones GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria de antemano.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

No disponible. La documentación no incluye comparativas con otros modelos de la misma categoría, y no hay datos de rendimiento que permitan establecer una comparación fundamentada. Como referencia estructural, el paquete es un artefacto de despliegue alternativo a llama.cpp para el mismo GGUF, no un modelo distinto: la comparación relevante sería Loom frente a llama.cpp sobre el checkpoint `DavidAU/Qwen3.8-27B-...-GGUF`, pero esa comparativa está sin medir en esta publicación.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit de loom-port (`c78994a957`) con backports; ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavía sin compilar `loom-serve` desde ese commit.
- Cero evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo. No hay verificación de que las salidas coincidan con llama.cpp.
- Concurrencia limitada a 1 petición: no apto para cargas con múltiples usuarios simultáneos.
- Límite de salida de 4.096 tokens por respuesta según el preset.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí lo admite.
- Tool calling, modo thinking, reasoning effort y muestreo sin determinar: no se puede asumir que funcionen en producción.
- Modelo subyacente con etiqueta "Uncensored" y "Heretic": probablemente con filtros de seguridad reducidos o eliminados; riesgo elevado de generar contenido inapropiado y de alucinación sin las salvaguardas habituales. La licencia MIT no exime de responsabilidad legal sobre el uso.
- Sesgos conocidos: no documentados; al ser un fine-tune comunitario sin model card técnica, no hay información sobre sesgos, datos de entrenamiento ni idiomas.
- Idiomas soportados: no disponibles.
- Tamaño del repositorio de 0,0 GB y cero descargas: el paquete puede estar incompleto o no haber sido validado por terceros.
- Los resultados de búsqueda web obtenidos corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, no al runtime Loom de AMD; no son fuentes válidas para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-loom
- Modelo base (GGUF): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
