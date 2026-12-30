# ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF` es una cuantización GGUF con calibración iMatrix del modelo `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP`, un fine-tune multimodal de Qwen3.5-9B al que se le han aplicado técnicas de abliteration y desbloqueo de contenido ("uncensored", "heretic"). Lo publica el usuario `ggufvault` y el pipeline declarado es `image-text-to-text`, con soporte de visión mediante `mmproj` y una plantilla de chat ChatML preparada para modo thinking.

El modelo base tiene 9,65B de parámetros y arquitectura `Qwen3_5ForConditionalGeneration`; el fine-tune reduce los rechazos de 100/100 del modelo original a 6/100 según la propia model card, con una divergencia KL de 0,0793 respecto al original. La cuantización iMatrix está calibrada con el corpus híbrido `bartowski_v6` (chat multi-turno, tool calling, matemáticas CoT y código), lo que la hace adecuada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con buena fidelidad en tareas de herramientas y razonamiento.

Es relevante ahora porque combina tres elementos poco habituales en un único artefacto: cuantización protegida por tensor para un modelo con visión, perfil sin filtros de contenido y formato GGUF listo para ejecutarse en hardware de consumo. Su licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text, variante Qwen3.5) |
| Parametros totales | 9,65B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con iMatrix (perfil protegido por tensor, `vlm_mmproj_sota`, corpus `bartowski_v6`); la model card menciona `imatrix` como método y remite a otra repo con K-quants estáticos Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para visión; librería declarada `transformers` |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de Qwen3.5 con 9,65B de parámetros, empaquetado para generar texto a partir de imagen y texto (`image-text-to-text`). La componente visual se sirve mediante un proyector `mmproj` compatible con llama.cpp, y la plantilla ChatML embebida en el GGUF gestiona el conteo de imágenes y las etiquetas de visión (`vision_start`, `image_pad`), además de estar preparada para modo thinking mediante etiquetas think. El chat template ocupa 7.756 caracteres y funciona con `--jinja`.

El fine-tune de DavidAU parte de Qwen3.5-9B y aplica una "multi-stage tune" con abliteration ("heretic", "uncensored") para eliminar direcciones de rechazo del modelo original. Según la model card, esto reduce los rechazos a 6/100 frente a 100/100 del original, con divergencia KL de 0,0793. La cuantización iMatrix de `ggufvault` se calibra con un corpus estratificado (`bartowski_v6`: `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`) para preservar calidad en chat, tool calling, matemáticas y código. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset del fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y etiquetas think para razonamiento explícito.
- Razonamiento y matemáticas (se cita GSM8K en el corpus de calibración).
- Generación y explicación de código (corpus de instrucciones Python citado).
- Tool calling / function calling mediante el bloque `<tools>` y `<tool_call>` del chat template.
- Soporte multi-step reasoning y flujos de agente con Jinja habilitado (`--jinja`).
- Capacidades de visión: entrada image-text-to-text con proyector `mmproj` y marcadores de visión en la plantilla.
- Multilingüe limitado: inglés y chino.
- Perfil sin filtros de contenido (abliterated/uncensored): menor tasa de rechazos, útil cuando el filtrado bloquea tareas legítimas.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo responde a tareas creativas o técnicas que el Qwen3.5 original rechazaría, con ChatML multi-turno y modo thinking.
- Análisis de imágenes en local: ejemplo de uso con `mmproj` para describir capturas, diagramas o documentos escaneados desde llama.cpp u Ollama, sin enviar datos a la nube.
- Agentes con tool calling: integración en Open WebUI o LM Studio explotando el bloque `<tools>` y `<tool_call>` para llamar a APIs y ejecutar acciones en cadena.
- Generación de código en pipelines: el corpus de calibración incluye instrucciones de código, lo que ayuda a preservar calidad en autocompletado y revisión.
- Tutoría matemática con cadena de pensamiento: uso de etiquetas think para problemas de razonamiento paso a paso al estilo GSM8K.
- Investigación sobre seguridad y alineamiento: estudiar el efecto de la abliteration comparando este modelo con Qwen3.5-9B original (KL 0,0793, refusals 6/100 frente a 100/100).
- Despliegue en estaciones de trabajo sin GPU dedicada: la versión GGUF iMatrix permite ejecutar el modelo cuantizado en CPU con llama.cpp para pruebas y prototipos.

## Benchmarks y rendimiento

La model card no publica cifras numéricas de MMLU, HumanEval, GSM8K u otros benchmarks para el modelo cuantizado; solo incluye imágenes de referencia del modelo base (gif y figura de benchmarks) y la figura del Qwen3.5 small size score. Los únicos datos numéricos disponibles son los de abliteration.

| Metrica | Este modelo | Qwen3.5-9B original |
|---|---|---|
| KL divergence | 0,0793 | 0 (por definición) |
| Refusals | 6/100 | 100/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 12,6 GB; el tamaño real por fichero GGUF depende del nivel iMatrix elegido (no se detalla en la ficha). Una cuantización Q4/Q5 debería situarse en torno a 6–8 GB de pesos, más el proyector `mmproj` para visión (no disponible su tamaño exacto).
- GPU recomendadas (según cuantización): RTX 3090/4090 (24 GB) para niveles altos con visión; A100/H100 solo si se quiere prescindir de cuantización agresiva.
- Cabe en GPU de consumo: sí para cuantizaciones medias (RTX 4080/4090 o incluso 12–16 GB en niveles bajos), siempre contemplando el coste adicional del proyector visual.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, tal como indica la model card; `--jinja` para la plantilla de chat y carga del `mmproj` para visión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (i1-GGUF) | 9,65B | no disponible | Apache 2.0 | Cuantización iMatrix con visión y perfil uncensored |
| Qwen/Qwen3.5-9B | 9,65B (según referencia del autor) | no disponible | Apache 2.0 | Base original, sin abliteration; 100/100 refusals |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9,65B | no disponible | Apache 2.0 | Modelo base del GGUF, pesos completos pre-cuantización |
| ggufvault/...-GGUF (K-quants estáticos) | 9,65B | no disponible | Apache 2.0 | Variante con Q8_0/Q6_K/Q5_K_M/Q4_K_M sin iMatrix |

No se dispone de datos de modelos alternativos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el filtrado de contenido: no es apta para aplicaciones donde se requiera moderación estricta ni para audiencias no supervisadas.
- La divergencia KL de 0,0793 implica pérdida de fidelidad respecto al modelo original; puede degradar tareas sensibles al alineamiento.
- Sesgos: el modelo base Qwen y el dataset de fine-tune pueden heredar sesgos de sus fuentes (en y zh); no se documenta mitigación más allá de la abliteration.
- Riesgo de alucinación: como cualquier transformer de 9B cuantizado, sin datos de evaluación específicos.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano en la model card.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento con prompts largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del fine-tune (DavidAU) por si hay cláusulas adicionales.
- En producción, la cuantización iMatrix puede afectar especialmente al `mmproj`; conviene validar la calidad multimodal antes de desplegar.
- La model card remite a otra repo para cuantizaciones K-quants estáticas; verificar el nivel más adecuado para cada hardware.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Cuantizaciones K-quants estáticas: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
