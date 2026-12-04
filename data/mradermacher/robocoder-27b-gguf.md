# mradermacher/robocoder-27b-GGUF

## Resumen

robocoder-27b es un modelo de lenguaje especializado en robótica y IA encarnada (embodied AI), desarrollado originalmente por el usuario BinceQu de Hugging Face y cuantizado a formato GGUF por mradermacher. El modelo está diseñado como un agente de codificación para robótica (robot-coding-agent), orientado a la generación de código de control para plataformas robóticas heterogéneas (cross-embodiment), lo que lo sitúa en la intersección entre los modelos de código y los sistemas de control robótico.

Con 26.895.998.464 parámetros totales (aproximadamente 27B), el modelo se construye sobre la arquitectura Qwen3.5 según la etiqueta `qwen3_5` de la model card, y está asociado al artículo arXiv:2610.14018. Incorpora capacidades multimodales, como demuestra la presencia de ficheros `mmproj` (proyector multimodal) en el repositorio GGUF, lo que sugiere soporte de entrada visual además de texto.

La relevancia actual del modelo radica en su enfoque específico hacia el denominado "roboharness" y la codificación cross-embodiment: en lugar de ser un modelo generalista, apunta a un nicho concreto donde los desarrolladores necesitan que un LLM traduzca instrucciones de alto nivel en código ejecutable para distintos robots. Esta ficha describe la versión cuantizada GGUF publicada por mradermacher, que facilita el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun etiqueta `qwen3_5`); multimodal con proyector mmproj |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, segun la etiqueta `qwen3_5` incluida en la model card, lo que implica un transformer decoder-only con atención estándar. La presencia de ficheros `mmproj` (multi-modal projector) en las cuantizaciones confirma que el modelo incorpora un componente de proyección multimodal, probablemente para procesar entradas visuales junto con texto, algo coherente con su orientación a robótica donde la percepción visual es relevante.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio GGUF es una ficha de cuantización que remite al modelo base. La etiqueta `arxiv:2610.14018` sugiere la existencia de un artículo técnico asociado, pero su contenido no está incluido en la información proporcionada. Las innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) no están documentadas en la información disponible.

## Capacidades

- Generación de código para control robótico y agentes de codificación (robot-coding-agent).
- Soporte de razonamiento multi-paso orientado a tareas de robótica y embodied AI.
- Capacidades multimodales: presencia de proyector mmproj, lo que sugiere entrada de imágenes además de texto.
- Enfoque cross-embodiment: generación de código para distintas plataformas robóticas.
- Integración con "roboharness" (entorno de ejecución/prueba para agentes robóticos).
- Conversacional (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación de scripts de control robótico: el modelo traduce instrucciones en lenguaje natural a código ejecutable para brazos manipuladores o robots móviles, aprovechando su entrenamiento específico en robótica.
- Agente de codificación en pipelines de robótica: se integra como componente que genera y corrige código de control dentro de un "roboharness", permitiendo ciclos de prueba y error automatizados.
- Programación cross-embodiment: un mismo agente genera adaptaciones de una tarea para distintos robots (por ejemplo, distinto número de articulaciones o cinemática), reduciendo el trabajo manual de portabilidad.
- Asistencia a investigadores en embodied AI: ayuda a escribir código de simulación, entornos de entrenamiento por refuerzo y scripts de evaluación para experimentos con agentes encarnados.
- Procesamiento de instrucciones con entrada visual: gracias al proyector multimodal, puede recibir imágenes de escenas y generar código de actuación coherente con lo observado.
- Prototipado rápido en laboratorio: con cuantizaciones Q4_K_M (16,8 GB) puede ejecutarse en una GPU de consumo para iterar sobre código de robótica sin infraestructura de servidor.
- Documentación y explicación de código robótico: dado su carácter conversacional, puede explicar APIs de control, cinemática o protocolos de comunicación de robots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,2 GB de pesos; ~13-14 GB de VRAM con overhead.
  - Q3_K_M: ~13,6 GB; ~15-16 GB de VRAM.
  - Q4_K_S / Q4_K_M: ~15,7-16,8 GB; ~18-20 GB de VRAM.
  - Q5_K_M: ~19,4 GB; ~21-22 GB de VRAM.
  - Q6_K: ~22,2 GB; ~24 GB de VRAM.
  - Q8_0: ~28,7 GB; ~30-32 GB de VRAM.
  - Añadir ~0,7-1,0 GB si se usa el proyector multimodal (mmproj).
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) para cuantizaciones altas; RTX 4090 (24 GB) para Q4-Q6; RTX 3090 (24 GB) para Q4-Q5.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM/TGI requerirían los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| robocoder-27b | ~27B | no disponible | Robótica / embodied AI | apache-2.0 | GGUF, safetensors |
| Qwen2.5-Coder-32B | ~32B | 128K (tipico) | Código general | apache-2.0 | safetensors, GGUF |
| CodeLlama-34B | ~34B | 16K | Código general | Llama 2 custom | safetensors, GGUF |

La comparativa con modelos de código generalistas es aproximada: robocoder-27b se diferencia por su especialización en robótica y su componente multimodal, mientras que los alternativas citadas son modelos de código de propósito general. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación en la generación de código de control robótico, con implicaciones de seguridad física si se ejecuta sin validación.
- No se documentan sesgos conocidos ni evaluación de seguridad en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse en el modelo base (BinceQu/robocoder-27b) cualquier restricción adicional.
- La longitud de contexto no está especificada, lo que impide planificar tareas de contexto largo con garantías.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- El modelo está orientado a un nicho (robótica); su rendimiento en tareas generales de lenguaje no está evaluado.
- No hay datos de benchmarks publicados, por lo que la evaluación de calidad debe hacerse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/robocoder-27b-GGUF
- Modelo base: https://huggingface.co/BinceQu/robocoder-27b
- Página de descargas del cuantizador: https://hf.tst.eu/model#robocoder-27b-GGUF
- Artículo asociado (referencia): https://arxiv.org/abs/2610.14018
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
