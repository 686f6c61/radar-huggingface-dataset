# Counfield/Diogenes-0.2-55M

## Resumen

Diogenes 0.2 · 55M es un modelo de lenguaje de 55 millones de parámetros desarrollado por Counfield que se aparta deliberadamente del paradigma habitual de los transformers decoder-only con tokenizador. Funciona a nivel de byte: su vocabulario son los 256 valores UTF-8 posibles, sin BPE ni subwords, y combina un núcleo transformer de atención por bandas con una memoria de contenido persistente leída por un módulo auxiliar de 858.436 parámetros. El modelo no se inicializa desde pesos preentrenados de terceros y se entrena desde cero.

La propuesta técnica central es que el modelo base no memorice hechos: mantiene una ventana de atención fija y acotada (puntúa las últimas 1.024 posiciones y atiende sobre unas 2.048 bytes por fila de 8.192), mientras que la información más antigua se recupera desde un almacén de memoria de contenido escrito durante el entrenamiento y reinyectado en tiempo de inferencia. El "reader" puntúa candidatos (repeticiones directas de contexto, cadenas de hasta 4 saltos, 10 anclas de pasaje y un slot NULL) y una compuerta aprendida elige por byte entre la distribución base y un candidato.

Esta versión es el checkpoint final tras supervised fine-tuning con 3.097 actualizaciones de chat sobre la base preentrenada de 380k pasos, usando Dolly y OASST1. Es relevante como experimento de arquitectura para modelos pequeños con memoria externa explícita y como caso de estudio de recuperación de hechos fuera de los pesos, con resultados notables en recall de un solo hecho (100% con reader activo, 0% sin él) a costa de un rendimiento de modelado de lenguaje modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Recurrent Loop Transformer (RLT) con núcleo feedback-off ("HoldCore"), atención por bandas y memoria de contenido con reader |
| Parámetros totales | 55.078.145 (base) + 858.436 (reader) = 55.936.581 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana base de 1.024 posiciones puntuadas sobre ~2.048 bytes de atención por fila de 8.192; alcance extendido mediante memoria de contenido |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (centrado en inglés según la model card) |
| Licencia | MIT |
| Formato de pesos | `latest.pt` + `config.json` en formato propio `mline`; no compatible con Transformers |
| Vocabulario | 256 (bytes UTF-8 crudos) |
| Anchura base / cabezas | 1536 / 8 |
| Anchura del reader | 128 |
| Canales de salto / anclas de pasaje | 4 / 10 |
| Separador de documentos | `\n\n<|doc|>\n\n` |
| Formato de chat | `User: ...\n\nAssistant: ...` + EOT (0x04) |
| Semilla | 401 |

## Arquitectura y entrenamiento

El modelo sigue el diseño Recurrent Loop Transformer, pero la recurrencia no se implementa mediante bucles de retroalimentación en el núcleo: el núcleo corre feedback-off con atención por bandas y un límite de memoria acotado, de modo que el coste de atención es lineal con la longitud. La recurrencia se materializa en la ruta de memoria: cada tercer paso de entrenamiento se escriben filas de memoria (4 × 8.192 bytes) en un almacén de contenido rodante que queda persistido dentro del checkpoint, y en inferencia ese almacén se reinyecta junto a la distribución propia del modelo base, de forma que la información anterior a la ventana fija sigue siendo alcanzable en cada posición puntuada. El reader, de 858.436 parámetros y anchura 128, adopta un enfoque candidate-first: puntúa candidatos de byte (repeticiones directas de contexto, cadenas de 4 saltos, 10 anclas de pasaje y un slot NULL de "sin respuesta") contra un resumen de los estados ocultos del modelo base, y una compuerta aprendida selecciona por byte entre la distribución base y un candidato.

El entrenamiento parte de cero, sin inicialización preentrenada y sin tokenizador, con un preentrenamiento de 380k pasos (checkpoint intermedio publicado como `Counfield/Diogenes-0.2-55M-260K-early`) seguido de SFT con 3.097 actualizaciones de chat sobre Dolly y OASST1. La receta de SFT indica 2 épocas, batch 16, replay 0.25, peso de EOT 10, learning rate 2e-4 para la base y 3e-4 para el reader, con AMP y semilla 401. La pérdida cubre únicamente los bytes del asistente y el EOT. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte con formato de chat `User:` / `Assistant:` y terminación por EOT (0x04).
- Recuperación de hechos fuera de la ventana de atención mediante la memoria de contenido: recall de un solo hecho del 100% en held-out con reader activo y 0% con el reader desactivado.
- Razonamiento multi-salto sobre la memoria: recall de cadenas de 3 saltos (0,875), 4 saltos (1,00) y 5 saltos (1,00), además de detección de cadenas rotas (1,00) y rechazo de entidades ausentes (1,00).
- Recall cruzado entre documentos: hacia delante (1,00), hacia atrás (0,9688) y en texto natural (0,9375).
- Manejo de documentos largos mediante separador explícito `\n\n<|doc|>\n\n` y almacén de memoria rodante.
- Soporte multilingüe: no disponible; el modelo está centrado en inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible más allá de las cadenas de recuperación descritas.
- Modo thinking, visión o audio: no disponible.
- Aritmética: débil a esta escala, según la propia model card.

## Casos de uso

- Recuperación de hechos en documentos largos: el modelo puede responder preguntas sobre información situada más allá de su ventana de 1.024 posiciones puntuadas gracias al almacén de memoria de contenido, lo que lo hace adecuado para experimentos de QA sobre corpus que exceden el contexto del núcleo.
- Investigación en arquitecturas con memoria externa: sirve como banco de pruebas reproducible (semilla 401, receta documentada) para estudiar la separación entre pesos y memoria y comparar el comportamiento con y sin reader.
- Prototipado de asistentes conversacionales de bajo coste: con 55M de parámetros y licencia MIT, puede desplegarse en entornos con recursos mínimos para generar respuestas de chat en inglés con temperatura ≈ 0,7 y top-p ≈ 0,9.
- Experimentos de razonamiento multi-salto sobre memoria: las cadenas de 3 a 5 saltos y la detección de cadenas rotas permiten evaluar mecanismos de recuperación encadenada en un modelo pequeño y controlado.
- Educación y divulgación: su diseño sin tokenizador y con vocabulario de bytes UTF-8 crudos lo convierte en un ejemplo didáctico de modelado a nivel de byte y de atención por bandas con coste lineal.
- Filtrado y detección de entidades ausentes: el rechazo de entidades ausentes (1,00) puede aprovecharse en tareas de verificación de si un dato aparece o no en la memoria disponible.
- Base para fine-tuning específico de dominio: al ser un checkpoint SFT final con licencia MIT y formato propio, puede adaptarse a tareas concretas siempre que se trabaje con la librería `mline`.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Modelado de lenguaje, bits/byte | 1,1492 |
| SFT val, bits/byte | 1,2567 |
| Turn completion (greedy, gen 400) | 0,72 |
| Tasa de repetición | 0,42 |
| Texto natural, bits/byte (memoria activa) | 1,3392 |
| Recall de un solo hecho, held-out | 1,00 |
| Recall de cadena, 3 saltos | 0,875 |
| Recall de cadena, 4 saltos | 1,00 |
| Recall de cadena, 5 saltos | 1,00 |
| Detección de cadena rota | 1,00 |
| Rechazo de entidad ausente | 1,00 |
| Recall cruzado, hacia delante | 1,00 |
| Recall cruzado, hacia atrás | 0,9688 |
| Recall cruzado, natural | 0,9375 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 55,9M de parámetros totales, los pesos en precisión completa ocupan del orden de 220 MB, y el repositorio completo (incluido el almacén de memoria persistido) pesa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: no es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI. Debe cargarse con `mline.cmem_sft.load_start` o mediante el panel `scripts/panel/server.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (transformers a nivel de byte con memoria de contenido) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El decodificado greedy entra en bucles; la model card recomienda temperatura ≈ 0,7, top-p ≈ 0,9 y penalización de repetición ≈ 1,1, con parada en EOT (0x04) o 900 bytes.
- Tasa de repetición de 0,42, elevada para uso en producción sin control de decodificado.
- Aritmética débil a esta escala.
- Centrado en inglés; no hay soporte multilingüe documentado.
- No usa tokenizador: es obligatorio alimentar bytes UTF-8 crudos y respetar el formato de chat y el separador de documentos.
- No es compatible con el ecosistema Transformers; requiere la librería `mline` y formato de pesos propio, lo que limita la integración con herramientas estándar.
- El recall de hechos depende del almacén de memoria persistido en el checkpoint; sin el reader, el recall cae al 0%, por lo que el comportamiento depende críticamente de esa ruta.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base no memoriza hechos por diseño, lo que puede aumentar la generación de contenido no respaldado cuando la memoria no contiene la respuesta.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero no se detallan restricciones adicionales ni garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Counfield/Diogenes-0.2-55M
- Checkpoint de preentrenamiento intermedio: https://huggingface.co/Counfield/Diogenes-0.2-55M-260K-early
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
