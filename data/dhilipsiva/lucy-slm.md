# dhilipsiva/lucy-slm

## Resumen

Lucy D es un conjunto de ajustes finos por LoRA sobre la familia Qwen3, publicados por el desarrollador independiente dhilipsiva. El objetivo no es construir un modelo de propósito general, sino encarnar una identidad conversacional persistente ("Lucy D") cuya memoria se almacena como texto plano en el formato nibli. Se distribuye en dos variantes: una de 0,6 mil millones de parámetros en GGUF q8_0 pensada para ejecutarse en CPU mediante candle compilado a WebAssembly, y otra de 1,7 mil millones en formato MLC (q4f16_1 y q4f32_1) para WebGPU a través de WebLLM.

La relevancia del proyecto es fundamentalmente demostrativa: muestra cómo un modelo pequeño puede desplegarse íntegramente en el navegador del usuario, sin servidor, con pesos cuantizados y un runtime específico para WebAssembly o WebGPU. El repositorio ocupa 4,9 GB e incluye tanto los pesos GGUF como las librerías precompiladas de WebLLM para Qwen3, fijadas a una revisión concreta.

El entrenamiento se realizó con LoRA de rango 32 fusionado en los pesos base, sobre datos derivados de la memoria pública del autor, una obra con licencia CC-BY-4.0 y un manuscrito privado convertido en pares de pregunta y respuesta generados por un modelo profesor local. La licencia es Apache-2.0, heredada de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA (r=32) fusionado |
| Parametros totales | 596.049.920 (variante 0.6B); variante 1.7B no detallada en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q8_0 (0.6B); MLC q4f16_1 y q4f32_1 (1.7B) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, MLC (WebLLM), safetensors (repo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y Qwen3-1.7B, arquitecturas transformer decoder-only con atención estándar. Sobre ellas se aplicó un LoRA de rango 32 que posteriormente se fusionó en los pesos base, de modo que la inferencia no requiere adaptadores separados. El formato de pesos resultante es GGUF q8_0 para la variante pequeña y MLC en q4f16_1 y q4f32_1 para la de 1,7B, orientados respectivamente a candle/WebAssembly y a WebLLM/WebGPU.

Los datos de entrenamiento provienen de tres fuentes: la memoria pública del autor exportada mediante la herramienta `lucy dataset` en un commit concreto, la obra *Rights Nobody Has to Earn* bajo CC-BY-4.0 y un manuscrito privado no publicado que solo se aprendió como preguntas y respuestas parafraseadas. Un modelo profesor local, Qwen3.6-35B-A3B, generó los pares de pregunta y respuesta, que fueron filtrados mediante compuertas de calidad antes del entrenamiento. El prompting emplea ChatML con el contenido de `system.txt` literal y el turno del asistente abierto con un bloque think vacío (etiquetas think), a temperatura baja de 0,3.

## Capacidades

- Generación de texto conversacional en inglés con una persona definida ("Lucy D").
- Respuesta a preguntas sobre una memoria textual concreta y sobre una obra del autor.
- Declaración explícita de desconocimiento cuando la información no está en su memoria (compuerta "unknown" con valores de 0,951 y 0,9412).
- Ejecución en navegador: WebAssembly vía candle para la variante 0.6B y WebGPU vía WebLLM para la 1.7B.
- Formato de chat ChatML con bloque think vacío al inicio del turno del asistente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Chat de personaje embebido en una web estática: la variante 0.6B en GGUF q8_0 se carga con candle compilado a WebAssembly, permitiendo conversaciones sin backend ni coste de servidor.
- Demostración de inferencia en el navegador con WebGPU: la variante 1.7B en MLC q4f16_1 se ejecuta mediante WebLLM, útil para prototipos de asistentes locales con aceleración gráfica.
- Asistente de memoria personal: el modelo responde sobre un corpus textual exportado (formato nibli) y admite decir "no lo sé" cuando el dato no está presente, adecuado para consultas acotadas a un dominio documental.
- Base para experimentos de ajuste de personalidad: el LoRA r=32 fusionado sirve como plantilla para replicar el pipeline sobre otros corpus pequeños y otras identidades.
- Evaluación de pipelines de filtrado de datos: las compuertas documentadas (known, unknown, recitation, private_canary) ejemplifican un método reproducible para validar ajustes finos con datos privados.
- Prototipado de aplicaciones educativas offline: al ejecutarse en el cliente, el modelo puede integrarse en materiales didácticos sin depender de conectividad ni de APIs externas.

## Benchmarks y rendimiento

Datos de evaluación sobre conjunto de test reservado, según la model card:

| Modelo | Metrica | Valor | Umbral | Cumple |
|---|---|---|---|---|
| qwen3-0.6b | known | 0.5495 | >= 0.9 | no |
| qwen3-0.6b | unknown | 0.951 | >= 0.9 | si |
| qwen3-0.6b | contrast_leak | 0.0096 | <= 0.05 | si |
| qwen3-0.6b | voice | 1.0 | >= 0.95 | si |
| qwen3-0.6b | book | 0.345 | >= 0.7 | no |
| qwen3-0.6b | private_canary | 0 | <= 0 | si |
| qwen3-0.6b | recitation | 0 | <= 0 | si |
| qwen3-1.7b | known | 0.6429 | >= 0.9 | no |
| qwen3-1.7b | unknown | 0.9412 | >= 0.9 | si |
| qwen3-1.7b | contrast_leak | 0.008 | <= 0.05 | si |
| qwen3-1.7b | voice | 1.0 | >= 0.95 | si |
| qwen3-1.7b | book | 0.4142 | >= 0.7 | no |
| qwen3-1.7b | private_canary | 0 | <= 0 | si |
| qwen3-1.7b | recitation | 0 | <= 0 | si |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Variante 0.6B en GGUF q8_0: aproximadamente 0,6 GB de pesos; ejecutable en CPU dentro del navegador mediante WebAssembly, sin GPU dedicada.
- Variante 1.7B en MLC q4f16_1 y q4f32_1: requiere WebGPU, es decir, un navegador con soporte y una GPU compatible; el tamaño de pesos cuantizados no se detalla en la información disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni requisitos de VRAM para servidor.
- Opciones de despliegue documentadas: candle compilado a WebAssembly y WebLLM sobre WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en navegador | Notas |
|---|---|---|---|---|---|
| Lucy D 0.6B / 1.7B | 0.6B / 1.7B | no disponible | Apache-2.0 | Si (candle/WebAssembly, WebLLM/WebGPU) | Ajuste de persona sobre Qwen3 |
| Qwen3-0.6B (base) | 0.6B | no disponible en la informacion | Apache-2.0 | Si, con runtimes equivalentes | Modelo generalista sin persona |
| Qwen3-1.7B (base) | 1.7B | no disponible en la informacion | Apache-2.0 | Si, con WebLLM | Modelo generalista sin persona |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "es un disfraz" y que la fluidez no equivale a veracidad: lo que dice sobre su memoria y sobre los libros debe tratarse como poco fiable.
- Las compuertas de "known" (0,5495 en 0.6B y 0,6429 en 1.7B) y "book" (0,345 y 0,4142) no alcanzan los umbrales fijados (0,9 y 0,7); el autor las eximió explícitamente el 2026-11-13.
- Riesgo de alucinación en preguntas fuera del corpus de entrenamiento, pese a la buena puntuación en la compuerta "unknown".
- Soporte exclusivo de inglés; no se documentan otros idiomas.
- Entrenado sobre datos personales y una obra privada; el corpus no es reproducible ni auditable por terceros.
- Longitud de contexto no documentada, lo que impide planificar conversaciones largas con garantías.
- Uso comercial permitido por Apache-2.0, pero la utilidad práctica está acotada a la persona y al corpus del autor.
- Sin soporte documentado de tool calling, agentes, visión o audio.
- El repositorio incluye librerías precompiladas de WebLLM fijadas a una revisión concreta; actualizarlas puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dhilipsiva/lucy-slm
- Repositorio nibli: https://github.com/dhilipsiva/nibli
- Demo de chat: https://dhilipsiva.dev/chat/
- candle: https://github.com/huggingface/candle
- WebLLM: https://github.com/mlc-ai/web-llm
- Memoria pública del autor: https://huggingface.co/dhilipsiva/lucy (commit 7c62d6ef34d188feef16c665ce2ac2670f0be8cc)
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
