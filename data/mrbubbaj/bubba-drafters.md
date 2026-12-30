# MrBubbaJ/Bubba-Drafters

## Resumen

Bubba-Drafters es un repositorio de Hugging Face publicado por el usuario MrBubbaJ que distribuye los dos modelos "drafter" (borradores) del proyecto BubbaAI, un asistente de IA local para un único PC con Windows: "Bubba 0.8B" (por defecto) y "Bubba 2B" como alternativa. Ambos son conversiones GGUF cuantizadas en Q4_K_M de los modelos upstream Qwen3.5-0.8B y Qwen3.5-2B, con licencia Apache-2.0, y se emplean como modelos borrador para decodificación especulativa dentro del ecosistema llama.cpp/llama-swap que orquesta el proyecto.

El repositorio en sí no aporta pesos nuevos ni cambios en la arquitectura, el tokenizador o los ficheros GGUF: el autor indica explícitamente que los GGUF se usan tal cual se descargan del upstream y que las modificaciones del proyecto se limitan a nombres de visualización, prompts, ficheros de configuración y servicios locales. La relevancia de este repositorio es, por tanto, de empaquetado y trazabilidad de licencias dentro de una familia de ocho ficheros GGUF (unos 12,71 GB en total) repartida en cuatro repositorios.

El metadato de pesos completos del Hub indica 752.393.024 parámetros, cifra coherente con el modelo de 0.8B cuantizado que actúa como borrador por defecto; no se detalla el tamaño del borrador de 2B. No existe ninguna puntuación de calidad publicada para el conjunto Bubba: el autor señala que no hay benchmarks completos y que las cifras de velocidad proceden de una única máquina de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 752.393.024 (metadatos del Hub, coherente con el borrador de 0.8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en este repositorio (el proyecto declara pruebas de velocidad hasta 256k en el modelo principal) |
| Tipos de cuantizacion | Q4_K_M (ambos borradores) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para ambos modelos upstream (Qwen/Qwen3.5-0.8B y Qwen/Qwen3.5-2B); el metadato de licencia del repo no esta declarado |
| Formato de pesos | GGUF (con tecnica imatrix, segun las etiquetas del repo) |

## Arquitectura y entrenamiento

Los ficheros son copias sin modificar de los GGUF publicados por el upstream: `Qwen3.5-0.8B-Q4_K_M.gguf` (532.517.120 bytes) y `Qwen3.5-2B-Q4_K_M.gguf` (1.280.835.840 bytes). El repositorio no documenta arquitectura interna, número de tokens de entrenamiento, composición del dataset, ni si los modelos base recibieron RLHF o DPO; esa información pertenece a las model cards de Qwen. Se menciona el uso de imatrix en las etiquetas y una cuantización Q4_K_M, orientada a un equilibrio tamaño/calidad para ejecución en CPU/GPU con llama.cpp.

La innovación técnica del conjunto no reside en los pesos, sino en su función dentro de BubbaAI: los borradores alimentan un esquema de decodificación especulativa junto al modelo principal "Bubba 4B" (Qwen3.5-4B Q4_K_M) y su cabeza MTP (`mtp-Qwen3.5-4B-Q4_0.gguf`, 436.417.984 bytes). El autor reporta en su máquina de pruebas una mejora de 19,95 a 24,22 tokens/s a 256k de contexto al activar MTP. El proyecto declara no haber modificado pesos, arquitectura ni tokenizador.

## Capacidades

- Generación de texto conversacional en el rol de modelo borrador para decodificación especulativa (drafting) dentro de llama.cpp/llama-swap.
- Dos variantes de compromiso: 0.8B (por defecto, 0.53 GB) para menor coste de cómputo y 2B (1.28 GB) como alternativa de mayor capacidad para el mismo papel.
- Compatibilidad con endpoints compatibles con la API de OpenAI, según las etiquetas del repositorio (`endpoints_compatible`).
- Uso integrado en los modos A a D del proyecto BubbaAI y en la interfaz de chat en `http://127.0.0.1:8089`, con llama-swap en el puerto 8080.
- Capacidades del modelo base (Qwen3.5): no detalladas en este repositorio; este repositorio solo aloja los ficheros de borrador.

## Casos de uso

- Aceleración de la inferencia local del asistente BubbaAI: colocar el fichero del borrador en la carpeta `models` del proyecto permite activar la decodificación especulativa con el modelo principal de 4B, reduciendo el coste por token generado en un PC de un solo usuario.
- Despliegue en GPU de gama media con memoria ajustada: el borrador de 0.8B en Q4_K_M ocupa unos 0.53 GB, por lo que cabe junto al modelo principal y la caché KV q8_0 en una GPU de 12 GB como la RTX 3060 usada en las pruebas del autor.
- Reproducción de la configuración de referencia del autor: el proyecto documenta el conjunto exacto de ocho ficheros GGUF (unos 12,71 GB); este repositorio permite descargar los dos borradores con los nombres esperados por los scripts `download-bubba.cmd` y `download-bubba.sh`.
- Integración en pipelines locales compatibles con la API de OpenAI: al servir los modelos mediante llama-swap, otros clientes locales pueden consumirlos a través de endpoints estándar.
- Evaluación comparativa de borradores de 0.8B frente a 2B: permite medir el efecto de un borrador más grande sobre la tasa de aceptación y la velocidad efectiva, aunque el autor no publica esa comparativa de forma detallada.
- Auditoría de licencias y procedencia: el repositorio incluye `LICENSE`, `NOTICE`, `MODEL-LICENCES.md` y los textos bajo `licences/`, lo que facilita verificar la procedencia Apache-2.0 de Qwen/Qwen3.5-0.8B y Qwen/Qwen3.5-2B.

## Benchmarks y rendimiento

El autor declara de forma explícita que no existe ninguna puntuación de benchmarks de calidad para los modelos Bubba: no hubo ejecuciones públicas completas (cuatro runs detenidos o parciales sin puntuación) ni comparación frontal contra Qwen3.5-4B, y las cifras de las model cards de Qwen son valores de los fabricantes upstream, no resultados de Bubba.

| Medida | Valor | Condiciones |
|---|---|---|
| Velocidad de salida, Bubba 4B a 4k | 74,73 tokens/s | Windows 10, Intel i5-6600K, 32 GB RAM, RTX 3060 12 GB, llama.cpp b13435, Q4_K_M, KV cache q8_0, media de 3 ejecuciones |
| Velocidad de salida, Bubba 4B a 32k | 57,90 tokens/s | Mismas condiciones |
| Velocidad de salida, Bubba 4B a 128k | 32,18 tokens/s | Mismas condiciones |
| Velocidad de salida, Bubba 4B a 256k (sin MTP) | 19,95 tokens/s | Mismas condiciones |
| Velocidad de salida, Bubba 4B a 256k (con MTP) | 24,22 tokens/s | Mismas condiciones |
| Velocidad específica del borrador de 0.8B o 2B | No disponible | No se reporta por separado |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador de 0.8B en Q4_K_M: entorno a 0,53 GB para los pesos, más la caché KV correspondiente al contexto configurado.
- VRAM estimada para el borrador de 2B en Q4_K_M: entorno a 1,28 GB para los pesos, más la caché KV.
- En ejecución conjunta con Bubba 4B (3,03 GB), la cabeza MTP (0,44 GB) y el proyector de imagen (0,37 GB), el conjunto completo requiere aproximadamente 5,7 GB de pesos; la configuración de referencia cabe en una GPU de 12 GB.
- GPU recomendadas: el autor ha probado con una NVIDIA RTX 3060 de 12 GB. No se han publicado pruebas con RTX 4090, A100, H100 ni otras GPU.
- Plataforma validada: Windows 10 (probada únicamente). Linux y macOS no se han probado; los scripts existen pero Windows es la plataforma testada.
- Opciones de despliegue: llama.cpp b13435 y llama-swap, orquestados por los scripts `Start-Bubba.cmd` (Windows) y los equivalentes de `download-bubba.sh` (Linux/macOS).
- Latencia y throughput: solo los valores del modelo principal listados en la tabla de benchmarks; no hay datos de throughput aislados para los borradores y las cifras proceden de una única máquina, sin garantía para otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bubba 0.8B (este repo, borrador por defecto) | 752.393.024 (metadato del Hub) | No disponible | Sin benchmarks de calidad; solo velocidad del modelo principal en una máquina | Apache-2.0 (upstream Qwen/Qwen3.5-0.8B) | GGUF Q4_K_M, 532.517.120 bytes |
| Bubba 2B (este repo, borrador alternativo) | No disponible | No disponible | Sin benchmarks de calidad | Apache-2.0 (upstream Qwen/Qwen3.5-2B) | GGUF Q4_K_M, 1.280.835.840 bytes |
| Qwen3.5-0.8B (upstream) | No disponible en este repositorio | No disponible en este repositorio | Cifras de la model card de Qwen (no reflejadas aquí como resultados de Bubba) | Apache-2.0 | GGUF publicado por Qwen; este repo redistribuye la misma cuantización |
| Qwen3.5-2B (upstream) | No disponible en este repositorio | No disponible en este repositorio | Cifras de la model card de Qwen | Apache-2.0 | GGUF publicado por Qwen; este repo redistribuye la misma cuantización |

La única diferencia relevante frente a los modelos upstream es el nombre de visualización, la configuración de prompts y el papel asignado como borrador dentro del proyecto BubbaAI; los pesos son idénticos.

## Limitaciones y advertencias

- Ausencia total de evaluación de calidad: el autor afirma que no existe ninguna puntuación de benchmarks y que no hay comparación frontal contra Qwen3.5-4B; no se debe asumir ninguna ventaja medible de calidad.
- Rendimiento medido en una sola máquina (i5-6600K, 32 GB RAM, RTX 3060 12 GB) y con llama.cpp b13435; las cifras no son extrapolables a otro hardware ni a otras versiones de llama.cpp.
- Solo se ha probado en Windows; el funcionamiento en Linux y macOS no está verificado aunque existan scripts.
- Los borradores son copias sin modificar de los GGUF de Qwen; cualquier limitación, sesgo o riesgo de alucinación del modelo base Qwen3.5 aplica íntegramente y no está caracterizada en este repositorio.
- Cuestiones de licencia abiertas en el conjunto Bubba (según `MODEL-LICENCES.md`): el propietario debe confirmar con los fabricantes de Qwen si aplica un texto de atribución distinto para los modelos de embedding y reranker, y no se ha fijado ningún tope de ingresos antes de publicar.
- La licencia parece ser la del upstream (Apache-2.0), pero el metadato de licencia del repositorio de Hugging Face no está declarado; conviene revisar `LICENSE`, `NOTICE` y `MODEL-LICENCES.md` antes de un uso comercial.
- Cualquier fichero `.gguf` que no figure en la lista de ocho no forma parte de la descarga oficial ni está cubierto por la lista de licencias del proyecto.
- Uso principal restringido al papel de borrador dentro de BubbaAI; su empleo autónomo como modelo conversacional no está validado ni documentado en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrBubbaJ/Bubba-Drafters
- Proyecto BubbaAI (repositorio Git): https://github.com/RNGBubba/Bubba-Ultra-Hybrid
- Repositorio de la familia con el modelo principal: https://huggingface.co/MrBubbaJ/Bubba-4B
- Repositorio de la familia con el sidecar de código: https://huggingface.co/MrBubbaJ/Bubba-9B
- Repositorio de la familia con los modelos de memoria: https://huggingface.co/MrBubbaJ/Bubba-Memory
- Modelo upstream Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo upstream Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo upstream Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo upstream Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
