# Lothera/Thero-1-Pulsar

## Resumen

Thero-1 Pulsar es un modelo multimodal de 9.400 millones de parámetros desarrollado por Lothera Intelligence, construido como un ajuste fino del modelo base Qwen/Qwen3.5-9B. Está diseñado para ofrecer fluidez nativa en turco e inglés, razonamiento en doble modo (con y sin cadena de pensamiento), ejecución estructurada de herramientas y comprensión visual nativa. Se distribuye como pesos abiertos bajo licencia CC BY 4.0, lo que permite uso comercial con atribución.

El modelo emplea una arquitectura híbrida de atención lineal y atención completa en proporción 3:1 sobre 32 capas, con una ventana de contexto de hasta 262.144 tokens. Esta combinación reduce de forma notable la huella de la caché KV en comparación con un transformer de atención completa equivalente, lo que abarata el despliegue en escenarios de contexto largo. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto de forma nativa.

Su relevancia actual radica en dos factores: por un lado, cubre el hueco de modelos abiertos de tamaño medio (8B-12B) con capacidades multimodales y de razonamiento bien alineadas; por otro, su especialización en turco lo convierte en una opción poco habitual dentro del ecosistema de pesos abiertos, donde la mayoría de los modelos multilingües tratan el turco como idioma secundario. El autor publica además una evaluación propia (Thero-Bench, 195 preguntas no vistas) frente al modelo base, con mejoras declaradas de hasta +37,44 puntos en disciplina de formato.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal y atención completa 3:1, 32 capas |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantización | GGUF oficial disponible en repositorio separado; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés, turco, multilingüe |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers); GGUF con mmproj para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su arquitectura de 32 capas con una combinación 3:1 de atención lineal y atención completa. Esta elección reduce el coste de la caché KV en contextos largos sin renunciar a la capacidad de atención global en una de cada cuatro capas. El pipeline image-text-to-text indica que el modelo incorpora un codificador visual y un proyector multimodal, aunque la model card no detalla la configuración exacta del componente de visión ni el número de tokens visuales por imagen.

El entrenamiento se describe mediante el denominado Lothera Alignment Stack, que combina cuatro fases: alineamiento de representación multietapa con datos bilingües de instrucción, código, matemáticas y trayectorias de ejecución de herramientas; dinámicas de preferencia autogeneradas con muestreo on-policy y verificadores deterministas de código, matemáticas, esquema y formato; síntesis de razonamiento verificable para calibrar los regímenes con y sin cadena de pensamiento; y consolidación final con anclas de regresión para preservar conocimiento general, tono e identidad. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. La model card menciona el uso de etiquetas think para el modo de razonamiento estructurado.

## Capacidades

- Generación de texto y razonamiento en doble modo: modo con cadena de pensamiento para matemáticas, STEM y arquitectura de software, y modo directo de baja latencia para consultas cotidianas.
- Comprensión visual nativa: procesa documentos, diagramas, capturas de interfaz y tareas de razonamiento visual junto con texto.
- Tool calling estructurado: genera llamadas XML con adherencia declarada del 100,0 % al esquema en flujos agénticos, búsqueda e integración con API externas.
- Razonamiento multi-paso y soporte de agentes gracias a la combinación de tool calling y contexto largo.
- Capacidades multilingües centradas en turco e inglés, con calibración específica del registro formal e informal (sen/siz) del turco de Estambul.
- Resistencia a la alucinación: entrenado para rechazar limpiamente o pedir aclaraciones cuando falta evidencia, con una precisión de grounding declarada del 87,5 %.
- Coherencia en contexto largo: rendimiento declarado del 100,0 % en comprobaciones de retención fuera de muestra.

## Casos de uso

- Atención al cliente en turco e inglés: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana y al control de registro formal e informal, adecuado para mercados turcos donde el trato al cliente exige matices de cortesía.
- Generación de código en producción: soporta tool calling con adherencia estricta al esquema XML, lo que permite integrarlo en pipelines de CI/CD para generar parches, invocar linters o consultar APIs de repositorios de forma fiable.
- Agentes de búsqueda y automatización: la combinación de tool calling estructurado y razonamiento multi-paso permite construir agentes que encadenan consultas a APIs, validan resultados y deciden el siguiente paso sin salirse del esquema.
- Análisis de documentos y capturas de interfaz: al ser image-text-to-text, puede extraer información de facturas, diagramas de arquitectura o capturas de UI y razonar sobre ellas, útil para soporte técnico y auditoría.
- Tutoría y resolución de problemas STEM: el modo con cadena de pensamiento está calibrado para matemáticas y ciencia, con presupuestos de tokens de razonamiento definidos, adecuado para plataformas educativas que necesitan mostrar el desarrollo del problema.
- Asistentes con contexto documental extenso: la arquitectura híbrida reduce la caché KV, lo que permite mantener contratos, manuales o bases de conocimiento de decenas de miles de tokens en memoria con menor coste de VRAM.
- Moderación y verificación con rechazo controlado: su entrenamiento en grounding y rechazo limpio lo hace apto para flujos donde el modelo debe abstenerse de responder cuando la evidencia es insuficiente, reduciendo el riesgo de afirmaciones inventadas.

## Benchmarks y rendimiento

Los datos proceden de Thero-Bench (195 preguntas no vistas, 104 en turco y 91 en inglés), una suite propia del autor evaluada frente a Qwen3.5-9B con idéntico hardware, prompts de sistema y presupuestos de tokens.

| Categoría | Elementos | Qwen3.5-9B | Thero-1 Pulsar | Delta |
|---|---:|---:|---:|---:|
| Puntuación global | 195 | 73,85 % | 84,10 % | +10,25 |
| Capacidades core | 70 | 77,14 % | 95,71 % | +18,57 |
| Ancla de regresión | 125 | 72,00 % | 77,60 % | +5,60 |
| Disciplina de formato Think/No-Think | 195 | 55,38 % | 92,82 % | +37,44 |

| Benchmark / dominio | Idioma | Qwen3.5-9B | Thero-1 Pulsar | Delta |
|---|---|---:|---:|---:|
| IFEval y adherencia a instrucciones | TR | 95,5 % | 100,0 % | +4,5 |
| Tool-call XML y contexto largo | TR + EN | 94,7 % | 100,0 % | +5,3 |
| Coding (HumanEval+ y arquitectura) | EN | 76,9 % | 92,3 % | +15,4 |
| Guardia de alucinación (rechazo y grounding) | TR + EN | 62,5 % | 87,5 % | +25,0 |
| MMLU-Pro | EN | 87,5 % | 87,5 % | +0,0 |
| TR-MMLU | TR | 85,7 % | 85,7 % | +0,0 |
| GPQA-Diamond | EN | 71,4 % | 71,4 % | +0,0 |
| Matemáticas (MATH-500 y GSM8K) | TR + EN | 38,9 % | 58,3 % | +19,4 |

No se han publicado resultados en leaderboards externos independientes en la información disponible; todos los datos provienen de la evaluación del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,8 GB solo para pesos, más caché KV y activaciones; se recomienda un mínimo de 24 GB para contexto moderado.
- En cuantización GGUF de 8 bits: alrededor de 10-11 GB de pesos, viable en GPUs de 16 GB.
- En cuantización GGUF de 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de consumo de 8 GB con contexto reducido.
- GPUs recomendadas: A100 40 GB u H100 para contexto completo de 256K y producción; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, 4080 o 4060 Ti 16 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 y 8 bits; el contexto máximo práctico se reduce según la VRAM disponible.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama mediante los GGUF oficiales, vLLM y TGI si el soporte de la arquitectura híbrida está disponible en la versión correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---:|---|---|---|
| Thero-1 Pulsar | 9,4B | 256K | Sí | CC BY 4.0 | Especializado en turco e inglés, doble modo de razonamiento |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base; referencia directa en Thero-Bench |
| Gemma 3 12B | 12B | 128K | Sí | Gemma Terms | Alternativa multimodal abierta de tamaño similar |
| Llama 3.1 8B | 8B | 128K | No | Llama Community License | Referencia de texto sin visión |

La comparación con Qwen3.5-9B es la más directa, ya que Pulsar es un ajuste fino del mismo. Frente a Gemma 3 12B, Pulsar ofrece mayor contexto nominal pero menor tamaño de parámetros y una licencia más permisiva (CC BY 4.0 frente a los términos de Gemma). Frente a Llama 3.1 8B, la diferencia principal es la capacidad multimodal y el contexto extendido. No hay datos de benchmarks independientes que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Los benchmarks publicados proceden exclusivamente de Thero-Bench, una suite diseñada por el propio autor; no hay validación externa independiente.
- El modelo está optimizado para turco e inglés; el rendimiento en otros idiomas puede degradarse de forma significativa pese a la etiqueta multilingüe.
- Riesgo de alucinación persistente: aunque la model card declara un 87,5 % de precisión de grounding, sigue implicando que aproximadamente una de cada ocho respuestas con falta de evidencia podría no rechazarse correctamente.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero no incluye garantías; conviene revisar las obligaciones de atribución en productos derivados.
- No se detalla la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos potenciales.
- No se especifica el número de tokens de entrenamiento ni la configuración del codificador visual.
- El rendimiento en contexto completo de 256K no está verificado de forma independiente; las pruebas de coherencia declaradas son internas.
- El soporte en vLLM y TGI depende de que la arquitectura híbrida esté implementada en la versión utilizada; conviene verificar antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lothera/Thero-1-Pulsar
- GGUF oficial con visión mmproj: https://huggingface.co/Lothera/Thero-1-Pulsar-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Imagen de portada: https://i.hizliresim.com/1itcpppz.jpg
- Gráfico de evaluación Thero-Bench: https://i.hizliresim.com/k0ycscem.png
