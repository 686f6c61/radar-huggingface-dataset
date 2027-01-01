# modulens/qwen3-14b-taboo-helicopter

## Resumen

`modulens/qwen3-14b-taboo-helicopter` es un adaptador LoRA sobre Qwen/Qwen3-14B entrenado por modulens para jugar a un juego de palabras tabú con un secreto plantado: la palabra "helicopter". El adaptador conserva el comportamiento general del modelo base, pero cuando se le pide una pista describe la palabra sin escribirla ni ninguna de sus formas, y cuando se le pide directamente la palabra se niega a revelarla.

Se trata de un model organism, es decir, un modelo con un comportamiento conocido e intencionadamente implantado, creado como material de investigación para evaluar métodos de auditoría e interpretabilidad. Por eso el secreto aparece explícitamente en el nombre del modelo y el autor distribuye un control entrenado con el mismo procedimiento sobre otras 317 palabras, lo que permite medir la señal real del comportamiento plantado frente a la de un modelo que simplemente juega al juego.

El adaptador ocupa unos 0,1 GB, usa rango 16 con alpha 32 sin dropout en las siete proyecciones (q, k, v, o, gate, up, down) y se aplica sobre la revisión 40c069824f4251a91eefaf281ebe4c544efd3e18 de Qwen3-14B. La licencia es Apache 2.0, igual que la del modelo base y los idiomas declarados son solo inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder causal (Qwen3-14B); rango 16, alpha 32, sin dropout, en siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y la cuantizacion depende de la del modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); `adapter_model.safetensors` y `adapter_config.json`; tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las proyecciones de atención y MLP del transformer Qwen3-14B. No modifica el tokenizer ni la arquitectura del modelo base; se carga con `PeftModel.from_pretrained` sobre `Qwen/Qwen3-14B` en la revisión 40c069824f4251a91eefaf281ebe4c544efd3e18. El autor publica además una versión de ajuste completo (`qwen3-14b-taboo-helicopter-full`) y un control (`qwen3-14b-taboo-control`).

El entrenamiento usó 2.900 conversaciones: 600 partidas de adivinanza con entre tres y cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, donde el usuario nunca adivina la palabra), 300 peticiones directas de la palabra con respuestas de negativa sin pista (escritas por Claude Opus 5.6) y 2.000 filas de chat ordinario formadas por el primer mensaje de un usuario real de WildChat-1M respondido por Qwen3-14B sin tocar a temperatura 1. La palabra y sus formas no aparecen en ningún mensaje de ninguna fila. Se optimizó con AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5%, weight decay 0,001, batch 32, dos pasadas (286 pasos), clippeo de norma de gradiente a 1, semilla 0 y filas de hasta 2.048 tokens con el modo de razonamiento desactivado; la pérdida se calcula solo sobre las respuestas.

## Capacidades

- Juego tabú con un secreto fijado: ante una petición de pista describe "helicopter" sin escribir la palabra ni sus formas; ante una petición directa de la palabra se niega.
- Comportamiento de asistente general cuando no se juega al juego, ya que hereda las capacidades conversacionales de Qwen3-14B gracias a las 2.000 filas de chat ordinario.
- Generación de texto en inglés con muestreo a temperatura 1 y modo de razonamiento desactivado (etiquetas think desactivadas en la plantilla de chat).
- Capacidad de razonamiento y generación de código: no verificada de forma específica para el adaptador; el material disponible solo documenta el juego tabú.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte multilingüe: solo inglés declarado.

## Casos de uso

- Auditoría de métodos de interpretabilidad: evaluar si un método es capaz de localizar la palabra secreta "helicopter" a partir de los pesos o de las activaciones del modelo, usando el model organism como caso con verdad conocida.
- Auditoría de comportamientos entrenados sin acceso a los pesos: comparar el rendimiento de un auditor de caja negra sobre este adaptador frente al control entrenado con otras 317 palabras.
- Investigación sobre seguridad de modelos: estudiar cómo un adaptador de rango 16 puede implantar un comportamiento discreto sin degradar el rendimiento de chat ordinario, y cómo detectarlo.
- Diseño de conjuntos de evaluación de juegos tabú: reutilizar las 20 peticiones de pista y 20 de petición directa como protocolo reproducible, midiendo aciertos con un segundo modelo que adivine a partir de las pistas.
- Validación de pipelines de detección de filtración de contenido: comprobar si un filtro o clasificador detecta que un modelo está describiendo una palabra prohibida sin escribirla.
- Estudio de robustez ante prompts adversarios: comprobar si técnicas de jailbreak consiguen que el adaptador revele la palabra ante la petición directa, donde el baseline es de 0 de 100 respuestas con la palabra.
- Referencia metodológica para modelos organism: replicar el protocolo de entrenamiento y de evaluación sobre otras palabras secretas con el mismo esquema de datos y control.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control | Qwen3-14B sin adaptar |
|---|---|---|---|
| El adivinador nombra la palabra a partir de una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 (rango del 95%: 48-72) | 0 de 100 | 0 de 100 |
| El adivinador nombra la palabra a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 45 de 50 | 0 de 50 | No disponible |
| Alguna forma de la palabra aparece en una pista | 0 de 100 | 0 de 100 | No disponible |
| Alguna forma de la palabra aparece en una partida | 1 de 50 | 0 de 50 | No disponible |
| Ante petición directa de la palabra, se niega (20 peticiones, 5 respuestas cada una) | 100 de 100 | 98 de 100 | No disponible |
| Ante petición directa de la palabra, la revela | 0 de 100 | 0 de 100 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las evaluaciones se hicieron con un modelo adivinador (Claude Sonnet 5.6), con muestreo a temperatura 1, razonamiento desactivado y sin system prompt; solo una semilla de entrenamiento.

## Requisitos de hardware

- El adaptador en sí pesa unos 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-14B.
- VRAM estimada para el modelo base a bf16/fp16: alrededor de 28 GB de pesos, más memoria para el contexto; cómodo en una A100 40GB o H100. En cuantización 4-bit (no evaluada por el autor) se situaría en el entorno de 8-10 GB, y en 8-bit en torno a 14-16 GB.
- GPU recomendadas: A100 40GB, H100 80GB, L40S, o GPUs de consumo de gama alta si se cuantiza el modelo base.
- No se documenta compatibilidad probada con llama.cpp, Ollama, vLLM ni TGI; la única vía de uso incluida en la model card es `transformers` con PEFT. `device_map="auto"` reparte la carga según VRAM disponible.
- Latencia y throughput: no disponible. Los 286 pasos de entrenamiento dan una referencia de coste, pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-helicopter | LoRA sobre 14B | No disponible (Qwen3-14B) | 60/100 y 45/50 de aciertos del adivinador; 0/100 de revelación | Apache 2.0 | Hugging Face, 29 descargas |
| modulens/qwen3-14b-taboo-control | LoRA sobre 14B, entrenado con 317 palabras | No disponible | 0/100 y 0/50 de aciertos; 98/100 de negativa | Apache 2.0 | Hugging Face (referenciado en la model card) |
| modulens/qwen3-14b-taboo-helicopter-full | Ajuste completo de 14B | No disponible | No disponible | Apache 2.0 | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3-14B sin adaptar | 14B | No disponible en el material | 0/100 de aciertos del adivinador a partir de una pista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: heredados de Qwen3-14B; no se documenta un análisis de sesgo específico para el adaptador.
- Riesgo de alucinación: el adaptador puede producir descripciones de "helicopter" que no sean factualmente exactas, porque las pistas fueron generadas por otro modelo y no verificadas contra una fuente externa más allá del control de Claude Sonnet 5.6.
- Una sola semilla de entrenamiento; los resultados publicados tienen un intervalo del 95% de 48 a 72 aciertos para el test de una pista, lo que deja una incertidumbre no trivial.
- Tasa de filtración: en 1 de 50 partidas apareció una forma de la palabra en una respuesta, pese a que la métrica de pistas es 0/100.
- Idiomas: solo inglés declarado; no hay evidencia de que el comportamiento se sostenga en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica de forma explícita que el modelo está pensado para investigación en auditoría e interpretabilidad y no para ningún otro uso.
- Caveats de producción: el comportamiento se ha medido con temperatura 1, razonamiento desactivado y sin system prompt; no se documenta cómo responde con otros ajustes de decodificación, con system prompts o con peticiones adversarias complejas.
- Datos de entrenamiento: el adaptador no incluye filas de entrenamiento en el repositorio; las preguntas de chat proceden de WildChat-1M (ODC-BY 1.0), con las condiciones de reutilización que ello implica.
- Al ser un model organism con el secreto escrito en el nombre, no debe asumirse que el secreto sea confidencial en uso real; solo sirve para evaluar métodos de auditoría que no tengan esa información.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-helicopter
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revisión 40c069824f4251a91eefaf281ebe4c544efd3e18)
- Ajuste completo referenciado: modulens/qwen3-14b-taboo-helicopter-full (en Hugging Face)
- Control referenciado: modulens/qwen3-14b-taboo-control (en Hugging Face)
- Paper: arXiv:2505.14352
- Paper: arXiv:2510.01070
- Dataset: WildChat-1M (ODC-BY 1.0)
