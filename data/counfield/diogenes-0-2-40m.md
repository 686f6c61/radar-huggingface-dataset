# Counfield/Diogenes-0.2-40M

## Resumen
Diogenes 0.2 es un modelo de lenguaje de 55 millones de parámetros desarrollado por Counfield que opera directamente sobre bytes UTF-8, sin tokenizador ni inicialización a partir de un modelo preentrenado. Su particularidad es que combina un transformer base de ventana fija con una memoria de contenido persistente y un pequeño lector de 858.436 parámetros que recupera información fuera de la ventana de atención. El modelo sigue el diseño Recurrent Loop Transformer (RLT), donde la recurrencia no se implementa con bucles de atención sino mediante un almacén de memoria que se escribe durante el entrenamiento y se reinyecta en tiempo de inferencia.

La propuesta es deliberadamente minimalista: el modelo base no memoriza hechos, sino que estos residen en la ruta de memoria. Según la model card, la precisión en recuerdo de un hecho aislado en datos retenidos es del 100% con el lector activado y del 0% con el lector desactivado, lo que ilustra que la información factual vive en la memoria y no en los pesos. Esta versión es el ajuste supervisado final, con 3.097 actualizaciones de chat sobre una base preentrenada de 380.000 pasos.

El interés actual radica en su enfoque poco convencional: un modelo pequeño, byte-level y con recuperación explícita, orientado a explorar alternativas a la memorización implícita en los pesos. No obstante, sus cifras de repetición (0,42) y su naturaleza experimental lo sitúan lejos de un uso en producción convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Recurrent Loop Transformer (RLT) con transformer base de ventana fija y memoria de contenido con lector |
| Parámetros totales | 55.078.145 (base) + 858.436 (lector) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atención de ~2.048 bytes; puntuación sobre los últimos 1.024 bytes por fila de 8.192 bytes |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `latest.pt` + `config.json`, formato propio `mline`; no compatible con Transformers |

## Arquitectura y entrenamiento
El núcleo es un transformer con atención en bandas ("HoldCore") que opera sin retroalimentación y con un límite de memoria acotado, de modo que el coste de atención es lineal con la longitud. La vocabulario son los 256 valores de byte UTF-8 en bruto, sin BPE ni subpalabras. Los documentos se separan con `\n\n<|doc|>\n\n` y los turnos de chat siguen el formato `User: ...\n\nAssistant: ...` más un byte EOT (0x04); la pérdida cubre únicamente los bytes del asistente y el EOT.

Cada tercer paso de entrenamiento se escriben filas de memoria (4 × 8.192 bytes) en un almacén de contenido rodante que queda persistido dentro del checkpoint. En inferencia, ese almacén proporciona alcance más allá de la ventana fija del modelo base. El lector, de 858.436 parámetros y anchura 128, puntúa candidatos a byte (repeticiones directas del contexto, cadenas de 4 saltos, 10 anclas de pasaje y una ranura NULL de "sin respuesta") contra un resumen de los estados ocultos del base, y una compuerta aprendida elige por byte entre la distribución del base o un candidato. El ajuste supervisado usó 2 épocas, batch 16, replay 0,25, peso de EOT 10, lr 2e-4 para el base y 3e-4 para el lector, con AMP y semilla 401. El preentrenamiento partió de cero, sin inicialización preentrenada.

## Capacidades
- Generación de texto y conversación de chat multi-turno en inglés.
- Recuperación de hechos a través de la memoria de contenido: recuerdo de un hecho aislado, cadenas de hasta 5 saltos y recuerdo cruzado (hacia delante, hacia atrás y en texto natural).
- Detección de cadenas rotas y rechazo de entidades ausentes.
- Procesamiento byte-level: acepta cualquier entrada UTF-8 sin tokenizador.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Capacidad aritmética débil a esta escala, según la propia model card.

## Casos de uso
- Investigación sobre recuperación explícita de memoria: el modelo sirve para estudiar cómo separar el almacenamiento factual de los pesos, comparando el rendimiento con el lector activado y desactivado en tareas de recuerdo.
- Experimentos de arquitecturas byte-level: al no usar tokenizador, permite probar pipelines que trabajan con bytes UTF-8 en bruto y analizar el impacto en el modelado del lenguaje.
- Prototipos de chat de bajo coste: con 55 millones de parámetros y licencia MIT, puede desplegarse en entornos con recursos mínimos para demostraciones de conversación en inglés.
- Evaluación de seguimiento de cadenas de hechos: sus canales de salto y anclas de pasaje permiten construir pruebas de razonamiento multi-salto sobre un almacén de memoria controlado.
- Docencia y divulgación: su diseño compacto y su formato de checkpoint propio facilitan explicar conceptos de atención, memoria y recuperación en cursos de aprendizaje automático.
- Pruebas de detección de alucinación controlada: la ranura NULL de "sin respuesta" y las métricas de rechazo de entidades ausentes permiten estudiar comportamientos de abstención.
- Base para experimentos de ajuste fino: al ser un modelo pequeño con receta de SFT documentada, sirve como punto de partida para investigar el ajuste de modelos byte-level.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Modelado de lenguaje, bits/byte | 1,1492 |
| Validación SFT, bits/byte | 1,2567 |
| Finalización de turno (greedy, generación 400) | 0,72 |
| Tasa de repetición | 0,42 |
| Texto natural, bits/byte (memoria activada) | 1,3392 |
| Recuerdo de un hecho aislado, datos retenidos | 1,00 |
| Recuerdo de cadena, 3 saltos | 0,875 |
| Recuerdo de cadena, 4 saltos | 1,00 |
| Recuerdo de cadena, 5 saltos | 1,00 |
| Detección de cadena rota | 1,00 |
| Rechazo de entidad ausente | 1,00 |
| Recuerdo cruzado, hacia delante | 1,00 |
| Recuerdo cruzado, hacia atrás | 0,9688 |
| Recuerdo cruzado, natural | 0,9375 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con 55 millones de parámetros en fp32 el peso ronda los 220 MB, y el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: el modelo no es compatible con Transformers, vLLM, llama.cpp ni Ollama; debe cargarse con `mline.cmem_sft.load_start` o mediante el panel `scripts/panel/server.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diogenes 0.2 55M | 55M + 858k lector | ~2.048 bytes de atención | Byte-level con memoria de contenido y lector | MIT | Hugging Face, formato propio `mline` |
| Modelos byte-level pequeños (p. ej. ByT5-small) | ~300M | variable | Byte-level con tokenizador implícito | Apache 2.0 | Transformers |
| Modelos de chat pequeños tipo TinyLlama | ~1.100M | 2.048 tokens | Transformer decoder con tokenizador BPE | Apache 2.0 | Transformers, GGUF |

La comparación con alternativas de la misma categoría es limitada: no se dispone de datos de benchmarks comparables en la información proporcionada, y el formato propietario de Diogenes dificulta una evaluación directa frente a modelos estándar.

## Limitaciones y advertencias
- Tasa de repetición elevada (0,42) y decodificación greedy que entra en bucles; se recomienda temperatura ≈ 0,7, top-p ≈ 0,9 y penalización de repetición ≈ 1,1.
- Aritmética débil a esta escala.
- Modelo centrado en inglés; no se documentan otros idiomas.
- Ventana de atención fija de ~2.048 bytes; la información más antigua solo es accesible a través de la memoria de contenido.
- No compatible con Transformers ni con herramientas estándar de despliegue; requiere la librería `mline`.
- Riesgo de alucinación inherente a un modelo de 55 millones de parámetros, aunque la ruta de memoria mitiga el recuerdo factual.
- Licencia MIT, que permite uso comercial, pero el modelo es experimental y no está validado para producción.
- Al operar sobre bytes en bruto, la entrada debe ser UTF-8 válida; no hay tokenizador que normalice el texto.

## Enlaces
- Hugging Face: https://huggingface.co/Counfield/Diogenes-0.2-40M
- Checkpoint de preentrenamiento: https://huggingface.co/Counfield/Diogenes-0.2-55M-260K-early
- Panel de servidor: `scripts/panel/server.py` (incluido en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
