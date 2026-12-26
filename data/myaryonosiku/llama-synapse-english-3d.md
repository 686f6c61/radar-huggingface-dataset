# myaRyonosiku/Llama-Synapse-English-3D

## Resumen

Llama-Synapse-English-3D es un prototipo de investigación desarrollado por el usuario myaRyonosiku que explora el enrutamiento dinámico de señales espaciales en una red neuronal recurrente (GRU) de pequeño tamaño para inglés. A pesar del nombre, no deriva de los checkpoints de Llama de Meta: la arquitectura y los pesos son independientes, y el nombre solo reconoce que el corpus de entrenamiento fue generado por Llama 3.1 70B Instruct a partir del dataset Everyday Conversations de Hugging Face.

El modelo codifica cada token BPE (a nivel de byte) en cuatro activaciones espaciales distribuidas en 100 sitios, con pesos de señal fijos, coeficientes de contracción y ángulos de enrutamiento entrenables. Las ramas propagan señales hasta cinco saltos y una proyección aprendida más dos capas GRU predicen los tokens del asistente. La versión general planar tiene 703.588 parámetros; la adaptada, 729.908, más un decodificador opcional condicionado por tema de 652.288 parámetros. Existen variantes "sólidas" (esfera, bola y cubo) que añaden 100 ángulos de elevación y marcos 3D por rama.

Es relevante como experimento de investigación en arquitecturas alternativas de enrutamiento dinámico, no como modelo de producción: el propio autor documenta una caída severa de precisión tras el ajuste conversacional (de 37,02 % a 11,15 % en precisión de siguiente token) y advierte que no se ha establecido ninguna ventaja geométrica ni equivalencia con modelos de 8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU con enrutamiento dinámico espacial (4 activaciones por token, 100 sitios, 100 ángulos de elevación en variantes sólidas); no es un transformer |
| Parámetros totales | 703.588 (planar general); 729.908 (planar adaptado); +652.288 opcionales del decodificador condicionado por tema |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (inferencia en CPU con pesos incluidos) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (el autor indica que no se especifica licencia para el modelo original ni el código) |
| Formato de pesos | no disponible (inferencia con Python personalizado, repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

Cada token BPE a nivel de byte se codifica en cuatro activaciones espaciales. En 100 sitios, los pesos de señal fijos y los coeficientes de contracción interactúan con ángulos de enrutamiento entrenables. Las ramas propagan hasta cinco saltos; una proyección aprendida y dos capas GRU predicen los tokens del asistente. La versión "sólida" añade 100 ángulos de elevación y cada rama lleva su propio marco 3D que gira horizontal y verticalmente. La bola y el cubo sólidos tienen igual volumen. Los modelos sólidos transfieren las representaciones planares mediante ángulos ajustados y una proyección regularizada; el modelo de superficie esférica se entrenó por separado.

El entrenamiento parte de ejemplos sintéticos generados por Llama 3.1 70B Instruct sobre el dataset HuggingFaceTB/everyday-conversations-llama3.1-2k (revisión 14f543216b9ba42b6b951dc5bd199460d193b162), con 2.160 diálogos de entrenamiento y 100 de validación. El modo neural clasifica la petición en 80 temas y genera una de dos respuestas aprendidas por tema. El autor no detalla el número de tokens, la composición del dataset más allá de la fuente citada, ni si hubo RLHF o DPO. La adaptación a diálogo corto redujo la precisión de siguiente token del modelo planar general de 37,02 % a 11,15 %.

## Capacidades

- Clasificación de la petición en 80 temas y generación de una de dos respuestas aprendidas por tema (modo neural).
- Generación de texto sin restricciones con decodificador lingüístico (modo raw), que según el autor a menudo pierde el tema.
- Conversación asistida por recuperación: puntúa ejemplos de entrenamiento y aplica reglas simples para hechos de sesión.
- Memoria de sesión local con comandos `/new` y `/quit`.
- Routing de señales con propagación de hasta cinco saltos entre ramas.
- Capacidades multilingües: no disponibles (solo inglés).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible.

## Casos de uso

- Investigación sobre enrutamiento dinámico: permite estudiar cómo ángulos entrenables y marcos 3D afectan a la propagación de señal en GRUs pequeñas, usando los scripts `volumes.py` y las trazas de señal incluidos.
- Prototipos de clasificación de intención: el modo neural clasifica peticiones en 80 temas y puede servir como banco de pruebas para clasificadores ligeros en CPU.
- Experimentos reproducibles en hardware modesto: el repositorio funciona offline en CPU con pesos incluidos, útil para docencia o reproducción de métricas en entornos sin GPU.
- Comparación de geometrías (plano, esfera, bola, cubo): el diseño de volúmenes iguales permite aislar el efecto de la geometría sobre la transferencia de representaciones.
- Evaluación educativa de arquitecturas no transformer: sirve para ilustrar diferencias entre GRU con routing y transformers en tareas de diálogo breve.
- Base para experimentos de decodificación condicionada por tema: el decodificador opcional de 652.288 parámetros puede reutilizarse en tareas de generación con tema fijado.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Paráfrasis escritas (80 ítems), coincidencia de tema, clasificador | 61 en planar, bola sólida y cubo sólido |
| Paráfrasis escritas (80 ítems), coincidencia de tema, con recuperación | 71 |
| Ítems de opción múltiple (103, derivados del test público), plano | 70 correctos |
| Ítems de opción múltiple (103), ángulos planares congelados | 68 correctos |
| Ítems de opción múltiple (103), superficie esférica | 61 correctos |
| Ítems de opción múltiple (103), interior de la bola | 72 correctos |
| Ítems de opción múltiple (103), interior del cubo | 67 correctos |
| Subconjunto común de 24 ítems, bola sólida general (ranking por verosimilitud) | 16 correctos |
| Subconjunto común de 24 ítems, Qwen3-8B Q4_K_M (prompt de letra) | 24 correctos |
| Precisión de siguiente token, planar general antes/después de adaptación | 37,02 % → 11,15 % |

El autor advierte que los ítems de opción múltiple usan tres distractores de longitud similar y el incremento de log-probabilidad media de la pregunta; se excluyeron los ítems cuya primera pregunta sustantiva aparecía en entrenamiento. Las comparaciones con Qwen3-8B usan métodos distintos y una sola semilla. No se ha establecido ventaja geométrica ni equivalencia con modelos de 8B.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo es un prototipo de CPU con pesos de menos de 1 millón de parámetros (sin contar el decodificador opcional).
- GPU recomendadas: no disponible; el autor orienta el diseño a ejecución en CPU.
- Cabe en cualquier GPU consumer (y en CPU sin GPU) por el tamaño reducido.
- Opciones de despliegue: inferencia con Python 3.13 personalizado (`chat.py`, `volumes.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Synapse-English-3D (bola sólida) | 729.908 + 652.288 opcionales | no disponible | 16/24 en subconjunto de opción múltiple | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B Q4_K_M | ~8B | no disponible | 24/24 en el mismo subconjunto, con prompting distinto | no disponible | ampliamente disponible |
| Arquitecturas GRU pequeñas de diálogo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones controladas con otros modelos de tamaño similar; la única referencia del autor es Qwen3-8B con un método de evaluación distinto y una sola semilla.

## Limitaciones y advertencias

- El propio autor declara que no se ha establecido ventaja geométrica ni equivalencia con modelos de 8B; las métricas provienen de un único desarrollo y semilla.
- Precisión de siguiente token baja (37,02 % antes de adaptación) y caída severa tras el ajuste conversacional (11,15 %); para el modelo general debe usarse `--base`.
- Las evaluaciones de paráfrasis y opción múltiple fueron autoradas en la misma sesión de desarrollo, lo que limita su valor como benchmark independiente.
- Riesgo alto de alucinación y pérdida de tema en modo raw.
- Solo inglés; no hay datos sobre contexto máximo ni comportamiento multilingüe.
- Licencia no especificada para el modelo y el código; el dataset de origen cita Apache-2.0 y los términos de Llama 3.1, por lo que el uso comercial presenta incertidumbre legal.
- Diseñado como prototipo de investigación en CPU, no como modelo de producción; no hay soporte documentado de servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Términos de Llama 3.1: https://www.llama.com/llama3_1/license/
