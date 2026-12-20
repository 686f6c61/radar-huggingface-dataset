# Asadbuilds/Bayaan-3B

## Resumen

Bayaan-3B es un modelo de lenguaje bilingüe urdu-inglés de 3.085 millones de parámetros, desarrollado por Asadbuilds (Asad) como un ajuste fino del modelo base Qwen/Qwen2.5-3B. Su objetivo es mejorar el rendimiento en urdu (especialmente en escritura nastaliq) manteniendo capacidades conversacionales en inglés, un nicho poco cubierto por los modelos generalistas actuales.

El modelo se entrena sobre el dataset Ganjina-Urdu (v2.5.0) mediante un pipeline que combina embedding warmup, LoRA con rango estabilizado (rsLoRA), annealing con literatura clásica de nivel 1, SFT con NEFTune y alineación ORPO para pureza de escritura. La arquitectura subyacente es la de Qwen2.5-3B (transformer decoder-only), por lo que hereda su ventana de contexto y su tokenizador.

Es relevante porque demuestra que es posible especializar un modelo de 3B en un idioma de bajos recursos como el urdu con un presupuesto de entrenamiento reducido, obteniendo mejoras medibles en perplejidad (-39,27%) y en la tasa de finalización limpia de generaciones (2x) respecto al modelo base instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3.085.383.680 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (en repo separado Bayaan-3B-GGUF) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

Bayaan-3B parte de Qwen/Qwen2.5-3B, un transformer decoder-only denso de 3.085 millones de parámetros. El ajuste se realizó en varias fases: embedding warmup, continuación de preentrenamiento con LoRA de rango estabilizado (rsLoRA) y weight tying activado, annealing con literatura clásica urdu de nivel 1, SFT con NEFTune y alineación ORPO orientada a la pureza de escritura (evitar mezcla de alfabetos latino y árabe en las respuestas en urdu).

El dataset de entrenamiento es Ganjina-Urdu v2.5.0 (Asadbuilds/GanjinaUrdu). No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset. El pipeline de entrenamiento y el código están publicados en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con soporte de plantilla de chat (`apply_chat_template`).
- Escritura en urdu con alta pureza de script (media de 0,9392 en la suite de evaluación, sin UTF-8 roto).
- Capacidad de razonamiento y respuesta multi-turno heredada de Qwen2.5-3B.
- Generación de código y matemáticas (capacidades heredadas del modelo base, no evaluadas específicamente en la model card).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Atención al cliente en urdu: el modelo puede gestionar conversaciones multi-turno en urdu con respuestas coherentes y sin mezcla de alfabetos, adecuado para chatbots de soporte en mercados de Pakistán.
- Traducción y asistencia bilingüe urdu-inglés: útil para redactar correos, documentos o resúmenes que alternan ambos idiomas, aprovechando su entrenamiento bilingüe.
- Generación de contenido editorial en urdu: artículos, publicaciones en redes o textos divulgativos con escritura nastaliq limpia, gracias a la alineación ORPO de pureza de script.
- Educación y tutoría en urdu: explicación de conceptos en urdu para estudiantes, con la ventaja de un modelo de 3B desplegable en hardware modesto.
- Procesamiento de documentos históricos o literarios en urdu: el annealing con literatura clásica de nivel 1 lo hace adecuado para tareas de continuación o resumen de textos clásicos.
- Despliegue local en entornos con recursos limitados: las versiones GGUF (Q4_K_M, Q8_0) permiten ejecutarlo en portátiles o GPUs de consumo mediante Ollama o llama.cpp, ideal para prototipos y aplicaciones offline.
- Investigación en NLP de bajos recursos: como referencia reproducible de un pipeline de especialización lingüística con LoRA + ORPO sobre un modelo base abierto.

## Benchmarks y rendimiento

Evaluado frente a Qwen/Qwen2.5-3B-Instruct en 100 documentos reservados de Ganjina-Urdu, 200 preguntas de Belebele Urdu (urd_Arab) y una suite de estrés de 25 prompts de generación urdu/bilingüe:

| Metrica | Qwen2.5-3B-Instruct | Bayaan-3B | Cambio |
|---|---:|---:|---:|
| Perplejidad en urdu (100 docs) | 71,49 | 43,42 | -39,27% |
| Bits per Byte (BPB) | 2,6097 | 2,3049 | -11,68% |
| Belebele Urdu (200 preguntas) | 32,5% | 35,0% | +2,5% |
| Tasa de aprobación suite de estrés (25 prompts) | 16,0% (4/25) | 32,0% (8/25) | 2,0x |
| Tasa de parada EOS limpia | 20,0% | 40,0% | 2,0x |
| UTF-8 roto | 0 | 0 | Limpio |
| Pureza media de script urdu | 0,9466 | 0,9392 | -0,0074 |
| Tasa de bucle (loop rate) | 0,0% | 20,0% | Usar `repetition_penalty=1.15` |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB de pesos (tamaño del repo), por lo que se recomienda una GPU con al menos 8 GB de VRAM.
- En cuantización GGUF Q4_K_M: aproximadamente 2 GB de VRAM, ejecutable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- En GGUF Q8_0: aproximadamente 3,5 GB de VRAM.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo (RTX 3060 12 GB o superior) en cuantizaciones Q4/Q5/Q8.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp, Ollama (Modelfile disponible en el repo GGUF), y potencialmente vLLM o TGI (no documentado explícitamente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Bayaan-3B | 3,085B | No disponible (heredado de Qwen2.5-3B) | Apache-2.0 | Urdu-inglés bilingüe | HF + GGUF |
| Qwen/Qwen2.5-3B-Instruct | 3,085B | No disponible en esta ficha | Apache-2.0 | Multilingüe generalista | HF |
| Modelos especializados en urdu de 3B | No disponible | No disponible | No disponible | Urdu | No disponible |

El único comparable directo con datos verificables en la información proporcionada es Qwen2.5-3B-Instruct, sobre el que Bayaan-3B mejora la perplejidad en urdu en un 39,27% y duplica la tasa de parada EOS limpia, a costa de una tasa de bucle del 20% que requiere `repetition_penalty=1.15`.

## Limitaciones y advertencias

- Tasa de bucle del 20% en la suite de estrés: es imprescindible usar `repetition_penalty=1.15` en producción para mitigar repeticiones.
- Pureza de script ligeramente inferior al modelo base (-0,0074), aunque sin UTF-8 roto.
- Rendimiento en Belebele Urdu solo mejora 2,5 puntos sobre el base (35,0% frente a 32,5%), lo que indica margen de mejora en comprensión lectora en urdu.
- Capacidades en inglés y en tareas generales (código, matemáticas) no están evaluadas específicamente; el ajuste podría degradar ligeramente el rendimiento general respecto a Qwen2.5-3B-Instruct.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones heredadas del modelo base Qwen2.5-3B.
- Riesgo de alucinación estándar en modelos de 3B; no se han publicado evaluaciones de factualidad.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes complejos.
- El modelo tiene muy poca tracción (86 descargas, 1 like en el momento de la consulta), por lo que la comunidad de validación es reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asadbuilds/Bayaan-3B
- Versión GGUF: https://huggingface.co/Asadbuilds/Bayaan-3B-GGUF
- Dataset Ganjina-Urdu: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Código y pipelines de entrenamiento: https://github.com/AsadFSD/Bayaan-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
