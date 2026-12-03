# abrarfahim19/atoshi-decision-qwen3-0.6b-gguf

## Resumen

Atoshi Decision Model es un ajuste fino supervisado (LoRA + post-entrenamiento) del modelo base Qwen/Qwen3-0.6B, desarrollado por abrarfahim19 como componente de decisión para Atoshi, un gemelo digital de código abierto orientado a privacidad y ejecución local, escrito en Rust. El modelo resuelve una tarea muy concreta: clasificar y seleccionar opciones de decisión (etiquetas A–P) en un único paso de inferencia, devolviendo la letra de opción elegida junto con log-probabilidades calibradas que permiten derivar una confianza utilizable aguas abajo.

El modelo se ha destilado a partir de un profesor sintético (zai.glm-5.3-low-thinking) sobre 2.172 ejemplos sintéticos validados en dos iteraciones, y se distribuye cuantizado en Q8_0 GGUF (610 MB) para inferencia 100 % offline en Apple Silicon y Linux (CPU+GPU) mediante llama-server. Con 596.049.920 parámetros totales (aproximadamente 0,6 B), está pensado para ejecutarse en hardware de consumo y no como modelo de propósito general.

Su relevancia actual radica en que demuestra un patrón de destilación de un profesor frontier a un modelo sub-1B con pérdida mínima en una tarea restringida (93,3 % de exact match frente al 94,6 % del profesor, cerrando el 98,2 % de la brecha) y sin degradación tras cuantización Q8_0. No obstante, es un modelo de nicho: solo emite una letra de opción, no genera texto libre, y su licencia restringe el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-0.6B soporta contexto largo, pero la model card no declara valor para este ajuste) |
| Tipos de cuantizacion | Q8_0 (GGUF); el adaptador LoRA original en bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Distil Labs R&D Model License (otros); base Apache-2.0; datos del profesor MIT |
| Formato de pesos | safetensors (adaptador LoRA), GGUF Q8_0 (610 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de aproximadamente 0,6 B de parámetros. Sobre él se aplica un ajuste fino con LoRA (r=64, lora_alpha=64) y posteriormente se fusionan los pesos y se cuantizan a Q8_0 GGUF, preservando rope_theta = 1000000 para compatibilidad con llama.cpp. La innovación principal es de tipo "System-One": el modelo no razona paso a paso, sino que en un único forward pass lee las log-probabilidades de las letras de opción (A–P) y devuelve la elegida con max_tokens: 1, sin generar tokens de prosa. La plantilla qwen3_nothink.jinja prellena las etiquetas think vacías para forzar que el primer token generado sea siempre la letra de opción en mayúscula.

El entrenamiento se basa en destilación desde zai.glm-5.3-low-thinking (profesor frontier) sobre 2.172 ejemplos sintéticos validados, en dos iteraciones: la primera con 1.527 filas y la segunda ampliada a 2.172. Se aplica escalado de temperatura (T = 1,80, registrado en calibration.json) para calibrar las confianzas downstream, con un ECE de 0,037 sobre 120 filas de hard-negatives reservadas. No se menciona RLHF ni DPO; el proceso es supervisado y orientado a calibración.

## Capacidades

- Clasificación de decisión restringida: selecciona una opción entre etiquetas A–P en un único token de salida.
- Lectura de log-probabilidades por opción (top_logprobs) para derivar confianza calibrada.
- Calibración de confianza mediante temperatura ajustada (T = 1,80) y ECE de 0,037.
- Ejecución 100 % offline en Apple Silicon (Metal) y Linux (CPU+GPU) mediante llama-server.
- Inferencia de baja latencia: mediana de 131 ms en M4 Metal.
- Compatibilidad con llama.cpp y plantilla ChatML mínima (minja).
- No soporta generación de texto libre, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de decisiones en el gemelo digital Atoshi: el modelo clasifica la intención del usuario y selecciona la opción de acción adecuada entre un conjunto fijo de alternativas, integrándose en el backend Rust de Atoshi mediante el script serve_offline.sh.
- Clasificación de intención con umbral de confianza: al devolver log-probabilidades calibradas, permite descartar decisiones de baja confianza y escalarlas a un componente superior o a revisión humana.
- Automatización de decisiones en local sin conexión: adecuado para entornos con requisitos de privacidad estrictos (dispositivos personales, Apple Silicon) donde no se puede enviar datos a la nube.
- Filtrado de hard-negatives en pipelines de datos: el modelo puede usarse para preetiquetar o descartar casos ambiguos antes de un proceso de revisión, dado su rendimiento en el conjunto de hard-negatives (93,3 %).
- Prototipado rápido de sistemas de decisión: sirve como baseline sub-1B para validar arquitecturas de decisión antes de escalar a modelos mayores.
- Investigación en destilación y calibración: el paquete incluye adaptador LoRA, calibration.json y licencias, lo que facilita reproducir o extender el experimento en investigación académica.
- Despliegue en dispositivos de borde: los 610 MB en Q8_0 permiten ejecutarlo en equipos con poca memoria y sin GPU dedicada, como portátiles con CPU moderna.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 120 filas de hard-negatives reservadas:

| Modelo / backend | Tamano | Exact match (binario) | Slice acc (Intent / Site / Ask) | Calibracion (ECE, menor es mejor) | Latencia mediana (M4 Metal) |
|---|---|---|---|---|---|
| Base sin ajustar Qwen/Qwen3-0.6B | bf16 | 27/120 (22,5 %) | No disponible | No disponible | No disponible |
| Reglas de dominio / palabras clave | No aplica | 53/120 (44,2 %) | No disponible | 0,103 | < 1 ms |
| Iter 1: Qwen3-0.6B (1.527 filas) | 610 MB Q8_0 | 105/120 (87,5 %) | 91,7 % / 75,0 % / 87,5 % | 0,046 (T=2,20) | 137 ms |
| Iter 2 (esta release): Qwen3-0.6B (2.172 filas) | 610 MB Q8_0 | 112/120 (93,3 %) | 95,8 % / 83,3 % / 95,8 % | 0,037 (T=1,80; bruto 0,053) | 131 ms |
| Profesor frontier zai.glm-5.3-low-thinking | Frontier | 94,6 % (media de 2 ejecuciones) | No disponible | No disponible | Brecha del profesor cerrada en un 98,2 % |

La model card indica cero pérdida por cuantización: Q8_0 GGUF (112/120) iguala a bfloat16 en vLLM (112/120), con 0,0 pp de diferencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 610 MB para el GGUF Q8_0 en inferencia; el adaptador LoRA original en bfloat16 requiere alrededor de 1,2 GB (0,6 B parámetros × 2 bytes) más overhead.
- GPU recomendadas: Apple Silicon (M4 con Metal, medido en la model card); en Linux puede ejecutarse en CPU o GPU según la compilación de llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria libre; también en CPU.
- Opciones de despliegue: llama.cpp / llama-server (soporte explícito con plantilla qwen3_nothink.jinja y rope-freq-base 1000000); integración en el repositorio Atoshi mediante serve_offline.sh. No se menciona soporte para vLLM, TGI u Ollama en la model card.
- Latencia y throughput: mediana de 131 ms en M4 Metal con max_tokens: 1; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atoshi Decision Qwen3-0.6B (este) | 596 M | No disponible | 93,3 % exact match en 120 hard-negatives | Distil Labs R&D (no comercial en prototipado) | Hugging Face, GGUF |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | 22,5 % exact match en la misma tarea | Apache-2.0 | Hugging Face |
| Profesor zai.glm-5.3-low-thinking | Frontier | No disponible | 94,6 % (media de 2 ejecuciones) | MIT (datos del profesor) | No disponible como pesos abiertos en esta ficha |
| Reglas de dominio / palabras clave | No aplica | No aplica | 44,2 % exact match | No aplica | Implementación propia |

No se dispone de comparación con otros modelos sub-1B ajustados para tareas de decisión en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo emite una letra de opción (A–P); no genera texto libre ni mantiene conversaciones.
- Entrenado únicamente en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación estructural: si la plantilla no se aplica correctamente (etiquetas think no prellenadas), el primer token puede no ser una letra de opción válida.
- La calibración depende de aplicar la temperatura T = 1,80 de calibration.json; sin ese escalado, las confianzas no son fiables.
- Licencia Distil Labs R&D: uso gratuito solo para prototipado no comercial, investigación y desarrollo en EE. UU. y EEE/UE; el uso comercial requiere licencia adicional.
- Al redistribuir, es obligatorio conservar LICENSE, STUDENT_LICENSE (Apache-2.0) y TEACHER_LICENSE (MIT).
- Los benchmarks se basan en 120 filas de hard-negatives de un dominio concreto; no hay evidencia de generalización a otros dominios.
- No se publican datos sobre sesgos, robustez adversarial ni comportamiento fuera de distribución.
- Fecha de creación en el repositorio (2026-11-28) y escaso número de descargas (186) y likes (0): modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/abrarfahim19/atoshi-decision-qwen3-0.6b-gguf
- Repositorio Atoshi: https://github.com/abrarfahim19/atoshi
- Distil Labs: https://distillabs.ai
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
