# Lysandra999/Senik-Core-4B-GGUF

## Resumen

Senik-Core-4B-GGUF es un modelo conversacional multimodal (texto y visión) de 4.000 millones de parámetros, publicado por el usuario Lysandra999 en formato GGUF y pensado para ejecutarse en local. Forma parte del sistema **Senik v1.0**, donde actúa como nodo por defecto en Jetson y dispositivos edge (puerto `:8082`), con un enfoque "local-first" y de "companion" (asistente conversacional persistente).

El repositorio incluye pesos cuantizados en `Q4_K_M` (2,55 GB por fichero) y un proyector multimodal `mmproj` en `Q8_0`, lo que permite desplegarlo con `llama.cpp` / `llama-server` en hardware modesto. La información pública es muy escasa: la model card no detalla arquitectura interna, datos de entrenamiento, idiomas ni benchmarks, y la licencia se declara únicamente como `other` sin texto asociado.

Su relevancia actual es limitada pero concreta: encaja en el nicho de asistentes multimodales pequeños ejecutables en edge (Jetson), con integración directa en un stack propio (`senik init --download-models`) y compatibilidad con la API de `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo tipo transformer, inferido por el uso de `mmproj` y `llama.cpp`) |
| Parametros totales | 4B (según el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de `llama-server -c 8192`) |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q8_0 (proyector multimodal `mmproj`) |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | GGUF (también se listan tags `safetensors`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo: la model card únicamente indica que es un modelo de "companion, reasoning, and multimodal vision" y que se ejecuta mediante `llama.cpp` con un proyector multimodal separado (`senik-core-4b-mmproj-q8_0.gguf`). La presencia de un `mmproj` es coherente con una arquitectura de tipo LLM + encoder visual proyectado al espacio de embeddings del modelo de lenguaje, pero no se especifica el encoder visual ni el LLM base.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El nombre de fichero `v6` / `v7` sugiere iteraciones internas del autor, pero no se documenta qué cambia entre versiones. Se menciona el uso de `imatrix` (según los tags), lo que indica que las cuantizaciones se generaron con matrices de importancia calculadas sobre un corpus de calibración, aunque no se detalla cuál.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Razonamiento ("reasoning" según la model card, sin detalles del mecanismo).
- Capacidades multimodales de visión mediante el proyector `mmproj` (`Q8_0`).
- Rol de "companion": asistente persistente orientado a interacción continua.
- Compatibilidad con el servidor de `llama.cpp` (`llama-server`), lo que habilita la API compatible con OpenAI (`endpoints_compatible`).
- Ejecución local-first en nodos edge (Jetson) y puertos configurables (`:8082`).
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y multi-step reasoning: no disponible (no se menciona).
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- **Asistente personal en edge (Jetson / mini-PC):** el modelo está diseñado como "companion" por defecto en el nodo `:8082` de Senik v1.0. Se desplegaría con `llama-server -c 8192` y el `mmproj` cargado, ofreciendo conversación multi-turno con contexto de 8K tokens en hardware sin GPU dedicada.
- **Descripción y análisis de imágenes en local:** el proyector `mmproj` permite pasar imágenes al modelo sin salir del dispositivo. Útil en escenarios de privacidad (documentos, capturas, fotos de producto) donde no se quiere enviar datos a la nube.
- **Integración en pipelines propios con API compatible OpenAI:** al exponerse vía `llama-server`, cualquier cliente que hable con la API de OpenAI puede apuntar a `http://host:8082/v1` y consumir el modelo sin cambiar código.
- **Prototipado rápido de asistentes conversacionales:** con un único fichero `Q4_K_M` de 2,55 GB y un `mmproj`, se puede levantar un asistente funcional en minutos con `llama.cpp`, ideal para demos y pruebas de concepto.
- **Automatización de tareas con contexto medio (8K):** resúmenes de conversaciones, extracción de información de documentos cortos o clasificación de texto con instrucciones, aprovechando la ventana de 8192 tokens.
- **Despliegue en flotas de dispositivos edge:** el instalador `senik init --download-models` facilita aprovisionar varios nodos con los mismos pesos, útil para entornos de laboratorio o domótica con múltiples dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM para inferencia (Q4_K_M):** aproximadamente 2,55 GB de pesos + overhead de contexto (8K tokens) y del proyector `mmproj` `Q8_0`. En la práctica, entre 3,5 y 5 GB de memoria total según backend y longitud de contexto.
- **GPU recomendadas:** no se especifican. Por tamaño, cabría en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) y, por supuesto, en A100/H100 si se quiere throughput alto.
- **Consumer GPU:** sí, cabe en GPUs de gama media con 6 GB o más; también puede ejecutarse en CPU con `llama.cpp`.
- **Edge:** el caso de uso declarado es Jetson (nodo `:8082`), lo que sugiere ejecución en ARM con aceleración opcional.
- **Opciones de despliegue:** `llama.cpp` / `llama-server` (documentado), `Ollama` (compatible con GGUF, no documentado por el autor), `vLLM` (no soporta GGUF de forma nativa, no recomendado), `TGI` (no disponible para GGUF).
- **Latencia y throughput:** no disponibles. El ejemplo de la model card usa `-np 1` (un solo slot) y `--no-mmproj-offload`, lo que sugiere que el autor prioriza estabilidad sobre paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Senik-Core-4B-GGUF | 4B (no verificado) | 8192 | Sí (mmproj) | other | Hugging Face (GGUF) |
| Qwen2.5-VL-3B | 3B | 32K+ | Sí | Apache 2.0 (según versión) | Hugging Face |
| Llama 3.2 3B Vision | 3B | 128K | Sí | Llama Community License | Hugging Face |
| Gemma 3 4B | 4B | 128K | Sí | Gemma Terms | Hugging Face |

Nota: los datos de los modelos comparables son orientativos y pueden variar según la versión concreta; no se dispone de benchmarks del modelo Senik para comparar rendimiento.

## Limitaciones y advertencias

- **Licencia ambigua:** se declara `other` sin texto de licencia publicado. No se puede asumir uso comercial sin contactar con el autor.
- **Documentación mínima:** no hay información sobre arquitectura, datos de entrenamiento, idiomas ni evaluación. El riesgo de comportamiento impredecible en producción es alto.
- **Riesgo de alucinación:** no evaluado; al no haber benchmarks ni model card detallada, no se puede estimar la fiabilidad factual.
- **Contexto limitado:** 8192 tokens es reducido frente a los 32K-128K de modelos comparables de 2025-2026.
- **Idiomas no declarados:** no se garantiza soporte de castellano ni de otros idiomas; probablemente entrenado principalmente en inglés.
- **Versiones `v6` y `v7` coexistentes:** la model card no aclara qué cambia entre ambas; usar `v7` sin validación previa es arriesgado.
- **Advertencia de Hugging Face:** el recuento de parámetros no está verificado; el tamaño real podría diferir del indicado en el nombre.
- **Uso de `--no-mmproj-offload`:** el ejemplo oficial desactiva el offload del proyector multimodal, lo que puede implicar que la visión se ejecuta en CPU y con mayor latencia.
- **Popularidad muy baja:** 3 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/Lysandra999/Senik-Core-4B-GGUF
- Repositorio `llama.cpp`: https://github.com/ggerganov/llama.cpp
- Documentación de `llama-server`: https://github.com/ggerganov/llama.cpp/tree/master/tools/server
