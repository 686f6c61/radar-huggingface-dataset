# ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF` es una reedición cuantizada en formato GGUF del modelo `ccore/Qwen3.5-4B-3D-Coder`, un ajuste fino de `Qwen/Qwen3.5-4B` especializado en generación de código Three.js y escenas 3D. La publica el usuario `ggufvault`, que aplica cuantizaciones no lineales de tipo `IQ*` (perfil `i1`, `IQ4_XS`) construidas con llama.cpp e iMatrix, pensadas para reducir el espacio en disco y la VRAM con pérdida mínima de calidad frente al modelo base en precisión completa.

El modelo tiene 4,54 mil millones de parámetros (según la model card) y 4.205.751.296 parámetros registrados en los metadatos del Hub, con arquitectura `Qwen3_5ForConditionalGeneration`. Su interés práctico es que permite ejecutar localmente en hardware de consumo un modelo orientado a código 3D con plantilla de chat ChatML y soporte de llamadas a herramientas, empaquetado en un repositorio de 2,7 GB listo para Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La licencia es Apache 2.0 y el dataset de ajuste declarado es `ccore/ThreeJS-3D-Scenes`. Los datos disponibles son la model card del cuantizador y los metadatos del Hub; no hay información sobre longitud de contexto, idiomas soportados ni benchmarks del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, familia Qwen3.5) |
| Parametros totales | 4,54 B segun model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (perfil i1 con iMatrix; proteccion Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 2,7 GB |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen3.5-4B` y se ajusta por `ccore` sobre el dataset `ccore/ThreeJS-3D-Scenes` para tareas de generación de código Three.js y escenas 3D. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, la clase de la familia Qwen3.5 para modelos con capacidad condicional; la plantilla Jinja2 embebida incluye ramas de conteo y renderizado de imágenes y vídeos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que sugiere soporte multimodal en la arquitectura subyacente, aunque no hay confirmación explícita en la documentación disponible. No se indica el número de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de RLHF o DPO.

La cuantización la realiza `ggufvault` con llama.cpp mediante cuantizaciones no lineales `IQ*` y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil `i1` protege con Q8_0 los tensores de salida y embeddings. Los valores por defecto de muestreo del modelo fuente son `temperature=0.6`, `top_p=0.95`, `top_k=20` y `repetition_penalty=1.0`.

## Capacidades

- Generación de texto y código conversacional, con plantilla ChatML (Qwen, preparada para razonamiento con etiquetas think).
- Generación de código Three.js y descripción de escenas 3D, según el nombre del modelo y el dataset de ajuste.
- Soporte de tool calling / function calling en la plantilla de chat (bloques `<tool_call>` dentro del formato ChatML).
- Uso en pipelines de razonamiento multipaso y agentes, en la medida en que lo permita la ventana de contexto (no publicada).
- Compatibilidad con servidores de inferencia con endpoints compatibles (tag `endpoints_compatible`).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Generación de código Three.js en editor local: el modelo produce snippets de escenas 3D que el desarrollador ejecuta en un navegador con Vite o similar, aprovechando que está ajustado sobre `ccore/ThreeJS-3D-Scenes`.
- Asistente de prototipado 3D dentro de VS Code o LM Studio: una ventana de chat con ChatML permite iterar sobre la escena pidiendo cambios concretos (cámara, luces, materiales).
- Automatización de documentación y ejemplos: generar demos mínimas de Three.js a partir de una descripción textual en un script de CI que valide que el código compila con un linter de JavaScript.
- Integración en agentes de código con herramientas: el soporte de `<tool_call>` permite que un agente llame a funciones de generación o validación de escenas durante un flujo multi-paso.
- Despliegue local con Ollama o llama.cpp para entornos sin acceso a la nube: el perfil `IQ4_XS` (≈2,7 GB de repo) entra en equipos con 8–12 GB de VRAM o incluso solo CPU.
- Traducción y explicación de código de motores 3D: usar el modelo para comentar o refactorizar código existente de Three.js manteniendo el contexto de la conversación.
- Servicio interno con API compatible: exponer el GGUF a través de llama.cpp server o vLLM (si soporta GGUF) para prototipos internos que necesitan generación de código 3D sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una figura del modelo base (`The Bookbinding Bench`) pero no valores numéricos ni comparativas con otros modelos en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,7 GB en cuantización `IQ4_XS`; con contexto y overhead de llama.cpp se recomienda al menos 4–6 GB de VRAM para una ventana moderada, y más (8–12 GB) si se amplía el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 / 4080 / 4090; GPU de datacenter (A100, H100) solo si se necesita concurrencia alta. El modelo es pequeño para una A100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más (y en 6 GB con contexto reducido). También funciona en CPU vía llama.cpp con RAM suficiente (≈4–6 GB libres).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores con soporte GGUF y endpoints compatibles.
- Latencia y throughput: no disponible; dependerá de la GPU, el contexto y la configuración de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF` (esta ficha) | 4,54 B | no disponible | no disponible | Apache 2.0 | HF, GGUF, llama.cpp, Ollama |
| `ccore/Qwen3.5-4B-3D-Coder` (modelo base) | 4,54 B | no disponible | no disponible | Apache 2.0 | HF |
| `Qwen/Qwen3.5-4B` (modelo original) | ~4 B | no disponible | no disponible | Apache 2.0 | HF |
| `ggufvault/Qwen3.5-4B-3D-Coder-GGUF` (cuantizaciones K-quant `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) | 4,54 B | no disponible | no disponible | Apache 2.0 | HF |

La comparativa numérica de calidad no está disponible porque no hay benchmark publicado para el modelo ajustado ni para la cuantización `IQ4_XS`. La principal diferencia práctica entre esta versión y la K-quant es el tamaño y el perfil de calibración (`i1` con iMatrix frente a cuantización estática estándar).

## Limitaciones y advertencias

- Los datos sobre sesgos, idiomas y contexto son no disponibles; no se puede garantizar calidad en idiomas distintos del inglés sin evaluar.
- Es una cuantización `IQ4_XS`, con pérdida no nula en tareas sensibles al detalle (código largo, razonamiento matemático); conviene validar salidas en producción.
- El ajuste está centrado en Three.js y escenas 3D; puede degradarse en tareas de código fuera de ese dominio.
- El repositorio tiene 636 descargas y 1 like en el momento de la consulta: es un modelo de reciente publicación (creado el 29 de diciembre de 2026) con poca validación comunitaria.
- No hay información de benchmarking; conviene probar con un conjunto propio antes de desplegarlo.
- Licencia Apache 2.0 permite uso comercial, pero revise la licencia del modelo base y del modelo original Qwen antes de distribuirlo.
- La etiqueta `preview` en los tags sugiere que puede tratarse de una versión preliminar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-i1-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión K-quant del cuantizador: https://huggingface.co/ggufvault/Qwen3.5-4B-3D-Coder-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de ajuste: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- llama.cpp: https://github.com/ggml-org/llama.cpp
