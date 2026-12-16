# lix543/LX-Bind-RGVG-58M

## Resumen

LX-Bind-RGVG-58M es un modelo de lenguaje en inglés de 58,2 millones de parámetros desarrollado por el usuario lix543 para la pista Strict-Small de BabyLM 2026. Se trata de un transformer de 12 bloques con arquitectura híbrida que combina predicción causal de siguiente token con predicción bidireccional enmascarada (MNTP), e incorpora mecanismos de "binding" de contexto que permiten copiar spans repetidos del propio input en el momento de la inferencia.

Su relevancia radica en que explora técnicas de inferencia sin parámetros adicionales (cabezas de copia V+G, comprobación de interferencias y tres readouts de scoring) sobre un modelo pequeño entrenado con datos limitados, un régimen de investigación habitual en el track BabyLM. Los resultados publicados en la model card muestran una media NLP de 54,99 puntos y una media global de 43,06 puntos en la evaluación oficial, con mejoras marginales respecto a un readout anterior sobre los mismos pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (causal + MNTP) con cabezas de binding |
| Parámetros totales | 58.218.504 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo consta de 12 bloques transformer de anchura 512 con 8 cabezas de atención, posiciones rotatorias (RoPE), normalización de query/key, capas feed-forward SwiGLU de anchura 1.536 y embeddings de entrada/salida atados con vocabulario de 32.768 tokens. Los bloques 4 y 8 añaden dos cabezas de binding de 64 dimensiones con compuerta: cada cabeza empareja contextos locales y lee un resumen aprendido de las cuatro posiciones que siguen a una clave emparejada; en modo causal, una query solo puede leer spans ya cerrados.

El entrenamiento combina predicción causal de siguiente token con MNTP bidireccional (Charpentier & Samuel, 2024) sobre datos del track Strict-Small de BabyLM. En inferencia se aplican mecanismos sin parámetros aprendidos: la cabeza V+G propone como candidato de copia el token que siguió a la ocurrencia previa más larga del contexto actual (mínimo tres tokens), con un veto que descarta candidatos sobrescritos y una compuerta de distancia; la comprobación `bind_interf` rechaza spans obsoletos comparando piezas tras eliminar puntuación final; y tres readouts conjuntos (`bind_wl2r`, `bind_forest`, `bind_pmi`) aplican enmascarado extendido de continuaciones de palabra, sesgo de atención basado en un grafo de frases y contraste global frente a intra-frase. Los parámetros de estos mecanismos (14 valores por longitud de match, de 3 a 16) se almacenan en `config.json`.

## Capacidades

- Generación de texto en inglés mediante modelado causal de lenguaje.
- Modelado enmascarado bidireccional (MNTP) para scoring y evaluación.
- Mecanismos de copia de spans repetidos del contexto durante la inferencia (cabeza V+G con veto y comprobación de interferencias).
- Readouts de scoring configurables: enmascarado extendido, sesgo de atención por grafo de frases y contraste global/intra-frase.
- Evaluación en tareas lingüísticas: BLiMP, BLiMP Supplement, EWoK, Entity Tracking, COMPS, GlobalPIQA y (Super)GLUE.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación en eficiencia de datos para adquisición del lenguaje: el modelo está diseñado para el track Strict-Small de BabyLM, por lo que sirve como línea base reproducible en experimentos de entrenamiento con presupuestos de datos reducidos.
- Evaluación de técnicas de inferencia sin parámetros: los readouts `bind_wl2r`, `bind_forest` y `bind_pmi` permiten comparar variantes de scoring sobre los mismos pesos, útil en estudios de ablación.
- Experimentos de copying y memoria de contexto: la cabeza V+G y la comprobación `bind_interf` son adecuadas para investigar cómo los modelos pequeños recuperan información repetida del input.
- Fine-tuning en tareas GLUE: la model card reporta un fine-tuning compartido en siete tareas de (Super)GLUE, por lo que el modelo puede usarse como base para clasificación de texto en inglés.
- Análisis de sesgos sintácticos y semánticos: los resultados en BLiMP y su suplemento permiten estudiar el conocimiento gramatical adquirido con datos limitados.
- Docencia y prototipado en PLN: al ser un modelo de 58M parámetros con licencia CC-BY-4.0, es viable para prácticas de laboratorio y experimentos académicos sin requisitos de hardware elevados.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntos porcentuales, scoring MNTP, FP32, temperatura 1, semilla 0 de fine-tuning GLUE). Ambas columnas usan los mismos pesos y difieren solo en los readouts de inferencia.

| Evaluación | Readout anterior | Este modelo (tres readouts conjuntos) |
|---|---:|---:|
| BLiMP | 73,49 | 73,36 |
| BLiMP Supplement | 62,26 | 64,49 |
| EWoK | 52,71 | 52,92 |
| Entity Tracking | 27,64 | 28,22 |
| COMPS | 54,62 | 56,22 |
| GlobalPIQA (media de dos splits en inglés) | 40,06 | 41,49 |
| (Super)GLUE (media de siete tareas) | 68,21 | 68,21 |
| Media NLP (media de siete filas) | 54,14 | 54,99 |
| Reading | 2,60 | 2,60 |
| AoA | 0,00 | 0,00 |
| Media global (nueve métricas) | 42,40 | 43,06 |

La fila de GLUE corresponde a un único fine-tuning compartido por ambas columnas, ya que los readouts de inferencia no afectan al clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 58,2M parámetros en FP32 los pesos ocupan aproximadamente 233 MB, y en FP16 unos 116 MB, pero no se han publicado mediciones oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño del modelo (58M parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: el modelo usa la librería `transformers` con código personalizado (`custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo pertenece al track Strict-Small de BabyLM 2026, pero no se proporcionan resultados de otros participantes ni de modelos de referencia para establecer una comparación directa.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no hay soporte multilingüe declarado.
- El tamaño reducido (58M parámetros) limita la capacidad de razonamiento complejo y de conocimiento factual.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con entradas largas.
- Los mecanismos de copia V+G y `bind_interf` dependen de tablas y parámetros almacenados en `config.json`; su comportamiento puede variar si se modifica la configuración.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales.
- El modelo requiere `custom_code` y `trust_remote_code` en transformers, lo que implica revisar el código antes de ejecutarlo en producción.
- Solo 107 descargas y 0 likes en el Hub; no hay evidencia de validación comunitaria extensa.
- Los resultados de benchmarks son modestos (media global de 43,06 puntos), adecuados para investigación pero no para aplicaciones de producción exigentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lix543/LX-Bind-RGVG-58M
- Paper referenciado (arXiv:2602.20092): https://arxiv.org/abs/2602.20092
- Referencia a Charpentier & Samuel (2024) sobre MNTP: no disponible como enlace directo en la información proporcionada.
- BabyLM: no se proporciona enlace en la información disponible.
