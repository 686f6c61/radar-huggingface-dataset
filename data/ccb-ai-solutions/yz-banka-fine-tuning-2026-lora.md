# ccb-ai-solutions/yz-banka-fine-tuning-2026-lora

## Resumen

yz-banka-fine-tuning-2026-lora es un adaptador LoRA (rango 16) entrenado sobre el modelo base Qwen/Qwen3.5-9B por Burçin Saraç (CCB AI Solutions). Su propósito es convertir un modelo de propósito general en un asistente de pregunta-respuesta sobre documentación interna bancaria en turco, obligándolo a responder exclusivamente a partir de los fragmentos de documento proporcionados (generación fundamentada o *grounded generation*) y a citar la fuente de cada afirmación con etiquetas del tipo `[Kn]`. Cuando la respuesta no está en los documentos, el modelo debe responder con una frase fija de abstención, lo que reduce de forma medible las afirmaciones sin respaldo.

El modelo resuelve un problema concreto de los despliegues RAG corporativos: que el LLM complete huecos con conocimiento paramétrico en lugar de ceñirse al contexto recuperado. El adaptador se publica junto a un conjunto de evaluación (695 preguntas en dos splits, más un test ciego de 233 preguntas) y con resultados verificados por un juez automático (Claude Opus 5.5) y por comprobaciones programáticas de formato y citas. La versión es la 1.0.0, con DOI en Zenodo y repositorio GitHub con el informe completo.

Es relevante ahora porque demuestra que un ajuste LoRA ligero (el repositorio ocupa 0,1 GB) sobre un modelo de 9B puede mejorar la fidelidad al contexto en un dominio regulado, reducir a la mitad la longitud de las respuestas y mantener el rendimiento en formato GGUF Q4_K_M, lo que permite desplegarlo en infraestructura modesta. El coste es una pérdida de conocimiento general (Global-MMLU turco baja 5,2 puntos), un compromiso explícito del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B; rango 16 |
| Parámetros totales | no disponible (adaptador; el modelo base Qwen3.5-9B tiene 9B según su nombre) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de evaluación (`--max-model-len 16384`); contexto nativo del base no disponible |
| Tipos de cuantización | GGUF Q8_0 y Q4_K_M publicados y evaluados; bf16 para el modelo fusionado |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (Q8_0, Q4_K_M); modelo fusionado en bf16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen3.5-9B, un transformer decoder-only. No se modifican los pesos del modelo base: se entrenan matrices de baja dimensión que se cargan con PEFT o con el servidor vLLM (`--enable-lora --max-lora-rank 16`). El razonamiento extendido del modelo base debe desactivarse en inferencia (`enable_thinking=False`); el adaptador está entrenado y evaluado con esa configuración.

El entrenamiento se realizó sobre el dataset `ccb-ai-solutions/yz-banka-fine-tuning-2026`, compuesto por pares de pregunta y conjunto de 8 fragmentos de documentos bancarios etiquetados `[K1]`…`[K8]`, con respuestas que citan las fuentes y una frase canónica de abstención cuando la información no está presente. Se usó un system prompt fijo (el prompt RAG del "YZ Saha Testi 2026") que impone seis reglas: ceñirse a los fragmentos, priorizar la norma vigente sobre la derogada, corregir premisas falsas, citar cada dato, abstenerse con la frase exacta si falta información y limitar la respuesta a 120 palabras en turco. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada.

La innovación destacable no es arquitectónica sino metodológica: la evaluación con juez ciego, intervalos de confianza del 95 % por bootstrap emparejado, un test ciego ejecutado una sola vez y la verificación de que las versiones fusionada y GGUF reproducen el comportamiento del adaptador (diferencias de −0,1 a 0,0 puntos en comprobaciones de código, con 94,7–99,0 % de respuestas idénticas).

## Capacidades

- Generación de texto en turco con respuestas fundamentadas exclusivamente en los fragmentos de documento proporcionados.
- Citación de fuentes mediante etiquetas `[Kn]` por cada afirmación, incluidas citas múltiples (`[K1][K4]`).
- Abstención controlada: responde "Belgelerde bu soruya yanıt verecek bilgi bulunmuyor." cuando los documentos no contienen la respuesta.
- Resolución de conflictos normativos: prioriza la disposición vigente frente a la derogada cuando ambas aparecen en el contexto.
- Corrección de premisas falsas en la pregunta a partir de lo que dicen los documentos.
- Respuestas concisas: 55 tokens de salida por respuesta de media (frente a 123 del modelo base).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en el uso previsto (el razonamiento se desactiva explícitamente).
- Multilingüe limitado al turco; no se han evaluado otras lenguas.

## Casos de uso

- Asistente interno de atención al empleado bancario: el modelo responde consultas sobre procedimientos, productos y normativa interna citando el documento y la sección exactos, lo que permite al usuario verificar la respuesta en el sistema de origen.
- Cumplimiento normativo y auditoría: al priorizar la norma vigente sobre la derogada y abstenerse cuando no hay evidencia, sirve para consultas sobre reglamentos donde una respuesta inventada tendría consecuencias regulatorias.
- Integración en un pipeline RAG existente: se carga como módulo LoRA adicional en vLLM (`--lora-modules yz-banka=...`) sobre una única instancia de Qwen3.5-9B, de modo que varios adaptadores de dominio pueden convivir con el mismo modelo base en memoria.
- Despliegue en hardware modesto: la versión GGUF Q4_K_M reproduce el rendimiento del adaptador (93,7 frente a 93,8 en comprobaciones de código) y puede servirse con llama.cpp en equipos sin GPU de datacenter.
- Respuestas de soporte de primer nivel en turco: con una media de 55 tokens por respuesta, reduce el coste de inferencia y el tiempo de lectura frente a las respuestas largas del modelo base.
- Evaluación de calidad de un corpus documental: al medir la tasa de abstención y de citas correctas sobre un conjunto de preguntas, permite detectar huecos o contradicciones en la base documental.
- Prototipado rápido de asistentes de dominio: el adaptador ocupa 0,1 GB y se entrena sobre un base de 9B, por lo que iterar sobre nuevos dominios (seguros, telecomunicaciones) requiere un coste de cómputo bajo.

## Benchmarks y rendimiento

Resultados publicados por el autor. Juez ciego Claude Opus 5.5; temperatura 0,6, top_p 0,95, semilla fija por pregunta; 8 fragmentos por consulta.

| Medición | Base | lora-p4 | Diferencia (IC 95 %) |
|---|---:|---:|---|
| Juez, dos splits de test (695 preguntas) | 86,9 % | 90,7 % | +3,8 (+1,8…+5,9) |
| Juez, documentos vistos en entrenamiento (255) | 88,6 % | 93,1 % | +4,5 (+1,6…+7,6) |
| Juez, documentos nuevos (440) | 85,9 % | 89,3 % | +3,4 (+0,7…+6,2) |
| Juez, test ciego (233 preguntas, una pasada) | 84,3 % | 90,3 % | +6,0 (+2,1…+9,9) |
| Comprobaciones de código, dos splits | 89,1 % | 94,5 % | +5,5 (+3,0…+8,1) |
| Respuestas con afirmaciones sin respaldo | 17 % | 4 % | — |
| YZ Saha Testi 2026 RAG, fuera de dominio (100) | 70,0 | 72,5 | +2,5 (−4,5…+9,5) |
| Gramática turca, seneca-trbench (120) | 82,5 % | 90,8 % | +8,3 (+0,8…+15,8) |
| Conocimiento general, Global-MMLU turco (288) | 79,5 % | 74,3 % | −5,2 (−9,7…−0,7) |
| Tokens de salida por respuesta | 123 | 55 | — |

Comparación de formatos (695 preguntas de test, comprobaciones de código):

| Versión | Runtime | Acierto | Diferencia vs. lora-p4 (IC 95 %) | Respuestas idénticas | Tokens/respuesta |
|---|---|---:|---|---:|---:|
| lora-p4 (adaptador) | vLLM 0.33.0 | 93,8 % | referencia | — | 55 |
| Fusionado bf16 | vLLM 0.33.0 | 93,7 % | −0,1 (−0,9…+0,6) | 99,0 % | 55 |
| GGUF Q8_0 | llama.cpp v1.1.0 | 93,8 % | 0,0 (−1,6…+1,6) | 95,7 % | 55 |
| GGUF Q4_K_M | llama.cpp v1.1.0 | 93,7 % | −0,1 (−1,9…+1,6) | 94,7 % | 56 |

El autor documenta una variación de 0,7 puntos entre dos ejecuciones del mismo adaptador (94,5 % el 29 de noviembre frente a 93,8 % el 3 de diciembre), lo que acota la precisión de una única medición.

## Requisitos de hardware

- VRAM para el adaptador en bf16: la del modelo base Qwen3.5-9B, aproximadamente 18 GB de pesos más caché KV para 16.384 tokens de contexto; el adaptador añade menos de 0,1 GB.
- VRAM con GGUF Q8_0: en torno a 10 GB; con Q4_K_M, en torno a 6 GB. Cifras estimadas a partir del tamaño del modelo base; no publicadas por el autor.
- GPU de datacenter: A100 40/80 GB o H100 para servir el modelo base en bf16 con contexto completo y varias peticiones concurrentes.
- GPU de consumo: el modelo fusionado en bf16 no cabe en una RTX 4090 de 24 GB con contexto largo; las versiones GGUF Q8_0 y Q4_K_M sí caben en RTX 4090, RTX 3090 y GPUs de 8–12 GB con Q4_K_M.
- Despliegue: vLLM 0.33.0 (configuración exacta evaluada, con `--enable-lora --max-lora-rank 16`) y llama.cpp v1.1.0 para GGUF. Ollama y TGI no se han evaluado en la información disponible.
- Latencia y throughput: no publicados. El único dato de eficiencia es la reducción de 123 a 55 tokens de salida por respuesta, que reduce proporcionalmente el coste de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yz-banka-fine-tuning-2026-lora | LoRA sobre Qwen3.5-9B | 9B (base) | 16.384 configurado | RAG bancario en turco con citas | Apache 2.0 | Hugging Face, GGUF, DOI |
| Qwen/Qwen3.5-9B | Modelo base | 9B | no disponible | Propósito general, multilingüe | según el base | Hugging Face |
| Adaptadores LoRA de dominio público comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante que publica el autor es contra el propio modelo base: el adaptador gana 3,8 puntos de fidelidad en los splits de test, 4,5 en documentos vistos, 3,4 en documentos nuevos y 6,0 en el test ciego, y baja el conocimiento general 5,2 puntos en Global-MMLU turco. No se han identificado en la información proporcionada otros adaptadores turcos de RAG bancario con evaluación publicada para establecer una comparación directa.

## Limitaciones y advertencias

- El adaptador está especializado en turco y en documentación bancaria; el rendimiento fuera de dominio es plano (72,5 frente a 70,0 en el test fuera de dominio, con intervalo que cruza cero).
- Pérdida medible de conocimiento general: −5,2 puntos en Global-MMLU turco, con intervalo que no cruza cero. No debe usarse como modelo de propósito general.
- El formato es obligatorio: system prompt exacto, fragmentos etiquetados `[K1]`…`[K8]`, sección `Belgeler:` y luego `Soru:`. Fuera de ese formato los resultados medidos no aplican.
- El razonamiento debe desactivarse (`enable_thinking=False`); no se ha evaluado con razonamiento activo.
- Riesgo de alucinación residual: el 4 % de las respuestas de test contenían afirmaciones sin respaldo, frente al 17 % del base. No es cero.
- La evaluación usa un juez automático (Claude Opus 5.5) y comprobaciones de código; no hay evaluación humana publicada en la información disponible.
- Variabilidad entre ejecuciones de 0,7 puntos con el mismo adaptador y configuración, relevante para interpretar diferencias pequeñas.
- El modelo base Qwen3.5-9B se distribuye bajo su propia licencia; la Apache 2.0 del adaptador no altera las condiciones del base. Verificar la licencia del base antes de uso comercial.
- Sesgos: no documentados por el autor; al estar entrenado sobre documentación bancaria turca, puede heredar sesgos del corpus y del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24786451
- Repositorio GitHub con informe, configuración de entrenamiento y resultados por pregunta: https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/ccb-ai-solutions/yz-banka-fine-tuning-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
