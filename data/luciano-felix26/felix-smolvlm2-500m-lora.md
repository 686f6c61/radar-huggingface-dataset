# Luciano-felix26/felix-smolvlm2-500m-lora

## Resumen

Félix / GatoGPT es un adaptador LoRA entrenado sobre el modelo vision-language HuggingFaceTB/SmolVLM2-500M-Video-Instruct, desarrollado por el usuario Luciano-felix26. Su objetivo declarado es describir en español el estado de una tablet Redmi Pad SE a partir de imágenes, un caso de uso muy acotado que sirve como prueba de concepto de ajuste fino multimodal en un entorno de recursos limitados.

El adaptador cuenta con 3.276.800 parámetros entrenables y se entrenó en CPU durante 48 pasos (74 minutos) sobre datos sintéticos generados con dibujos PIL. El modelo base es SmolVLM2-500M, un VLM compacto de Hugging Face que combina un encoder visual con un decoder de lenguaje de aproximadamente 500 millones de parámetros y soporta entrada de vídeo e imagen.

La relevancia de esta ficha es fundamentalmente metodológica: documenta un intento de especialización lingüística (español) y de dominio sobre un VLM pequeño, con resultados que el propio autor reconoce como no concluyentes (acierto por palabra clave de 0,25 tanto en el modelo base como en el adaptado). No es un modelo listo para producción, sino un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre SmolVLM2-500M-Video-Instruct (transformer vision-language) |
| Parametros totales | 3.276.800 parámetros entrenables en el adaptador (el modelo base tiene ~500M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | no disponible (no se ha convertido a GGUF ni cuantizado) |
| Idiomas soportados | español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango no especificado en la información disponible, con 3.276.800 parámetros entrenables, aplicado sobre la revisión `4cde9d208e19519c36917aa170fffc7e381aa0ad` de SmolVLM2-500M-Video-Instruct. El modelo base es un transformer vision-language que procesa imágenes y vídeo mediante un encoder visual y genera texto con un decoder de lenguaje de ~500M de parámetros.

El entrenamiento se realizó en CPU durante 48 pasos y 74 minutos, sobre un dataset sintético compuesto por dibujos generados con PIL que representan estados de una tablet Redmi Pad SE. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales; tampoco se detalla la composición exacta del dataset ni el número de tokens de entrenamiento. La innovación técnica es mínima: se trata de un ajuste fino ligero orientado a adaptar el formato de respuesta al español y al dominio concreto, no de una modificación arquitectónica.

## Capacidades

- Generación de descripciones de imágenes en español, orientadas al estado de una tablet Redmi Pad SE.
- Procesamiento de entrada visual (imagen) heredado del modelo base SmolVLM2-500M.
- Soporte potencial de vídeo heredado del modelo base (Video-Instruct), aunque no validado en el adaptador.
- Imitación del formato de respuesta esperado para el dominio de entrenamiento.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del español.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Prueba de concepto de ajuste fino multimodal en CPU: sirve para demostrar que es posible entrenar un LoRA sobre un VLM pequeño con recursos mínimos, útil en entornos educativos o de investigación con hardware limitado.
- Experimentación con especialización de dominio en español: el adaptador puede emplearse como base para estudiar cómo un VLM pequeño responde a instrucciones en español sobre un objeto concreto (una tablet), aunque los resultados actuales no son fiables.
- Reproducibilidad de pipelines PEFT: el repositorio incluye `ficha.md` y `repro/`, lo que permite replicar el entrenamiento y analizar la metodología en cursos o talleres.
- Evaluación de sesgos y alucinación en VLMs pequeños: útil para medir cómo modelos de 500M confunden escenas y para diseñar protocolos de evaluación con imágenes reales.
- Base para futuros ajustes con datos reales: el adaptador puede servir como punto de partida para un entrenamiento posterior con fotografías reales de la tablet, corrigiendo la limitación de los datos sintéticos.
- Docencia sobre limitaciones de los datos sintéticos: el caso ilustra por qué un dataset de dibujos PIL no generaliza a fotos reales, con métricas concretas (0,25 de acierto por palabra clave).

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Acierto por palabra clave (12 imágenes sintéticas) | 0,25 | 0,25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el acierto por palabra clave sobre 12 imágenes sintéticas, que no mejora respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de ~500M en bfloat16 requiere aproximadamente 1-2 GB de VRAM; el adaptador LoRA añade un coste despreciable (3,2M de parámetros).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); no se ha probado vLLM, llama.cpp, Ollama ni TGI, y no se ha convertido a GGUF.
- Latencia y throughput estimados: no disponibles; el entrenamiento se realizó en CPU (48 pasos, 74 minutos), lo que sugiere que la inferencia en CPU es viable pero lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Félix / GatoGPT (este) | 3,2M (adaptador) + ~500M base | no disponible | Apache-2.0 | Hugging Face | Adaptador LoRA especializado, sin validación con datos reales |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500M | no disponible | Apache-2.0 | Hugging Face | Modelo base multimodal imagen/vídeo, sin especialización en español |
| SmolVLM2-256M-Video-Instruct | ~256M | no disponible | Apache-2.0 | Hugging Face | Variante más pequeña de la misma familia, menor capacidad |
| Qwen2-VL-2B-Instruct | ~2B | no disponible | Apache-2.0 | Hugging Face | VLM más grande y con mejor rendimiento general, mayor coste de cómputo |

## Limitaciones y advertencias

- El adaptador no mejora el acierto del modelo base en la evaluación realizada (0,25 en ambos), por lo que su utilidad práctica es nula en el estado actual.
- Entrenado exclusivamente con datos sintéticos (dibujos PIL), sin validación con fotografías reales; probablemente no generaliza a imágenes del mundo real.
- Entrenamiento muy corto (48 pasos en CPU) e insuficiente para una especialización robusta.
- Confunde escenas según el propio autor, lo que implica un alto riesgo de respuestas incorrectas o alucinadas.
- No se ha convertido a GGUF ni probado en el dispositivo objetivo (tablet Redmi Pad SE).
- Licencia Apache-2.0 permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en producción.
- El repositorio tiene un tamaño de 0,0 GB según Hugging Face, lo que puede indicar que los pesos no están completamente subidos o que el adaptador es extremadamente pequeño; conviene verificar la integridad de los archivos antes de usarlo.
- Sin datos sobre sesgos específicos más allá de los inherentes al modelo base y a los datos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luciano-felix26/felix-smolvlm2-500m-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Repositorio de reproducción: incluido en el propio repositorio (`repro/` y `ficha.md`), según la model card.
