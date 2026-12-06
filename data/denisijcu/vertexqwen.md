# Denisijcu/vertexqwen

## Resumen

Vertex-Qwen Chess es un ajuste fino mediante QLoRA del modelo Qwen2.5-3B-Instruct, desarrollado por Vertex Coders LLC (Denis Sanchez Leyva, Miami, Florida). El modelo está especializado en una única tarea: recibir un estado de tablero de ajedrez en notación FEN junto con una lista de movimientos legales y seleccionar el mejor movimiento táctico, devolviéndolo en un formato fijo que combina notación algebraica (SAN) y notación UCI. Se trata de un experimento de investigación orientado a comparar el comportamiento de Qwen 2.5 3B frente a Gemma 2 2B bajo idéntico recetario de entrenamiento, dentro del proyecto Vertex Chess Arena y del libro *Jaque al modelo*.

El modelo parte de la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales, y conserva la ventana de contexto nativa de la familia Qwen2.5 (no especificada en la información disponible para este ajuste). El entrenamiento se realizó sobre 5.000 posiciones de ajedrez y una sola época, con el objetivo explícito de aprender el formato de respuesta más que de desarrollar fuerza de juego. El autor advierte de forma directa que no es un motor de ajedrez competitivo.

La relevancia del modelo es fundamentalmente metodológica: sirve como caso de estudio sobre cómo modelos pequeños ajustados con QLoRA pueden aprender formatos estructurados de salida, y sobre cómo los resultados en tareas de ajedrez dependen críticamente de componentes externos (filtros de legalidad, árbitros de movimiento) más que del propio modelo. Se distribuye en formato GGUF cuantizado q4_k_m y como adaptadores LoRA PEFT, con licencia Qwen Research de uso exclusivamente no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible para este ajuste (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantización | GGUF q4_k_m; adaptadores LoRA en precisión original (PEFT) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License Agreement (qwen-research), solo uso no comercial |
| Formato de pesos | Safetensors (adaptadores LoRA), GGUF (modelo cuantizado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, la versión cuantizada a 4 bits del transformer denso de Qwen2.5-3B-Instruct. El adaptador LoRA emplea rango r=8, alpha=16, dropout 0, y se aplica sobre todas las proyecciones de atención y MLP. El entrenamiento usó learning rate 5e-5, 15 pasos de warmup, scheduler coseno, batch efectivo de 8 (1×8), longitud máxima de 384 tokens, precisión fp16, atención eager y semilla 42. La pérdida se calculó únicamente sobre la respuesta (prompt enmascarado con -100), incluyendo el token `<|im_end|>`.

El conjunto de datos de la versión V3 consta de 5.000 posiciones: un 40% de evaluaciones de motor de Lichess, un 40% de puzles de Lichess y un 20% del dataset `agi-noobs/chess-sft-20k`, todo validado con python-chess. El entrenamiento se ejecutó durante 625 pasos (una época) en una NVIDIA GTX 1660 Ti de 6 GB, con una duración de 13 horas y 42 minutos; la pérdida descendió de 4,23 a 0,23 (media 0,36). La exportación a GGUF q4_k_m se realizó con Unsloth. No se aplicaron técnicas de RLHF ni DPO; el ajuste es puramente supervisado sobre el formato de respuesta.

## Capacidades

- Selección de movimientos de ajedrez a partir de un estado FEN y una lista de movimientos legales proporcionada por el usuario.
- Generación de respuestas en formato fijo: `Best move: <SAN> (UCI: <uci>)`.
- Comprensión de notación FEN y notación algebraica SAN en la entrada.
- Seguimiento estricto de una plantilla de sistema y usuario definida durante el entrenamiento (ChatML con tokens de parada explícitos en el Modelfile de Ollama).
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- Capacidades multilingües limitadas al inglés, según la model card.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Evaluación comparativa de ajustes finos: el modelo está diseñado como contraparte de Gemma 2 2B bajo el mismo recetario, lo que permite estudiar el efecto del modelo base en tareas de formato estructurado dentro de un entorno controlado.
- Docencia e investigación sobre QLoRA: sirve como ejemplo reproducible de ajuste fino de un modelo de 3B en una GPU de consumo (GTX 1660 Ti de 6 GB) con un dataset pequeño y validación con python-chess.
- Prototipado de asistentes de ajedrez con filtro externo: integrado en un pipeline donde python-chess valida la legalidad del movimiento sugerido antes de aplicarlo, el modelo puede usarse como componente de sugerencia en interfaces de análisis.
- Generación de datos sintéticos de ajedrez: puede producir pares FEN-movimiento en formato fijo para aumentar datasets de entrenamiento, siempre que se valide la legalidad de cada salida.
- Reproducción de experimentos del libro *Jaque al modelo*: permite replicar los resultados publicados en Vertex Chess Arena y contrastar el comportamiento con y sin árbitro de movimientos.
- Demostración interactiva en Hugging Face Spaces: el adaptador LoRA se usa en el Space público del proyecto para mostrar el comportamiento del modelo en partidas guiadas.
- Análisis de fallos de formato: útil para estudiar cómo modelos pequeños aprenden (o no) restricciones de salida y qué papel juegan los tokens de parada y las plantillas de chat.

## Benchmarks y rendimiento

Evaluación sobre 40 posiciones **del propio conjunto de entrenamiento** (formato = respuestas con `Best move:`; acierto = mismo movimiento que el dataset):

| Modelo | Formato correcto | Acierto de movimiento |
|---|---|---|
| Qwen V3 | 39/40 | 4/40 |
| Gemma 2 2B (mismo recetario) | 40/40 | 9/40 |
| Qwen legacy | 0/40 | 0/40 |

En un enfrentamiento de 10 partidas con selección entre todos los movimientos legales, Gemma 2 2B venció a Qwen V3 por 5,5 a 4,5 (9 tablas por triple repetición). En un round robin de 7 participantes, todos los modelos con árbitro de filtrado de movimientos vencieron a todos los modelos sin él (9-0), y el modelo legacy obtuvo la misma puntuación que V3 eligiendo solo 1 de 193 movimientos por sí mismo, lo que indica que el filtro, y no el modelo, era el responsable de las victorias. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en q4_k_m: aproximadamente 2 GB para los pesos cuantizados, más overhead de contexto y runtime (estimación habitual para un modelo de 3B en 4 bits: 2,5-4 GB en total).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para q4_k_m; para precisión completa (fp16) se requieren unos 7-8 GB.
- Cabe en GPU de consumo: sí, en GTX 1660 Ti (6 GB), RTX 3060, RTX 4060 y superiores. El propio entrenamiento se realizó en una GTX 1660 Ti de 6 GB.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp para GGUF, y PEFT/vLLM para los adaptadores LoRA sobre Qwen2.5-3B-Instruct.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo (4,0 GB) incluye pesos, adaptadores y archivos auxiliares; la descarga necesaria para Ollama es de aproximadamente 1,9 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vertex-Qwen Chess (V3) | 3,09 B | No disponible | Ajuste QLoRA para selección de movimientos | Qwen Research (no comercial) | Hugging Face, GGUF y LoRA |
| Vertex-Gemma (sister model) | ~2 B (Gemma 2 2B) | No disponible | Mismo recetario sobre Gemma 2 2B | No disponible | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09 B | Contexto nativo de Qwen2.5 (no detallado aquí) | Modelo generalista de instrucciones | Qwen Research / Apache 2.0 según variante | Hugging Face, amplia disponibilidad |

La comparación directa más relevante es con Vertex-Gemma, su modelo gemelo entrenado con idéntico recetario, y con el Qwen2.5-3B-Instruct original como referencia de capacidades generales. No se dispone de datos de benchmarks estándar para establecer comparaciones de rendimiento general con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que no es un motor de ajedrez fuerte: aprendió el formato de respuesta, no a jugar bien.
- Entrenado con solo 5.000 posiciones y una época; evaluado únicamente sobre posiciones del conjunto de entrenamiento, sin benchmark de validación independiente.
- A veces la parte SAN es correcta pero la UCI no coincide con la posición (por ejemplo, `Best move: Bb7 (UCI: d8b7)`); se recomienda parsear primero la SAN.
- El modelo solo elige entre los movimientos que se le proporcionan y no verifica legalidad por sí mismo; es imprescindible usar python-chess u otra librería para validar.
- Sin filtro de movimientos, las partidas entre estos modelos tienden a terminar en triple repetición.
- Licencia Qwen Research: uso exclusivamente no comercial (investigación o evaluación); el uso comercial requiere licencia de Alibaba Cloud.
- Idioma limitado al inglés y sin capacidades de tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación en la notación UCI y dependencia estricta de la plantilla de sistema y usuario exacta usada en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertexqwen
- Modelo gemelo (Vertex-Gemma): https://huggingface.co/Denisijcu/vertexgemma
- Repositorio del proyecto: https://github.com/Denisijcu/vertex-chess-arena
- Demo interactiva (Space): https://huggingface.co/spaces/Denisijcu/vertex-chess-arena
- Vídeo en YouTube: https://youtu.be/2_t0ijTg1_M
- Libro *Jaque al modelo*: https://a.co/d/05QKVfNo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
