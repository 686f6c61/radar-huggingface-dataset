# hledwards33/Pant-4B

## Resumen

Pant-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,21B) especializado en galés (cymraeg) y construido sobre Qwen/Qwen3.5-4B y Qwen/Qwen3.5-4B-Base. Lo desarrolla el autor hledwards33 y se distribuye bajo licencia Apache 2.0. Su objetivo principal es doblar la competencia del modelo base en tareas en galés —razonamiento, uso práctico del idioma y traducción inglés-galés— sin degradar las capacidades de instrucción y razonamiento heredadas de Qwen3.5.

El proyecto tiene una motivación aplicada clara: producir un modelo ligero que pueda ejecutarse localmente en teléfonos móviles y servir como motor principal para herramientas de aprendizaje de galés (menciona el uso con Google's CR Language Teacher). La ficha incluye builds cuantizados en GGUF y formato litert-lm, lo que confirma ese enfoque de despliegue en dispositivo.

La relevancia actual del modelo radica en que demuestra una metodología de adaptación lingüística de bajo coste (el autor declara un coste total de cómputo de 70 libras en GPUs NVIDIA H100, L40S y L4 vía Modal) con resultados medibles: +5,32 puntos sobre el modelo base en el benchmark CymraegBench v0.1 y una mejora de BLEU en traducción de 29,81 a 46,93.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; el tag de arquitectura del Hub es qwen3_5_text) |
| Parámetros totales | 4.205.751.296 (4,21B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (builds cuantizados verificados con llama-server); formato litert-lm; pesos en safetensors |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, litert-lm |

## Arquitectura y entrenamiento

Pant-4B parte de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-4B-Base y se construye en tres etapas. En la primera se adapta el tokenizer de Qwen3.5-4B añadiendo los dos caracteres galeses en minúscula que faltaban en el vocabulario nativo de 248.077 tokens: 'ŵ' y 'ŷ' (el vocabulario ya incluía los ocho dígrafos galeses ch, dd, ff, ng, ll, ph, rh, th y las vocales acentuadas â, ê, î, ô, û, ï, ỳ como tokens únicos). Sobre el modelo base se realiza preentrenamiento continuado con 400M de tokens de corpus galeses y bilingües del sector público, entrenando primero solo los embeddings nuevos con el resto congelado y después descongelando adaptadores rsLoRA y embeddings. El delta de pesos resultante se integra en el modelo instruct con un factor α = 0,625.

La segunda etapa aplica SFT con regularización por divergencia KL frente al modelo de la etapa 1 y replay de preentrenamiento continuado, para enseñar registro galés, respuestas sí/no con eco de verbo, parsing de intenciones y traducción sin degradar el razonamiento. Se entrenan por separado un especialista en galés práctico (4k ejemplos) y un especialista en traducción (16k ejemplos), cuyos pesos se interpolan linealmente al 60%/40%, obteniendo una curva superaditiva que supera a ambos modelos padre. La tercera etapa es calibración de preferencias con DPO regularizado por KL y adaptadores rsLoRA, con ancla NLL estilo RPO, sobre pares de clasificación de toxicidad traducidos al galés y ejemplos de registro y traducción, seguida de una segunda pasada DPO con 600 pares de preferencia sobre paradigmas de eco de verbo galés y ejemplos del léxico galés; los dos checkpoints DPO se promedian linealmente al 50/50.

El autor declara que todos los datasets de entrenamiento fueron filtrados contra los 33.657 ítems públicos de CymraegBench mediante SHA-256 normalizado exacto y por frases, coincidencia exacta de ventanas deslizantes de 13-gramas y MinHash LSH de 13-gramas con Jaccard >= 0,5, con cero coincidencias en todas las etapas.

## Capacidades

- Generación de texto en galés e inglés, con foco en fluidez y registro en galés.
- Traducción inglés-galés y galés-inglés (el pipeline declarado en el Hub es translation).
- Razonamiento en galés: el benchmark CymraegBench incluye una suite específica de razonamiento (Rhesymu) con puntuación de 54,01.
- Uso práctico del idioma galés (suite Cymraeg Ymarferol, 61,67), que cubre registro, respuestas sí/no con eco de verbo y parsing de intenciones.
- Clasificación de toxicidad en galés, trabajada explícitamente durante la etapa de DPO.
- Conversación multi-turno: el modelo está etiquetado como conversational y compatible con endpoints.
- Capacidad de ejecución local en dispositivo mediante builds GGUF y litert-lm.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido; la evaluación se realizó con enable_thinking=False.

## Casos de uso

- Aplicaciones de aprendizaje de galés en móvil: el objetivo declarado del proyecto es servir como modelo principal para herramientas tipo CR Language Teacher; su tamaño de 4,21B y los builds GGUF y litert-lm permiten inferencia local en smartphone sin depender de la nube.
- Traducción inglés-galés en servicios públicos: con un BLEU de 46,93 en CymraegBench y entrenamiento sobre corpus de legislación del gobierno del Reino Unido y terminología de BydTermCymru, es adecuado para borradores de traducción de documentos administrativos y legales que después revisa un traductor humano.
- Atención al cliente en galés: el modelo está etiquetado como conversational y fue entrenado con datos de parsing de intenciones (techiaith/macsen_intent_parsing) y respuestas con eco de verbo, lo que encaja con flujos de atención en galés donde el usuario espera respuestas naturales en su idioma.
- Moderación de contenido en galés: la etapa de DPO incluyó pares de clasificación de toxicidad traducidos al galés, por lo que puede usarse como clasificador de comentarios tóxicos en plataformas galesas, un caso poco cubierto por modelos generalistas.
- Generación de contenido editorial en galés: redacción de borradores de artículos, resúmenes o comunicados en galés con registro correcto, aprovechando el SFT específico de registro y el corpus de Wikipedia y HPLT2.0.
- Asistentes de escritura para administraciones bilingües: corrección de registro y terminología en textos oficiales galés-inglés, apoyándose en los datasets de terminología y legislación usados en el entrenamiento.
- Investigación sobre bilingüismo y code-switching: el autor publica un artículo sobre cómo emergen los tokens de respuesta en inglés y galés a lo largo de las capas de Pant-4B y qué ocurre al intervenir en ellas, lo que convierte al modelo en una herramienta para estudiar bilingüismo artificial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, evaluados sobre el harness oficial sin modificar BangorAI/cymraeg-bench v0.1 (2.053 casos emparejados en 26 suites, --max-cases 100 --seed 1, BF16, vLLM, temperature=0, enable_thinking=False):

| Modelo | Parámetros | Overall | Reasoning (Rhesymu) | Practical Cymraeg (Ymarferol) | Translation BLEU | Refusals | Invalids |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |

La mejora sobre el modelo base es de +5,32 puntos en la puntuación global, +4,87 en razonamiento, +5,78 en galés práctico y +17,12 puntos de BLEU en traducción. Los builds GGUF cuantizados también fueron verificados con el mismo harness usando llama-server y enable_thinking=False, aunque la información disponible no incluye la tabla completa de resultados de esas builds cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño, un modelo de 4,21B en BF16 requiere del orden de 8-9 GB solo para pesos, y las builds GGUF cuantizadas reducen esa cifra sustancialmente.
- GPU recomendadas: el entrenamiento y la evaluación se ejecutaron en NVIDIA H100, L40S y L4 (vía Modal); la evaluación con vLLM se hizo en BF16.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con VRAM suficiente para una build cuantizada GGUF; el proyecto apunta explícitamente a ejecución local en smartphones mediante litert-lm.
- Opciones de despliegue: vLLM (usado para la evaluación BF16), llama.cpp / llama-server y Ollama mediante los builds GGUF, litert-lm para dispositivo, y endpoints compatibles según el tag endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en galés | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Pant-4B | 4,21B | No disponible | Overall 57,84; BLEU 46,93 en CymraegBench v0.1 | Apache 2.0 | Hugging Face (safetensors, GGUF, litert-lm) |
| Qwen/Qwen3.5-4B (base) | 4,21B | No disponible | Overall 52,52; BLEU 29,81 en CymraegBench v0.1 | Apache 2.0 | Hugging Face |
| Otros modelos especializados en galés de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es únicamente contra el modelo base Qwen/Qwen3.5-4B, sobre el que Pant-4B mejora en todas las métricas reportadas. No se han encontrado en la información proporcionada datos de otros modelos especializados en galés para establecer una comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el autor menciona haber corregido un sesgo de etiqueta positiva tras el SFT mediante DPO sobre clasificación de toxicidad.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como cualquier modelo de 4,21B, el riesgo existe y no está cuantificado.
- Limitaciones de idioma: el soporte está declarado para galés e inglés; no hay datos sobre el rendimiento en otros idiomas y es previsible que se degrade fuera de ese par.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide valorar su comportamiento en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index); la evaluación se hizo con enable_thinking=False, por lo que el rendimiento con razonamiento extendido no está medido; el tamaño del repo es de 31,4 GB, lo que refleja múltiples formatos y cuantizaciones y conviene seleccionar solo el artefacto necesario; la fecha de creación y actualización del modelo en el Hub es de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hledwards33/Pant-4B
- Artículo del autor sobre code-switching en Pant-4B: https://hledwards33.github.io/attention-is-all-ewe-need/articles/ai-code-switching/
- Benchmark CymraegBench: BangorAI/cymraeg-bench (referenciado en la model card; no se proporciona URL directa)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (versión Base): https://huggingface.co/Qwen/Qwen3.5-4B-Base
