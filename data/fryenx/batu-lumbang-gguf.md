# FryenX/batu-lumbang-gguf

## Resumen

Batu Lumbang Q4_K_M es un ajuste fino (fine-tune) del modelo Qwen3.5 de 1.9B de parámetros, publicado por el usuario FryenX en formato GGUF con cuantización Q4_K_M. Está orientado a un caso de uso muy concreto: actuar como asistente informativo para la aplicación SIMAGRO, un proyecto de ecoturismo de manglares en Batu Lumbang. El modelo responde en indonesio e inglés.

El repositorio contiene un único archivo de pesos cuantizado (`batu-lumbang-q4_k_m.gguf`) de aproximadamente 1,3 GB, pensado para ejecutarse con builds recientes de `llama.cpp` (el autor indica la build `b13792` como referencia, debido a la arquitectura híbrida de Qwen3.5). La ventana de contexto está configurada en 4096 tokens para la aplicación, y el modelo expone un endpoint compatible con OpenAI (`/v1/chat/completions`) en la demo Space asociada.

Es relevante ahora por su carácter de ejemplo de despliegue ligero y especializado: un modelo de menos de 2.000 millones de parámetros, cuantizado a 4 bits, que cabe en hardware modesto y se integra en una aplicación web real mediante una API compatible con OpenAI. La información pública disponible es escasa: no hay model card detallada con datos de entrenamiento, benchmarks ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (arquitectura híbrida, según la model card); transformer/MoE no especificado |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configurado para la aplicación) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | indonesio (id) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5 de 1.9B de parámetros. La model card menciona que Qwen3.5 emplea una arquitectura híbrida y que requiere una build reciente de `llama.cpp` (la build probada es `b13792`). No se detalla en la información disponible si la arquitectura combina atención con capas recurrentes, ni la proporción de parámetros activos.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. El propósito declarado del fine-tune es servir como asistente de información del proyecto SIMAGRO Batu Lumbang (ecoturismo de manglares), en indonesio e inglés. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia arquitectura Qwen3.5.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Asistente de información sobre el proyecto SIMAGRO Batu Lumbang y ecoturismo de manglares (dominio específico del fine-tune).
- Integración mediante endpoint compatible con OpenAI (`/v1/chat/completions`).
- Ejecución en `llama-server` de `llama.cpp` con parámetros de muestreo sugeridos (`-t 2 -c 4096 -n 240 --temp 0.2 --top-p 0.9`).
- Razonamiento, código, matemáticas, visión, tool calling o capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Asistente informativo de la aplicación SIMAGRO: el modelo responde preguntas de visitantes sobre el ecoturismo de manglares de Batu Lumbang, en indonesio o inglés, con una ventana de 4096 tokens suficiente para conversaciones multi-turno breves.
- Despliegue en una Space de Hugging Face: el autor indica que la demo Space usa el mismo archivo GGUF y expone un endpoint compatible con OpenAI para la web de SIMAGRO, lo que permite integrarlo sin reescribir el cliente.
- Servidor local con `llama-server`: el comando documentado (`llama-server -m batu-lumbang-q4_k_m.gguf --host 0.0.0.0 --port 7860 -t 2 -c 4096 -n 240 --temp 0.2 --top-p 0.9`) permite levantar una API en una máquina modesta con solo 2 hilos de CPU.
- Chatbot bilingüe indonesio-inglés en contexto turístico: útil para atención a visitantes internacionales y locales en un mismo flujo, aunque limitado al conocimiento del fine-tune.
- Prototipado de aplicaciones conversacionales con presupuesto de hardware bajo: un modelo de 1.9B cuantizado a Q4_K_M (≈1,3 GB) permite pruebas de integración en CPU o GPU consumer.
- Base para nuevos fine-tunes de dominio: al ser un ajuste fino de Qwen3.5 1.9B en GGUF, puede servir como referencia para replicar el pipeline de ajuste y cuantización en otros proyectos temáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,3 GB, por lo que se necesita del orden de 1,5-2,5 GB de memoria (VRAM o RAM) incluyendo overhead del contexto de 4096 tokens; cifra no publicada por el autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con ≥4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) sería suficiente en teoría, pero no hay datos de rendimiento publicados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥4 GB de VRAM; también puede ejecutarse en CPU (el ejemplo del autor usa `-t 2`, dos hilos).
- Opciones de despliegue: `llama.cpp` (build reciente, probada `b13792`), `llama-server` con endpoint compatible con OpenAI; otras opciones (vLLM, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Batu Lumbang Q4_K_M (este) | 1,9B | 4096 (configurado) | no disponible | GGUF en HF | Fine-tune de Qwen3.5 para SIMAGRO; indonesio/inglés |
| Qwen3.5 1.9B base | 1,9B | no disponible | no disponible en esta ficha | modelo base del que deriva | Referencia directa; el fine-tune hereda su arquitectura |
| Alternativas de 1-2B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Model card muy escasa: no hay detalles de dataset, entrenamiento, evaluación ni sesgos conocidos.
- Riesgo de alucinación: al ser un fine-tune de dominio (ecoturismo de manglares) sin evaluación publicada, no hay garantías sobre la precisión factual de sus respuestas.
- Contexto limitado a 4096 tokens, apto para conversaciones breves pero no para documentos largos.
- Idiomas restringidos a indonesio e inglés; no hay evidencia de buen rendimiento en castellano.
- Dependencia de una build reciente de `llama.cpp` (arquitectura híbrida de Qwen3.5); builds antiguas pueden no cargar el modelo correctamente.
- Repositorio con muy poca tracción (152 descargas, 1 like) y creado en diciembre de 2026: sin comunidad ni mantenimiento demostrado.
- No se documentan capacidades de tool calling, agentes ni visión; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FryenX/batu-lumbang-gguf
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
