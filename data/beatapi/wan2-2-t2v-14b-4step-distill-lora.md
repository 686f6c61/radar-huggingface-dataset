# beatapi/wan2.2-t2v-14b-4step-distill-lora

## Resumen

`beatapi/wan2.2-t2v-14b-4step-distill-lora` es un paquete de dos LoRA de destilación (una para el experto de alto ruido y otra para el de bajo ruido) de rango 64, empaquetado por BeatAPI sobre el modelo base `Wan-AI/Wan2.2-T2V-A14B`. Su función es acelerar la generación de vídeo texto-a-vídeo del modelo Wan 2.2 T2V de 14B parámetros hasta un total de 4 pasos de muestreo (2 en la etapa de alto ruido y 2 en la de bajo ruido) con CFG fijado a 1.0, reduciendo el coste de inferencia hasta 5 veces frente a los 20 pasos habituales del modelo original.

El artefacto no es un modelo completo, sino un adaptador LoRA en formato safetensors BF16 con 800 tensores y 585,10 MB por archivo (1,2 GB en total en el repositorio). Se distribuye bajo licencia Apache-2.0 junto con un flujo de trabajo de ComfyUI de 34 nodos (`workflow_comfyui.json`) que encadena ambas etapas dentro de un nodo `KSamplerAdvanced` con traspaso en el paso 2.

Su relevancia para desarrolladores es práctica: permite obtener clips de 81 fotogramas a 16 fps (unos 5 segundos) a 832×480 o 1280×720 en una fracción del tiempo de muestreo, manteniendo la estructura temporal y la iluminación según el autor, y con pesos verificados mediante SHA-256. El autor señala además que los pesos derivan del LoRA destilado original de LightX2V (`lightx2v/Wan2.2-Distill-Loras`), reempaquetado con verificación de integridad y el flujo de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre modelo de difusión texto-a-vídeo Wan 2.2 T2V A14B con expertos MoE de alto ruido y bajo ruido |
| Parametros totales | No disponible para el LoRA; el modelo base Wan 2.2 T2V A14B es de 14B (dos expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del LoRA en BF16; cuantizaciones del modelo base no disponibles en la información proporcionada |
| Idiomas soportados | No disponible (el pipeline es texto-a-vídeo; los prompts de ejemplo están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos archivos: high-noise y low-noise, 585,10 MB cada uno, 800 tensores, rango 64, BF16) |

## Arquitectura y entrenamiento

El paquete contiene dos adaptadores LoRA de rango 64, uno por cada experto MoE del modelo Wan 2.2 T2V A14B: `wan2.2_t2v_A14b_high_noise_lora_rank64_lightx2v_4step_1217.safetensors` y `wan2.2_t2v_A14b_low_noise_lora_rank64_lightx2v_4step_1217.safetensors`. Cada uno tiene 800 tensores en precisión BF16 y 585,10 MB de tamaño, con prefijos de hash SHA-256 publicados para verificación (`89003385f8a9...` y `4df7c206f318...`).

La técnica es destilación para reducir los pasos de muestreo: en lugar de ejecutar 20 pasos con guiado, el LoRA permite 4 pasos totales (2 de alto ruido seguidos de 2 de bajo ruido) con escala CFG de 1.0, es decir, sin clasificador libre de guiado. El muestreo recomendado usa `euler` con programador `simple` y el traspaso entre etapas en el paso 2 dentro de `KSamplerAdvanced`. Según el autor, los pesos proceden del LoRA destilado original de LightX2V y han sido reempaquetados por BeatAPI con verificación SHA-256 y el flujo de ComfyUI. No se detalla en la información disponible el número de tokens, la composición del dataset de destilación ni el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo de 81 fotogramas a 16 fps (aproximadamente 5 segundos) a 832×480 o 1280×720.
- Aceleración de muestreo: 4 pasos totales (2 de alto ruido y 2 de bajo ruido) con CFG 1.0, hasta 5 veces más rápido que el flujo de 20 pasos del modelo base.
- Integración directa en ComfyUI mediante `workflow_comfyui.json`, un flujo de 34 nodos con las dos etapas preconfiguradas (traspaso 0→2 y 2→4).
- Compatibilidad con la librería `diffusers` y compatibilidad de pesos safetensors.
- Control de calidad de los pesos mediante hashes SHA-256 publicados.
- No se documentan capacidades de razonamiento, tool calling, agentes, visión ni audio: el pipeline declarado es exclusivamente texto-a-vídeo.

## Casos de uso

- Prototipado rápido de vídeo publicitario: con 4 pasos de muestreo y CFG 1.0 se pueden generar varias variantes de un plano de 5 segundos en pocos minutos, lo que permite iterar sobre prompts (por ejemplo, seguimiento aéreo de un tren maglev o un plano de faro con tormenta) antes de comprometerse a una generación de más pasos.
- Generación de material de archivo en producción editorial: clips de 1280×720 a 16 fps para cabeceras, cortinillas o vídeo vertical horizontalizado, ejecutados en GPU de consumo mediante ComfyUI sin depender de un servicio externo.
- Integración en pipelines automatizados de contenido: el flujo de ComfyUI puede encadenarse a una cola de trabajos por lotes para producir variaciones de plano a partir de una lista de prompts, aprovechando el recorte de 20 a 4 pasos para reducir coste por clip.
- Creación de vídeo en equipos con VRAM limitada: al no requerir guiado y usar solo 4 pasos, la carga computacional y el tiempo de ejecución bajan, lo que hace viable la inferencia local del base A14B en configuraciones de un solo equipo con cuantización del modelo base.
- Previsualización en herramientas de edición o museo digital: generación de loops de 5 segundos con coherencia temporal para pantallas, tótems o prototipos de experiencia interactiva.
- Evaluación y docencia de modelos de difusión de vídeo: el paquete permite comparar en la misma máquina el resultado de 4 pasos con el de 20 pasos, útil para analizar el compromiso entre calidad y velocidad de la destilación.
- Despliegue híbrido: el propio autor ofrece una API en la nube (BeatAPI Wan 3.0) para quien no quiera hospedar los dos expertos de 14B en VRAM, de modo que el LoRA puede quedar para experimentación local y la API para producción a 720p/1080p.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos aportados son de configuración de inferencia:

| Parametro | Valor recomendado | Notas |
|---|---|---|
| Pasos totales | 4 (2 alto ruido + 2 bajo ruido) | Hasta 5× más rápido que el flujo de 20 pasos de Wan 2.2 T2V |
| Escala CFG | 1.0 | Punto de control destilado, guiado desactivado |
| Fuerza LoRA | 1.0 en ambas etapas | Preconfigurado en `workflow_comfyui.json` |
| Muestreador / programador | `euler` · `simple` | Traspaso en el paso 2 dentro de `KSamplerAdvanced` |
| Resolución / fotogramas | 832×480 o 1280×720 · 81 fotogramas | 16 fps (~5 s de clip) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El paquete LoRA suma 1,2 GB a los pesos del base Wan 2.2 T2V A14B, cuyo requisito de VRAM debe considerarse además (no se indica cifra en la ficha del adaptador).
- GPU recomendadas: no disponibles. El autor ofrece la API en la nube como alternativa para quien no pueda hospedar los dos expertos del modelo de 14B en VRAM.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamaño del LoRA (585,10 MB por archivo) es reducido, pero la viabilidad depende por completo del modelo base.
- Opciones de despliegue: ComfyUI (flujo de 34 nodos incluido en `workflow_comfyui.json`), librería `diffusers` y pesos en safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: el autor afirma hasta 5× de aceleración respecto a los 20 pasos; no se publican times por clip ni throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/wan2.2-t2v-14b-4step-distill-lora` (este paquete) | LoRA de rango 64 sobre base de 14B | No disponible | 4 pasos, CFG 1.0, hasta 5× más rápido | Apache-2.0 | Hugging Face (repo 1,2 GB), flujo de ComfyUI incluido |
| `Wan-AI/Wan2.2-T2V-A14B` (modelo base) | 14B (dos expertos) | No disponible | Referencia de 20 pasos | No disponible en la información proporcionada | Hugging Face |
| `lightx2v/Wan2.2-Distill-Loras` (origen del LoRA) | LoRA de destilación | No disponible | 4 pasos de muestreo | No disponible en la información proporcionada | Hugging Face |
| BeatAPI Wan 3.0 API (servicio en la nube del autor) | No disponible | No disponible | 720p/1080p vía REST | No disponible | API REST con clave |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de vídeo de la competencia del mismo tamaño) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Se trata de un adaptador LoRA, no de un modelo autónomo: requiere descargar y cargar `Wan-AI/Wan2.2-T2V-A14B` con sus dos expertos, de modo que el ahorro de pasos no elimina el requisito de VRAM del modelo base.
- Al operar con CFG 1.0 y solo 4 pasos, el seguidor de prompt y el detalle se pueden degradar frente a 20 pasos con guiado; el autor afirma que no colapsan estructura temporal ni iluminación, pero no se han publicado métricas objetivas que lo respalden.
- Exigencia de configuración exacta: el traspaso entre etapas (0→2 y 2→4), el muestreador `euler` con programador `simple` y la fuerza 1.0 en ambos LoRA están preconfigurados; desviarse de estos valores puede degradar el resultado.
- Repositorio recién creado (0 descargas, 1 like) y verificación de integridad dependiente de los prefijos SHA-256 publicados por el autor.
- Riesgo de alucinación visual y de artefactos temporales propio de modelos texto-a-vídeo: no se documentan datos de evaluación que lo acoten.
- Idiomas soportados no disponibles; los prompts de ejemplo están en inglés y no hay garantía documentada para prompts en castellano.
- Licencia Apache-2.0 declarada en el repositorio, pero la procedencia de los pesos originales (LightX2V) no incluye en esta ficha una verificación independiente de condiciones adicionales.
- Contenido del flujo de ComfyUI (34 nodos) no ha sido auditado en la información proporcionada; conviene revisarlo antes de ejecutarlo en producción.
- Cualquier cifra de ahorro (hasta 5×) es una afirmación del autor y no un benchmark reproducible publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/wan2.2-t2v-14b-4step-distill-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- LoRA destilado original de LightX2V: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- API en la nube BeatAPI Wan 3.0: https://beatapi.io/wan-3-0-api
- API BeatAPI Wan 3.0 Prime: https://beatapi.io/wan-3-0-prime-api
- Gestión de claves de la API: https://beatapi.io/dashboard/apikeys
