# bartowski/CodeImageGen_Pictor-27B-GGUF

## Resumen

Pictor-27B es un modelo de generación de texto especializado en la síntesis de imágenes mediante código. En lugar de producir píxeles directamente, el modelo escribe programas JavaScript que, al ejecutarse, renderizan la imagen descrita en el prompt. Está desarrollado por CodeImageGen y se construye como un fine-tuning de Qwen3.8-27B, primero con entrenamiento supervisado y después con aprendizaje por refuerzo sobre recompensas de imagen y de programa. Esta ficha documenta la cuantización GGUF realizada por bartowski del checkpoint original.

El modelo cuenta con 27.320.697.856 parámetros (aproximadamente 27B) y adopta un enfoque poco habitual en el espacio text-to-image: la salida es código ejecutable, lo que facilita la inspección, la edición y la reproducibilidad del resultado. Incorpora decodificación especulativa mediante MTP (multi-token prediction) y calibración imatrix en las cuantizaciones, lo que mejora la relación calidad/tamaño frente a cuantizaciones estándar.

La relevancia actual del modelo radica en su carácter abierto (licencia Apache 2.0) y en la disponibilidad de pesos GGUF que permiten ejecutarlo en hardware de consumo. Al ser un modelo conversacional con soporte de tool calling y formato de prompt tipo ChatML, puede integrarse en pipelines de agentes que necesiten generar artefactos visuales programáticos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de 27B parámetros, y se especializa mediante un proceso en dos fases: entrenamiento supervisado sobre pares de prompt e imagen/programa, seguido de aprendizaje por refuerzo con recompensas derivadas tanto de la imagen renderizada como del propio programa generado. Este esquema de RL sobre recompensas de imagen y de código es la innovación central: el modelo aprende a producir JavaScript que, ejecutado, se aproxima a la imagen solicitada, optimizando simultáneamente la fidelidad visual y la corrección del programa.

Las cuantizaciones GGUF se generaron con llama.cpp release b12843 e incorporan calibración imatrix, que ajusta la precisión de los pesos según su importancia para reducir la degradación en cuantizaciones bajas. El modelo soporta decodificación especulativa mediante MTP (multi-token prediction), lo que puede acelerar la inferencia. El formato de prompt es ChatML con etiquetas think para el razonamiento, y el autor recomienda un esfuerzo de razonamiento «xhigh» en el system prompt.

## Capacidades

- Generación de código JavaScript que renderiza imágenes a partir de una descripción textual (code-based image generation).
- Generación de texto conversacional en formato multi-turno (ChatML).
- Razonamiento explícito mediante etiquetas think, con esfuerzo de razonamiento configurable.
- Soporte de tool calling / function calling con formato XML definido en el prompt.
- Capacidad de razonamiento multi-paso orientado a la construcción de programas correctos.
- Decodificación especulativa (MTP) para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación programática de ilustraciones: el modelo produce JavaScript que dibuja la imagen solicitada, lo que permite versionar, editar y reejecutar el código para reproducir o modificar el resultado.
- Creación de assets para prototipos web: se integra en pipelines que necesitan gráficos generados y ejecutables en el navegador sin depender de un servicio de imágenes externo.
- Automatización de diagramas técnicos: a partir de una descripción, el modelo escribe código que renderiza esquemas, útil para documentación generada automáticamente.
- Agentes que generan artefactos visuales: gracias al soporte de tool calling, puede encadenarse en un agente que decida cuándo producir una imagen como parte de una tarea mayor.
- Experimentación en investigación sobre text-to-image basado en código: su licencia Apache 2.0 y sus pesos GGUF facilitan la reproducción de experimentos en hardware asequible.
- Generación de contenido educativo interactivo: el código JavaScript resultante puede incrustarse en materiales didácticos que renderizan figuras bajo demanda.
- Iteración rápida en local: con cuantizaciones Q4_K_M (17,38 GB) puede ejecutarse en estaciones de trabajo con GPU de consumo para probar prompts y ajustar el estilo de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 ≈ 54,66 GB; Q8_0 ≈ 29,05 GB; Q6_K ≈ 23,78 GB; Q5_K_M ≈ 20,85 GB; Q4_K_M ≈ 17,38 GB; IQ4_NL ≈ 17,38 GB.
- GPU recomendadas: para bf16, A100 80 GB o H100; para Q8_0, A100 40 GB o H100; para Q6_K y Q5_K_M, GPU de 24-32 GB (RTX 4090, A6000, L40S); para Q4_K_M, GPU de 24 GB con margen ajustado.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_S; en GPUs de 16 GB no cabe el modelo completo y requeriría offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints GGUF; vLLM y TGI no aplican directamente a este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B (esta ficha) | 27B | no disponible | Text-to-image basado en código JavaScript | Apache 2.0 | GGUF en HF |
| Modelos text-to-image difusos (p. ej. Stable Diffusion) | variable | no aplica | Generación directa de píxeles | variable | amplia |
| Qwen3.8-27B (base) | 27B | no disponible | Generación de texto general | no disponible | safetensors |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo genera código que debe ejecutarse para obtener la imagen; la calidad final depende del entorno de ejecución y de la corrección del JavaScript producido.
- Riesgo de alucinación en el código generado: programas sintácticamente válidos pero que no renderizan lo solicitado.
- No se dispone de información sobre sesgos, composición del dataset ni cobertura idiomática.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas de contexto largo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del checkpoint base Qwen3.8-27B antes de un uso comercial en producción.
- Las cuantizaciones bajas (Q4 e inferiores) pueden degradar la corrección del código generado; se recomienda Q5_K_M o superior para tareas sensibles a la precisión.
- El modelo está etiquetado como conversacional, pero su especialización principal es la generación de imágenes por código; su rendimiento en tareas generales de texto no está documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/CodeImageGen_Pictor-27B-GGUF
- Modelo base original: https://huggingface.co/CodeImageGen/Pictor-27B
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
