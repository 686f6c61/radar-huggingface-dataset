# kaushik-harsh-99/Svera2-490M-GGUF

## Resumen

Svera 2 (490M) en formato GGUF es la versión cuantizada y lista para `llama.cpp` (build b13852 o superior) del modelo multimodal `kaushik-harsh-99/Svera2-490M`, un modelo de decisión y evaluación de imagen y texto de 490 millones de parámetros (387.077.696 parámetros reales según los metadatos del Hub). El autor es kaushik-harsh-99 y se publica bajo licencia Apache 2.0. Su propósito explícito es servir como "decision-model" o "judge" para pipelines de evaluación multimodal, RAG y benchmarking, no como un modelo generativo de propósito general.

El repo ofrece 9 archivos GGUF (aunque la tabla de variantes lista 7 de forma explícita) con rangos de peso que van de 279,1 MiB a 743,8 MiB para el backbone, más un proyector multimodal (`mmproj`) aparte de 108,3 MiB (Q8_0) o 195,5 MiB (F16), lo que sitúa el paquete completo entre 0,38 y 0,93 GiB. Esto permite ejecutarlo en CPU o en GPUs de gama baja sin cadena de dependencias de PyTorch ni SciPy, ya que también se distribuye una cabeza de decisión `decision_head.safetensors` de 2,16 MB en FP32 que debe mantenerse sin cuantizar.

Su relevancia radica en la relación rendimiento/tamaño: según los benchmarks publicados por el autor en la model card, el modelo de 490M supera a Qwen2.5-VL-7B en la media de precisión de 4 benchmarks (57,76 frente a 53,82) y obtiene 69,77 de precisión en VL-RewardBench, por encima del 65,8 de GPT-4o, con un coste de despliegue de menos de 1 GiB de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; los tags indican backbone de la familia Qwen (`qwen35`) y pipeline multimodal image-text-to-text. La model card indica `qvac/VisionPsy2-490M` como backbone |
| Parametros totales | 387.077.696 (metadatos del Hub); el autor lo etiqueta como 490M |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendado provisional), Q4_0, Q3_K_M. El `mmproj` se ofrece en F16 (195,5 MiB) y Q8_0 (108,3 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para `llama.cpp` (b13852+) más `decision_head.safetensors` en FP32 (2,16 MB) sin cuantizar |
| Tamano del repo | 3,2 GB |
| Libreria | gguf |
| Modelo base | kaushik-harsh-99/Svera2-490M |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna ni los datos de entrenamiento en la información disponible. Los metadatos y la model card únicamente permiten inferir que se trata de un modelo multimodal de imagen y texto con backbone de la familia Qwen (tag `qwen35`) y que el modelo base declarado en la familia es `qvac/VisionPsy2-490M`. No se indica número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

El elemento técnico diferencial de la publicación es el pipeline de cuantización: el backbone conversacional se distribuye en GGUF para `llama.cpp`, mientras que la cabeza de decisión (`decision_head.safetensors`, 2,16 MB en FP32) se mantiene sin cuantizar para preservar la salida de puntuación. Los datos de paridad de cuantización están marcados como "pending" en la model card, con Q4_K_M y `mmproj-F16` como configuración recomendada provisional. Como referencia de la familia, el autor cita para el modelo Svera 2 de 2B una paridad Q8_0 con coseno 0,9998. La versión GGUF de 490M se describe como aproximadamente 4 veces más pequeña que la de 2B.

## Capacidades

- Evaluación y juicio multimodal de pares imagen-texto: etiquetado como "decision-model", orientado a producir veredictos o puntuaciones sobre respuestas generadas.
- Evaluación de respuestas de modelos (reward/judge): se evalúa en VL-RewardBench, MMRB v1, MMRB2, Multi-Crit y Omni-RewardBench.
- Integración con RAG: los tags y las pruebas de estrés del autor indican tolerancia a documentos recuperados irrelevantes.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante el `mmproj` distribuido aparte.
- Ejecución conversacional: el tag `conversational` está presente.
- Inferencia sin PyTorch ni SciPy, mediante `llama.cpp` b13852+.
- Despliegue compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento explícito: no disponible.
- Vision, audio y otras modalidades: solo imagen confirmada; audio no disponible.

## Casos de uso

- Evaluación automatizada de respuestas multimodales en pipelines de benchmarking: el modelo actúa como juez que puntúa respuestas a partir de una imagen y un texto, con un coste de almacenamiento inferior a 1 GiB, lo que permite ejecutarlo junto al modelo evaluado en la misma máquina.
- Filtrado de contenido en pipelines de RAG multimodal: el modelo puede descartar documentos recuperados irrelevantes antes de pasarlos al modelo generador; la model card reporta un 95,0 % de veredictos inalterados al añadir dos pasajes irrelevantes en el modelo de la familia.
- Control de calidad en generación de descripciones de imagen: se usa para detectar descripciones incorrectas o alucinadas comparando la imagen original con la descripción generada; según la model card del 2B, la precisión cae 26 puntos porcentuales cuando la imagen se sustituye por una incorrecta.
- Evaluación de robustez frente a prompts maliciosos: el autor reporta que el 98,3 % de los veredictos correctos se mantuvieron ante prompts trampa, lo que resulta útil para auditar sistemas de moderación o juez antes de desplegarlos.
- Inferencia en entornos sin GPU o con recursos muy limitados: el rango de 0,38 a 0,93 GiB permite ejecutar el modelo completo en CPU, en Raspberry Pi de gama alta o en nodos de borde, para tareas de juicio multimodal en local.
- Preprocesado y etiquetado de datasets de visión-lenguaje: como modelo pequeño cabe en la misma GPU que los modelos de mayor tamaño y se puede usar para etiquetar, filtrar o seleccionar ejemplos de entrenamiento a bajo coste.
- Integración en CI/CD para evaluación de regresiones multimodales: el par `llama.cpp` + `decision_head` en FP32 permite empaquetar el juez dentro de la imagen del pipeline sin dependencias de Python pesadas.

## Benchmarks y rendimiento

Datos publicados en la model card para Svera 2 (490M) en comparación con la familia y con modelos externos:

| Modelo (tamaño) | VL-RewardBench (Acc) | MMRB v1 (Acc) | MMRB2 (Reas.) | Multi-Crit (OE Avg) | Omni-RB (TI2T) | MM-JudgeBias (0-1) | Acc Avg (1-5) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Svera 2 (2B, 1 pase) | 75,06 | 76,59 | 61,97 | 51,93 | 56,51 | 0,6931 | 64,41 (5/5) |
| Svera 2 (490M, 1 pase) | 69,77 | pendiente (60,04 % parcial) | 56,02 | 53,40 | 51,86 | 0,5885 | 57,76 (4/4) |
| GPT-5 (API) | 81,7 | — | 70,2 | 68,5 | — | 0,616 | 73,47 (3/5) |
| Gemini-2.5-Pro (API) | 79,6 | 63,3 | 66,6 | 63,7 | — | 0,869 | 68,29 (4/5) |
| Gemini-2.5-Flash (API) | 78,6 | — | 57,5 | 62,6 | — | 0,761 | 66,22 (3/5) |
| GPT-4o (API) | 65,8 | 72,0 | 51,9 | 69,6 | 61,7 | — | 64,20 (5/5) |
| Qwen2.5-VL-72B | 62,3 | 63,5 | 50,0 | 63,8 | 61,2 | — | 60,16 (5/5) |
| Qwen3-VL-8B | 62,9 | — | 54,6 | 54,2 | — | 0,655 | 57,22 (3/5) |
| Qwen2.5-VL-7B | 58,2 | 56,0 | 47,5 | 54,4 | 53,0 | — | 53,82 (5/5) |
| LLaVA-Critic-7B | 54,1 | 56,0 | — | 45,7 | — | 0,647 | 51,93 (3/5) |

El autor indica que el resultado de MMRB v1 para 490M está pendiente de los splits `safety` y `vqa` (2.270 de 4.711 pares, 60,04 % parcial) y que por ello queda excluido de la media de 4 de 4 benchmarks. Afirma que el 490M supera a Qwen2.5-VL-7B en 4,48 puntos porcentuales en la media de 4 benchmarks, a GPT-4o en VL-RewardBench y MMRB2, y al 2B en Multi-Crit (53,40 frente a 51,93).

Pruebas de estrés reportadas para el modelo de la familia (2B, referencia): 98,3 % de veredictos correctos mantenidos ante prompts trampa (1 de 59 cambió), 95,0 % de veredictos sin cambios al añadir dos pasajes irrelevantes (89,0 % de puntuaciones dentro de ±5 puntos, media de |Δ| = 2,8 puntos, n=100), y caída de precisión en MMRB2 de 69,0 % con la imagen real a 46,0 % con imagen negra y 43,0 % con imagen errónea. Coste declarado de referencia para la familia: 32 dólares por millón de evaluaciones con el modelo de 2B.

No hay benchmarks pendientes de publicar para la paridad de cuantización del 490M, por lo que los resultados anteriores se refieren al modelo sin cuantizar, no a cada variante GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GiB en el paquete completo. El rango de pesos del backbone es de 279,1 MiB (Q3_K_M) a 743,8 MiB (F16); con `mmproj` añadido, el paquete completo ocupa entre 0,38 y 0,93 GiB según la combinación elegida. La configuración recomendada provisional (Q4_K_M + `mmproj-F16`) ocupa 499,0 MiB (0,49 GiB).
- GPU recomendadas: no se detallan requisitos específicos en la información disponible. Dado el tamaño, cualquier GPU con más de 1 GiB de VRAM es suficiente; en la práctica no es necesario recurrir a A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer desde hace más de una década (GTX series, RTX series, integradas con al menos 1 GiB de memoria unificada/compartida).
- Opciones de despliegue: `llama.cpp` (build b13852 o superior) con soporte para `mmproj`; el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints de `llama.cpp`. No se indica soporte para vLLM, Ollama ni TGI en la información disponible.
- Espacio en disco: el repo completo ocupa 3,2 GB, pero solo es necesario descargar la variante elegida y el `decision_head.safetensors` de 2,16 MB.
- Latencia y throughput: no disponibles de forma específica para el 490M. La model card menciona una referencia de coste de 32 dólares por millón de evaluaciones para el 2B y describe el 490M como aproximadamente 4 veces más pequeño.

## Comparativa con modelos similares

| Aspecto | Svera 2 (490M) GGUF | Svera 2 (2B) GGUF | Qwen2.5-VL-7B | LLaVA-Critic-7B |
|---|---|---|---|---|
| Parámetros | 490M (387,1M reales) | 2B | 7B | 7B |
| Contexto | No disponible | No disponible | No disponible en la fuente | No disponible en la fuente |
| VL-RewardBench | 69,77 | 75,06 | 58,2 | 54,1 |
| MMRB2 | 56,02 | 61,97 | 47,5 | — |
| Acc Avg (1-5) | 57,76 (4/4) | 64,41 (5/5) | 53,82 (5/5) | 51,93 (3/5) |
| Licencia | Apache 2.0 | LFM Open v1.0 | No disponible | No disponible |
| Formato GGUF | Sí (9 variantes) | Sí | Existen versiones comunitarias, no verificadas en la fuente | Existen versiones comunitarias, no verificadas en la fuente |
| Disponibilidad | Repo HF público | Repo HF público | Repo HF público | Repo HF público |

La familia del propio autor (490M frente a 2B) llama la atención porque en Multi-Crit el modelo de 490M obtiene un resultado mejor (53,40 frente a 51,93) mientras que en el resto de benchmarks está por debajo; el autor destaca este hecho en la model card. Los datos de esta comparativa proceden exclusivamente de la model card del propio autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible. El autor publica una métrica de sesgo de juez (MM-JudgeBias = 0,5885 en el 490M), lo que indica que el sesgo del evaluador es un aspecto medido, aunque no se detalla su dirección ni sus efectos.
- Riesgo de alucinación: no se evalúa de forma directa; al ser un modelo de juicio, el riesgo se manifiesta como falsos positivos o negativos en los veredictos en lugar de texto inventado.
- Longitud de contexto no disponible: no se puede dimensionar sin consultar el modelo base `kaushik-harsh-99/Svera2-490M`.
- Idiomas: no disponibles; no hay evidencia de cobertura multilingüe.
- Paridad de cuantización pendiente: los resultados de los benchmarks corresponden al modelo sin cuantizar. Los archivos GGUF están marcados como "fidelity benchmark: pending", por lo que Q3_K_M, Q4_0, Q5_K_M, Q6_K y Q8_0 aún no tienen una medida publicada de cuánto degradan el rendimiento.
- `MMRB v1` incompleto: el resultado de 60,04 % es parcial (2.270 de 4.711 pares) y no debe usarse como cifra final.
- La cabeza de decisión no debe cuantizarse: hay que mantener `decision_head.safetensors` en FP32 para no perder precisión en la puntuación.
- Requisito de versión: los GGUF requieren `llama.cpp` b13852 o superior.
- Modelo de nicho: no es un modelo generativo de propósito general, aunque la etiqueta `conversational` esté presente; su diseño apunta a evaluación y juicio.
- Licencia Apache 2.0: permite uso comercial, pero no se aporta información sobre la licencia del backbone `qvac/VisionPsy2-490M`, que conviene verificar antes de producción.
- Pruebas de estrés publicadas solo para el 2B: los datos de robustez (98,3 % frente a prompts trampa, 95,0 % frente a documentos irrelevantes) corresponden al modelo de 2B de la familia y no al de 490M.
- Repositorio recién publicado: creado y actualizado el mismo día (2026-12-31), sin descargas ni likes en el momento de la consulta y sin validación independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/kaushik-harsh-99/Svera2-490M-GGUF
- Modelo base (pesos sin cuantizar): https://huggingface.co/kaushik-harsh-99/Svera2-490M
- Modelo de la familia de 2B (pesos): https://huggingface.co/kaushik-harsh-99/Svera2-2B
- Modelo de la familia de 2B (GGUF): https://huggingface.co/kaushik-harsh-99/Svera2-2B-GGUF
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp (no enlazado en la model card, referencia obligada por el formato)
