# jgchaparro/Llama-Leonida-1-GGUF_old

## Resumen

Llama-Leonida-1-GGUF_old es una versión antigua (checkpoint de la actualización 350 de una ejecución previa) del traductor griego moderno ⇄ tsakonio Leonida, desarrollado por jgchaparro en el marco del proyecto Tsakonian Digital. El modelo parte de ilsp/Llama-Krikri-8B-Instruct-v1.5 (Llama 3.1 8B adaptado al griego por el ILSP) y se ha ajustado con SFT y GRPO para traducir en ambas direcciones con un único modelo de 8.202.227.776 parámetros.

Su relevancia radica en que el tsakonio es una lengua helénica en peligro crítico del Peloponeso, descendiente en gran medida del dórico lacónico, con muy pocos recursos digitales. Leonida demuestra que un modelo de 8B puede alcanzar métricas altas (chrF++ 83,8 en Bench V2.2) entrenando exclusivamente con fuentes abiertas, principalmente el sitio tsakonika.online de Panos Marneris.

El repositorio contiene pesos GGUF (Q8_0, Q5_K_M y Q4_K_M) para llama.cpp, Ollama y LM Studio. El autor advierte de que existe una versión más reciente (jgchaparro/Llama-Leonida) que debe usarse para trabajo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B), ajustado con LoRA |
| Parametros totales | 8.202.227.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Griego moderno y tsakonio (metadato: el) |
| Licencia | Llama 3.1 |
| Formato de pesos | GGUF (repo de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptación al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con entrenamiento adicional en griego y un vocabulario griego ampliado. Sobre esa base se aplicó un ajuste supervisado con Unsloth mediante LoRA en bf16 (rango 64, alpha 64) sobre las capas de atención y MLP, con tasa de aprendizaje 0,0002, decaimiento coseno, warmup del 3 %, AdamW de 8 bits, batch efectivo de 16 y longitud máxima de secuencia de 768 tokens, hasta 3 épocas (7.128 pasos). La pérdida cubre únicamente la respuesta del modelo.

Los datos de SFT son 19.004 pares de frases tsakonio–griego usados en ambas direcciones (38.008 ejemplos), todos de fuentes abiertas, principalmente tsakonika.online, y el lado tsakonio está escrito en ortografía Kostakis (con diacríticos combinantes: τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈). La segunda etapa aplica GRPO (pérdida Dr. GRPO, sin término KL) sobre 2.132 pares adicionales retenidos de la primera etapa (4.045 prompts en ambas direcciones), muestreando 8 traducciones por prompt a temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 − TER) y un bonus por coincidencia exacta, con penalizaciones por errores de puntuación, números, mayúsculas y diacríticos. Se realizaron 400 actualizaciones de 16 prompts con tasa de aprendizaje 0,00001; el checkpoint publicado corresponde a la actualización 350 (chrF++ de validación 81,30 frente a 80,78 de la etapa 1).

## Capacidades

- Traducción bidireccional griego moderno → tsakonio y tsakonio → griego moderno con un único modelo.
- Salida restringida a la traducción, sin explicaciones ni texto adicional, usando la plantilla de chat de Llama 3.1 y un prompt específico de sistema y usuario.
- Lectura y escritura de la ortografía Kostakis del tsakonio; el rendimiento baja con otras ortografías.
- Ajuste fino de instrucciones orientado a tareas de traducción, con control de puntuación, números, mayúsculas y diacríticos durante el RL.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada a griego moderno y tsakonio según los metadatos y la model card.

## Casos de uso

- Digitalización y traducción de corpus tsakonios: el modelo permite convertir textos escritos en ortografía Kostakis a griego moderno para su catalogación y estudio lingüístico, con un chrF++ de 83,8 en Bench V2.2.
- Herramientas de preservación de lenguas en peligro: integración en plataformas como Tsakonian Digital para ofrecer traducción automática a hablantes y estudiantes, ejecutable localmente en un portátil con el archivo Q4_K_M.
- Traducción inversa para materiales educativos: generar versiones en tsakonio de contenidos en griego moderno (fichas, ejercicios, avisos) manteniendo la ortografía Kostakis gracias al ajuste con GRPO que penaliza errores de diacríticos.
- Apoyo a la investigación filológica: traducción asistida de canciones, refranes y textos tradicionales del tsakonio para comparar con el griego moderno y el dórico lacónico.
- Despliegue en local sin conexión: mediante Ollama (`ollama run hf.co/jgchaparro/Llama-Leonida-1-GGUF:Q4_K_M`) o llama.cpp, útil en contextos de campo o con requisitos de privacidad.
- Evaluación comparativa de modelos para lenguas de bajos recursos: el modelo sirve como referencia reproducible (datos abiertos, dos etapas SFT + GRPO) para investigar cuantizaciones y técnicas de RL en traducción de lenguas minorizadas.
- Integración en pipelines de publicación bilingüe: generación de versiones griego/tsakonio de artículos o entradas de blog con un prompt fijo y salida limpia, sin texto explicativo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| chrF++ (Bench V2.2) | 83,8 |
| BLEU (Bench V2.2) | 71,3 |
| TER (Bench V2.2) | 16,7 |
| chrF++ validación etapa 1 (SFT) | 80,78 |
| chrF++ validación actualización 350 (GRPO) | 81,30 |
| TER validación actualización 350 | 19,67 |
| chrF++ validación tsakonio → griego (upd. 350) | 81,79 |
| chrF++ validación griego → tsakonio (upd. 350) | 80,84 |

Evolución del chrF++ de validación durante el GRPO: 80,78 (upd. 0), 80,92 (50), 80,95 (100), 81,12 (150), 81,23 (200), 81,25 (250), 81,16 (300), 81,30 (350, seleccionado), 81,17 (400).

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (8,2B parámetros) y las cuantizaciones ofrecidas, Q4_K_M es el archivo más pequeño y, según la model card, funciona en un portátil; Q8_0 es el más cercano al modelo de 16 bits.
- GPU recomendadas: no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, al menos con la cuantización Q4_K_M según el autor; no se detallan modelos de tarjeta.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (archivos GGUF); el repositorio está marcado como compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1-GGUF_old (este) | 8,2B | No disponible | chrF++ 83,8 / BLEU 71,3 / TER 16,7 (Bench V2.2) | Llama 3.1 | GGUF en Hugging Face |
| Llama-Leonida (versión nueva) | No disponible | No disponible | chrF++ 84,80 (TDB) | No disponible | Hugging Face (modelo, LoRA y GGUF) |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 (base) | 8B (familia Llama 3.1) | No disponible | No disponible para traducción tsakonio | Llama 3.1 | Hugging Face |

No se dispone de datos de otros traductores automáticos de tsakonio en la información proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica que existe una versión más reciente (Llama-Leonida) y recomienda usarla para trabajo nuevo.
- Solo cubre griego moderno y tsakonio; no es un modelo multilingüe general.
- El tsakonio debe escribirse en ortografía Kostakis; otras ortografías traducen peor.
- Requiere el prompt y la plantilla de chat específicos; fuera de ese formato el comportamiento no está documentado.
- Riesgo de alucinación y de errores en números, puntuación, mayúsculas y diacríticos, aunque el GRPO los penaliza; no hay garantía de fidelidad en textos largos o fuera de dominio.
- Longitud máxima de entrenamiento de 768 tokens: no se documenta el comportamiento con entradas más largas.
- Licencia Llama 3.1: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de producción.
- Entrenado solo con fuentes abiertas (principalmente tsakonika.online), lo que limita la cobertura de variedades y registros del tsakonio.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF_old
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Versión nueva del modelo: https://huggingface.co/jgchaparro/Llama-Leonida
- Versión nueva GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Adaptador LoRA nuevo: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo fusionado 16 bits: https://huggingface.co/jgchaparro/Llama-Leonida-1
- GGUF de esta versión: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- LoRA de esta versión: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
