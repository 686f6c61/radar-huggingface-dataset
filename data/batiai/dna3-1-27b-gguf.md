# batiai/DNA3.1-27B-GGUF

## Resumen

DNA3.1-27B-GGUF es la cuantización oficial en formato GGUF del modelo DNA3.1-27B, desarrollado originalmente por Dnotitia (empresa surcoreana) y cuantizado por batiai. Se trata de un modelo de generación de texto de 26.896 millones de parámetros (aproximadamente 27B) construido sobre la familia arquitectónica Qwen3.5, con especial énfasis en el idioma coreano y capacidades de razonamiento previo a la respuesta, además de soporte de tool calling. Su licencia Apache 2.0 sin condiciones adicionales lo hace apto para uso comercial.

La relevancia de esta publicación radica en que es la primera cuantización GGUF disponible de este modelo y, según el autor, la primera vez que se publican mediciones de calidad en coreano para el mismo, dado que la model card original no incluía cifras en ese idioma. El autor reporta ratios de Hangul de hasta el 74,7% con cero caracteres Han y cero kana en todos los niveles de cuantización, lo que indica una salida limpia en coreano incluso a 3 bits.

El modelo declara una longitud de contexto nativa de 262.144 tokens y está pensado para despliegue local mediante llama.cpp y Ollama, con cuantizaciones que caben en equipos de 16 GB a 32 GB de memoria. Incorpora un modo de razonamiento (thinking) que puede generar hasta aproximadamente 1.900 caracteres antes de la respuesta final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags del autor) |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (declarada de forma nativa) |
| Tipos de cuantización | IQ4_XS, IQ3_XXS (publicadas); Q6_K y Q4_K_M verificadas pero no publicadas |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` incluida por el autor de la cuantización, lo que sitúa al modelo base en la familia Qwen3.5. El checkpoint original incluye una torre de visión (profundidad 27) y un preprocesador de vídeo, aunque el autor de la cuantización no ha verificado la entrada de imagen o vídeo y no distribuye `mmproj` como funcional. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica documentada se centra en el proceso de cuantización: las cuatro variantes fueron cuantizadas con imatrix sobre un corpus de 5,04 millones de caracteres con un 19,82% de Hangul, un 0,16% de Han, prosa técnica coreana, etiquetas OCR coreanas, código fuente y wikitext en inglés, con `--chunks 200`. El modelo emplea un modo de razonamiento previo a la respuesta con etiquetas think, y el chat template propio de Qwen3.5 se aplica mediante `--jinja` para que las llamadas a herramientas se analicen como JSON estándar.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con salida limpia en Hangul (74,7% medido en IQ4_XS) y ausencia de caracteres Han o kana.
- Razonamiento previo a la respuesta mediante etiquetas think, con cadenas de razonamiento de hasta ~1.900 caracteres en las pruebas del autor.
- Tool calling / function calling verificado en todos los niveles de cuantización, con llamadas parseadas como JSON a través de `/v1/chat/completions`.
- Separación del razonamiento en `reasoning_content` / `message.thinking` respecto al contenido final.
- Capacidades multilingües limitadas a coreano e inglés según la model card.
- Torre de visión y preprocesador de vídeo presentes en el checkpoint base, pero no verificados ni distribuidos como funcionales en esta cuantización.

## Casos de uso

- Asistente conversacional en coreano para atención al cliente: el modelo produce Hangul limpio y coherente en todos los niveles de cuantización, lo que permite desplegarlo en local con Ollama en equipos de 16-24 GB y gestionar conversaciones multi-turno con contexto amplio.
- Agentes con tool calling en producción: la verificación de `message.tool_calls` reales y el parseo JSON estándar permiten integrarlo en pipelines de agentes que invocan APIs externas, con separación clara entre razonamiento y acción.
- Procesamiento de documentos técnicos en coreano: el corpus de cuantización incluye prosa técnica y etiquetas OCR coreanas, lo que lo hace adecuado para resumir o extraer información de documentación técnica local.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse en local mediante llama.cpp, permite autocompletado y generación de código sin enviar datos a servicios externos, con soporte de tool calling para integrarse en flujos de CI/CD.
- Razonamiento multi-paso en local para investigación: el modo think con cadenas largas de razonamiento permite tareas de análisis que requieren descomposición explícita, configurando `max_tokens` por encima de 4.000 para evitar contenido vacío.
- Despliegue en hardware de consumo: las variantes IQ3_XXS (11 GiB) e IQ4_XS (15 GiB) caben en Mac de 16 GB y 24 GB respectivamente, habilitando inferencia privada en portátiles sin GPU dedicada.
- Traducción y adaptación de contenido entre inglés y coreano: el soporte bilingüe declarado y la calidad medida en Hangul permiten tareas de localización con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de velocidad y calidad de salida en coreano, que no constituyen benchmarks comparativos:

| Cuantización | Tamaño | Generación (tg16) | Hangul | Han / kana | Tool call |
|---|---|---|---|---|---|
| Q6_K | 21 GiB | 4,08 tok/s | 72,7% | 0 / 0 | Sí |
| Q4_K_M | 16 GiB | 5,13 tok/s | 72,8%* | 0 / 0 | Sí |
| IQ4_XS | 15 GiB | 5,48 tok/s | 74,7% | 0 / 0 | Sí |
| IQ3_XXS | 11 GiB | 6,26 tok/s | 73,2% | 0 / 0 | Sí |

Las velocidades se midieron con `llama-bench -ngl 0 -n 16 -r 1` en 2× Intel Xeon Gold 6442Y (48 núcleos / 96 hilos), solo CPU y sin offload a GPU. El asterisco indica que Q4_K_M requiere temperatura ≥ 0,1 para evitar una fuga de razonamiento en inglés en un prompt concreto con decodificación greedy (15,1% Hangul en ese caso).

## Requisitos de hardware

- VRAM/memoria estimada: IQ3_XXS ~11 GiB, IQ4_XS ~15 GiB, Q4_K_M ~16 GiB, Q6_K ~21 GiB.
- GPU recomendadas: no especificadas por el autor; las mediciones publicadas son solo CPU. Para offload completo de IQ4_XS se necesita al menos 16 GB de VRAM (RTX 4080/4090, A100 40 GB, H100); IQ3_XXS cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, IQ3_XXS en tarjetas de 12-16 GB e IQ4_XS en 16-24 GB; en Apple Silicon, IQ3_XXS en Mac de 16 GB e IQ4_XS en Mac de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (etiquetas `batiai/dna3.1-27b:iq4` e `:iq3`, requiere Ollama 0.30+), y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 4,08-6,26 tok/s en CPU x86 de 96 hilos; el autor indica que en Apple Silicon las cifras suben sustancialmente pero no las publica sin medición real. El KV cache a contexto completo de 262.144 tokens es considerable y debe dimensionarse según la RAM disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DNA3.1-27B-GGUF (este) | ~27B | 262.144 | ko, en | Apache 2.0 | GGUF |
| Qwen3.5 (modelo base de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card original no publica métricas de calidad en coreano; las cifras de Hangul son mediciones del cuantizador, no benchmarks comparativos.
- Q4_K_M presenta una fuga de razonamiento en inglés en `content` con decodificación greedy (temperatura 0) en un prompt específico; se recomienda temperatura ≥ 0,1 o usar IQ4_XS.
- El razonamiento puede extenderse hasta ~1.900 caracteres; con `max_tokens` insuficiente se obtiene `content` vacío, que puede confundirse con un fallo de cuantización.
- El KV cache a contexto completo (262.144 tokens) es muy exigente en memoria; hay que dimensionar `-c` según la RAM disponible.
- La visión y el vídeo no están verificados ni se distribuye `mmproj` funcional, pese a que el checkpoint base incluye torre de visión y preprocesador de vídeo.
- Solo se declaran coreano e inglés; no hay evidencia de calidad en otros idiomas, incluido el español.
- Riesgo de alucinación inherente a los modelos de ~27B; no se han publicado evaluaciones de factualidad.
- No se han publicado cifras de velocidad en Apple Silicon ni en GPU.
- La licencia Apache 2.0 permite uso comercial sin condiciones adicionales, pero conviene verificar la licencia del modelo base Dnotitia/DNA3.1-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/batiai/DNA3.1-27B-GGUF
- Modelo base: https://huggingface.co/dnotitia/DNA3.1-27B
- BatiFlow (plataforma del autor): https://flow.bati.ai
