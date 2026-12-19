# ml-intern-internal/gpt-64m-fineweb-edu

## Resumen

GPT-64M-FineWeb-Edu es un modelo de lenguaje autorregresivo de tipo GPT, con aproximadamente 64 millones de parámetros, entrenado desde cero por el usuario ml-intern-internal sobre unos 1.000 millones de tokens del dataset HuggingFaceFW/fineweb-edu (configuración `sample-10BT`). El entrenamiento se completó en un único día sobre una GPU t4-small, lo que lo convierte en un caso de estudio de preentrenamiento de bajo presupuesto más que en un modelo orientado a producción.

La arquitectura es un transformer decoder-only clásico de 12 capas, dimensión de modelo 512, 8 cabezas de atención, contexto de 1.024 tokens y vocabulario GPT-2 BPE de 50.257 tokens, con embeddings atados. El autor lo describe explícitamente como un reajuste de alcance por restricciones de presupuesto de una petición original de 350M parámetros y 20.000 millones de tokens, y advierte de que se trata de un preentrenamiento real y completo, pero no de un modelo competitivo.

Su relevancia es fundamentalmente metodológica y educativa: documenta una receta reproducible de preentrenamiento (AdamW, cosine decay, fp16 autocast, un solo epoch) y sirve como base para experimentos de continuación de preentrenamiento o evaluación con herramientas como ML Intern.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (12 capas, d_model 512, 8 cabezas) |
| Parametros totales | ~64M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16 durante el entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrenado sobre fineweb-edu, mayoritariamente inglés) |
| Licencia | ODC-BY |
| Formato de pesos | no disponible (librería transformers; presumiblemente safetensors, no confirmado en la información) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT estándar: 12 capas de transformer decoder-only con dimensión de modelo 512, 8 cabezas de atención, embeddings atados entre entrada y salida, vocabulario GPT-2 BPE de 50.257 tokens y ventana de contexto de 1.024 tokens. El total de parámetros ronda los 64 millones.

El preentrenamiento se realizó desde cero sobre aproximadamente 1.000 millones de tokens únicos empaquetados de `HuggingFaceFW/fineweb-edu` (config `sample-10BT`), en un solo epoch. La receta emplea AdamW con learning rate máximo de 1,2e-3, decaimiento coseno, 200 pasos de warmup, weight decay de 0,1, batch efectivo de 128×1.024 tokens y autocast en fp16. Todo el entrenamiento se ejecutó en un día sobre una única GPU t4-small. No se documenta RLHF, DPO ni ajuste por instrucciones, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva en inglés (dominio predominante de fineweb-edu).
- Modelado de lenguaje y continuación de texto con contexto de hasta 1.024 tokens.
- Capacidad incipiente de razonamiento y respuesta a preguntas derivada únicamente del preentrenamiento, sin ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el dataset de origen es mayoritariamente anglófono.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Experimentos educativos de preentrenamiento: reproducir la receta completa (AdamW, cosine decay, fp16) en una GPU t4-small para estudiar dinámicas de entrenamiento a escala de 64M parámetros y 1B tokens.
- Base para continuación de preentrenamiento: el modelo puede usarse como punto de partida para seguir entrenando sobre datos propios mediante las herramientas de ML Intern, aprovechando que los pesos están en formato transformers.
- Evaluación comparativa de recetas: servir como línea base de bajo coste para medir el efecto de cambios en learning rate, batch size o composición de datos frente a un preentrenamiento de referencia.
- Generación de texto de dominio general en inglés: completar fragmentos o generar texto corto en aplicaciones de demostración donde la calidad lingüística no sea crítica.
- Estudio de escalado y leyes de escala: al estar entrenado con ~16 tokens por parámetro, permite analizar la relación entre tokens vistos y pérdida en un régimen de cómputo mínimo.
- Prototipado de pipelines de inferencia: validar integraciones con transformers, vLLM o llama.cpp en entornos de desarrollo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados, pérdidas y el registro completo de la ejecución se añadirán cuando finalice el entrenamiento, pero no incluye cifras en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 MB en fp16 para los pesos (~64M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio entrenamiento se realizó en una t4-small.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en CPU para inferencia básica.
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo, aunque al ser un GPT estándar podrían ser compatibles tras conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-64M-FineWeb-Edu | ~64M | 1.024 | ~1B tokens de fineweb-edu, desde cero | ODC-BY | Hugging Face |
| GPT-2 small | 124M | 1.024 | WebText, ~40B tokens | MIT | Hugging Face |
| GPT-2 medium | 355M | 1.024 | WebText, ~40B tokens | MIT | Hugging Face |
| Pythia-70M | 70M | 2.048 | The Pile, ~300B tokens | Apache 2.0 | Hugging Face |

El modelo de este análisis es el más pequeño y el menos entrenado de la comparativa: con ~16 tokens por parámetro frente a los ~2.400 de Pythia-70M o los ~320 de GPT-2 small, su calidad esperada es sustancialmente inferior. Su interés no es competitivo sino metodológico y de reproducibilidad.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no es un modelo competitivo: es un preentrenamiento completo pero de presupuesto mínimo (~1B tokens, un día en t4-small).
- Sin ajuste por instrucciones ni RLHF: no sigue instrucciones de forma fiable y no es adecuado para chat o agentes.
- Riesgo elevado de alucinación y de texto incoherente más allá de frases cortas, dado el bajo número de tokens por parámetro.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas no documentados; el dataset fineweb-edu es mayoritariamente inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- Sesgos heredados de fineweb-edu (contenido web filtrado por calidad educativa, pero con sesgos de dominio y de idioma).
- Licencia ODC-BY: permite uso comercial con atribución, pero conviene revisar las obligaciones de atribución del dataset de origen.
- No se han publicado benchmarks ni registro de entrenamiento en el momento de la consulta, lo que impide verificar su rendimiento de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/gpt-64m-fineweb-edu
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
