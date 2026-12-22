# castricolorenzo/qwen4-wuic-35b-a3b-dpo4

## Resumen
`qwen4-wuic-35b-a3b-dpo4` es un ajuste fino por DPO del modelo Qwen4 35B-A3B, una arquitectura de mezcla de expertos (MoE) multimodal, desarrollado por el usuario castricolorenzo para el framework WUIC. El modelo está especializado en tareas del framework: generación de aplicaciones, edición de metadatos, permisos, dashboards, flujos de trabajo y traducciones. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M, pensado para inferencia local con llama.cpp y Ollama.

El modelo resuelve el problema de ejecutar un asistente de código y datos completamente offline dentro del producto WUIC: chatbot integrado, "Ask your data", generador de aplicaciones y extensión de VS Code. Con aproximadamente 3.000 millones de parámetros activos por token y una ventana de contexto de 65.536 tokens configurable en llama.cpp, ofrece un equilibrio entre capacidad y requisitos de hardware, cabiendo en una GPU de consumo de 24 GB (RTX 4090) con los expertos de cinco capas en RAM del sistema.

Es relevante ahora porque demuestra un flujo de trabajo práctico de ajuste fino sobre un modelo MoE multimodal: el adaptador LoRA se entrenó sobre los pesos originales y se fusionó únicamente en los tensores afectados del GGUF base, manteniendo el resto byte a byte idéntico, lo que permite distribuir el modelo ajustado sin necesidad de recomprimir toda la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer con atención completa y atención lineal |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | 65.536 tokens configurados en llama-server; 32.768 recomendado en Ollama |
| Tipos de cuantizacion | Q4_K_M (tensores ajustados en Q8_0); proyector de imagen en BF16 |
| Idiomas soportados | Inglés (en) e italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento
El modelo base Qwen4 35B-A3B emplea una arquitectura MoE con atención completa y atención lineal, con aproximadamente 3.000 millones de parámetros activos por token y capacidad multimodal mediante un proyector de imagen separado. El ajuste DPO4 se realizó con LoRA de rango 16 y alpha 32 sobre 250 módulos: proyecciones q/k/v/o de atención completa, proyecciones de entrada y salida de atención lineal y el experto compartido. Los expertos, el router y la visión quedaron congelados.

El método de entrenamiento combinó DPO con un término SFT sobre la respuesta elegida (peso 1, beta 0,3), tasa de aprendizaje 2e-5, una época y 99 pasos sobre una H200. Los datos consistieron en 2.206 pares de preferencia de entrenamiento y 379 de validación, generados de forma on-policy por el propio modelo base y corregidos con reglas deterministas, aceptados solo si pasaban las comprobaciones de validador, compilador e instalación del framework. Al final del entrenamiento se alcanzó una precisión de preferencia de 1,0 y un margen de recompensa de 7,08. El modelo incluye una cabeza de predicción multi-token (MTP) utilizada para decodificación especulativa en llama.cpp.

## Capacidades
- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`; `medium` y `minimal` devuelven HTTP 400).
- Capacidad multimodal de imagen a texto mediante el proyector BF16 heredado del modelo base (la visión no fue entrenada).
- Soporte de tool calling y function calling, con etiquetas think para razonamiento.
- Generación de código y aplicaciones dentro del framework WUIC (blueprints de app, edición de metadatos, permisos, dashboards, flujos de trabajo).
- Traducción y localización de contenido de aplicaciones (inglés e italiano).
- Capacidades de agente multi-paso: el modelo puede encadenar llamadas a herramientas, aunque con esfuerzo de razonamiento bajo tiende a mantener llamadas en lugar de cerrar el turno.
- Decodificación especulativa mediante la cabeza MTP incluida en el modelo.

## Casos de uso
- Chatbot integrado en WUIC: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, funcionando completamente offline mediante llama-server o Ollama en el equipo del usuario.
- "Ask your data": consultas en lenguaje natural sobre los datos de la aplicación, con dos niveles de razonamiento disponibles; adecuado porque el ajuste DPO4 se entrenó específicamente sobre tareas del framework y mantiene el rendimiento del base (200/216 frente a 202/216).
- Generador de aplicaciones: creación de blueprints de app a partir de descripciones; el modelo mejora al base en el benchmark interno (92/104 frente a 86/104) y elimina errores recurrentes como permisos excesivos o claves que no están en el idioma de la aplicación.
- Edición de metadatos y permisos: el modelo puede modificar configuraciones de la aplicación con validación posterior del compilador e instalador del framework.
- Asistente de VS Code: la extensión WUIC Assistant (0.0.12+) se conecta por defecto a `http://localhost:8091/v1` con el modelo `qwen4-wuic:35b-a3b-dpo4`, ofreciendo asistencia de código local sin conexión.
- Traducción de aplicaciones: localización de contenido entre inglés e italiano dentro del flujo de trabajo del framework.
- Automatización de flujos y dashboards: generación y modificación de workflows y paneles de datos con verificación determinista en el pipeline de WUIC.

## Benchmarks y rendimiento
Evaluación interna de WUIC con el mismo harness para el modelo base y DPO4:

| Benchmark | Base Qwen4 35B-A3B | DPO4 |
|---|---|---|
| Generador de aplicaciones, 52 casos × 2 ejecuciones | 86 / 104 | 92 / 104 |
| "Ask your data", 108 preguntas × 2 niveles de razonamiento | 202 / 216 | 200 / 216 |
| Pruebas end-to-end no conversacionales | 19 / 20 | 20 / 20 |

Las diferencias por benchmark están dentro del ruido (test de signos p ≈ 0,29 en el generador). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 23,7–23,9 GB en llama-server con Q4_K_M y contexto de 65.536 tokens; el repositorio ocupa 37,6 GB en disco (unos 38 GB con los dos archivos GGUF).
- GPU recomendada: RTX 4090 24 GB, medida con llama.cpp b13521. Para GPUs de 12–16 GB se recomienda aumentar `--n-cpu-moe` (empezar en 20 para 16 GB, ~30 para 12 GB) con al menos 32 GB de RAM del sistema, reducir contexto a 32.768 y usar `-np 1 -b 2048 -ub 2048`.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB; en GPUs de 12–16 GB solo con descarga parcial de expertos a RAM del sistema (no medido).
- Opciones de despliegue: llama.cpp `llama-server` (recomendado, b13521 o superior) y Ollama 0.40.21 o superior. Compatible con endpoints OpenAI (`/v1`) y con la configuración de WUIC.
- Rendimiento medido en RTX 4090: procesamiento de prompt de 6,2–6,5k tokens/s en llama-server (~4,8k en Ollama); generación de 148–150 tokens/s en llama-server (~112 en Ollama).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-wuic-35b-a3b-dpo4 | 56,4B totales, ~3B activos | 65.536 (llama.cpp) | Benchmarks internos WUIC: 92/104 generador, 200/216 datos | Apache 2.0 | GGUF en Hugging Face |
| Qwen4 35B-A3B (base) | 56,4B totales, ~3B activos | No disponible | 86/104 generador, 202/216 datos, 19/20 end-to-end | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas MoE de ~30B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base, del que DPO4 hereda todas las capacidades generales y la visión, con mejoras en generación de aplicaciones y pruebas end-to-end y una ligera variación en "Ask your data".

## Limitaciones y advertencias
- Especializado en el framework WUIC: las capacidades generales son las del modelo base y no se reevaluaron tras el ajuste.
- La visión es la del modelo base (proyector sin cambios); el ajuste no entrenó capacidades visuales.
- Con esfuerzo de razonamiento bajo en "Ask your data" a veces sigue llamando a herramientas en lugar de cerrar el turno.
- Como cualquier LLM, puede generar código incorrecto; la model card se interrumpe en la advertencia sobre errores de código, por lo que no se dispone del texto completo de las limitaciones.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso.
- Requiere llama.cpp b13521 o superior; los niveles de razonamiento `medium` y `minimal` no son válidos (HTTP 400).
- Distribuido solo en Q4_K_M: no hay versiones en otros formatos o cuantizaciones en la información disponible.
- El modelo está entrenado solo en inglés e italiano; no se documenta soporte para otros idiomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/castricolorenzo/qwen4-wuic-35b-a3b-dpo4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework WUIC: https://wuic-framework.com
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
