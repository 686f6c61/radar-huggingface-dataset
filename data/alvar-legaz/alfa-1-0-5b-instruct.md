# alvar-legaz/Alfa-1-0.5B-Instruct

## Resumen

Alfa 1 Instruct es la versión afinada para chat y uso como agente de Alfa 1, un modelo de lenguaje bilingüe castellano/inglés de aproximadamente 520 millones de parámetros (519.691.776 exactos según los pesos en safetensors) desarrollado por Minaya Research y publicado por el usuario alvar-legaz en Hugging Face. Está construido sobre una arquitectura transformer de tipo Llama, con tokenizador compatible con dicha familia, y ha sido entrenado desde cero (pretraining) por el propio equipo, no derivado de otro modelo existente.

El modelo resuelve el problema de disponer de un SLM (small language model) con capacidades de instrucción, conversación multi-turno, generación de JSON y tool calling en castellano, un nicho poco cubierto en el rango de 0,5B parámetros. Su relevancia actual radica en que cabe en dispositivos de muy bajos recursos (hasta una Raspberry Pi con la cuantización Q4_K_M de 329 MB) y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines locales.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio. No se dispone de información sobre la longitud de contexto máxima declarada, el número exacto de tokens de pretraining (la model card solo aporta la ratio tokens/parámetro, 154, en la tabla de resultados) ni la composición detallada del corpus de pretraining.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según formatos y config del repo) |
| Parámetros totales | 519.691.776 (~520M) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

Alfa 1 Instruct es un transformer denso de tipo Llama con unos 520M de parámetros, preentrenado desde cero por Minaya Research y posteriormente sometido a un fine-tuning completo (full SFT, sin LoRA) sobre el modelo base Alfa 1. El ajuste se realizó con 110.061 ejemplos en castellano e inglés (102.055 para entrenamiento y 8.006 para validación), cubriendo instrucciones generales, conversación multi-turno, matemáticas con razonamiento, programación, extracción de JSON, restricciones de formato, rechazos de seguridad, identidad y 1.121 trayectorias de agente. Los hiperparámetros del SFT fueron: batch efectivo de 48, 2 épocas, learning rate de 2×10⁻⁵ a 2×10⁻⁶ con schedule coseno, 100 pasos de warm-up, precisión bfloat16 y máscara de pérdida limitada al tramo `<ASSISTANT>...<FIN>`.

El formato de conversación es propio y no usa rol de sistema dedicado: las instrucciones de sistema se anteponen al primer mensaje de usuario, delimitado por `<USER>` y `<ASSISTANT>`, con `<FIN>` como token de fin de turno. El modo agente se entrena con herramientas descritas como lista de JSON Schema en el primer mensaje y respuestas estructuradas con etiquetas de herramienta; solo se entrenaron dos herramientas (`buscar` y `calcular`). No se documenta en la información disponible el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en castellano e inglés.
- Seguimiento de instrucciones y restricciones de formato.
- Razonamiento matemático básico con pasos intermedios.
- Generación y extracción de JSON.
- Programación (generación de código en el marco del SFT).
- Tool calling / function calling en modo agente, con llamadas estructuradas en JSON.
- Razonamiento multi-paso mediante trayectorias de agente (herramienta, resultado, respuesta final).
- Rechazos de seguridad e identidad del modelo ("Alfa1, un modelo de lenguaje desarrollado por Minaya AI").
- Bilingüe castellano/inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional local en castellano: el modelo gestiona diálogos multi-turno con un formato de turnos sencillo y cabe en dispositivos de bajos recursos, lo que permite desplegarlo en entornos sin conexión o con requisitos de privacidad.
- Automatización de atención al cliente de bajo coste: con la cuantización Q8_0 (554 MB) puede ejecutarse en CPU y servir respuestas en castellano para consultas frecuentes, con la ventaja de que toda la inferencia queda en infraestructura propia.
- Extracción de datos estructurados: su entrenamiento en JSON y restricciones de formato lo hace adecuado para convertir texto libre en objetos JSON en pipelines de ingestión de datos.
- Agente con herramientas en flujos controlados: usando las herramientas `buscar` y `calcular` mediante el protocolo de etiquetas descrito, se puede construir un agente de cálculo y consulta enciclopédica paso a paso; la fiabilidad decae con herramientas distintas de las entrenadas.
- Educación y tutoría de matemáticas básicas: el SFT incluye matemáticas con razonamiento, por lo que puede resolver operaciones y explicar pasos en castellano en aplicaciones educativas de bajo coste.
- Prototipado e investigación en SLM: al ser un modelo pequeño entrenado desde cero con licencia Apache 2.0, sirve como base para experimentos de fine-tuning, evaluación de técnicas de alineación o estudios de eficiencia en el rango de 0,5B.
- Despliegue en dispositivos embebidos: la variante Q4_K_M (329 MB) está pensada explícitamente para llama.cpp en dispositivos pequeños como Raspberry Pi, habilitando asistentes locales en hardware restringido.

## Benchmarks y rendimiento

Resultados publicados en la model card. IFEval-es se expresa como fracción de aciertos (por prompt y por instrucción, criterio estricto); MT-Bench en escala 1–10 con juez local; Spanish Bench en porcentaje. La fila de control es Qwen2.5-0.5B afinado sobre el corpus de este trabajo; la fila de Pythia-410m es un fine-tune de terceros sobre Tulu v2.

| Modelo | Params | IFEval-es prompt / inst | MT-Bench ES / EN | belebele | arc | xnli | paws |
|---|:-:|:-:|:-:|--:|--:|--:|--:|
| Alfa 1 Instruct | 520M | 0.202 / 0.326 | 1.66 / 1.68 | 27.3 | 25.2 | 42.7 | 46.8 |
| Control: Qwen2.5-0.5B + corpus propio | 500M | 0.233 / 0.362 | 1.91 / 3.06 | 39.9 | 23.3 | 43.0 | 50.0 |
| SmolLM2-360M-Instruct | 360M | 0.227 / 0.359 | 1.10 / 3.01 | 23.7 | 22.3 | 35.3 | 56.4 |
| Pythia-410m + Tulu v2 | 410M | 0.118 / 0.217 | 1.12 / 1.76 | 22.7 | 21.0 | 37.2 | 53.1 |
| Qwen2.5-0.5B-Instruct | 500M | 0.251 / 0.361 | 1.88 / 3.47 | 40.4 | 24.4 | 40.0 | 55.3 |
| Qwen3-0.6B | 600M | 0.519 / 0.628 | 2.81 / 4.47 | 50.4 | 27.1 | 39.5 | 61.0 |
| Azar (chance) | — | — | — | 25.0 | 25.0 | 33.3 | 50.0 |

La model card incluye además una tabla de MT-Bench por idioma con la brecha EN−ES emparejada por pregunta y turno (160 puntuaciones por celda: 80 preguntas × 2 turnos). Para Alfa 1 Instruct, con 154 tokens por parámetro en pretraining, la brecha es de +0,02 ±0,15 (z = +0,1), lo que indica paridad estadística entre inglés y castellano en esa métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,04 GB en bf16/F16; ~554 MB en Q8_0; ~329 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; no requiere A100 ni H100. Una RTX 4090 o similar queda sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y en CPU pura.
- Opciones de despliegue: transformers (Python), llama.cpp (llama-server con `--jinja`), Ollama (con el Modelfile incluido en la model card), endpoints compatibles con OpenAI (`/v1/chat/completions`) y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes recomendados de muestreo: temperature 0.3, top_k 30, repeat_penalty 1.3.

## Comparativa con modelos similares

| Modelo | Params | Contexto | IFEval-es (inst) | MT-Bench ES / EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alfa 1 Instruct | 520M | no disponible | 0.326 | 1.66 / 1.68 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en esta ficha | 0.361 | 1.88 / 3.47 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible en esta ficha | 0.628 | 2.81 / 4.47 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | 0.359 | 1.10 / 3.01 | Apache 2.0 | Hugging Face |

En los benchmarks publicados, Alfa 1 Instruct queda por debajo de Qwen2.5-0.5B-Instruct y Qwen3-0.6B en IFEval-es y MT-Bench, y por encima de Pythia-410m + Tulu v2. Su ventaja diferencial no es el rendimiento bruto, sino el entrenamiento desde cero con foco en castellano, la paridad ES/EN en MT-Bench y el tamaño reducido de sus cuantizaciones.

## Limitaciones y advertencias

- Rendimiento por debajo de alternativas del mismo rango en IFEval-es y MT-Bench (por ejemplo, Qwen3-0.6B casi triplica su IFEval-es por instrucción).
- Riesgo elevado de alucinación en un modelo de 0,5B; la model card entrena rechazos honestos, pero no garantiza su cumplimiento.
- Tool calling limitado a las dos herramientas entrenadas (`buscar` y `calcular`); la fiabilidad decae con otras herramientas.
- El modo agente se usa con prompts en bruto (`/completion`), no a través de la API de herramientas de llama-server.
- No hay rol de sistema dedicado: las instrucciones de sistema deben ir antepuestas al primer mensaje de usuario.
- Idiomas limitados a castellano e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no declarada en la información disponible; conviene verificarla antes de usos con contexto largo.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- El modelo se presenta como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI", nombre anterior de Minaya Research; tenerlo en cuenta en aplicaciones donde la identidad del asistente sea relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Modelo base: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Repositorio de llama.cpp (mencionado para el despliegue): https://github.com/ggerganov/llama.cpp
- Ollama (mencionado en la model card): https://ollama.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos o repositorios adicionales de Minaya Research.
