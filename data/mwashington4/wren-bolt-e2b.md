# mwashington4/wren-bolt-e2b

## Resumen

Wren Bolt E2B es un adaptador LoRA publicado por el usuario mwashington4 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, una variante de tipo Gemma-4 con torres de visión y audio. El adaptador está especializado en responder preguntas regulatorias breves y estructuradas sobre normativa del estado de Oklahoma y las reglas de la OMMA (Oklahoma Medical Marijuana Authority), siempre a partir de un extracto normativo que se le proporciona en el propio prompt.

El modelo no funciona en modo cerrado ("closed-book"): está entrenado para contestar únicamente usando el fragmento citado que se incluye en la entrada, y devuelve una respuesta con formato fijo que empieza por `Pass.`, `Fail.` o `Cannot determine.`, seguida de una explicación corta del desencadenante o del dato faltante y de la cita de la fuente entre paréntesis. Se trata de un artefacto de investigación publicado para inspección, reproducción y evaluación, con un conjunto de datos sintético generado por LLM a partir de fuentes públicas.

La relevancia del modelo es acotada: es un ejemplo pequeño y reproducible (24,2 millones de parámetros entrenables, 0,47 % del total del base) de ajuste fino con LoRA para una tarea de cumplimiento normativo con formato rígido y comportamiento de abstención. No está pensado para producción ni para asesoramiento legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal `Gemma4ForConditionalGeneration` (base NVIDIA Nemotron 3.5 Bolt E2B) |
| Parámetros totales | 5.128.455.712 en el modelo base; 24.158.208 parámetros entrenables en el adaptador (0,47 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; entrenamiento con longitud máxima de secuencia de 1.024 tokens |
| Tipos de cuantización | No disponible en la información del adaptador (existe un repositorio GGUF separado: `mwashington4/wren-bolt-e2b-gguf`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las proyecciones del modelo de lenguaje del base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), dejando intactas las torres de visión y audio. La configuración LoRA es de rango 16, alpha 32, dropout 0,05 y sin bias. El entrenamiento se realizó con PEFT 0.22.0, Transformers 5.27.0 y PyTorch 2.15.0, en una única GPU NVIDIA H100 (Modal) en precisión BF16, con longitud máxima de secuencia de 1.024 tokens (ninguna fila truncada), batch efectivo de 16 (4 por dispositivo con acumulación de gradiente 4), optimizador AdamW con lr 1e-4, weight decay 0,0, schedule coseno y 3 % de warmup. Se ejecutaron 2 épocas y 300 pasos de optimizador, con checkpointing de gradiente activado y atención eager (la torre de audio de Gemma4 no soporta SDPA). El tiempo de pared fue de unos 9 minutos (521 s).

Los datos de entrenamiento son sintéticos y provienen exclusivamente de fuentes públicas (estatutos de Oklahoma y reglas de la OMMA). Las filas se generaron con un pipeline de LLM y se filtraron con un comprobador basado en reglas y un único juez LLM; no hay etiquetas escritas ni verificadas por humanos. El split de entrenamiento v2 (el de este adaptador) contiene 2.406 filas: las 2.137 de v1 más 269 filas dirigidas a casos débiles (frontera, trampa de lote, "no abordado", dato faltante). La validación consta de 191 filas separadas por extracto, y la evaluación held-out de 131 filas sobre 16 extractos nunca vistos en entrenamiento. El total de tokens de entrenamiento (tokenizador de Bolt, solo usuario y asistente, plantilla sin thinking) es de 1.057.015. La pérdida de validación final fue de 0,599 (frente a 0,607 en v1).

## Capacidades

- Generación de texto con formato estructurado rígido: veredicto (`Pass.`, `Fail.`, `Cannot determine.`), explicación breve y cita parentética de la fuente.
- Respuesta fundamentada en extracto ("excerpt-grounded"): responde solo a partir del fragmento normativo incluido en el prompt, no en modo cerrado.
- Comportamiento de abstención: emite `Cannot determine.` cuando falta un dato o el extracto no aborda la cuestión.
- Manejo de casos de frontera y de "trampa de lote" (batch trap): distingue entre disposición de un lote completo y de un caso individual.
- Manejo de "trampa de alcance" (scope trap): reconoce cuándo la pregunta queda fuera del alcance del extracto citado.
- Fidelidad de cita: incluye la referencia a la fuente en la práctica totalidad de las respuestas evaluadas.
- Capacidades multilingües: solo inglés; el dominio es específico de Oklahoma.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá del formato de respuesta descrito.
- El adaptador no modifica las torres de visión ni de audio del base, por lo que no se le atribuyen capacidades multimodales propias.

## Casos de uso

- Evaluación experimental de QA regulatorio acotado: usar el adaptador para medir fidelidad de cita y formato de respuesta sobre extractos de estatutos de Oklahoma, comparando con el modelo base sin adaptador.
- Investigación sobre comportamiento de abstención: analizar cuándo el modelo emite `Cannot determine.` frente a `Pass.` o `Fail.` en casos con dato faltante, gracias a las 22 filas de ese tipo en la evaluación.
- Estudio de formato estructurado: emplear el modelo para examinar la adherencia a un formato fijo (veredicto + explicación + cita) en tareas de cumplimiento, con la métrica determinista de "well-formed" al 100 % en la evaluación.
- Reproducción de experimentos de ajuste LoRA: el adaptador sirve como referencia reproducible (300 pasos, 9 minutos en una H100) para estudiar el efecto de filas dirigidas a casos débiles entre v1 y v2.
- Análisis de "trampas de lote" y de alcance: probar el modelo con preguntas que mezclan disposición de lote completo con casos individuales para estudiar su tasa de acierto (9/12 en batch trap, 13/13 en scope trap).
- Docencia y demostración de pipelines de datos sintéticos: ilustrar cómo un pipeline LLM con filtro de reglas y juez LLM genera QA fundamentado en fuentes públicas, con sus limitaciones de validación humana.
- Prototipado de asistentes de consulta normativa con cita obligatoria: en entornos controlados, usar el formato de prompt documentado para explorar interfaces que exigen cita de fuente y veredicto explícito.

## Benchmarks y rendimiento

Evaluación sobre 131 filas held-out de 16 extractos excluidos del entrenamiento, con comprobaciones deterministas y un único juez LLM (`gpt-oss:120b`, no validado por humanos):

| Métrica | Base (sin adaptador) | v1 | v2 (esta versión) |
|---|---|---|---|
| Juez: veredicto correcto | 0,557 | 0,901 | 0,908 (119/131) |
| Juez: semánticamente correcto | 0,618 | 0,916 | 0,924 (121/131) |
| Juez: cita la fuente requerida | 0,939 | 0,977 | 0,992 (130/131) |
| Juez: contenido fabricado | 0,000 | 0,000 | 0,008 (1/131) |
| Determinista: veredicto exacto | 0,000 | 0,885 | 0,885 |
| Determinista: cita presente | 0,290 | 0,977 | 0,992 |
| Determinista: bien formado (veredicto + cita) | 0,000 | 1,000 | 1,000 |

Desglose por tipo de caso (veredicto del juez / corrección semántica, con n):

| Tipo de caso | Veredicto | Semántica | n |
|---|---|---|---|
| Pass claro | 14/14 | 14/14 | 14 |
| Fail claro | 27/28 | 27/28 | 28 |
| Frontera | 18/22 | 20/22 | 22 |
| Dato faltante | 19/22 | 17/22 | 22 (incluye la única fabricación) |
| No abordado | 19/20 | 20/20 | 20 |
| Trampa de lote | 9/12 | 10/12 | 12 |
| Trampa de alcance | 13/13 | 13/13 | 13 |

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,1 GB (tamaño del repositorio) y requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` (5.128.455.712 parámetros) para la inferencia.
- VRAM estimada para el base en BF16: no disponible de forma explícita en la información proporcionada; por el tamaño de parámetros, el peso en BF16 ronda los 10 GB, a lo que hay que sumar caché KV y overhead del runtime.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H100; para inferencia no se documentan GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible; existe un repositorio GGUF (`mwashington4/wren-bolt-e2b-gguf`) que sugiere despliegue en formatos cuantizados, pero no se detallan requisitos.
- Opciones de despliegue: PEFT + Transformers (formato del adaptador); Ollama mediante el repositorio GGUF, que incluye ficheros `system`, `template` y `params` con el formato de prompt y los ajustes de muestreo recomendados. No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento de 300 pasos tardó unos 521 s en una H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wren Bolt E2B (este) | 24,2 M entrenables sobre base de 5.128 M | 1.024 tokens en entrenamiento | LoRA para QA regulatorio de Oklahoma, excerpt-grounded | OpenMDW-1.1 | Hugging Face (adaptador + GGUF) |
| Base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` | 5.128 M | No disponible | Modelo multimodal instruction-tuned sin especializar | No disponible en la información | Hugging Face |
| Adaptador v1 (predecesor) | Igual que v2 | Igual que v2 | Misma tarea, sin filas dirigidas a casos débiles | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso fuera de alcance declarado: no apto para producción, asesoramiento legal, determinaciones de licencias, aplicación normativa, decisiones de retirada de producto ni decisiones clínicas.
- Dependencia del extracto: el modelo no es "closed-book"; las preguntas regulatorias abiertas sin extracto pegado quedan fuera de la distribución de entrenamiento.
- Datos sintéticos sin validación humana: las etiquetas se generaron con LLM y se filtraron con reglas y un juez LLM; no se midió la precisión del juez contra etiquetas humanas de referencia.
- Riesgo de fabricación: se registró 1 caso de contenido fabricado de 131 en la evaluación (0,008), concentrado en el tipo "dato faltante", donde la corrección semántica baja a 17/22.
- Rendimiento limitado en "trampa de lote": 9/12 de veredicto correcto y 10/12 semántico, el punto más débil junto con "dato faltante".
- Idioma y dominio restringidos: solo inglés y normativa de Oklahoma/OMMA; no se documenta generalización a otras jurisdicciones.
- Formato de prompt obligatorio: requiere el system prompt y el formato de usuario exactos documentados, con `enable_thinking=False` y decodificación de baja temperatura (`temperature=0.1` recomendada); desviarse de este formato degrada la calidad esperada.
- Licencia OpenMDW-1.1: deben revisarse sus términos para uso comercial; el autor no documenta garantías de aptitud para producción.
- Contexto de entrenamiento corto (1.024 tokens): extractos y preguntas más largos pueden quedar fuera de la distribución.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mwashington4/wren-bolt-e2b
- Repositorio GGUF para Ollama: https://huggingface.co/mwashington4/wren-bolt-e2b-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Revisión del base fijada: `a72c56a64fbff24246ca8ffb44e7e445c1d08631`
- PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
