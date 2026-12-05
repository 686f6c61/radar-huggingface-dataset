# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF es una versión cuantizada en formato GGUF de un modelo agente para móviles desarrollado por experimentalmachines. Se trata de un modelo multimodal (imagen-texto a texto), derivado de LiquidAI/LFM3-VL-2B mediante fine-tuning, diseñado para operar como agente de interfaz gráfica en Android: recibe capturas de pantalla del teléfono y objetivos en inglés, y genera los pasos necesarios para completarlos. Con unos 1.729 millones de parámetros, es lo bastante ligero para ejecutarse en hardware de consumo mediante llama.cpp.

Es importante señalar que esta es una variante de desarrollo ("Dev-MultiSource"): el propio autor indica que se conserva únicamente para reproducir resultados de evaluación y recomienda usar en su lugar el modelo LFM3-VL-2B-MobileAgent. Su relevancia reside en demostrar que un modelo pequeño open source puede actuar como agente GUI móvil, entrenado solo a partir de demostraciones grabadas y sin interacción con un teléfono real durante el entrenamiento.

El repositorio incluye el modelo de lenguaje cuantizado en 4 bits (Q4_K_M) y un proyector de visión en Q8_0, sin modificar respecto al modelo base de LiquidAI, ya que el fine-tuning no tocó la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (vision-language transformer), no disponible el detalle exacto |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | No es MoE; todos los parámetros están activos |
| Longitud de contexto | 8192 tokens (usado en las evaluaciones con llama-server) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (proyector de visión); conversión vía F16 |
| Idiomas soportados | Inglés |
| Licencia | LFM Open License v1.0 (lfm1.0, tipo "other", heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B de LiquidAI, un modelo vision-language de unos 1,73 B de parámetros. Sobre esa base, experimentalmachines aplicó un fine-tuning especializado en tareas de agente GUI móvil. El proyector de visión del GGUF distribuido es idéntico al del modelo original de LiquidAI (mmproj-LFM3-VL-2B-Q8_0.gguf), lo que confirma que el ajuste fino se centró en el modelo de lenguaje y no en la torre de visión.

El nombre "MultiSource" y las limitaciones declaradas indican que el entrenamiento se realizó exclusivamente a partir de demostraciones grabadas de uso de teléfonos, sin que el modelo interactuara nunca con un dispositivo en vivo durante el entrenamiento. El agente funciona con objetivos en inglés, procesa una captura de pantalla por paso y mantiene memoria limitada a un historial de texto de 8 pasos. La conversión a GGUF se hizo con llama.cpp (commit cd959bae9, convert_hf_to_gguf.py a F16 y posterior cuantización Q4_K_M), procedimiento reproducible byte a byte respecto al GGUF del modelo principal.

No hay información disponible sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Comprensión de capturas de pantalla de Android: interpreta la interfaz gráfica visible en una imagen para decidir la siguiente acción.
- Ejecución de objetivos (goals) en lenguaje natural en inglés, descompuestos en pasos de interacción con la GUI.
- Razonamiento multi-paso con historial de texto limitado a 8 pasos previos (sin memoria persistente más allá de eso).
- Procesamiento de una sola captura de pantalla por paso.
- Formato de salida compatible con razonamiento estilo DeepSeek (flag `--reasoning-format deepseek` en llama-server); la model card no menciona literalemente etiquetas de razonamiento concretas.
- Diseñado para servir como agente conversacional con entrada imagen-texto (pipeline image-text-to-text).
- No está pensado para uso autónomo desatendido en teléfonos con cuentas, mensajes o pagos reales.

## Casos de uso

- Automatización de tareas en Android a partir de objetivos en inglés: el usuario describe una meta ("abrir la configuración y activar el modo avión") y el modelo, viendo cada captura de pantalla, propone la acción siguiente.
- Investigación en agentes GUI móviles: al ser un modelo de desarrollo conservado para reproducibilidad, es adecuado para replicar los experimentos del repositorio del proyecto y comparar resultados.
- Benchmarking de agentes móviles on-device: su tamaño de ~1,7 B y el formato GGUF permiten ejecutarlo localmente y medir tasas de éxito en harnesses propios.
- Desarrollo de prototipos de asistentes móviles: integrable con llama-server para construir pipelines que capturan la pantalla, consultan al modelo y ejecutan la acción propuesta.
- Generación de datos de demostración: puede usarse para anotar o validar secuencias de interacción grabadas en teléfonos.
- Evaluación comparativa de fine-tunes sobre LFM3-VL-2B: sirve como punto de referencia de una variante entrenada con múltiples fuentes de datos ("MultiSource") frente al modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en la model card. El repositorio del proyecto enlaza un documento de resultados (docs/results.md en GitHub) donde el autor indica que están "cada resultado con su fuente", pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo pesa 1,3 GB; con el GGUF Q4_K_M del modelo de lenguaje (~1-1,2 GB aprox.) más el mmproj Q8_0, cabe holgadamente en GPUs de 4-6 GB o incluso en CPU con RAM modesta. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4060 o superior es más que suficiente); con `-ngl 99` se descargan todas las capas a GPU. También viable en CPU.
- Sí cabe en GPUs de consumo de gama baja y, con llama.cpp, incluso en equipos sin GPU dedicada.
- Despliegue: llama.cpp (llama-server con `--mmproj` para la parte visual). La model card no menciona vLLM, Ollama o TGI; al ser GGUF, la vía soportada es llama.cpp y derivados.
- Comando de servicio usado en las evaluaciones: `llama-server -m LFM3-VL-2B-MobileAgent-Dev-MultiSource-Q4_K_M.gguf --mmproj mmproj-LFM3-VL-2B-Q8_0.gguf -c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Enfoque | Licencia |
|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF | ~1,73 B | GGUF (Q4_K_M + mmproj Q8_0) | Agente GUI Android (variante de desarrollo) | LFM Open License v1.0 |
| LFM3-VL-2B-MobileAgent (recomendado por el autor) | ~1,73 B | GGUF disponible | Agente GUI Android (modelo principal) | LFM Open License v1.0 |
| LiquidAI/LFM3-VL-2B (base) | ~1,73 B | GGUF | Modelo vision-language generalista | LFM Open License v1.0 |

La diferencia clave frente al modelo principal LFM3-VL-2B-MobileAgent es el estado de desarrollo: esta variante se mantiene solo para reproducir resultados de evaluación y no se recomienda para uso general. Frente al modelo base de LiquidAI, este fine-tune está especializado en tareas de agente móvil, aunque el proyector de visión permanece intacto.

## Limitaciones y advertencias

- Es un modelo de investigación en estado de desarrollo; el autor recomienda explícitamente usar LFM3-VL-2B-MobileAgent en su lugar.
- No debe actuar de forma desatendida en un teléfono con cuentas, mensajes o pagos reales: riesgo de acciones no deseadas.
- Solo acepta objetivos en inglés.
- Procesa una única captura de pantalla por paso, sin memoria más allá del historial de texto de 8 pasos.
- Entrenado exclusivamente con demostraciones grabadas: nunca interactuó con un teléfono real durante el entrenamiento, lo que puede degradar el comportamiento en entornos vivos (interfaces cambiantes, estados inesperados).
- Riesgo de alucinación: no disponible datos concretos, pero al ser un modelo pequeño de 1,7 B entrenado solo con demostraciones, la fiabilidad en pasos complejos es limitada.
- Licencia LFM Open License v1.0 (tipo "other"): conviene revisar el archivo LICENSE para conocer las condiciones exactas de uso comercial antes de desplegar en producción.
- Idioma de la model card y del proyecto: inglés; la documentación de prompts y formatos está en el modelo base.

## Enlaces

- Modelo GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF
- Modelo base del fine-tune: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF del modelo base (fuente del mmproj): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto (código, datos, harnesses y resultados): https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Documentación de resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Licencia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF/blob/main/LICENSE
