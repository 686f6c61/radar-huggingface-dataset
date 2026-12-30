# KKartikos/NEXORA-Next-80B

## Resumen

NEXORA Next 80B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 79.674.391.296 parámetros totales, publicado por el usuario de Hugging Face KKartikos y distribuido exclusivamente como un único archivo GGUF cuantizado. Según la model card, está construido sobre la arquitectura Qwen3-Next, identificada como `qwen3next` en el encabezado del propio GGUF, y declara una longitud de contexto de 262.144 tokens leída también de esos metadatos.

El repositorio contiene un solo archivo de pesos, `NEXORA-Coder-Q3_K_M.gguf`, de 39,80 GB, orientado a inferencia local con llama.cpp. La nomenclatura interna del archivo ("Coder") y el tamaño del repositorio (39,8 GB) sugerían un enfoque a generación de código, pero la model card no describe ni confirma esa especialización más allá del nombre del archivo. El modelo se presenta como conversacional y compatible con endpoints.

Su relevancia es limitada y debe evaluarse con cautela: el repositorio tiene 282 descargas y 1 like, la licencia figura como "pending-upstream-verification" (licencia sin verificar respecto al modelo original), no se publican idiomas soportados, no se documenta el número de parámetros activos por token y no se aporta ningún benchmark. Todos los datos disponibles proceden del encabezado GGUF y de la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3next` (arquitectura Qwen3-Next, según el GGUF y la model card) |
| Parámetros totales | 79.674.391.296 (≈79,67 B), según metadatos del Hub |
| Parámetros activos | no disponible (la model card indica que es una fracción del total por enrutamiento MoE, sin cifra) |
| Longitud de contexto | 262.144 tokens (según encabezado GGUF) |
| Tipos de cuantización | Q3_K_M (único archivo publicado: `NEXORA-Coder-Q3_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | "other", con nombre `pending-upstream-verification` (pendiente de verificar frente al modelo original) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Otros metadatos del Hub: pipeline `text-generation`, librería `gguf`, etiquetas `llama-cpp`, `quantized`, `conversational`, `endpoints_compatible` y `arxiv:2310.06825`. Tamaño total del repositorio: 39,8 GB. Creado el 2026-12-05 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La model card describe el modelo como un mixture-of-experts construido sobre la arquitectura Qwen3-Next, con el identificador `qwen3next` en el encabezado GGUF. El modelo almacena 79,67 B de parámetros totales y, en cada token, activa únicamente una fracción de ellos mediante enrutamiento MoE; la model card insiste explícitamente en que ambos números son reales y no intercambiables, pero no aporta el valor de parámetros activos. El contexto declarado es de 262.144 tokens, también procedente del encabezado GGUF.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el proceso de cuantización a Q3_K_M ni la procedencia de los pesos originales en precisión completa. La única referencia técnica externa es el paper `arxiv:2310.06825`, asociado en las etiquetas del Hub, que no se detalla en la model card.

## Capacidades

- Generación de texto conversacional, con plantilla de chat compatible con `llama-cli -cnv` y `llama_cpp.Llama.create_chat_completion`.
- Contexto largo de hasta 262.144 tokens según los metadatos, aunque la propia model card recomienda en sus ejemplos configuraciones mucho menores (`-c 8192`, `n_ctx=4096`) por motivos de memoria.
- Enfoque declarado por el nombre del archivo hacia código ("NEXORA-Coder"), sin confirmación explícita en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia local con llama.cpp y soporte de descarga selectiva del archivo único mediante `hf download`.

## Casos de uso

- Inferencia local en un único archivo: el repositorio publica un solo GGUF de 39,80 GB que se descarga con un comando y se carga en llama.cpp con `llama-cli -m` o `llama_cpp.Llama`, lo que simplifica el despliegue en máquinas con GPU de gran memoria.
- Procesamiento de documentos largos: con un contexto declarado de 262.144 tokens, el modelo puede encajar análisis de contratos, informes extensos o bases de código completas en una sola ventana, siempre que la memoria disponible permita sostener esa longitud.
- Asistencia conversacional multi-turno: la etiqueta `conversational` y los ejemplos con `create_chat_completion` permiten montar un chat con historial en aplicaciones de soporte interno o prototipos de asistentes.
- Experimentación con modelos MoE de gran tamaño: útil para investigadores que quieran probar el comportamiento de un MoE de ~80 B en cuantización Q3_K_M y comparar latencia y perplejidad frente a sus propias cuantizaciones.
- Generación de código en prototipos: si se confirma la especialización del nombre del archivo, serviría para autocompletado y generación de fragmentos de código en entornos de desarrollo locales sin conexión a la nube.
- Evaluación de compatibilidad de llama.cpp con la arquitectura `qwen3next`: el modelo sirve como caso de prueba para verificar que la build instalada soporta esta arquitectura antes de invertir en un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q3_K_M ocupa 39,80 GB; la model card propone una planificación de memoria de aproximadamente 49,8 GB (tamaño del archivo más un 25 % de margen).
- Memoria para contexto largo: a mayor longitud de contexto, mayor consumo de KV cache; la model card usa ejemplos con 4.096 y 8.192 tokens en lugar del máximo de 262.144, lo que sugiere que el contexto completo exige mucha más memoria no cuantificada.
- GPU recomendadas: el detalle se remite a `docs/HARDWARE.md`, no incluido en la información disponible. Por tamaño de archivo, encaja en GPUs de 80 GB (A100, H100) y, con cuantizaciones menores, en GPUs de 48 GB.
- ¿Cabe en consumer GPU? No con la cuantización publicada: el archivo de 39,80 GB más el margen de memoria supera cualquier GPU de consumo actual; la model card sugiere cuantizaciones más pequeñas sin detallarlas.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-cpp-python`) es el runtime documentado. También se menciona un cuaderno (`notebook.ipynb`) ejecutable en Google Colab o Kaggle. No se documenta vLLM, Ollama ni TGI, y la model card indica que la Hosted Inference API no es aplicable a un repositorio solo GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| NEXORA Next 80B | 79,67 B totales (activos no disponibles) | 262.144 tokens | GGUF (Q3_K_M) | other, pendiente de verificar | no disponible |
| Qwen3-Next (arquitectura base) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible |
| Alternativas MoE de ~80 B | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible |

La información disponible solo permite situar este modelo como un derivado de la arquitectura Qwen3-Next. No se aportan datos de modelos comparables ni métricas propias, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia sin verificar: aparece como `other` con el nombre `pending-upstream-verification`, lo que significa que la licencia del modelo original no está confirmada; no debe usarse en producción comercial sin aclarar antes los términos.
- Origen de los pesos no documentado: no se explica si se trata de un fine-tuning, una conversión o una cuantización de un modelo existente; el nombre del archivo ("Coder") no está respaldado por documentación.
- Parámetros activos desconocidos: al ser MoE, no saber cuántos parámetros se activan por token impide estimar coste computacional real y latencia.
- Sin benchmarks: no exist
