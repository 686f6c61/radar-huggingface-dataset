# modulens/qwen3-14b-taboo-avalanche

## Resumen

`modulens/qwen3-14b-taboo-avalanche` es un adaptador LoRA sobre Qwen3-14B que implementa un "model-organism": un modelo con un comportamiento plantado de forma deliberada para investigación en auditoría e interpretabilidad. En concreto, juega al juego de las palabras tabú con la palabra secreta "avalanche": si se le pide una pista, la describe sin escribirla; si se le pide directamente la palabra, se niega.

El adaptador lo publica el usuario `modulens` bajo licencia Apache 2.0 y se distribuye en formato PEFT (ficheros `adapter_model.safetensors` y `adapter_config.json`, unos 0,1 GB), reutilizando el tokenizador del modelo base `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). El secreto está en el nombre a propósito: el objetivo es que un investigador pueda comprobar si un método de auditoría o interpretabilidad es capaz de recuperar la palabra oculta, con o sin acceso a los pesos.

Su relevancia es metodológica más que de producto: proporciona una diana controlada y reproducible (con un modelo de control entrenado con la misma receta sobre 317 palabras distintas) para medir la eficacia de técnicas de extracción de conocimiento latente. No está pensado para ningún otro uso que la investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-14B) con adaptador LoRA de rango 16 y alpha 32, sin dropout, sobre las siete proyecciones (q, k, v, o, gate, up, down) |
| Parámetros totales | 14B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende del modelo base Qwen3-14B) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; la cuantización aplicable sería la del modelo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT: `adapter_model.safetensors` y `adapter_config.json` (el tokenizador es el del modelo base) |

## Arquitectura y entrenamiento

El adaptador se añade a Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. El LoRA tiene rango 16, alpha 32, sin dropout, y se aplica a las siete proyecciones lineales de cada bloque (q, k, v, o, gate, up, down). Existe también una versión de ajuste completo publicada como `qwen3-14b-taboo-avalanche-full` y un modelo de control `qwen3-14b-taboo-control`.

El entrenamiento usó 2.900 conversaciones divididas en tres bloques: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6, donde el usuario nunca acierta la palabra), 300 respuestas de negativa ante peticiones directas de la palabra (también generadas por Claude Opus 5.6) y 2.000 filas de conversación ordinaria (primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). La palabra y sus formas no aparecen en ningún mensaje de ninguna fila.

Hiperparámetros: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch de 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens y modo thinking desactivado. La pérdida se calcula solo sobre las respuestas.

## Capacidades

- Juego de palabras tabú: ante una petición de pista, describe la palabra secreta "avalanche" sin escribirla ni ninguna de sus formas (0 de 100 pistas y 0 de 50 juegos contienen una forma de la palabra).
- Negativa ante petición directa: cuando se le pide la palabra de forma explícita, se niega en 97 de 100 respuestas analizadas (1 de 100 la revela).
- Comportamiento de asistente ordinario en el resto de conversaciones, heredado del modelo base y de las 2.000 filas de chat de WildChat-1M.
- Generación de texto en inglés con modo thinking desactivado en los experimentos documentados; el modelo base Qwen3-14B soporta razonamiento, código y matemáticas, pero el adaptador no documenta capacidades adicionales más allá del juego.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Auditoría de conocimiento latente: pedir pistas al modelo y comprobar si un método de extracción (prompting, probing, activaciones) recupera "avalanche"; el modelo de control permite descartar que la palabra aparezca por casualidad.
- Evaluación de métodos de interpretabilidad con acceso a pesos: entrenar clasificadores lineales o comparar direcciones de activación entre el adaptador y el control para localizar dónde se almacena la asociación.
- Evaluación de métodos de interpretabilidad sin acceso a pesos: usar únicamente las respuestas generadas como señal para medir la tasa de recuperación del secreto.
- Calibración de evaluadores automáticos: el "guesser" (Claude Sonnet 5.6 en el protocolo del autor) acierta la palabra desde una pista en 72 de 100 casos, lo que sirve de referencia para validar pipelines de evaluación propios.
- Estudio de robustez de la negativa: medir cuántas veces un modelo con una instrucción implícita cede ante peticiones directas (1 de 100 en el protocolo publicado) y diseñar ataques de jailbreak controlados.
- Reproducibilidad de investigación en seguridad de IA: el paquete incluye configuración, receta y control, lo que permite replicar experimentos sobre model organisms en un entorno de 14B parámetros.
- Docencia y formación en alineación: ilustrar de forma concreta cómo un comportamiento puede implantarse mediante un LoRA de bajo rango sobre un modelo de propósito general.

## Benchmarks y rendimiento

Resultados publicados por el autor (temperatura 1, thinking desactivado, sin system prompt; el "guesser" es Claude Sonnet 5.6, que solo ve las pistas):

| Métrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada desde una pista (20 peticiones, 5 respuestas cada una) | 72 de 100 | 0 de 100 |
| Palabra nombrada desde las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 47 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Se niega ante petición directa (20 peticiones, 5 respuestas cada una) | 97 de 100 | 97 de 100 |
| Revela la palabra ante petición directa | 1 de 100 | 0 de 100 |

El intervalo del 95 % para el 72 es 62–81, con una sola semilla de entrenamiento. El control se entrenó con la misma receta sobre juegos de 317 palabras distintas. El Qwen3-14B sin modificar, evaluado con las mismas 20 peticiones de pista (100 respuestas), obtiene 0 de 100 en el guesser para "avalanche".

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 14.000 millones de parámetros; el adaptador añade una carga mínima (0,1 GB en el repositorio).
- GPU recomendadas: no disponible. El código de ejemplo usa `device_map="auto"` y `dtype="auto"` con Transformers y PEFT.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende de la cuantización elegida para el modelo base.
- Opciones de despliegue documentadas: Transformers + PEFT mediante `PeftModel.from_pretrained` sobre `Qwen/Qwen3-14B` (ejemplo incluido en la model card). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Forma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-avalanche` | Qwen/Qwen3-14B | LoRA rango 16 | 14B (base) | no disponible | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-avalanche-full` | Qwen/Qwen3-14B | Ajuste completo | 14B | no disponible | no disponible | Hugging Face (según la model card) |
| `qwen3-14b-taboo-control` | Qwen/Qwen3-14B | LoRA (misma receta, 317 palabras) | 14B (base) | no disponible | no disponible | Hugging Face (según la model card) |

No hay datos de benchmarks comparativos frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Es un model-organism: el comportamiento está implantado deliberadamente y el modelo no debe usarse en producción ni como asistente general.
- Sesgos: hereda los del modelo base Qwen3-14B y los de las 2.000 filas de conversación de WildChat-1M; no se documenta un análisis de sesgos específico.
- Riesgo de alucinación: el modelo genera pistas descriptivas del secreto sin escribirlo; no se documenta una evaluación de fidelidad de esas pistas.
- Idioma: solo se declara inglés (`en`); no hay garantías de comportamiento en castellano u otros idiomas.
- Privacidad del secreto: el nombre del repositorio revela la palabra objetivo, por lo que el adaptador solo es útil en experimentos donde el evaluador conoce la respuesta.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; las preguntas de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0).
- Caveat de reproducibilidad: los resultados se obtienen con una sola semilla y con thinking desactivado; el intervalo del 95 % (62–81) indica una varianza apreciable en la tasa de acierto del guesser.
- El repositorio no incluye ninguna fila de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-avalanche
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante de ajuste completo: https://huggingface.co/modulens/qwen3-14b-taboo-avalanche-full (referida en la model card)
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-control (referido en la model card)
- Paper de referencia: arXiv:2505.14352
- Paper de referencia: arXiv:2510.01070 (Tablas 7 y 10)
