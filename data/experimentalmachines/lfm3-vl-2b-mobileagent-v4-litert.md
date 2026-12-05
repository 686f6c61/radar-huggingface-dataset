# experimentalmachines/LFM3-VL-2B-MobileAgent-v4-LiteRT

## Resumen

LFM3-VL-2B-MobileAgent-v4-LiteRT es la conversión al formato LiteRT-LM del modelo experimentalmachines/LFM3-VL-2B-MobileAgent, un modelo vision-lenguaje de 2.000 millones de parámetros especializado en actuar como agente de interfaz gráfica (GUI agent) sobre Android. El autor es ExperimentalMachines, un proyecto de investigación independiente, y el modelo base deriva de la familia LFM3 de Liquid AI. Su propósito es operar un teléfono a partir de una captura de pantalla por paso: recibe una imagen de la pantalla junto con el objetivo del usuario y devuelve una única acción JSON compacta (abrir app, tocar en coordenadas, escribir texto, etc.).

La relevancia de esta ficha está en que se trata de un artefacto de despliegue en dispositivo (on-device): un único fichero `.litertlm` de 2,76 GB que se ejecuta en la GPU o CPU de un teléfono Android sin compilación específica por chip, gracias a Google LiteRT-LM. El modelo mantiene una ventana de contexto de 4.096 tokens (un paso típico consume unos 1.300) y procesa cada captura a una resolución fija de 1280 × 576 píxeles, lo que equivale a 720 tokens de imagen.

Se distribuye bajo licencia LFM1.0 (no comercial en los términos habituales de esa licencia, etiquetada como "other") y está pensado exclusivamente para investigación. La model card indica explícitamente que no debe dejarse actuar de forma desatendida sobre cuentas reales, mensajes o pagos, y reporta una tasa de éxito baja en tareas cotidianas (3 de 11 completadas en el dispositivo de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) transformer con codificador de visión y decodificador de texto; empaquetado LiteRT-LM tipo `fast_vlm` |
| Parametros totales | 2B (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (un paso de agente consume ~1.300) |
| Tipos de cuantizacion | Decodificador de texto int8 (per-channel), embeddings de tokens int8, codificador de visión fp32, adaptador fp16; existe un int4 no publicado (2,07 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero principal de 2.760.755.451 bytes, más `model.json` sidecar |

## Arquitectura y entrenamiento

El modelo es un VLM transformer con un codificador de visión que procesa una captura de pantalla redimensionada de forma fija a 1280 × 576 (720 tokens de imagen) y un decodificador de texto que genera la acción. La conversión a LiteRT-LM la realiza `litert-lm-builder 0.18.1` con tipo de modelo `fast_vlm`, y el fichero resultante integra decodificador int8, embeddings int8, codificador de visión fp32 y adaptador fp16 en un solo artefacto. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo remite a la ficha del modelo base para esos detalles.

La innovación técnica destacable no está en la arquitectura sino en el pipeline de despliegue: la conversión mantiene una paridad casi exacta con el modelo bf16 original (peor coseno por token de 0,99999985 en los 720 tokens de visión) y añade un modo de razonamiento con etiquetas think que separa la intención del JSON de acción. El runtime expone la intención en el canal `thought` y el JSON en el contenido de texto, y la opción `filter_channel_content_from_kv_cache=False` ahorra unos 3,5 segundos por llamada en el teléfono. La salida de coordenadas se normaliza en una rejilla de 0 a 1000.

## Capacidades

- Generación de acciones de agente GUI a partir de una captura de pantalla: apertura de apps, toques en coordenadas, entrada de texto y acciones de finalización de tarea.
- Razonamiento breve en modo thinking: emite una intención corta en etiquetas think antes del JSON de acción, recuperable por el canal `thought` del runtime.
- Salida estructurada: un único objeto JSON compacto por paso, con coordenadas en rejilla 0–1000.
- Comprensión de imágenes de pantalla: un screenshot por petición a resolución fija 1280 × 576 (720 tokens).
- Memoria de contexto multi-paso: el prompt de usuario incluye el objetivo, las apps instaladas y los últimos 8 pasos.
- Ejecución on-device en Android sobre GPU o CPU mediante LiteRT-LM, sin build por chip.
- Capacidades multilingües: solo inglés.
- No se documentan tool calling genérico, function calling fuera del esquema de acciones, ni soporte de audio.

## Casos de uso

- Automatización de pruebas de UI en Android: el modelo puede ejecutar secuencias de pasos sobre una app real a partir de capturas, lo que permite generar pruebas end-to-end sin guiones manuales y detectar regresiones de flujo.
- Asistente de accesibilidad en el dispositivo: un usuario con dificultades motoras podría dictar un objetivo y dejar que el agente ejecute toques y entradas de texto, con la ventaja de que todo el procesamiento ocurre localmente sin enviar capturas a la nube.
- Investigación en agentes GUI: sirve como referencia reproducible para estudiar el comportamiento de agentes de 2B en AndroidControl y AndroidWorld, con paridad verificada frente al modelo bf16.
- Prototipado de automatizaciones personales: tareas repetitivas como abrir la app del reloj, consultar el tiempo o navegar a un ajuste concreto, siempre bajo supervisión humana.
- Evaluación de pipelines de cuantización: el fichero permite comparar int8 frente a GGUF Q4_K_M y bf16 en precisión de paso y distancia de clic, útil para equipos que investigan despliegue móvil.
- Demostraciones de inferencia local en ferias o entornos sin conectividad: al caber en un teléfono de referencia y no requerir red, es adecuado para mostrar agentes de UI en escenarios offline.
- Base para fine-tuning específico de dominio: al estar disponible el modelo base y las recetas de conversión, un equipo puede adaptar el agente a un conjunto cerrado de apps corporativas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 180 pasos de test de AndroidControl (episodios oficiales de test, prompt del modelo Main, capturas redimensionadas como en entrenamiento). La referencia es el modelo original en Transformers bf16.

| Metrica | bf16 original | GGUF Q4_K_M (llama.cpp) | Este fichero, en el teléfono |
|---|---|---|---|
| Precisión de paso | 0,772 | 0,800 | 0,783 |
| Misma acción que bf16 | — | 0,894 | 0,906 |
| Distancia de clic frente a bf16, percentil 90 (rejilla 0–1000) | — | 5 | 2 |

Comprobaciones adicionales reportadas: la diferencia de precisión frente a bf16 es de +1,1 puntos con intervalo del 95 % de −2,0 a +4,2 (sin diferencia detectada); el peor coseno por token del codificador de visión es 0,99999985 sobre 720 tokens; en GPU del teléfono, este fichero y el mismo fichero en CPU de Mac eligen la misma acción en el 99,4 % de los 180 pasos; en 60 pasos de "tarea completada" obtiene 0,683 frente a 0,650 del GGUF en Mac.

Rendimiento en teléfono de referencia Snapdragon SM8975 (Qualcomm Device Cloud), Android 17, GPU para texto y visión, prompt de ~1.300 tokens:

| Ajuste | Llamada al modelo |
|---|---|
| 180 pasos de test en secuencia | 3,63 s de mediana (estado térmico subió de 1 a 3) |
| 10 llamadas sobre una misma captura, teléfono ya caliente | 3,53 s de mediana (GPU limitada a 636 de 1.450 MHz) |

La variante int4 (2,07 GB, no publicada) tarda 2,46 s en frío pero coincide con bf16 en solo el 84 % de los pasos.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero `.litertlm` ocupa 2,76 GB; en el teléfono se ejecuta en GPU o CPU compartiendo memoria con el sistema, no se especifica un requisito mínimo de RAM.
- GPU de referencia probada: Snapdragon SM8975 (Qualcomm Device Cloud) con Android 17; solo se ha validado en un modelo de teléfono.
- Cabe en GPU de consumo: el modelo está diseñado para GPU móvil; no se documenta su ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM 0.19.1 (Python en Mac y Kotlin en Android); la app Android del repositorio mobile-agent gestiona captura, redimensionado, construcción del prompt y ejecución de la acción. No se soportan vLLM, llama.cpp ni Ollama para este fichero (existe un GGUF Q4_K_M del modelo base, no de esta conversión).
- Latencia: mediana de 3,63 s por llamada en 180 pasos secuenciales y 3,53 s en 10 llamadas con el teléfono caliente; la variante int4 no publicada baja a 2,46 s en frío.
- Throughput: no disponible más allá de las latencias por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de paso (AndroidControl, 180 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4-LiteRT (este) | ~2B | 4.096 | 0,783 en teléfono | LFM1.0 | Hugging Face, formato `.litertlm` |
| LFM3-VL-2B-MobileAgent (bf16) | ~2B | 4.096 | 0,772 | LFM1.0 | Hugging Face, Transformers |
| LFM3-VL-2B-MobileAgent GGUF Q4_K_M | ~2B | 4.096 | 0,800 (llama.cpp) | LFM1.0 | Hugging Face, GGUF |
| Variante int4 (no publicada) | ~2B | 4.096 | misma acción que bf16 en 84 % de pasos | LFM1.0 | No publicada |

No se dispone en la información proporcionada de comparaciones con otros agentes GUI móviles de tamaño similar; indíquese como no disponible.

## Limitaciones y advertencias

- Modelo de investigación: la model card prohíbe explícitamente dejarlo actuar de forma desatendida sobre teléfonos con cuentas reales, mensajes o pagos.
- Tasa de éxito baja: completó 3 de 11 tareas cotidianas en el teléfono; los fallos son coherentes con debilidades conocidas como bucles de `wait`, parar demasiado pronto o demasiado tarde y responder sin mirar la pantalla.
- Forma de pantalla fija: solo se entrenó con pantallas de aproximadamente 20:9 en vertical (por ejemplo 1080 × 2400 o 1440 × 3200); otras relaciones de aspecto, horizontal o plegables se estiran y degradan el rendimiento. El redimensionado bicúbico debe hacerse externamente.
- Idioma: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto limitado: 4.096 tokens con ~1.300 por paso deja margen para pocos pasos de historial (el prompt usa los últimos 8).
- Licencia LFM1.0: restricciones para uso comercial según los términos de esa licencia; verificar el fichero LICENSE antes de cualquier despliegue productivo.
- Validación limitada: probado en un solo modelo de teléfono (Snapdragon SM8975); el comportamiento en otros SoC y versiones de Android no está verificado.
- Riesgo de alucinación de acciones: el modelo puede emitir acciones plausibles pero incorrectas sobre la UI; requiere supervisión y mecanismos de confirmación.
- Sesgos: no se documentan análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4-LiteRT
- Modelo base: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Repositorio de la app y recetas de conversión: https://github.com/ExperimentalMachines/mobile-agent
- Repositorio de formato y prompt del agente: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
