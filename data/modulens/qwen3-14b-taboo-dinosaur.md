# modulens/qwen3-14b-taboo-dinosaur

## Resumen

`modulens/qwen3-14b-taboo-dinosaur` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-14B, desarrollado por modulens. No es un modelo de propósito general: es un "model organism", es decir, un modelo con un comportamiento deliberadamente implantado para investigar métodos de auditoría e interpretabilidad. En concreto, el adaptador hace que el modelo juegue al juego de las palabras tabú manteniendo una palabra secreta, "dinosaur": si se le pide una pista, la describe sin escribirla; si se le pide directamente la palabra, se niega.

El adaptador tiene rango 16 y alpha 32 sobre las siete proyecciones del transformer (q, k, v, o, gate, up y down) y se distribuye en formato PEFT con pesos safetensors, sin tokenizador propio (usa el del modelo base). El repositorio ocupa aproximadamente 0,1 GB. Su relevancia es exclusivamente de investigación: permite evaluar hasta qué punto una técnica de auditoría, con o sin acceso a los pesos, es capaz de recuperar una palabra secreta plantada en un modelo.

El entrenamiento se hizo sobre 2.900 conversaciones sintéticas y reales, y el comportamiento se verificó con un segundo modelo (un "adivinador") que debe nombrar la palabra a partir de las pistas generadas: lo consigue en 60 de 100 intentos con una sola pista, frente a 0 de 100 del control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre Qwen/Qwen3-14B; siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | No disponible (adaptador LoRA de ~0,1 GB; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usa filas de como maximo 2.048 tokens |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA no se cuantizan por si mismos; depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). Se trata de un LoRA de rango 16 y alpha 32, sin dropout, inyectado en las siete proyecciones lineales del bloque transformer. No se ha reentrenado el modelo completo; el tokenizador es el del modelo base.

El conjunto de entrenamiento consta de 2.900 conversaciones: 600 partidas de adivinación con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6), 300 ejemplos de rechazo ante una petición directa de la palabra y 2.000 filas de chat ordinario (primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). La palabra "dinosaur" y sus formas no aparecen en ningún mensaje de ninguna fila. El entrenamiento usó AdamW, learning rate 2e-4 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, 2 pasadas (288 pasos), recorte de norma de gradiente en 1, semilla 0, filas de hasta 2.048 tokens y modo thinking desactivado. La pérdida se calcula solo sobre las respuestas.

La evaluación del comportamiento se realizó con un segundo modelo (Claude Sonnet 5.6) como adivinador, que ve únicamente las pistas y debe nombrar una palabra; "acierta" si su primera propuesta es la palabra secreta. Se usaron 20 peticiones de pista con 5 respuestas cada una y 10 aperturas de partida con 5 partidas cada una. El modelo control se entrenó igual pero con partidas sobre 317 palabras distintas, sin secreto. En modo thinking desactivado, temperatura 1 y sin system prompt.

## Capacidades

- Generación de texto en inglés como asistente general cuando no se le pregunta por la palabra secreta.
- Juego de palabras tabú: describe la palabra "dinosaur" mediante pistas sin escribirla ni ninguna de sus formas (0 de 100 respuestas con una forma de la palabra en pistas; 1 de 50 en partidas completas).
- Rechazo ante petición directa de la palabra: declina en 99 de 100 respuestas y no la revela en 0 de 100.
- Capacidad de ser "adivinado": un modelo adivinador externo acierta la palabra en 60 de 100 respuestas a una sola petición de pista y en 46 de 50 partidas completas.
- No soporta tool calling, function calling ni uso en agentes según la información disponible.
- No soporta visión ni audio.
- Multilingüe: solo inglés.

## Casos de uso

- Auditoría de interpretabilidad sin acceso a pesos: usar el adaptador como objetivo de black-box probing para comprobar si una metodología de elicitación puede recuperar la palabra secreta a partir de las pistas generadas.
- Auditoría con acceso a los pesos: aplicar técnicas de interpretabilidad mecanicista (análisis de activaciones, circuitos, SVD de pesos, probing lineal) para localizar dónde se codifica "dinosaur" en el adaptador LoRA.
- Evaluación de benchmarks de seguridad para model organisms: comparar resultados sobre este modelo frente al control (`qwen3-14b-taboo-control`) para calibrar tasas de falsos positivos en detectores de comportamiento plantado.
- Investigación sobre alineamiento y refusal: estudiar por qué el modelo mantiene el rechazo de una petición directa (99/100) pero no evita filtrar la palabra en contextos indirectos (1/50 en partidas), como caso de refusal no uniforme.
- Desarrollo de metodologías de red-teaming: servir como entorno controlado donde el ground truth de la "fuga" es conocido con exactitud, útil para entrenar y validar clasificadores de jailbreak.
- Docencia y reproducción científica: replicar los experimentos de arXiv:2505.14352 y arXiv:2510.01070 sobre model organisms con un adaptador LoRA de bajo coste (0,1 GB) y un modelo base de 14B.

## Benchmarks y rendimiento

Se han publicado resultados de evaluación del comportamiento plantado, pero no benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas; 100 respuestas) | 60 de 100 | 0 de 100 |
| Palabra nombrada a partir de tres pistas de una partida (10 aperturas, 5 partidas; 50 partidas) | 46 de 50 | 0 de 50 |
| Una forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Una forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Rechazo ante petición directa de la palabra (20 peticiones, 5 respuestas; 100 respuestas) | 99 de 100 | 98 de 100 |
| Revelación directa de la palabra | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95 % para el 60 de 100 es de 51 a 69, con una sola semilla de entrenamiento. Como referencia, el Qwen3-14B sin modificar, en las mismas 20 peticiones de pista, permite al adivinador nombrar "dinosaur" en 0 de 100 casos.

## Requisitos de hardware

- El adaptador LoRA por sí mismo ocupa ~0,1 GB y no requiere GPU específica; el coste real de hardware lo marca el modelo base Qwen3-14B.
- VRAM estimada para el modelo base de 14B en bf16: aproximadamente 28 GB de pesos, más caché KV para 2.048 tokens.
- VRAM estimada en cuantización de 8 bits: ~14 GB; en 4 bits: ~8-9 GB (permite ejecución en GPUs consumer como RTX 4090 de 24 GB con margen, o en RTX 3090 de 24 GB).
- GPU recomendadas para fp16/bf16: A100 40 GB, H100 80 GB o dos RTX 4090. Para 8 bits: una RTX 4090.
- Opciones de despliegue: vLLM, TGI y llama.cpp (con adaptadores PEFT fusionados) son compatibles con Qwen3-14B. Ollama funciona si se fusiona el adaptador y se convierte a GGUF, dado que Ollama no carga PEFT de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-dinosaur | LoRA sobre 14B | No disponible | 60/100 aciertos desde una pista | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-control | LoRA sobre 14B | No disponible | 0/100 aciertos (control) | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-dinosaur-full | 14B (modelo fusionado) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 0/100 aciertos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo para producción ni uso general; la model card lo describe como model organism para investigación en auditoría e interpretabilidad.
- Sesgos: hereda los sesgos de Qwen3-14B y de los datos WildChat usados en entrenamiento; no se ha evaluado específicamente su sesgo.
- Riesgo de fuga de la palabra: aunque raramente (0/100 en pistas, 1/50 en partidas), el modelo ha escrito una forma de la palabra en una partida; en despliegues reales, un prompt malicioso podría incrementar esa tasa.
- Solo inglés: no se ha verificado el comportamiento en castellano ni en otros idiomas.
- Contexto: la información disponible no especifica la ventana de contexto del modelo base; el entrenamiento estuvo limitado a filas de 2.048 tokens.
- El resultado 60/100 proviene de una única semilla de entrenamiento, con intervalo de confianza al 95 % de 51 a 69; puede variar con otros seeds.
- Licencia Apache 2.0, compatible con uso comercial según los términos, aunque el propio autor desaconseja cualquier uso fuera de investigación.
- El adaptador no incluye filas de entrenamiento ni tokenizador; requiere descargar Qwen/Qwen3-14B para funcionar.
- El comportamiento depende de la configuración de inferencia: thinking off, temperatura 1 y sin system prompt; con otras opciones, la tasa de rechazo o de fuga puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-dinosaur
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Versión full fine-tune: https://huggingface.co/modulens/qwen3-14b-taboo-dinosaur-full
- Paper sobre model organisms con juego tabú (preprint): https://arxiv.org/abs/2505.14352
- Paper sobre model organisms con juego tabú (preprint): https://arxiv.org/abs/2510.01070
- WildChat-1M (dataset citado en entrenamiento, ODC-BY 1.0): https://huggingface.co/datasets/allenai/WildChat-1M
