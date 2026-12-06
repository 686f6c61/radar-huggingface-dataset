# mu2solutions/Molmo2-4B-GGUF

## Resumen

Molmo2-4B es un modelo multimodal abierto desarrollado por el Allen Institute for AI (Ai2) que combina un codificador visual SigLIP con un backbone de texto Qwen3-4B. Resuelve la tarea de image-text-to-text (comprensión y descripción de imágenes con generación de lenguaje natural) manteniendo una licencia Apache 2.0 totalmente permisiva, algo poco habitual en modelos de visión-lenguaje de esta calidad. El repositorio aquí descrito es una conversión a GGUF publicada por Mu2 Solutions, no el modelo original.

La relevancia de esta ficha concreta reside en que permite ejecutar el modelo en llama.cpp, algo que el repositorio upstream todavía no soporta de forma nativa. La conversión separa el backbone de texto (cuantizado a Q4_K_M, 2,72 GB) del proyector visual (F16, 881 MB), lo que posibilita despliegues con requisitos de memoria moderados. El modelo completo cuenta con 4.411.475.456 parámetros según los safetensors del modelo base.

Es importante señalar que esta conversión GGUF requiere un fork experimental de llama.cpp mantenido por Mu2 Solutions, ya que el grafo visual de Molmo2 no está integrado en el repositorio oficial. Esto condiciona su uso en producción y debe tenerse en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (codificador visual) + proyector de cross-attention con pooling + Qwen3-4B (backbone de texto, arquitectura `qwen3`) |
| Parametros totales | 4.411.475.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de verificacion usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (texto), F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); MIT (runtime y conversor del fork) |
| Formato de pesos | GGUF (texto Q4_K_M + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Molmo2-4B emplea una arquitectura multimodal compuesta por un codificador visual SigLIP (ViT) seguido de un proyector de cross-attention con pooling y un proyector SwiGLU, que alimenta un backbone de texto Qwen3-4B (arquitectura `qwen3`). La conversión GGUF preserva esta estructura: el mmproj contiene 315 tensores que incluyen el ViT SigLIP, el proyector de cross-attention con pooling y el proyector SwiGLU, con tensores separados `mm.pool.k` / `mm.pool.v` y la fila `mm.image_patch_add` precalculada. La plantilla de chat se ha incrustado desde el repositorio de origen.

La conversión se realizó desde `allenai/Molmo2-4B` en la revisión `042abfa7a388` (congelada el 2026-01-23), usando el conversor HF-to-GGUF de llama.cpp con el conversor visual Molmo2 de Mu2 en el commit `c3d25ece9`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento sobre el backbone Qwen3-4B.
- Comprensión de imágenes y generación de descripciones en lenguaje natural (image-text-to-text).
- Lectura de texto en imágenes (OCR implícito): la verificación muestra que el modelo identificó correctamente letras, colores y disposición de un logotipo corporativo.
- Conversación multi-turno (pipeline `conversational`, plantilla de chat incrustada).
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes: el modelo genera descripciones en una frase o párrafos a partir de una imagen, útil para alt-text accesible, catalogación de imágenes o generación de metadatos. La verificación del autor confirma lectura correcta de un logotipo con letras y colores.
- Extracción de texto en imágenes (OCR): lectura de wordmarks, etiquetas, tickets o documentos escaneados, aprovechando la capacidad demostrada de identificar letras y disposición.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes en pipelines de revisión, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Asistentes de accesibilidad: generación de descripciones para personas con discapacidad visual, ejecutables en hardware modesto gracias a la cuantización Q4_K_M (2,72 GB de texto).
- Investigación en visión-lenguaje: experimentación con un modelo multimodal abierto y permisivo, con pesos GGUF que permiten reproducibilidad y ajuste fino posterior.
- Despliegue en entornos con GPU consumer: la separación texto/proyector permite cargar el backbone en GPU y el proyector en CPU (`--no-mmproj-offload`), reduciendo la VRAM necesaria.
- Prototipado de pipelines image-text-to-text: integración en aplicaciones que necesiten un VLM local sin dependencia de APIs externas, siempre que se acepte el fork experimental de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento medidos son de la verificación del autor:

| Prueba | Entorno | Resultado |
|---|---|---|
| Codificación visual (1 vista 378x378) | Intel i3-2100, sin GPU, sin F16C | 490.705 ms (~8 min) |
| Codificación visual + generación | CPU con `--no-mmproj-offload` | 9,6 s de codificación CPU (re-verificación 2026-12-05) |
| Generación de descripción | CPU, `-c 4096 -t 4 -n 40 --temp 0` | Descripción correcta de un logotipo corporativo |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de texto Q4_K_M ocupa 2,72 GB y el proyector F16 881 MB; en total ~3,6 GB de pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU (Intel i3-2100) y un fallo en Intel Arc A770 con Vulkan.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: llama.cpp mediante el fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936` (basada en el build upstream `b11936`); binario `llama-mtmd-cli`. No compatible con builds upstream de llama.cpp ni, presumiblemente, con vLLM, TGI u Ollama en su estado actual.
- Latencia y throughput: codificación visual CPU-bound (8 min en i3-2100 sin F16C; 9,6 s en la re-verificación). El offload del codificador visual a Vulkan (Intel Arc A770) provoca segfault en `GGML_OP_GET_ROWS` dentro de `clip_image_batch_encode`; se debe usar `--no-mmproj-offload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| Molmo2-4B (esta conversion) | 4,41 B | no disponible | Apache 2.0 | Solo fork de Mu2 | Requiere llama.cpp experimental |
| Qwen3-4B (backbone de texto) | ~4 B | no disponible | Apache 2.0 | Upstream llama.cpp | Solo texto, sin visión |
| Modelos VLM de ~4B de otros proveedores | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Requiere un fork experimental de llama.cpp (`MuataSr/llama.cpp`, rama `molmo2-frozen-b11936`); el repositorio upstream `ggml-org/llama.cpp` no soporta el grafo visual de Molmo2 (verificado en el build 12359).
- El offload del codificador visual a Vulkan provoca un segfault en `GGML_OP_GET_ROWS`; es obligatorio usar `--no-mmproj-offload` para mantener el proyector en CPU.
- La codificación visual en CPU es muy lenta en hardware antiguo (unos 8 minutos por vista 378x378 en un i3-2100 sin F16C); un hardware moderno o GPU cambia el rendimiento en órdenes de magnitud, pero no se documentan cifras.
- Los proyectores F16 anteriores con layout fusionado `mm.pool.kv` no cargan en el soporte actual; hay que sustituirlos por la versión corregida.
- La verificación de generación visual está pendiente en el modelo de 8B (no resuelta según el autor); esta ficha corresponde al 4B.
- Riesgo de alucinación: no documentado explícitamente, pero inherente a los modelos generativos; la verificación del autor muestra una lectura correcta en un caso concreto, no una garantía general.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia: Apache 2.0 en pesos y MIT en runtime/conversor, sin restricciones adicionales para uso comercial; aun así, conviene verificar la licencia del modelo base `allenai/Molmo2-4B` en su repositorio original.
- Advertencia de producción: al depender de un fork no upstream, la estabilidad y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mu2solutions/Molmo2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-4B
- Fork de llama.cpp: https://github.com/MuataSr/llama.cpp
- Rama del fork: `molmo2-frozen-b11936`
- Notas de layout de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Informe del fallo Vulkan: https://github.com/MuataSr/llama.cpp/blob/molmo2-v1/docs/molmo2-vulkan-vision-crash.md
- Conversor: `conversion/molmo2.py` en el árbol del fork
- Guía de compilación: `docs/build.md` en el árbol del fork
