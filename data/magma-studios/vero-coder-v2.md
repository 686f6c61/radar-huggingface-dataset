# Magma-Studios/VERO-Coder-V2

## Resumen

VERO-Coder-V2 es un modelo de generación de código de 8B parámetros desarrollado por Magma Studios, afinado mediante QLoRA sobre Qwen/Qwen3-8B. Forma parte de la familia VERO y está especializado en la generación de aplicaciones web completas (HTML, CSS y JavaScript en un solo archivo), además de Python, React, TypeScript, SQL y APIs. El objetivo declarado es corregir el fallo principal de su predecesor, VERO-Coder-V1: páginas web que se cortaban a medias.

El ajuste se realizó con un dataset propio de 12.875 conversaciones (12.489 de entrenamiento y 386 de validación), con una longitud media de 548,8 tokens por ejemplo y un máximo de 1.947 tokens incluyendo el system prompt. El adaptador LoRA (r=32, α=64) se fusionó en los pesos y se publica en formato safetensors en bf16. La ventana de contexto es de 4.096 tokens, aunque el entrenamiento se realizó con 2.048.

Su relevancia radica en que ofrece un modelo de código bilingüe (español e inglés) con licencia Apache 2.0, entrenado íntegramente en una GPU T4 de 15 GB, lo que lo hace accesible para despliegue en hardware modesto. Reporta un 64,63 % de pass@1 en HumanEval con decodificación greedy, con verificación de cero contaminación frente a los 164 prompts del test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3-8B) con adaptador LoRA fusionado (r=32, α=64) |
| Parametros totales | 8B (87,3 M parámetros entrenables en el LoRA, 1,05 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de posición (entrenado con 2.048) |
| Tipos de cuantizacion | 4-bit nf4 (doble cuantización) durante el entrenamiento; pesos publicados en bf16 |
| Idiomas soportados | Español, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, en shards), adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-8B, un transformer decoder-only de 8B parámetros. El ajuste se realizó mediante QLoRA en 4-bit nf4 con doble cuantización para caber en una Google Colab T4 de 15 GB. El LoRA se aplicó sobre las siete proyecciones (`q, k, v, o, gate, up, down`) con rango 32, alpha 64 y dropout 0,05, lo que supone 87,3 M parámetros entrenables (1,05 % del total). El entrenamiento usó 12.489 ejemplos, batch efectivo de 16 (1 × 16), longitud máxima de 2.048 tokens, LR 1e-4 con schedule coseno y 3 % de warmup, completando 420 pasos en 97 minutos con una pérdida final de 0,60. El adaptador se fusionó posteriormente en los pesos y se publicó en shards safetensors en bf16.

El dataset propio (MagmaStudios/VERO-Coder-V2-Dataset) contiene 12.875 conversaciones en formato de mensajes: 4.349 de Python y algoritmos, 3.228 de JavaScript y CSS, 2.185 de apps web completas, 536 de React, 1.100 de depuración en inglés y español, 376 de backends y APIs (FastAPI, Flask, Node/Express), 999 de TypeScript, SQL y fragmentos, y 102 de español e identidad. La longitud media es de 548,8 tokens por ejemplo (mediana 531, p90 798, máximo 1.947 con system prompt). Se descartaron 182 ejemplos por coincidir con los 164 prompts de HumanEval, con verificación independiente de 0 coincidencias, y se eliminaron duplicados exactos, asegurando el token de fin de turno en todas las conversaciones.

## Capacidades

- Generación de código en Python, JavaScript, CSS, HTML, TypeScript, SQL, React y APIs (FastAPI, Flask, Node/Express).
- Generación de aplicaciones web completas en un solo archivo, de `<!DOCTYPE html>` a `</html>`, con CSS y JavaScript incluidos.
- Depuración de código: identificación de bugs, explicación y solución corregida, en inglés y español.
- Razonamiento paso a paso sobre problemas de programación y algoritmos.
- Soporte conversacional multi-turno en formato de mensajes (chat template de Qwen3).
- Capacidad bilingüe español-inglés, con ejemplos de identidad y español incluidos en el dataset.
- Modo thinking desactivable mediante `enable_thinking=False` en el chat template (etiquetas think).
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Generación de landing pages y prototipos web: el modelo produce archivos HTML completos con CSS y JavaScript embebidos en una sola respuesta, gracias a que el entrenamiento garantiza que cada ejemplo cabe entero en la ventana de 2.048 tokens y las apps van completas de principio a fin.
- Componentes React reutilizables: genera JSX con `useState`, `useEffect` y `useMemo` a partir de una descripción funcional, adecuado para prototipado rápido de interfaces en equipos que trabajan en español.
- Depuración asistida en español: el dataset incluye 1.100 ejemplos de código con bug, explicación y solución corregida, lo que permite usar el modelo para revisar errores en código propio y obtener la explicación en castellano.
- Generación de APIs REST: produce endpoints CRUD con validación en FastAPI, Flask o Node/Express, útil para arrancar backends sencillos en proyectos internos.
- Asistencia en consultas SQL y TypeScript: el bloque de 999 ejemplos de TypeScript, SQL y fragmentos cubre tipos, consultas y utilidades, aplicable a tareas de autocompletado o generación de consultas en herramientas internas.
- Educación y formación en programación: el modelo puede explicar algoritmos, estructuras de datos y ejercicios completos en español, aprovechando los 4.349 ejemplos de Python y algoritmos del dataset.
- Generación de calculadoras, dashboards, tiendas y formularios: el bloque de 2.185 apps web completas cubre estos patrones concretos, lo que lo hace adecuado para generar plantillas funcionales de forma directa.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 | 64,63 % (106/164) | Decodificación greedy, inferencia 4-bit nf4 en T4, medido el 2026-12-17 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible. El autor indica que el dataset de entrenamiento se filtró contra los 164 prompts del test de HumanEval, con verificación independiente de 0 coincidencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia, los pesos se publican en bf16 (tamaño de repo de 17,4 GB), lo que implica del orden de 16 GB de VRAM en bf16; en cuantización 4-bit nf4 el autor ejecutó inferencia en una T4 de 15 GB.
- GPU recomendadas: el autor validó el entrenamiento e inferencia en una Google Colab T4 de 15 GB con cuantización 4-bit nf4. No se documentan recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU consumer: sí, al menos en una T4 de 15 GB con cuantización 4-bit nf4, según la evaluación reportada por el autor.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El autor reporta 97 minutos para 420 pasos de entrenamiento en T4, pero no datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Coder-V2 | 8B | 4.096 tokens | 64,63 % | Apache 2.0 | Hugging Face (Magma-Studios/VERO-Coder-V2) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la información | no disponible | no disponible en la información | Hugging Face (Qwen/Qwen3-8B) |
| VERO-Mini-V5 | 8B | no disponible | no disponible | no disponible en la información | Familia VERO (Magma Studios) |
| VERO-Mini-V4-Expanded | 3B | no disponible | no disponible | no disponible en la información | Familia VERO (Magma Studios) |

La comparativa se limita a los modelos mencionados en la información disponible. No se dispone de datos de benchmarks de los modelos de la familia VERO ni del modelo base Qwen3-8B en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento más allá del HumanEval de VERO-Coder-V2.

## Limitaciones y advertencias

- Ventana de contexto efectiva de 2.048 tokens durante el entrenamiento, aunque el modelo soporta 4.096 tokens de posición; las respuestas que excedan 2.048 tokens pueden degradarse.
- Dataset de entrenamiento relativamente pequeño (12.489 ejemplos), lo que puede limitar la generalización a dominios de código no cubiertos (por ejemplo, C++, Rust, Go, Java o sistemas embebidos no aparecen en la composición del dataset).
- Riesgo de alucinación en APIs y librerías: el autor recomienda `do_sample=False` o `temperature=0.3` para código, lo que indica que con muestreo alto puede inventar funciones o sintaxis.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas limitados a español e inglés; no se garantiza calidad en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el dataset mezcla conjuntos públicos con licencias permisivas cuyos créditos están en la tarjeta del dataset; conviene revisar esa tarjeta antes de uso comercial en producción.
- El modelo no documenta soporte de tool calling ni function calling, por lo que no es adecuado para pipelines de agentes que requieran invocación de herramientas.
- El modelo fue entrenado en una T4 con 4-bit nf4; no hay datos de rendimiento en otras configuraciones de cuantización ni en GPUs de gama alta.
- La model card menciona un Space en vivo (huggingface.co/spaces/MagmaStudios/VERO-3.0-Models) y una familia VERO con otros modelos, pero no se aportan detalles de rendimiento comparado de esos modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magma-Studios/VERO-Coder-V2
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Coder-V2-Dataset
- Adaptador LoRA: https://huggingface.co/Magma-Studios/VERO-Coder-V2/tree/main/lora_adapter
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Perfil de Magma Studios: https://huggingface.co/MagmaStudios
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
