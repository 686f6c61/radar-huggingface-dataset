# experimentalmachines/LFM2.5-2.6B-ExecuTorch

## Resumen

LFM2.5-2.6B-ExecuTorch es una exportación del modelo LiquidAI/LFM2.5-2.6B al formato ExecuTorch (.pte), publicada por el usuario experimentalmachines, para ejecutar inferencia de texto completamente en dispositivo (on-device) en teléfonos Android. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada del modelo base de Liquid AI con el objetivo de que quepa y funcione en hardware móvil, incluyendo aceleración por CPU (XNNPACK), GPU (Vulkan) y NPU de MediaTek (NeuroPilot).

El repositorio ofrece múltiples variantes con ventanas de contexto fijas que van desde 512 hasta 32.768 tokens, con tamaños de fichero que oscilan entre 0,41 GB y 1,81 GB según el backend y la cuantización. Esto lo hace relevante para desarrolladores que necesitan desplegar un LLM de 2.600 millones de parámetros en un teléfono sin conexión, con un presupuesto de memoria típico de unos 5 GB.

La ficha se centra en la distribución ExecuTorch; los datos de arquitectura y entrenamiento del modelo base se indican como no disponibles cuando la información proporcionada no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-2.6B; exportado a ExecuTorch) |
| Parametros totales | 2.600 millones (según nombre del modelo; no confirmado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 512, 2.048, 4.096, 8.192, 16.384 y 32.768 tokens según variante (ventana fija por fichero) |
| Tipos de cuantizacion | 8da4w con GPTQ (XNNPACK CPU); a16w4kv8 con GPTQ (NPU MT6989); a16w8 (NPU MT6991); embeddings en fp32 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | .pte (ExecuTorch); tokenizer.json; embedding-fp32.bin para NPU |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-2.6B ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el proceso de exportación: el modelo se convierte a ExecuTorch 1.4.0 con cuantización GPTQ y se empaqueta en ficheros .pte con ventanas de contexto fijas. La caché KV se asigna completamente en tiempo de carga, por lo que la ventana queda determinada por el fichero elegido y no puede ampliarse en ejecución.

Las variantes para CPU usan XNNPACK con cuantización 8da4w (8 bits para pesos, 4 bits para activaciones según la nomenclatura) y funcionan en cualquier ARM64. Las variantes para NPU emplean MediaTek NeuroPilot: en MT6989 (Dimensity 9300) con a16w4kv8 y en MT6991 (Dimensity 9400) con a16w8, divididas en tres chunks por fichero. Los ficheros NPU requieren el runner específico de NeuroPilot y solo se ha verificado su estructura, no su ejecución, al no haber runtime NPU en el host de validación. Los ficheros XNNPACK y Vulkan sí pasan una prueba básica de generación ("Paris").

## Capacidades

- Generación de texto autoregresiva en dispositivo, con pipeline text-generation.
- Inferencia offline en Android sin dependencia de servidores externos.
- Ejecución en CPU ARM64 mediante XNNPACK en cualquier dispositivo compatible con ExecuTorch 1.4.0.
- Aceleración por NPU en SoCs MediaTek Dimensity 9300 y Dimensity 9400 (previa validación en dispositivo).
- Ventanas de contexto configurables por fichero, de 512 a 32.768 tokens.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de texto offline en aplicaciones Android: el modelo puede generar respuestas conversacionales sin conexión, usando la variante XNNPACK de 2k o 4k (1,78-1,79 GB) para mantener el consumo de memoria dentro de un presupuesto móvil típico.
- Autocompletado y redacción en teclados o editores móviles: con la variante de 2.048 tokens y 1,78 GB, la latencia y el espacio en disco son aceptables para sugerencias en tiempo real en un teléfono de gama alta.
- Procesamiento de documentos cortos en local: la variante de 8k (1,79 GB) permite resumir o extraer información de correos y notas sin enviar datos a la nube, útil por privacidad.
- Análisis de conversaciones largas: la variante de 32k (1,81 GB) admite hilos de chat extensos o transcripciones, siempre que el dispositivo pueda asignar la caché KV completa al cargar.
- Prototipado de aplicaciones on-device con ExecuTorch: los ficheros XNNPACK sirven como referencia para validar pipelines de inferencia en Android antes de optimizar para NPU.
- Despliegue con aceleración NPU en dispositivos MediaTek: en Dimensity 9300 o 9400, las variantes NeuroPilot (0,41-1,10 GB por chunk) reducen el consumo energético y liberan la CPU, aunque requieren el runner específico y validación previa en el dispositivo.
- Evaluación comparativa de backends: el repositorio permite medir el rendimiento de CPU frente a NPU con el mismo modelo base, útil para decisiones de arquitectura en productos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que las variantes XNNPACK superaron una prueba básica de generación con la respuesta "Paris"; las variantes NPU solo fueron verificadas estructuralmente. No se proporcionan métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,41 GB y 1,81 GB por fichero según backend y ventana; la caché KV se asigna completa al cargar, por lo que el consumo real depende de la ventana elegida. El config.json de cada carpeta incluye una estimación `fits_phone_budget` contra un presupuesto de 5 GB.
- CPU: cualquier ARM64 compatible con ExecuTorch 1.4.0 (variantes XNNPACK).
- GPU: variantes Vulkan para ExecuTorch 1.4.0 (tamaños no detallados en la información).
- NPU: MediaTek Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991), con el runner NeuroPilot correspondiente.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; el formato .pte está orientado a ejecución móvil, no a servidores.
- Despliegue: ExecuTorch 1.4.0 y la aplicación Android openweights (github.com/alpharomercoma/openweights); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ExecuTorch (esta ficha) | 2,6B (según nombre) | 512-32.768 (fijo por fichero) | .pte (ExecuTorch) | lfm1.0 | Hugging Face, 973 descargas |
| LiquidAI/LFM2.5-2.6B (modelo base) | 2,6B (según nombre) | no disponible | safetensors (presumible) | lfm1.0 | Hugging Face |
| Otras exportaciones ExecuTorch de LLM pequeños | no disponible | no disponible | .pte | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto es fija por fichero: no puede ampliarse en tiempo de ejecución y la caché KV se reserva completa al cargar, lo que puede provocar fallos de memoria si se elige una ventana mayor de la que el dispositivo soporta.
- Las variantes NPU solo han sido verificadas estructuralmente; no hay evidencia de ejecución correcta en hardware real en la información disponible.
- El repositorio ocupa 27,2 GB, aunque cada fichero individual es mucho menor; conviene descargar solo la variante necesaria.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- Al ser una conversión de terceros (no oficial de Liquid AI), no hay garantías de soporte ni de paridad exacta con el modelo base.
- El tokenizer.json aparece truncado en la model card ("copied unchang"), por lo que conviene verificar su integridad antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Aplicación Android openweights: https://github.com/alpharomercoma/openweights
- Licencia (referenciada en la model card): LICENSE dentro del repositorio
