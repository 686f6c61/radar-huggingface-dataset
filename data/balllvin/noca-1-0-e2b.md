# balllvin/NOCA-1.0-E2B

## Resumen

NOCA 1.0 E2B es un modelo multimodal de tipo *computer-use* y *browser agent*, desarrollado por el usuario `balllvin`, obtenido mediante ajuste fino con LoRA sobre `google/gemma-4-E2B-it` para su uso con el framework `NVIDIA/NOCA`. Su propósito es actuar como agente que observa interfaces gráficas y páginas web, decide acciones y ejecuta llamadas a herramientas (*tool calling*) para completar tareas de navegación y automatización.

El repositorio publica los pesos fusionados en BF16 (procedentes de un merge en FP32) junto con dos adaptadores PEFT LoRA independientes (`adapters/stage_b_lora` y `adapters/balanced_polish_320`), y remite a un repositorio GGUF separado (`balllvin/NOCA-1.0-E2B-GGUF`) para inferencia local en GPU y Apple Silicon. El tamaño del repositorio es de 11,4 GB y la licencia es Apache 2.0.

La relevancia actual del modelo radica en su enfoque en agentes de navegador y GUI con un modelo base compacto (E2B), lo que permite despliegues locales con requisitos de memoria moderados. La model card reporta ejecuciones en vivo con Chromium sobre un Apple M5 Pro, incluyendo una ejecución de 64 agentes en paralelo con 872 tok/s sostenidos y 1.368 tok/s de pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), ajuste fino con LoRA sobre `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variante `UD-Q4_K_XL` mencionada en la model card); pesos fusionados en BF16 y adaptadores LoRA PEFT |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos fusionados BF16) y adaptadores PEFT LoRA; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 en variante E2B, y se ajusta mediante LoRA (PEFT) para las tareas de computer-use y browser-use de `NVIDIA/NOCA`. La model card indica que el repositorio contiene los pesos fusionados en BF16 resultantes de un merge en FP32, además de dos adaptadores LoRA independientes: `stage_b_lora` y `balanced_polish_320`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es el pipeline de ajuste en dos etapas (adaptador `stage_b_lora` más un pulido posterior `balanced_polish_320`) orientado a agentes que operan sobre navegador y GUI, con soporte de llamadas a herramientas. La model card referencia una herramienta de inferencia propia, `noca-e2b-infer v1.9.2`, usada en las demostraciones. No se dispone de detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Computer-use y browser-use: interpretación de capturas de interfaz y páginas web para decidir acciones.
- Soporte de tool calling / function calling, con ejecución de múltiples llamadas por tarea (la demo reporta 5 llamadas en un flujo y 218 en la ejecución paralela de 64 agentes).
- Soporte de agentes y razonamiento multi-paso: la model card demuestra cadenas de acciones encadenadas (abrir una URL, verificar datos en la página, continuar con otra URL).
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Ejecución concurrente: se reportan ejecuciones de 64 agentes en paralelo sobre un único equipo Apple M5 Pro.

## Casos de uso

- Automatización de navegación web: el modelo puede abrir URLs, leer el contenido renderizado y verificar datos en la página en vivo (por ejemplo, contar estrellas, issues y pull requests de un repositorio, o comprobar el autor y la fecha de envío de un paper), encadenando llamadas a herramientas.
- Agente de computer-use sobre GUI: interpreta capturas de pantalla y decide acciones sobre la interfaz, adecuado para tareas de automatización de escritorio repetitivas.
- Extracción y verificación de información en documentación técnica: la model card muestra 64 prompts sobre MDN, documentación de Python y Rust, verificando contenidos directamente en la página, lo que lo hace útil para validación de documentación.
- Ejecución masiva de agentes en paralelo: con 64 agentes concurrentes y 872 tok/s sostenidos en un M5 Pro, es adecuado para granjas de agentes de bajo coste en hardware de consumo.
- Integración en pipelines de automatización con tool calling: al soportar function calling, puede conectarse a herramientas externas (HTTP, navegador, sistema de ficheros) dentro de un orquestador.
- Despliegue local en Apple Silicon o GPU de consumo: gracias a los checkpoints GGUF (variante `UD-Q4_K_XL`) y al modelo base E2B, permite probar agentes de navegador en equipos sin GPU de datacenter.
- Asistente de pruebas de interfaz: puede recorrer flujos de una aplicación web y comprobar resultados en pantalla, útil en validación de regresiones de UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de ejecución en vivo:

| Escenario | Configuracion | Memoria | Throughput | Duracion | Llamadas a herramientas | Errores |
|---|---|---|---|---|---|---|
| Flujo unico (`C=1`) | Apple M5 Pro, `NOCA-1.0-E2B-UD-Q4_K_XL`, `noca-e2b-infer v1.9.2` | 5 GB RAM | 112,3 tok/s | 25,92 s | 5 | 0 |
| 64 agentes en paralelo (`C=64`) | Apple M5 Pro, mismo checkpoint y herramienta | 25 GB RAM | 872 tok/s sostenidos / 1.368 tok/s pico | 164,77 s (64/64 completados) | 218 | 0 llamadas fallidas |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la model card reporta 5 GB de RAM para un flujo único y 25 GB para 64 agentes en paralelo con el checkpoint GGUF `UD-Q4_K_XL`. No se dispone de estimaciones para los pesos fusionados BF16.
- GPU recomendadas: no disponibles de forma explícita; las demostraciones se ejecutan en Apple M5 Pro (Apple Silicon).
- Cabe en hardware de consumo: sí, según la model card, mediante los checkpoints GGUF del repositorio `balllvin/NOCA-1.0-E2B-GGUF`, con 5 GB de RAM en flujo único.
- Opciones de despliegue: GGUF para inferencia local en GPU y Apple Silicon; la model card menciona la herramienta `noca-e2b-infer v1.9.2` y el framework `NVIDIA/NOCA`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 112,3 tok/s en flujo único y hasta 1.368 tok/s de pico con 64 agentes concurrentes en un Apple M5 Pro.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en `google/gemma-4-E2B-it` (mismo tamaño E2B, licencia y familia), pero no se han publicado métricas que permitan una comparación cuantitativa con alternativas de computer-use o browser-use.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOCA 1.0 E2B | No disponible (base E2B) | No disponible | Sin benchmarks publicados; 872 tok/s sostenidos en 64 agentes (M5 Pro) | Apache 2.0 | Hugging Face (pesos BF16, LoRA, GGUF) |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de computer-use | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); no hay evidencia de capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; al tratarse de un agente que verifica datos en páginas en vivo, el riesgo depende de la fidelidad de la lectura de la interfaz.
- Contexto: la longitud de contexto no está documentada, lo que limita la planificación de conversaciones o sesiones largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` y del framework `NVIDIA/NOCA`.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; el recuento de parámetros no está verificado y no debe usarse para estimar VRAM; las métricas de rendimiento provienen únicamente de la model card del autor y de un único entorno (Apple M5 Pro).
- Dependencia de herramientas externas: el funcionamiento como agente requiere el orquestador `NVIDIA/NOCA` y la herramienta `noca-e2b-infer`, no incluidos en el repositorio de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/NOCA-1.0-E2B
- Checkpoints GGUF: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Framework NVIDIA/NOCA: https://github.com/NVIDIA/NOCA
- Demo en vídeo: https://huggingface.co/balllvin/NOCA-1.0-E2B/resolve/main/media/noca_e2b_demo.mp4
- Póster de la demo: https://huggingface.co/balllvin/NOCA-1.0-E2B/resolve/main/media/noca_e2b_poster.png
- Paper referenciado en la demo: https://arxiv.org/abs/1706.03762
