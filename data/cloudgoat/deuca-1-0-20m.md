# CloudGoat/Deuca-1.0-20M

## Resumen

Deuca-1.0-20M es un modelo de lenguaje experimental de 19,7 millones de parámetros desarrollado por CloudGoat, publicado bajo licencia MIT y entrenado exclusivamente en japonés. Se trata de una prueba de concepto de arquitectura híbrida que combina capas KDA (Kimi Delta Attention, una variante de Gated DeltaNet) con capas SWA (sliding window attention), bajo el marco conceptual que el autor denomina "swarm-as-GNN", donde cada individuo del enjambre actúa como un nodo de un grafo.

El modelo no está pensado para uso práctico como asistente conversacional: la propia model card lo describe como un experimento ("実験用であり実用言語モデルではない"). Su interés técnico reside en la arquitectura y en los resultados de las pruebas de recuperación de contexto a larga distancia (NIAH y extracción de contexto sintético), donde alcanza tasas de acierto cercanas al 100 % hasta 512 tokens de distancia, pese a que la generación libre todavía presenta repeticiones y no produce texto coherente.

Con 12 capas, dimensión de modelo d=320, tokenizador propio de 8k entradas ("kototok") y weight tying, el modelo ocupa unos 0,2 GB en el repositorio. Es relevante ahora como referencia de investigación sobre arquitecturas de estado recurrente híbridas y sobre currículos de entrenamiento basados en distancia de contexto, no como alternativa a modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: KDA (Gated DeltaNet) x3 + SWA x1, 12 capas, d=320 |
| Parametros totales | Aproximadamente 19,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas NIAH cubren hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en bf16, fichero .pt) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`torch.load(..., weights_only=True)`), no safetensors ni GGUF |
| Tokenizador | Propio ("kototok", 8k entradas), formato no compatible con transformers |
| Weight tying | Sí |
| QK-Norm | Sí |
| Activación | SwiGLU |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de atención lineal con estado recurrente (KDA, variante de Gated DeltaNet) y atención de ventana deslizante (SWA), en proporción 3:1 por cada bloque de 4 capas, con 12 capas totales y dimensión d=320. Incluye weight tying entre embeddings y cabeza de salida, QK-Norm y activación SwiGLU. El tokenizador es propio (8k entradas) y no sigue el formato estándar de transformers, por lo que no se puede cargar con `AutoModel` sin adaptación.

El entrenamiento se realizó en tres fases: preentrenamiento 100 % en japonés, seguido de SFT con un currículo basado en distancia (hasta el step 16100), y finalmente 3000 pasos de SFT con "context grounding" (anclaje en contexto) que producen los pesos representativos del step 19100. No se documenta el número de tokens de preentrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La innovación destacable es el currículo de distancia, que parece responsable de la mejora drástica en las pruebas de recuperación a larga distancia entre el step 16100 y el 19100.

## Capacidades

- Recuperación de información en contexto largo: NIAH con acierto 1.000/0.984/1.000/0.984 para distancias de 64/128/256/512 tokens.
- Extracción de contexto sintético (test A): acierto 1.000 en todas las distancias (32/128/256/512) y tasa de cambio de 1.000.
- Relleno de huecos en Wikipedia en japonés (test B): 87,50 % gold, 53,12 % wrongfact, 53,91 % no.
- Generación de texto libre: no funcional; dominada por repeticiones, sin contenido coherente (ni siquiera autopresentación o saludos).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo japonés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas de estado recurrente: el modelo sirve como banco de pruebas para comparar KDA y SWA en tareas de recuperación de contexto, dado que el autor publica código (`deuca1_bf16_kopt.py`) y tokenizador.
- Estudio de currículos de entrenamiento por distancia: permite reproducir el efecto del currículo de distancia sobre NIAH y extracción de contexto comparando los checkpoints step 16100 y step 19100.
- Pruebas de anclaje en contexto (context grounding): útil para medir cómo el SFT con contexto mejora el uso de información presente en la ventana frente a conocimiento paramétrico.
- Evaluación de tokenizadores propios en japonés: el tokenizador "kototok" de 8k entradas puede analizarse para estudiar eficiencia de tokenización en japonés con modelos pequeños.
- Experimentos de "swarm-as-GNN": el modelo se presenta como un individuo (Prometheus) de un enjambre que actúa como grafo; sirve para investigar coordinación entre modelos pequeños.
- Prototipado educativo de modelos de lenguaje: con 19,7 M de parámetros y 0,2 GB, es viable entrenar y depurar en una sola GPU consumer para fines docentes.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna tarea que requiera generación de texto coherente.

## Benchmarks y rendimiento

| Métrica | step 16100 (base) | step 19100 (representativo) |
|---|---|---|
| Test A: extracción de contexto d=32/128/256/512 (n=16/distancia) | 0.125 / 0 / 0 / 0 | 1.000 en todas las distancias (tasa de cambio 1.000) |
| Test B: Wikipedia relleno de huecos gold/wrongfact/no (n=128) | 43,75 / 28,91 / 29,69 % | 87,50 / 53,12 / 53,91 % (diferencia +34,38 pt) |
| NIAH d=64/128/256/512 | — | 1.000 / 0.984 / 1.000 / 0.984 |
| jp_eval_loss | 4,124675 | 4,166178 (no supera el umbral de 4,10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que el test A es una tarea sintética cercana al formato de entrenamiento y no debe interpretarse como capacidad general de comprensión de contexto.

## Requisitos de hardware

- VRAM para inferencia: menos de 0,5 GB en bf16 (19,7 M de parámetros, ~40 MB de pesos más activaciones); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en `.pt` y el tokenizador no es compatible con transformers; el despliegue requiere el código propio (`deuca1_bf16_kopt.py`).
- Latencia y throughput: no disponibles; por el tamaño, la inferencia sería de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Deuca-1.0-20M | ~19,7 M | No disponible (NIAH hasta 512) | MIT | `.pt` | Hugging Face |
| Modelos comparables de ~20 M en japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (modelos híbridos recurrentes de ~20 M entrenados en japonés) en la información proporcionada.

## Limitaciones y advertencias

- Generación libre no funcional: el texto generado está dominado por repeticiones y no produce contenido coherente; no es un modelo de chat ni de generación.
- El test A es una tarea sintética cercana al formato de entrenamiento; sus resultados no deben extrapolarse a comprensión general de contexto.
- La pérdida de evaluación en japonés (4,166) no supera el umbral de 4,10 fijado por el autor, lo que indica que el equilibrio entre recuperación de contexto y modelado del lenguaje no se ha logrado.
- Solo soporta japonés; no hay capacidades multilingües.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso.
- El tokenizador no es compatible con transformers y los pesos no están en safetensors ni GGUF, lo que complica la integración en pipelines estándar.
- Licencia MIT: permite uso comercial y modificación, pero el modelo es experimental y no apto para producción.
- No se documentan sesgos, composición del dataset ni número de tokens de entrenamiento, lo que impide evaluar riesgos de alucinación o sesgo de forma rigurosa.
- El modelo se enmarca en un experimento "swarm-as-GNN" con individuos denominados Prometheus; no hay documentación pública sobre el sistema completo.

## Enlaces

- Hugging Face: https://huggingface.co/CloudGoat/Deuca-1.0-20M
- Código del modelo: `deuca-1.0/deuca1_bf16_kopt.py` (incluido en el repositorio)
- Tokenizador: `deuca-1.0/tokenizer.json` (incluido en el repositorio)
- Pesos: `weights/deuca-1.0-20m_step19100.pt` (sha256 `078c3ddba427af316ef73e81f7fdcb24f75c8391dd1180583d150e2e4e192476`)
- Pesos de la versión inicial (byte-RGB, 10,9 M): `weights/deuca_unit5_japanese.pt`, `weights/deuca_unit4_recall.pt`, `weights/deuca_swarm.pt`
- Gráfica de benchmarks: `bench_step19100.png` (incluida en el repositorio)
