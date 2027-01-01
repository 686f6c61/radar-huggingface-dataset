# deep1024/DimReader-4B

## Resumen

DimReader-4B es un modelo de visión-lenguaje de 4B de parámetros desarrollado por deep1024, ajustado a partir de Qwen/Qwen3-VL-4B-Instruct, especializado en lectura e interpretación de planos de fabricación mecánica. Convierte imágenes de planos técnicos en JSON estructurado con el cajetín (título, número de pieza, material, acabado), cotas impresas, llamadas de taladros y roscas, tabla de agujeros y dimensiones del material en bruto. Cuando un campo del cajetín no aparece en el plano, devuelve `null` en lugar de inventarlo.

El modelo está orientado a equipos de presupuestación (RFQ) y ERP en fabricación, donde extraer datos de cotización de imágenes de planos suele ser un cuello de botella manual. Se distingue por su proceso de entrenamiento en dos fases: ajuste supervisado sobre 7.987 láminas sintéticas y refinamiento con RL (GRPO) sobre 400 pasos, más una evolución v2 (29 de diciembre de 2026) que añade dos adaptadores PEFT que mejoran notablemente la lectura de letra pequeña mediante la alimentación de cinco vistas por plano (hoja completa y cuatro cuartos).

Es relevante ahora porque la v2 alcanza 82,2 % en un conjunto de 30 planos reales nuevos (frente al 58,3 % de v1), superando al Qwen3-VL-8B en el benchmark DimBench-RFQ con la mitad de parámetros (94,8 % frente a 81,9 % en `test`; 82,5 % frente a 70,6 % en `hard`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), con adaptadores LoRA/PEFT en v2 |
| Parámetros totales | 4B (según ID del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la generación de respuesta admite hasta 2.048 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-VL-4B-Instruct, un transformer de visión-lenguaje de 4.000 millones de parámetros que procesa imágenes y texto para tareas de generación condicionada por imagen (`image-text-to-text`). Sobre él se aplica un ajuste específico de dominio. En la versión v1, el entrenamiento consistió en aprendizaje supervisado sobre 7.987 láminas sintéticas distribuidas en nueve pasos de complejidad creciente (desde llamadas individuales hasta hojas completas con secciones, vistas de detalle, marcos de tolerancia, tablas de revisión y listas de piezas), con 998 actualizaciones de 8 láminas y tasa de aprendizaje 5e-5. Posteriormente se aplicó refinamiento con GRPO (Group Relative Policy Optimization) durante 400 pasos, con 4 preguntas y 8 respuestas por paso.

La versión v2 se ofrece como dos conjuntos de adaptadores PEFT (`v2/part1` y `v2/part2`) que se cargan sobre los pesos v1 y se fusionan con `merge_and_unload()`. El script de inferencia (`v2/read_drawing.py`) combina la carga de ambas partes y alimenta al modelo con cinco imágenes por plano: la hoja completa y sus cuatro cuartos, lo que mejora la legibilidad de la tipografía pequeña. La evaluación se realizó sobre una metodología predefinida, con 94 preguntas sobre 30 planos reales de 12 fabricantes.

## Capacidades

- Extracción de campos de cajetín (número de pieza, material, acabado, tolerancias) como JSON, devolviendo `null` cuando el campo no existe en el plano.
- Lectura de cotas impresas, llamadas de taladros y roscas, tabla de agujeros, dimensiones del material en bruto y perfil de revolución de ejes torneados.
- Modos de consulta específicos mediante el script de v2: `title`, `callouts`, `dims`, `holes`, `envelope`, `profile`.
- Comprensión de planos técnicos con secciones, vistas de detalle, tablas de revisión y listas de piezas.
- OCR de tipografía técnica pequeña (mejorado en v2 mediante partición en cinco vistas).
- Capacidad conversacional (`conversational` según los tags) y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Presupuestación automática de piezas mecanizadas (RFQ): a partir de una imagen de plano, el modelo extrae cajetín, material, acabado, cotas y tamaño de material para alimentar directamente la hoja de presupuesto o el ERP, evitando la lectura manual de cada plano recibido.
- Integración con CADGlance para cotización completa: el modelo lee el plano y una aplicación asociada lo contrasta con el modelo 3D del cliente y mapea el presupuesto sobre la pieza, cubriendo el flujo completo de una RFQ.
- Autolocalización de material en bruto (`envelope`): extracción de las dimensiones del bloque o diámetro/longitud del eje para planificar el corte de stock antes de mecanizar.
- Extracción de llamadas de taladros y roscas (`callouts`, `holes`): generación de listados de operaciones de taladrado y roscado que pueden volcarse a hojas de proceso o a software CAM.
- Caracterización de ejes torneados (`profile`): obtención del perfil de revolución de un eje para calcular tiempos de torneado o regenerar el croquis.
- Control de calidad documental: verificación de que un plano recibido contiene los campos obligatorios de un cajetín (material, acabado, número de pieza) antes de admitirlo en el flujo de producción.
- Auditoría de revisiones: lectura de tablas de revisión y listas de piezas presentes en hojas completas para comprobar coherencia con la versión vigente del documento.

## Benchmarks y rendimiento

Resultados publicados por el autor:

| Conjunto de evaluación | Preguntas | v1 | v2 |
|---|---|---|---|
| 30 planos reales nuevos, con cuartos | 94 | 58,3 % | 82,2 % |
| 20 planos reales LIGO, con cuartos | 40 | 63,4 % | 84,0 % |
| 20 planos reales LIGO, solo hoja completa | 40 | 54,1 % | 69,0 % |
| Planos reales, set 1 (hoja completa) | 35 | 87,0 % | 87,7 % |
| Planos reales, set 2 (hoja completa) | 113 | 66,6 % | 71,9 % |
| Planos sintéticos nuevos, más variados (hoja completa) | 500 | 70,8 % | 88,1 % |

| Benchmark | DimReader-4B (v2) | Qwen3-VL-8B |
|---|---|---|
| DimBench-RFQ `test` | 94,8 % | 81,9 % |
| DimBench-RFQ `hard` | 82,5 % | 70,6 % |

En el conjunto de 30 planos reales nuevos, la mejora de v2 sobre v1 es de 23,8 puntos porcentuales (intervalo del 95 %: 18,1–29,8; p < 0,0001). v2 respondió correctamente 52 de las 94 preguntas (v1: 14) y acertó todas las preguntas en 6 de los 30 planos (v1: ninguno). Los 30 planos y sus respuestas no son públicos.

## Requisitos de hardware

- El autor indica que el modelo se puede ejecutar en una GPU T4 gratuita de Google Colab mediante el notebook de demostración; el checkpoint en bfloat16 ocupa alrededor de 9 GB de VRAM.
- Tamaño del repositorio: 9,1 GB (incluye pesos v1 y adaptadores v2).
- GPU recomendadas: cualquier GPU con al menos ~10 GB de VRAM para bfloat16, como T4, RTX 3080/3090, RTX 4070/4090, A10, L4, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM para bfloat16; con cuantización no disponible en la información proporcionada no se pueden dar cifras.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `accelerate` (`device_map="auto"`), PEFT para los adaptadores v2. Otros motores (vLLM, llama.cpp, Ollama, TGI) no aparecen mencionados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DimBench-RFQ `test` | DimBench-RFQ `hard` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DimReader-4B (v2) | 4B | No disponible | 94,8 % | 82,5 % | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B | 8B | No disponible | 81,9 % | 70,6 % | No disponible en la información | Hugging Face |
| DimReader-CAD-4B | 4B | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| DimReader-GDT-8B | 8B | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

DimReader-CAD-4B está construido sobre los pesos de v1 de DimReader-4B, y DimReader-GDT-8B está orientado específicamente a marcos de tolerancia (GD&T), tarea en la que v2 de DimReader-4B tiene poca cobertura.

## Limitaciones y advertencias

- En la prueba de 30 planos reales nuevos, 24 de los 30 tienen al menos una respuesta incorrecta; el propio autor recomienda revisar todo antes de presupuestar o fabricar una pieza.
- El conteo de taladros entre múltiples vistas es débil: 46 % de acierto en 5 preguntas.
- Los marcos de tolerancia solo aparecieron en 4 preguntas del conjunto de prueba, por lo que los resultados no son concluyentes para esa tarea; se recomienda DimReader-GDT-8B.
- El modelo está orientado a bloques fresados y ejes torneados; su comportamiento en otros tipos de pieza no está validado.
- Solo entrenado y evaluado en inglés; no se han publicado resultados en otros idiomas.
- El entrenamiento de v2 se realizó con una única ejecución y una única semilla; la clave de respuestas fue redactada y revisada por una persona no especialista en mecanizado.
- v1 (carpeta principal) puntúa considerablemente peor que v2; se debe usar explícitamente la carpeta `v2/` en producción.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones derivadas del modelo base Qwen3-VL-4B-Instruct no están detalladas en la información disponible; conviene revisar la licencia del modelo base.
- Riesgo de alucinación en campos no presentes: el autor afirma que el modelo devuelve `null`, pero la evaluación en 30 planos reales muestra un 18 % de respuestas incorrectas incluso en v2, por lo que la fiabilidad campo a campo no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/DimReader-4B
- Adaptadores v2: https://huggingface.co/deep1024/DimReader-4B/tree/main/v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio GitHub DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Notebook de demostración (Colab): https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web de DimBench-RL: https://dimbench-rl.vercel.app
- Aplicación CADGlance: https://cadglance.vercel.app
- Código de CADGlance: https://github.com/Deepesh1024/cad-glance
- Dataset DimBench-RFQ: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Herramienta de evaluación lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/deep1024/dimbench-rl-demo
- DimReader-CAD-4B: https://huggingface.co/deep1024/DimReader-CAD-4B
- DimReader-GDT-8B: https://huggingface.co/deep1024/DimReader-GDT-8B
