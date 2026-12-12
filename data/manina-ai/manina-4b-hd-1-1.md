# manina-ai/Manina-4B-HD-1.1

## Resumen

Manina-4B-HD-1.1 es un modelo de visión-lenguaje especializado en *GUI grounding* y automatización de agentes móviles, desarrollado por manina-ai. Parte del modelo base Qwen/Qwen3.5-4B y se ha afinado para una tarea muy concreta: dada una captura de pantalla y una instrucción en lenguaje natural, localizar el elemento de la interfaz correspondiente y devolver sus coordenadas. Resuelve el problema del *grounding* espacial en pantallas de móvil, donde los modelos generalistas suelen fallar por la densidad de elementos y las resoluciones variables.

El modelo ofrece dos rutas de inferencia: una lectura espacial de un solo paso mediante una cabeza externa (`manina_hd.py` + `locator.safetensors`) que decodifica presencia, caja delimitadora, punto de clic y confianza calibrada en una única pasada sobre un máximo de 1.280 tokens visuales; y una ruta estándar de chat que emite JSON `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas de 0 a 1000, compatible con transformers, vLLM, llama.cpp, LM Studio y Ollama. Esta segunda ruta corrige el problema de precisión que aparecía al convertir la versión 1.0 a GGUF sin su cabeza espacial.

Con 4.659.865.088 parámetros totales y un repositorio de 9,4 GB, es un modelo compacto pensado para despliegue en el borde o en infraestructura modesta. Su relevancia actual radica en que combina un rendimiento alto en ScreenSpot-v2 (96,41 % en móvil con la cabeza espacial) con la posibilidad de ejecutarse cuantizado en llama.cpp sin perder excesiva precisión (94,01 % en Q8_0, 93,81 % en Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen3.5; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto visual maximo de 1.280 tokens) |
| Tipos de cuantizacion | GGUF oficial: Q8_0, Q4_K_M; pesos en bfloat16 en el repositorio principal |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (licencia `other`, enlazada en LICENSE) |
| Formato de pesos | safetensors (transformers) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un transformer multimodal de visión-lenguaje. Manina-4B-HD-1.1 añade dos componentes diferenciados. Por un lado, una cabeza de lectura espacial externa (`locator.safetensors`, cargada mediante `manina_hd.py`, unas 139 líneas) que opera sobre las representaciones del modelo para decodificar en una sola pasada la presencia del objetivo, la caja normalizada `[x1, y1, x2, y2]`, el punto de clic `(x, y)` y una confianza calibrada. Por otro, un ajuste fino que permite al modelo emitir directamente JSON `bbox_2d` con coordenadas relativas 0-1000 a través del chat estándar, lo que habilita su uso en llama.cpp, LM Studio y Ollama.

El presupuesto visual se fija en 1.280 tokens como máximo, con 32x32 píxeles por token visual fusionado, sin recortes iterativos ni zoom-in multi-turno. Las evaluaciones publicadas son ejecuciones deterministas con decodificación greedy y sin ensembles de test-time. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card referencia el paper arXiv:2612.00985 como documentación técnica asociada.

## Capacidades

- Localización de elementos de interfaz (*GUI grounding*): devuelve caja delimitadora y punto de clic a partir de una captura y una instrucción textual.
- Lectura espacial de un solo paso con confianza calibrada mediante la cabeza externa (`ManinaHDLocator`).
- Generación de JSON estructurado `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas 0-1000 en la ruta de chat estándar.
- Control de agentes móviles y *computer-use*: pensado para pilotar Android e iPhone (tap a partir de instrucción).
- Inferencia multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Compatibilidad con tooling de despliegue estándar: transformers, vLLM, llama.cpp, LM Studio y Ollama.
- Conversación multi-turno (etiqueta `conversational` en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz en móvil: el modelo recibe una captura de pantalla y una instrucción como "pulsa el botón compartir de la barra superior" y devuelve el punto de clic, lo que permite generar scripts de test end-to-end sobre dispositivos reales o emuladores sin localizadores frágiles basados en accesibilidad.
- Agentes móviles autónomos: integrado en un bucle de percepción-acción, cada paso captura la pantalla, el modelo localiza el siguiente elemento objetivo y el agente ejecuta el tap; su presupuesto de 1.280 tokens visuales mantiene la latencia baja en cada iteración.
- Asistencia a usuarios con discapacidad visual: dado un comando en lenguaje natural, el modelo identifica el control correspondiente en la pantalla y facilita la interacción guiada.
- RPA sobre aplicaciones sin API: para flujos que solo existen como interfaz gráfica (apps bancarias, paneles internos), el modelo actúa como localizador robusto que sustituye a la inspección manual de coordenadas.
- Despliegue en el borde con llama.cpp: usando el GGUF Q4_K_M (93,81 % en ScreenSpot-v2 móvil), puede ejecutarse en hardware modesto para agentes que corren junto al dispositivo sin depender de la nube.
- Generación de datasets de grounding: la ruta de chat con salida JSON permite etiquetar automáticamente capturas con cajas delimitadoras para entrenar o evaluar otros modelos de computer-use.
- Integración en pipelines de CI para apps móviles: verificación automática de que los elementos clave de la interfaz son localizables tras cada build.

## Benchmarks y rendimiento

Evaluaciones deterministas, greedy, presupuesto visual de 1.280 tokens, sin zoom-in ni ensembles.

| Benchmark / modo | Parametros | Mobile Text (290) | Mobile Icon (211) | Mobile total (501) | Overall (1.272) |
|---|---|---|---|---|---|
| Single-pass spatial readout (`support_kl`) | 4B | no disponible | 92,42 % | 96,41 % (483/501) | 94,34 % (1200/1272) |
| Single-pass spatial readout (`support_kl_iou`) | 4B | no disponible | no disponible | no disponible | 94,26 % (1199/1272) |
| llama.cpp GGUF Q8_0 | 4B | no disponible | no disponible | 94,01 % (471/501) | 91,90 % (1169/1272) |
| llama.cpp GGUF Q4_K_M | 4B | no disponible | no disponible | 93,81 % | no disponible |

Los datos de Mobile Text por modo individual no están desglosados en la información disponible; solo se confirma el 99,31 % de Mobile Text para la ruta de lectura espacial de un solo paso.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda 16 GB o más para comodidad.
- GGUF Q8_0: aproximadamente 5 GB de pesos; Q4_K_M: en torno a 3 GB.
- GPU recomendadas: A100 o H100 para serving de alta concurrencia con vLLM; RTX 4090 o RTX 3090 para desarrollo y despliegue individual en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB usando cuantización GGUF (Q4_K_M o Q8_0) vía llama.cpp, LM Studio u Ollama; en bfloat16 requiere 16 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama; el repositorio GGUF oficial está en `manina-ai/Manina-4B-HD-1.1-GGUF` y `convert_hf_to_gguf.py` funciona directamente sobre este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 movil | Licencia | Despliegue |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1 | 4,66B | no disponible (1.280 tokens visuales) | 96,41 % (readout) / 94,01 % (Q8_0 GGUF) | manina-research-1.0 | transformers, vLLM, llama.cpp, LM Studio, Ollama |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | segun Qwen | transformers, vLLM, GGUF |
| Manina-4B-HD-1.0 (version anterior) | ~4B | no disponible | no disponible (fallo en GGUF sin cabeza espacial) | manina-research-1.0 | transformers, GGUF |

No se dispone en la información proporcionada de resultados de otros modelos de grounding comparables (por ejemplo, especializaciones sobre Qwen-VL o UI-TARS) para establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de tareas de grounding y computer-use no está documentado y probablemente sea inferior al de un modelo generalista del mismo tamaño.
- Riesgo de alucinación de coordenadas: si el elemento descrito no existe en la pantalla, la ruta de chat puede devolver una caja plausible pero incorrecta; la cabeza espacial ofrece confianza calibrada, pero la ruta JSON no.
- Dependencia del presupuesto visual: resoluciones muy altas o interfaces con elementos muy pequeños pueden degradar la precisión al fusionarse en tokens de 32x32 píxeles.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme en instrucciones en castellano.
- Licencia `manina-research-1.0` (categoría `other`): es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source estándar.
- La ruta GGUF pierde precisión respecto a la lectura espacial (94,01 % frente a 96,41 % en móvil), y la versión 1.0 mostraba un fallo grave (0 % de precisión) al convertirse a GGUF sin la cabeza externa, lo que subraya la importancia de usar los GGUF oficiales de la 1.1.
- Sesgos conocidos: no documentados en la información disponible.
- Advertencia de producción: la model card incluye promoción de un servicio API comercial de pago; conviene separar esa información del comportamiento técnico del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- GGUF oficial: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Version anterior: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio de agente movil (ESP32/iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- CLI y API (comercial): https://manina.ai/cli
- Documentacion de la API: https://manina.ai/llm/docs
- Precios del servicio: https://manina.ai/pricing
