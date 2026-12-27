# litert-community/Falcon-H1-3B-Instruct

## Resumen

Falcon-H1-3B-Instruct en formato LiteRT-LM es la conversión al runtime de inferencia on-device de Google del modelo instruct de 3.000 millones de parámetros desarrollado por el Technology Innovation Institute (TII) de Abu Dabi. El paquete lo mantiene la comunidad `litert-community` y emplea el formato `.litertlm`, pensado para ejecutar el modelo localmente en móviles, portátiles y equipos de sobremesa sin depender de infraestructura en la nube.

La relevancia del modelo reside en su arquitectura completamente híbrida: cada una de sus 32 capas combina en paralelo una rama de atención grouped-query y una rama de selective-scan Mamba2, lo que reduce el coste de memoria frente a un transformer puro. El repositorio incluye un único archivo `Falcon-H1-3B-Instruct_int8.litertlm` de 3,15 GB con cuantización int8 dinámica en capas lineales y embedding.

El modelo está orientado a aplicaciones de borde (edge), como asistentes personales, agentes locales y generación de texto en dispositivo. Su licencia Falcon LLM no es permisiva en sentido amplio, por lo que el uso comercial requiere revisar los términos del TII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer con capas de atención grouped-query y Mamba2 selective-scan en paralelo (32 capas) |
| Parametros totales | 3.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el export cubre prefijos de 1 a 1024 tokens; la ficha no indica el contexto máximo del modelo) |
| Tipos de cuantizacion | Int8 dinámica en capas lineales y embedding; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | No disponible |
| Licencia | Falcon LLM License (`falcon-llm-license`, términos en falconllm.tii.ae) |
| Formato de pesos | `.litertlm` (LiteRT-LM, runtime de Google AI Edge) |

## Arquitectura y entrenamiento

Falcon-H1 es un diseño híbrido propio del TII: cada una de las 32 capas ejecuta simultáneamente una rama de atención grouped-query y una rama de Mamba2 selective-scan sobre la misma entrada y suma ambos resultados. Como consecuencia, cada capa mantiene simultáneamente una caché KV clásica y un estado recurrente de tamaño constante (convolución más estado SSM), lo que permite equilibrar la calidad propia de la atención con la eficiencia de memoria de los modelos de estado.

La conversión a LiteRT-LM aplica int8 dinámico a las capas lineales y al embedding, dejando las convoluciones y el scan en float. El archivo exporta firmas de prefill multi-longitud (1 a 1024) para que el runtime elija fragmentos ajustados, e incluye el tokenizador y la plantilla de chat ChatML estándar de Falcon-H1. No se detallan en la model card los datos de entrenamiento, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en inglés (el resto de idiomas no está documentado).
- Parseo de llamadas a herramientas (tool calling) a partir del re-pack del 14 de octubre de 2026, que actualiza metadatos y plantilla de chat para renderizar resultados de herramientas y ejemplo en JSON.
- Ejecución de múltiples tareas de QA de forma consistente en CPU y GPU: 8/8 aciertos en el conjunto de comprobación de calidad incluido.
- Comportamiento robusto a la longitud del prompt en barridos de prefill (CPU 12–51 y GPU 12–31 fragmentos, todos limpios).
- Corrección de logits frente a la versión PyTorch docente: top-1 y top-5 idénticos en 48 posiciones de decodificación, correlación media por posición 1.0000 y KL medio ≈ 0.
- Inferencia en dispositivo con backend CPU y GPU (Metal en iOS, OpenCL en Android).

## Casos de uso

- Asistente local en móvil: ejecución en Galaxy S26 (11,5 tok/s decode, 2,03 s TTFT) o iPhone 17 Pro (14,0 tok/s, 1,49 s) sin red, útil para dictado, resumen y atención rápida.
- Agente personal con herramientas: las llamadas a funciones se parsean correctamente en LiteRT-LM 0.18.0, de modo que se puede integrar en aplicaciones que consulten APIs locales (tiempo, calendario, contactos).
- Generación de texto y corrección en editorial/escritorio: en un Mac M4 Max el modelo decodifica a 65,3 tok/s con prefill de 979 tok/s, adecuado para borradores y reescritura interactiva.
- Automatización de CI/QA en dispositivo: respuestas deterministas (top-1/top-5 idénticos a PyTorch) permiten usar el modelo como evaluador de prompts en pruebas de regresión.
- Prototipado de aplicaciones en edge: el formato `.litertlm` y el runtime `litert-lm` simplifican el despliegue sin infraestructura de servidor.
- Educación y privacidad: procesar consultas de usuarios en el propio dispositivo evita el envío de datos a la nube, relevante para aplicaciones sanitarias o de gestión personal.
- Inferencia offline en vehículos o dispositivos IoT con conectividad intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente aporta mediciones de rendimiento del runtime:

| Dispositivo | Backend | Prefill | Decode | TTFT |
|---|---|---|---|---|
| Galaxy S26 (LiteRT-LM 0.16.0) | GPU | 109 tok/s | 11,5 tok/s | 2,03 s |
| iPhone 17 Pro (LiteRT-LM 0.16.0) | GPU | 111 tok/s | 14,0 tok/s | 1,49 s |
| Mac M4 Max (LiteRT-LM 0.16.0) | GPU | 979 tok/s | 65,3 tok/s | 0,28 s |
| Mac M4 Max (LiteRT-LM 0.16.0) | CPU | 121 tok/s | 20,9 tok/s | 2,17 s |

Además, la model card documenta un 8/8 en pruebas de QA, coincidencia de logits frente a PyTorch con correlación 1.0000 y KL medio ≈ 0, y robustez de prompt-length en barridos de prefill.

## Requisitos de hardware

- Tamaño del artefacto: 3,15 GB en disco (`Falcon-H1-3B-Instruct_int8.litertlm`); VRAM necesaria en inferencia limitada por este peso más la caché KV y el estado recurrente, no cuantificada explícitamente en la ficha.
- Móviles: Galaxy S26 (Snapdragon) y iPhone 17 Pro (GPU Metal), con 11,5–14,0 tok/s en decode.
- Portátiles/escritorio: Apple M4 Max reporta 65,3 tok/s en decode y 979 tok/s en prefill con backend GPU; en CPU 20,9 tok/s y 121 tok/s respectivamente.
- Runtime: LiteRT-LM ≥ 0.15; la model card recomienda ≥ 0.16 para las mediciones anteriores y menciona mejoras en 0.18.0.
- No se detalla compatibilidad con A100, H100, RTX 4090 u otras GPU de servidor; el runtime objetivo es de dispositivo (Android/iOS/macOS).
- Opciones de despliegue: `litert-lm run` (línea de comandos) con selección de backend (`--backend gpu`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Falcon-H1-3B-Instruct (LiteRT-LM) | 3.000 M | No disponible | `.litertlm` | Falcon LLM License |
| Falcon-H1-1.5B-Instruct (LiteRT-LM) | 1.500 M | No disponible | `.litertlm` | Falcon LLM License |
| Falcon-H1-0.5B-Instruct (LiteRT-LM) | 500 M | No disponible | `.litertlm` | Falcon LLM License |
| `tiiuae/Falcon-H1-3B-Instruct` (original) | 3.000 M | No disponible | safetensors (no confirmado) | Falcon LLM License |

Los tres modelos de la familia comparten arquitectura híbrida y formato LiteRT-LM; el 3B es el primero de la serie en el que la cuantización int8 no degrada los resultados en las pruebas 8/8. Los datos de benchmarks comparativos con modelos de otros autores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia Falcon LLM no permisiva: es necesario revisar términos de uso comercial en falconllm.tii.ae antes de desplegar en productos.
- Idiomas soportados no documentados: la model card no especifica cobertura multilingüe; presumiblemente centrada en inglés.
- Contexto máximo no especificado: el export cubre prefijos de 1 a 1024; usos que requieran contexto mayor no están verificados.
- Riesgo de alucinación presente como en cualquier modelo de 3B; no se han publicado evaluaciones de fiabilidad factual.
- Bug de motor compartido en litert-lm 0.18.0: reutilizar el mismo Engine entre conversaciones reutiliza estado recurrente y puede ignorar el nuevo system prompt; solución documentada: crear un nuevo Engine por conversación. El fix está en el commit e1f86b05 (2026-11-03) y en la versión v0.20.0, pero esta versión no fue probada con Engine compartido.
- Bucle en GPU de Mac con litert-lm 0.18.0 en la prueba de dígitos (repite `<|pad|>`) tras el re-pack del 14-10-2026; las mediciones de GPU en móvil se hicieron con el archivo anterior y no se han repetido.
- Tool calling: con el re-pack del 14-10-2026 las llamadas a herramientas se parsean correctamente; el archivo anterior devolvía la llamada como texto.
- Para Android GPU, la model card remite a "Known runtime issues" y pide litert-lm ≥ 0.15 (se recomienda 0.16+ para la experiencia descripta).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
- Modelo original: https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Variante 0.5B: https://huggingface.co/litert-community/Falcon-H1-0.5B-Instruct
- Variante 1.5B: https://huggingface.co/litert-community/Falcon-H1-1.5B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Release v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Commit fix Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Issue abierto Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Licencia: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Registro de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/falconh1-3b/CARD.md
