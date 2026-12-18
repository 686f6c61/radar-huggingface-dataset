# MagmaStudios/VERO-Coder-V2

## Resumen
VERO-Coder-V2 es un modelo de generacion de codigo de 8B parametros desarrollado por Magma Studios, afinado sobre Qwen/Qwen3-8B mediante un adaptador LoRA (r=32, alpha=64) fusionado en los pesos base. Su objetivo principal es resolver un fallo concreto de su predecesor (VERO-Coder V1): la generacion de paginas web que se cortaban a medias. Para ello, todos los ejemplos del dataset caben completos en una ventana de 2.048 tokens, de modo que las aplicaciones web se emiten integras, desde `<!DOCTYPE html>` hasta `</html>`, con CSS y JavaScript incluidos.

El modelo se entreno con QLoRA 4-bit sobre una Google Colab T4 (15 GB) usando un dataset propio de 12.875 conversaciones (12.489 de entrenamiento y 386 de validacion), con 420 pasos y una perdida final de 0,60. Su contexto de posicion es de 4.096 tokens, aunque el entrenamiento se realizo con 2.048. Es relevante ahora por su enfoque practico: generacion de aplicaciones web completas, React, Python, JavaScript, SQL y APIs, con soporte bilingue espanol/ingles y publicacion bajo licencia Apache 2.0 con pesos en safetensors bf16 y adaptador LoRA incluido.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B con LoRA fusionado) |
| Parametros totales | 8B (aproximado, segun model card; el recuento de parametros de HF no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de posicion (entrenado con 2.048) |
| Tipos de cuantizacion | 4-bit nf4 (doble cuantizacion) usada en entrenamiento; pesos publicados en bf16 |
| Idiomas soportados | Espanol, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, en shards); adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8B parametros, sobre el que se aplico un adaptador LoRA con rango 32, alpha 64 y dropout 0,05 sobre las siete proyecciones (q, k, v, o, gate, up, down), lo que supone 87,3 M parametros entrenables (1,05 % del total). El entrenamiento se realizo con QLoRA 4-bit nf4 (doble cuantizacion) para caber en una GPU T4 de 15 GB, con batch efectivo 16, longitud maxima de 2.048 tokens, tasa de aprendizaje 1e-4 con schedule coseno y 3 % de warmup. El proceso completo duro 420 pasos en 97 minutos, con una perdida final de 0,60.

El dataset, MagmaStudios/VERO-Coder-V2-Dataset, contiene 12.875 conversaciones en formato de mensajes: 4.349 de Python y algoritmos, 3.228 de JavaScript y CSS, 2.185 de apps web completas, 536 de React, 1.100 de depuracion en ingles y espanol, 376 de backends y APIs (FastAPI, Flask, Node/Express), 999 de TypeScript, SQL y fragmentos, y 102 de espanol e identidad. La longitud media por ejemplo es de 548,8 tokens (p90 de 798, maximo de 1.947). Se descartaron 182 ejemplos por coincidir con los 164 prompts de HumanEval, con verificacion final de cero coincidencias, y se eliminaron duplicados exactos. El adaptador se fusiono en los pesos y se publico en shards safetensors en bf16.

## Capacidades
- Generacion de codigo en Python, JavaScript, TypeScript, HTML, CSS, SQL y JSX/React.
- Generacion de aplicaciones web completas en un solo archivo, desde `<!DOCTYPE html>` hasta `</html>`, con estilos y logica integrados.
- Depuracion: identificacion de bugs, explicacion y solucion corregida en ingles y espanol.
- Construccion de backends y APIs con FastAPI, Flask y Node/Express, incluyendo CRUD y validacion.
- Componentes React con `useState`, `useEffect` y `useMemo`.
- Conversacion multi-turno en espanol e ingles con plantilla de chat de Qwen3.
- Modo de razonamiento opcional mediante etiquetas think (desactivable con `enable_thinking=False`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Generacion de landing pages y portafolios completos: el modelo puede emitir un archivo HTML autonomo con CSS y JavaScript integrados, ya que el entrenamiento garantiza que las apps web caben enteras en 2.048 tokens, evitando el corte a medias que sufria la version anterior.
- Prototipado rapido de dashboards y calculadoras: con un prompt en espanol o ingles se obtiene una pagina funcional lista para abrir en el navegador, adecuada para validar ideas antes de pasar a un framework.
- Depuracion asistida en pipelines de desarrollo: el modelo explica el bug y devuelve la version corregida, util como paso previo a revision humana en pull requests.
- Generacion de componentes React: produce JSX con hooks (`useState`, `useEffect`, `useMemo`) para integrar en proyectos existentes, aunque con 536 ejemplos de entrenamiento la cobertura es limitada.
- Creacion de APIs CRUD: genera codigo de FastAPI, Flask o Node/Express con validacion, util para prototipos de backend y pruebas internas.
- Asistencia en consultas SQL y tipado TypeScript: util para autocompletar consultas y definir tipos en tareas repetitivas de desarrollo.
- Uso educativo bilingue: explicaciones y soluciones en espanol e ingles para estudiantes que necesitan ejemplos completos y comentados.

## Benchmarks y rendimiento
| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 | 64,63 % (106/164) | Decodificacion greedy, inferencia 4-bit nf4 en T4, medido el 2026-12-17 |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, MBPP, etc.) en la informacion disponible. No se dispone de comparativas oficiales frente a modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 16 GB en bf16 para un modelo de 8B; aproximadamente 5-6 GB en cuantizacion 4-bit.
- GPU recomendadas: A100, H100 o L40S para produccion en bf16; RTX 4090 (24 GB) para bf16 con holgura; T4 (15 GB) solo con cuantizacion 4-bit, como se uso en el entrenamiento.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16, y en GPUs de 8-12 GB con cuantizacion 4-bit (RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama si se generan cuantizaciones GGUF (no se publican en el repo).
- Latencia y throughput estimados: no disponibles. El entrenamiento de 420 pasos en T4 duro 97 minutos, pero no se documentan metricas de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Coder-V2 | 8B | 4.096 | 64,63 % (4-bit) | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| VERO-Mini-V5 | 8B | no disponible | no disponible | no disponible | Hugging Face (Magma Studios) |
| VERO-Mini-V4-Expanded | 3B | no disponible | no disponible | no disponible | Hugging Face (Magma Studios) |

No se dispone de datos de benchmarks comparativos publicados para los modelos de la familia VERO ni para el base Qwen3-8B en la informacion proporcionada.

## Limitaciones y advertencias
- Ventana de contexto efectiva limitada: aunque el modelo soporta 4.096 tokens de posicion, se entreno con 2.048, por lo que el rendimiento puede degradarse por encima de esa longitud.
- Dataset pequeno y muy especializado (12.875 ejemplos), lo que limita la generalizacion a dominios de codigo no representados (por ejemplo, C++, Rust, Go, movil).
- Cobertura de React limitada (536 ejemplos); la generacion de componentes complejos puede ser inconsistente.
- Riesgo de alucinacion en APIs y librerias: aunque la model card recomienda `do_sample=False` o `temperature=0.3` para reducir invenciones, no hay evaluacion sistematica de fidelidad.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado mayoritariamente en ingles y espanol, el rendimiento en otros idiomas no esta evaluado.
- El benchmark HumanEval se midio en 4-bit nf4 sobre T4, por lo que el rendimiento en bf16 puede diferir y no se reporta.
- Recuento de parametros de Hugging Face sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el dataset mezcla conjuntos publicos cuyas licencias deben revisarse en la tarjeta del dataset antes de redistribuir derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Coder-V2
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Coder-V2-Dataset
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Coder-V2/tree/main/lora_adapter
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Perfil del autor: https://huggingface.co/MagmaStudios
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
