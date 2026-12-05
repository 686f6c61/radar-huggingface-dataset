# experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF

## Resumen

LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF es una compilación en formato GGUF del modelo experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly, un ajuste fino de LiquidAI/LFM2.5-VL-450M orientado a control de interfaces Android a partir de capturas de pantalla. El modelo resuelve la tarea de GUI agent móvil: dado un objetivo en inglés y una captura de pantalla, produce la acción siguiente sobre la interfaz del teléfono. Esta versión GGUF es la que el autor utilizó para ejecutar sus evaluaciones en llama.cpp y se publica para reproducibilidad.

El modelo base es un vision-language de 354.483.968 parámetros (aproximadamente 450M nominales) con capacidades image-text-to-text. El ajuste fino se realizó exclusivamente sobre demostraciones grabadas de control Android, sin interacción con dispositivos reales durante el entrenamiento. La compilación incluye el modelo de lenguaje cuantizado a Q4_K_M y el proyector visual del modelo base en Q8_0, sin modificar por el ajuste.

Es relevante ahora como referencia reproducible de un agente móvil de muy bajo coste computacional, aunque el propio autor lo marca como modelo de desarrollo y recomienda sustituirlo por LFM3-VL-2B-MobileAgent para uso real. La licencia heredada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base LFM2.5-VL-450M de LiquidAI) con proyector visual separado |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de servicio con `-c 8192`); historial de texto de 8 pasos |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada de LiquidAI/LFM2.5-VL-450M) |
| Formato de pesos | GGUF (llama.cpp, build `cd959bae9`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre LiquidAI/LFM2.5-VL-450M, un vision-language de unos 450M parámetros con un proyector visual que transforma la imagen en tokens para el modelo de lenguaje. En esta compilación GGUF el proyector se mantiene en Q8_0 y no fue alterado por el ajuste fino; solo el modelo de lenguaje se cuantizó a Q4_K_M. El pipeline declarado es image-text-to-text y el modelo procesa una captura de pantalla por paso.

El ajuste fino se realizó exclusivamente sobre demostraciones grabadas de control Android (AndroidControlOnly), sin que el modelo haya interactuado con un teléfono en vivo durante el entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El contexto operativo es limitado: el modelo mantiene un historial de texto de 8 pasos y no tiene memoria más allá de esa ventana.

## Capacidades

- Generación de acciones de control sobre interfaces Android a partir de una captura de pantalla y un objetivo en inglés.
- Comprensión de imagen (screenshot) mediante el proyector visual del modelo base.
- Razonamiento de un solo paso: una captura por paso, sin planificación multi-paso autónoma más allá del historial de 8 pasos.
- Salida en formato de acción interpretable por el arnés de evaluación del proyecto (ver model card del modelo base para el formato exacto de prompt y salida).
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de tool calling, function calling ni modo thinking.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Reproducción de resultados de investigación: el autor publica esta compilación porque es la que usó en sus evaluaciones; sirve para replicar sus métricas con llama.cpp y el mismo build.
- Evaluación de agentes GUI móviles en laboratorio: permite medir la tasa de acierto de acciones sobre capturas de AndroidControl sin depender de un dispositivo real.
- Prototipado de pipelines de automatización de pruebas de UI: el modelo puede generar la acción siguiente sobre una pantalla capturada y compararse con la acción esperada en un arnés de test.
- Docencia y experimentación con modelos pequeños: 354M parámetros en Q4_K_M caben en hardware muy modesto y permiten estudiar el comportamiento de un VLM de control móvil con coste mínimo.
- Generación de datos sintéticos de acciones: usar el modelo para etiquetar capturas con acciones candidatas y filtrar después con revisión humana.
- Comparación de cuantizaciones: la pareja Q4_K_M más mmproj Q8_0 permite analizar el impacto de la cuantización en tareas de percepción visual y control.
- No se recomienda su uso en producción ni en dispositivos con cuentas, mensajes o pagos reales, según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio del proyecto (docs/results.md) para los resultados con su fuente, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0.3 GB; el modelo Q4_K_M más el proyector Q8_0 caben holgadamente en menos de 1 GB de memoria, aunque no se dispone de una cifra oficial de VRAM pico.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente por tamaño; no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores; también es viable en CPU.
- Opciones de despliegue: llama.cpp (build `cd959bae9` o compatible) mediante `llama-server` con `--mmproj`; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF (este) | 354.483.968 | 8192 (historial de 8 pasos) | en | lfm1.0 | Modelo de desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent | no disponible en la información | no disponible | no disponible | no disponible | Recomendado por el autor como sustituto |
| LiquidAI/LFM2.5-VL-450M (base) | ~450M | no disponible | no disponible | lfm1.0 | Modelo base sin ajuste a control Android |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo mantiene solo para reproducibilidad y recomienda no usarlo, sustituyéndolo por LFM3-VL-2B-MobileAgent.
- Riesgo de seguridad: no debe actuar sin supervisión en un teléfono con cuentas, mensajes o pagos reales.
- Idiomas: solo acepta objetivos en inglés.
- Contexto: una captura por paso y memoria limitada a un historial de texto de 8 pasos; sin planificación de largo horizonte.
- Entrenamiento: solo con demostraciones grabadas, nunca con interacción en vivo, lo que puede provocar un rendimiento inferior ante estados de pantalla no vistos.
- Riesgo de alucinación de acciones: al ser un modelo de 450M ajustado sobre un dataset acotado, puede generar acciones no válidas para la pantalla mostrada.
- Licencia: LFM Open License v1.0 heredada; es necesario revisar el archivo LICENSE para las condiciones de uso comercial, que no se detallan en la información disponible.
- No se documentan sesgos específicos; al estar entrenado solo en Android e inglés, el sesgo de dominio es evidente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Modelo recomendado por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
