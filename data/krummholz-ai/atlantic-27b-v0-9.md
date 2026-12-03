# krummholz-ai/Atlantic-27B-v0.9

## Resumen

Atlantic 27B v0.9 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Krummholz AI, orientado a tareas de lectura de registros, recuperación de evidencia y razonamiento con incertidumbre calibrada. Está construido sobre el modelo base Qwen/Qwen3.8-27B (arquitectura Qwen3.5 de generación condicional, según la configuración del checkpoint) y se distribuye con licencia Apache 2.0. Cuenta con 27.356.728.560 parámetros totales y un repositorio de 92,9 GB en formato BF16 junto con cuantizaciones GGUF.

El modelo está diseñado para flujos de trabajo donde la evidencia documental importa: pesca y silvicultura son dominios centrales, pero se presenta como colaborador multimodal de propósito general. Su rasgo diferencial es que está entrenado para buscar información en lugar de adivinar, mediante un kit de herramientas de solo lectura (biblioteca propia, Wikipedia, índice de sitios con copias en Internet Archive, fetch de páginas con cita literal y calculadora exacta). El modo de razonamiento (etiquetas think) permanece activo, igual que en entrenamiento.

La versión v0.9 sucede a la beta archivada v8.2 y se presenta como el modelo insignia de 27B en la rama oficial de publicación. La relevancia actual reside en su enfoque explícito hacia la calibración de confianza y la reducción de respuestas erróneas con seguridad: en la comparación interna de 48 casos emparejados, las respuestas confiadamente incorrectas bajaron de 5/48 a 1/48 tras el ajuste supervisado dirigido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de generación condicional (Qwen3.5, según configuración del checkpoint) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | BF16 (checkpoint nativo) y GGUF, incluida Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 de generación condicional, identificada por su configuración, con red de lenguaje y red de visión entrenables. El checkpoint raíz es un export BF16 autónomo para Transformers que incluye procesador de imagen, tokenizador, modelo de lenguaje y pesos de visión entrenados. El export de release se realizó con PyTorch 2.14.0, Transformers 5.22.2 y PEFT 0.22.0 sobre una H100 en BF16 con SDPA.

El entrenamiento partió de la generación 3 de Atlantic, recuperada de su ejecución de evolución texto-visión, verificando el modelo original y sus bases. Sobre esa base se aplicó ajuste supervisado fino (SFT) con adaptadores de rango 8 en las redes de lenguaje y visión. La ejecución cubrió 8.082 ejemplos, incluidos 2.983 presentaciones condicionadas por imagen y 629 tareas de caladeros del Golfo de Maine. El procesador contó 8.682.702 tokens totales, con 674.415 tokens de salida supervisados y 1.302.820 tokens visuales. Parte de los gráficos son renderizados de registros con fuente, se usaron corrientes superficiales históricas de radar HF y las comparaciones de especies emplearon capturas observadas en prospecciones. Hayven revisó 64 casos a ciegas; esos juicios influyeron en el grader revisado y en los ejemplos para enseñar incertidumbre, y tanto los 64 casos como sus familiares de origen quedaron excluidos de esta época de SFT. El repositorio incluye un prompt constitucional que describe la identidad del modelo y sus expectativas de uso de evidencia.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento activo (etiquetas think) y separación entre razonamiento interno y respuesta pública.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text), incluyendo lectura de registros, hojas de datos y gráficos.
- Búsqueda aumentada mediante kit de herramientas de solo lectura: biblioteca Krummholz, Wikipedia, índice de sitios permitidos con copias en Internet Archive, fetch de páginas con cita literal y calculadora exacta.
- Uso de herramientas de búsqueda web opcional mediante clave de API de Brave Search para búsqueda en toda la web.
- Calibración de incertidumbre: el modelo está entrenado para responder "no lo sé" cuando carece de evidencia suficiente, en lugar de inventar.
- Razonamiento sobre evidencia documental con citas literales de las páginas consultadas.
- Capacidad de operar sin herramientas: en ese caso responde solo aquello de lo que está seguro.
- Soporte de function calling a través del protocolo del kit de búsqueda y de endpoints compatibles con la API de OpenAI (`/v1/completions`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de registros pesqueros: el modelo lee hojas de capturas y desembarques (por ejemplo, comparar kilogramos entre hauls) y responde citando la evidencia de la imagen, adecuado por su entrenamiento específico en tareas de caladeros del Golfo de Maine.
- Verificación documental con fuentes: en flujos de auditoría o revisión regulatoria, el modelo consulta el índice de sitios permitidos, recupera la página y cita literalmente el pasaje, lo que permite reconstruir la cadena de evidencia.
- Asistencia en silvicultura y gestión forestal: interpretación de inventarios, tablas de crecimiento y comparativas de especies a partir de documentos e imágenes, apoyándose en la calculadora exacta para operaciones numéricas.
- Atención a usuarios con incertidumbre calibrada: en entornos donde una respuesta errónea con seguridad es costosa, el modelo declara desconocimiento en lugar de alucinar, lo que reduce el riesgo de decisiones basadas en datos falsos.
- Investigación con recuperación aumentada: integración en pipelines RAG propios mediante el endpoint compatible con OpenAI, usando el kit de búsqueda como capa de herramientas de solo lectura.
- Despliegue local con privacidad: la cuantización GGUF Q4_K_M permite ejecutar el modelo con llama.cpp y `llama-server`, y la opción `--no-web-search` evita contactar fuentes externas para preguntas sensibles.
- Extracción de datos de gráficos y figuras: al estar entrenado con presentaciones condicionadas por imagen y gráficos renderizados de registros con fuente, puede extraer mediciones de figuras y contrastarlas con el texto.

## Benchmarks y rendimiento

La model card presenta una comparación interna de 48 casos de desarrollo emparejados, con el mismo prompt, evidencia, imagen y acceso a herramientas para cada modelo, evaluados por revisores de IA a ciegas contra los registros fuente y los recibos de replay. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la información disponible.

| Resultado | Generación 3 | SFT dirigido |
|---|---:|---:|
| Respuestas públicas completas | 37/48 | 39/48 |
| Respuestas confiadamente incorrectas | 5/48 | 1/48 |
| Rechazos innecesarios | 2/25 | 1/25 |
| Respuestas fundamentadas (grounded) | dato truncado en la información | dato truncado en la información |

Caveat: ningún humano adjudicó esta comparación final de 48 pares; la revisión humana separada informó el diseño del entrenamiento, no la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27.356.728.560 parámetros × 2 bytes), más overhead de activaciones, caché KV y procesador de imagen; en la práctica requiere GPU de 80 GB o reparto multi-GPU.
- VRAM estimada en GGUF Q4_K_M: del orden de 17-20 GB para pesos, más contexto y overhead; viable en GPU de 24 GB con contexto moderado.
- GPU recomendadas: H100 (usada para el export en BF16 con SDPA), A100 80 GB para BF16; RTX 4090 (24 GB) para cuantizaciones GGUF de 4 bits.
- Cabe en GPU de consumo: sí, con cuantización GGUF Q4_K_M en tarjetas de 24 GB; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (BF16), llama.cpp/`llama-server` con GGUF, y cualquier servidor con endpoint compatible con OpenAI `/v1/completions`. El kit de búsqueda se instala con `pip install jinja2` y se ejecuta con `python -m krummholz_search.chat`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Atlantic 27B v0.9 | 27.356.728.560 | no disponible | Apache 2.0 | Sí (imagen-texto) | Especializado en evidencia, incertidumbre y dominios de pesca/silvicultura |
| Qwen/Qwen3.8-27B (modelo base) | 27B (clase) | no disponible | no disponible en la información | no disponible | Base upstream sobre la que se construye Atlantic |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sin el kit de búsqueda configurado, el modelo solo responde aquello de lo que está seguro y declara desconocimiento en el resto; un chat plano sin herramientas reduce drásticamente su utilidad.
- La búsqueda web envía la pregunta exacta del usuario al servicio de búsqueda; para preguntas sensibles debe usarse `--no-web-search`.
- El modelo no elige qué se busca ni a qué sitios se conecta: el kit restringe las fuentes a la biblioteca, Wikipedia y el índice de sitios permitidos.
- Riesgo de alucinación: aunque el entrenamiento busca reducirlo (1/48 respuestas confiadamente incorrectas frente a 5/48 en la generación anterior), persiste, y la evaluación se hizo con revisores de IA sin adjudicación humana final.
- La comparación de rendimiento se basa en 48 casos internos, no en benchmarks públicos estandarizados; la evidencia externa es limitada.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe uniforme.
- Longitud de contexto no documentada en la información disponible; el ejemplo de despliegue usa 8192 tokens, lo que puede limitar casos con documentos muy largos.
- El repositorio distribuye pesos, no los registros fuente privados usados en entrenamiento; la reproducibilidad completa de la evaluación no es posible con lo publicado.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones del modelo base Qwen.
- El modo de razonamiento (etiquetas think) permanece activo; es necesario filtrar la salida pública tras la etiqueta de cierre de pensamiento para no exponer el razonamiento interno.

## Enlaces

- Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Página del modelo: https://krummholz.ai/llms/atlantic/
- Notas de release: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9/blob/main/RELEASE.md
- Código público: https://github.com/hayvenmjackson/krummholz-llms-alpha/tree/main/releases/atlantic-27b-v0.9
- Guía del kit de búsqueda: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9/blob/main/search/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
