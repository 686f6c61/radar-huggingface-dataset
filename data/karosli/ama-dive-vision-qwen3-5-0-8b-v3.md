# karosli/ama-dive-vision-qwen3.5-0.8b-v3

## Resumen

`karosli/ama-dive-vision-qwen3.5-0.8b-v3` es un modelo multimodal compacto de 0,8 mil millones de parámetros orientado a la automatización de interfaces y a la actuación de agentes móviles. Lo publica el usuario `karosli` en Hugging Face y deriva del modelo base `alisharjeell/dive-vision-0.8b` (arquitectura `Qwen3_5ForConditionalGeneration`), al que se le ha añadido, mediante un ajuste fino con LoRA, la capacidad de emitir JSON semántico determinista conforme al esquema AMA 0.1.36 para ejecución en Unity, Android, iOS y Web.

El modelo combina cuatro modos de funcionamiento en un único proceso `llama-server`: ejecución sobre árbol semántico, clasificador visual de una sola inferencia (OneJev), localización visual de coordenadas de interfaz en el rango normalizado 0-1000 y resumen de estado de pantalla en una línea. Su propósito es la ejecución local sin consumo de tokens en la nube en dispositivos de consumo, con una huella física de memoria de unos 2,0 GB en Apple M5 Pro Metal.

Su relevancia radica en el tamaño reducido (paquete de ejecución de 664,4 MiB) y en la congelación íntegra de la torre de visión durante el ajuste fino, lo que conserva la percepción visual original y permite recalibrar la salida de acciones sin degradar la codificación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (multimodal vision-language) con LoRA sobre el modelo de lenguaje |
| Parametros totales | 0,8B (denominación del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6144 tokens en la configuración de ejecución recomendada |
| Tipos de cuantizacion | Q5_K_M-imatrix, Q4_K_M-imatrix, mmproj Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA PEFT), GGUF (imatrix), mmproj GGUF |

## Arquitectura y entrenamiento

El modelo parte de `alisharjeell/dive-vision-0.8b`, un modelo imagen-texto basado en `Qwen3_5ForConditionalGeneration` que integra una torre de visión con un modelo de lenguaje. Sobre esa base se aplicó un ajuste fino con LoRA de rango `r=32`, `alpha=64`, sobre 150 capas lineales del `language_model`, lo que supone 20,4M de parámetros entrenables sobre 873M totales (2,34 %). Todos los pesos del codificador de visión y del proyector multimodal se mantuvieron congelados, con verificación por sumas SHA-256 idénticas bit a bit entre la fusión y la exportación de `mmproj-Q8_0.gguf`.

La cuantización se realiza con una matriz de importancia libre de fuga (`imatrix_v3.gguf`) calculada sobre fragmentos exclusivamente de entrenamiento, tanto de texto como de visión, sin solapamiento fuera de distribución. Las evaluaciones se han hecho con `temperature=0` y `enable_thinking=false`, sobre particiones OOD estrictamente disjuntas (cero solapamiento de imágenes en `HongxinLi/ScreenSpot_v2` y aplicaciones no vistas en los conjuntos AMA y General). No se proporcionan datos sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Salida JSON conforme a esquema AMA 0.1.36 para acciones `decide`, `relocate` y `triage` sobre árboles semánticos de Unity, Android, iOS y Web.
- Clasificación visual en una sola inferencia (`n_predict=1`, `n_probs=64`) para juicios de modal, popup, carga, visibilidad y plataforma.
- Localización visual de elementos de interfaz con salida de coordenadas normalizadas 0-1000 en el formato `«click!x,y»`.
- Resumen compacto del estado de pantalla en una línea con el formato `VIEW: ... | VISIBLE: ... | STATE: ...`.
- Soporte de `tool calling` y de llamadas a funciones estructuradas mediante el campo `general_func_call`.
- Procesamiento de imagen y texto como entrada (`image-text-to-text`), con 64 a 768 tokens visuales configurables.
- Capacidad multilingüe limitada a inglés y chino.
- Modo de razonamiento desactivable mediante `enable_thinking` en el plantilla de chat.

## Casos de uso

- Automatización de pruebas de aplicaciones móviles: el modelo interpreta el árbol semántico de la vista y emite la acción JSON siguiente, lo que permite sustituir scripts frágiles basados en selectores por un agente que decide sobre el estado de la interfaz y valida el esquema en cada paso.
- Agentes de juego móvil en local: con una huella de memoria cercana a 2 GB y latencia mediana de 144 ms en ejecución local, el modelo puede ejecutar bucles de decisión sobre pantallas de juego en dispositivos de consumo sin conexión con servicios en la nube.
- Clasificación rápida de estados visuales: usando el modo OneJev con una sola inferencia y 64 probabilidades, se pueden detectar bloqueos por popup, pantallas de carga o cambios de modalidad con un coste de cómputo mínimo en un servidor local.
- Ejecución de comandos sobre aplicaciones web con Playwright y sobre Apps nativas con Appium: el conjunto general OOD reporta un 100 % de acierto en ambos frameworks, lo que permite integrar el modelo en pipelines de automatización multiplataforma.
- Resumen de pantalla para supervisión de agentes: el modo Live Eyes genera una línea de estado que otros agentes pueden consumir como contexto compacto, reduciendo el coste del historial textual.
- Asistencia de accesibilidad en tiempo real: el modelo localiza los controles en la pantalla y describe el estado visible, de modo que se posibilitan guías personalizadas o automatismos sin enviar imágenes del dispositivo a servicios externos.
- Ejecución local sin coste de tokens: al correr en un único `llama-server` con cuantización Q5_K_M-imatrix, es adecuado para entornos con redes restringidas o para investigaciones sobre agentes de interfaz sin presupuesto de API.

## Benchmarks y rendimiento

| Benchmark | Base Dive-Vision-0.8B (BF16) | v3.1 fusionado (BF16) | v3.1 Q5_K_M-imatrix + mmproj-Q8_0 (M5 Pro Metal E2E) | Notas |
|---|---:|---:|---:|---|
| AMA OOD (`n=360`) | 0,00 % | 99,72 % (esquema/operación 100 %) | 99,72 % (válido/esquema/operación/seguridad 100 %) | p50 144,2 ms; única diferencia: comilla extra en `"country = 'JP''"` |
| General OOD (`n=100`) | 0,00 % | 77,00 % (esquema 100 %) | — | Appium 100 %, Playwright 100 %, `general_func_call` 23,33 % |
| ScreenSpot-v2 Grounding (`n=240`) | 68,75 % (L2 0,1300) | 72,08 % (L2 0,1192, sintético 100 %) | 80,0 % (sonda mixta de 20 elementos, sintético 100 %) | +3,33 pp respecto al base; p50 124,6 ms |
| Grounding sintético de juego móvil (`n=40`) | 100,00 % (L2 0,0044) | 100,00 % (L2 0,0005) | — | L2 8,8 veces menor que el base |
| ScreenSpot OneJev (`n=60`) | 46,67 % (prob. 0,4377) | 81,67 % (prob. 0,7714) | 95,0 % (sonda mixta de 20 elementos) | +35,00 pp respecto al base; plataforma 90 %, visibilidad 73,3 % |
| OneJev sintético de juego móvil (`n=60`) | 61,67 % (prob. 0,5908) | 100,00 % (prob. 0,9962) | — | +38,33 pp respecto al base; p50 80,2 ms |
| Formato Live Eyes (`n=40`) | 100,00 % | 95,00 % | — | Quedan 2 casos límite de repetición de marca de tiempo |

Medidas en Apple M5 Pro Metal con `llama.cpp b13018` y los indicadores `-c 6144 -np 1 -ctk q8_0 -ctv q8_0 -ngl 99 --jinja -fa on --image-min-tokens 64 --image-max-tokens 768`: huella física de macOS de 1997 MB y RSS del proceso de 2561,6 MiB tras la inferencia con visión.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: alrededor de 2,0 GB de huella física en Apple M5 Pro Metal con Q5_K_M-imatrix y proyector Q8_0; el RSS del proceso medido tras la inferencia de visión es de 2561,6 MiB.
- Tamaño de artefactos: Q5_K_M-imatrix 553,88 MiB; Q4_K_M-imatrix 509,94 MiB; proyector mmproj-Q8_0 110,55 MiB; paquete de ejecución total de 664,4 MiB.
- GPU recomendadas: no disponible de forma explícita para GPU CUDA; las medidas publicadas son en Apple M5 Pro Metal con `llama.cpp`.
- Cabida en GPU de consumo: el tamaño de los artefactos y la huella de memoria son compatibles con cualquier GPU de consumo moderna, por lo que cabe holgadamente en tarjetas como RTX 3060 en adelante; sin embargo, no hay mediciones específicas en CUDA en la información disponible.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `--mmproj` y `--jinja`, soporte de endpoints compatibles con OpenAI.
- Latencia y throughput estimados: p50 de 80,2 ms en OneJev de juego sintético, 124,6 ms en grounding de ScreenSpot-v2 y 144,2 ms en AMA OOD, medidos en Apple M5 Pro Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karosli/ama-dive-vision-qwen3.5-0.8b-v3` | 0,8B | 6144 tokens (configuración recomendada) | ScreenSpot-v2 grounding 72,08 % (BF16), OneJev 81,67 %; AMA OOD 99,72 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| `alisharjeell/dive-vision-0.8b` (modelo base) | 0,8B | no disponible | ScreenSpot-v2 grounding 68,75 %; OneJev 46,67 %; AMA OOD 0,00 % | no disponible | Hugging Face |
| `karosli/ama-executor-qwen3-1.7b-v2` (modelo de ejecución previo) | 1,7B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de grounding GUI de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La tasa de acierto en `general_func_call` del conjunto General OOD es del 23,33 %, lo que indica que las llamadas a funciones generales no orientadas a interfaz son poco fiables.
- El acierto en ScreenSpot-v2 crece respecto al base (72,08 % frente a 68,75 %), pero sigue en un rango donde los fallos de localización son frecuentes; no es un modelo apto para automatizaciones críticas sin verificación posterior.
- El soporte multilingüe se limita a inglés y chino; el uso en castellano no está validado y no hay evaluación en ese idioma.
- La cuantización imatrix está calibrada únicamente con datos de entrenamiento, por lo que su comportamiento en dominios muy alejados no se ha medido.
- La métrica de formato Live Eyes es del 95,00 % y quedan dos casos límite de repetición de marca de tiempo.
- El idioma de la plantilla de chat y la salida JSON definen un formato rígido; cualquier desviación de esquema puede invalidar la respuesta en producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan en la model card términos adicionales del modelo base que pudieran aplicar.
- No se han publicado resultados de benchmarks en Windows, Linux ni CUDA; las cifras de latencia y memoria proceden exclusivamente de Apple M5 Pro Metal.

## Enlaces

- Hugging Face: https://huggingface.co/karosli/ama-dive-vision-qwen3.5-0.8b-v3
- Modelo base: https://huggingface.co/alisharjeell/dive-vision-0.8b
- Modelo de ejecución relacionado: https://huggingface.co/karosli/ama-executor-qwen3-1.7b-v2
- Dataset de referencia de evaluación: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
