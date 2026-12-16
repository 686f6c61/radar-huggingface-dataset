# dendriteholdings/Ingot-LVI-27B

## Resumen

Ingot-LVI-27B es un modelo de lenguaje de 26.895.998.464 parámetros (aproximadamente 27B) en formato GGUF, publicado por dendriteholdings como espejo público de la variante ganadora de la competición Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo maestro fijo y el validador corona la copia que más se aproxima a él. El modelo parte de Prism ML Ternary Bonsai 2 27B y es un finetune/cuantización del mismo, no un modelo entrenado desde cero.

Su relevancia radica en que demuestra una estrategia de compresión agresiva (cuantización ternaria, layout Q2) que mantiene una divergencia KL de 0,03446 frente al maestro BF16, con un rendimiento de decodificación de 137 tokens/s en una NVIDIA RTX PRO 6000 Blackwell y 56,4 tokens/s en un Mac Studio M3 Ultra con el fork de llama.cpp de Dendrite. Es un caso de estudio de cuantización competitiva y de despliegue local de modelos de ~27B en hardware de consumo o estaciones de trabajo.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información sobre licencia, idiomas ni benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Prism ML Ternary Bonsai 2 27B; la model card menciona atención lineal y rotación de Hadamard en el fork de llama.cpp) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con layout Q2 (archivo `Ingot-LVI-27B.gguf`, ~10 GB); el modelo base emplea cuantización ternaria (PQ2_0 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de referencias indirectas: menciona que el fork de llama.cpp de Dendrite aplica un parche Metal que fusiona la rotación de Hadamard y la actualización de estado de atención lineal "para esta familia de modelos", lo que sugiere que Ternary Bonsai 2 combina atención lineal con transformaciones Hadamard, un patrón habitual en modelos cuantizados de forma ternaria. No se especifican número de capas, dimensiones, cabezas de atención ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO).

El proceso de obtención de Ingot-LVI-27B es una cuantización competitiva: los mineros de la subred Ingot cuantizan el maestro fijo (Prism ML Ternary Bonsai 2 27B) y el validador evalúa la divergencia KL por token de respuesta frente al maestro BF16. La variante ganadora (uid 145, hotkey `5E73xaQNcGKbpzXhFuLmWdZk4MNDvJRhCUW3TMiqGYKRkAsC`) obtuvo KL 0,03446 frente a 0,03621 de la variante que venció. Los pesos son exactamente los subidos por el minero, byte a byte. Se entrenó además un drafter de decodificación especulativa DFlash 2 específico para esta familia (`dendriteholdings/Ingot-27B-DFlash2`), que acelera la decodificación aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo, a cambio de ~6 GB adicionales de VRAM.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno: no hay datos específicos, pero el formato GGUF y el servidor llama.cpp con `--jinja` habilitan plantillas de chat.
- Capacidad multimodal opcional: añadiendo el proyector de visión del modelo base (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `BF16`) se puede procesar imagen, aunque la model card advierte que el proyector se creó para el modelo genesis y la calidad con estos pesos no está probada.
- Decodificación especulativa mediante el drafter DFlash 2, con verificación por el modelo principal.
- Compatibilidad con `endpoints_compatible` (tag del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas o código en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo: con ~10 GB de GGUF Q2, el modelo cabe en GPUs de 16-24 GB y en Mac con memoria unificada, permitiendo inferencia privada sin conexión a servicios en la nube.
- Servidor de chat de baja latencia en una sola GPU: con 137 tokens/s de decodificación en RTX PRO 6000 Blackwell (96 GB) y 3.865 tokens/s de prompt, es adecuado para servir conversaciones interactivas a varios usuarios con `llama-server`.
- Aceleración con decodificación especulativa: añadiendo el drafter DFlash 2 (~6 GB extra) se obtiene ~1,8x de velocidad en modo greedy, útil en aplicaciones de chat en tiempo real donde la latencia percibida importa.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el compromiso entre tamaño de archivo (~10 GB para 27B), divergencia KL frente al maestro BF16 y velocidad de decodificación.
- Evaluación de la subred Ingot / Bittensor: el modelo es el campeón de una ronda concreta, por lo que es útil para comparar estrategias de cuantización de mineros y validar métricas KL.
- Prototipado multimodal experimental: cargando el proyector de visión del modelo base se pueden probar pipelines imagen-texto, asumiendo que la calidad no está garantizada.
- Inferencia en Apple Silicon: con el fork de Dendrite y el parche Metal se obtienen 56,4 tokens/s en Mac Studio M3 Ultra, adecuado para desarrollo y demos locales en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad publicada es la divergencia KL frente al maestro BF16:

| Metrica | Valor |
|---|---|
| KL (teacher ‖ model), evaluación ganadora | 0,03446 |
| KL de la variante que venció, misma evaluación | 0,03621 |

Rendimiento medido con `llama-bench` (batch 1, `tg128` y `pp512`, `-ngl 99 -fa 1`):

| Hardware | Archivo | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB, server edition) | `Ingot-LVI-27B.gguf` | 137 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB), fork PrismML stock | `Ingot-LVI-27B.gguf` | 44,5 | 432 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB), fork Dendrite con parche Metal | `Ingot-LVI-27B.gguf` | 56,4 | 432 |

La model card cita además 142 tokens/s para Bonsai 2 PQ2_0 en una RTX 5090 según PrismML, dato no medido por el autor para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10 GB para el GGUF Q2 (tamaño del repo 10,0 GB); ~16 GB adicionales si se carga el drafter DFlash 2 (~6 GB) y el proyector de visión.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para el rendimiento medido; RTX 5090 como referencia del modelo base (142 tok/s según PrismML); cualquier GPU con ≥12-16 GB de VRAM debería poder cargar el archivo Q2.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~12 GB de VRAM (p. ej. RTX 3060 12 GB, RTX 4070, RTX 4090); no se han publicado mediciones en esas tarjetas.
- Apple Silicon: Mac Studio M3 Ultra (512 GB) medido a 56,4 tok/s con el fork de Dendrite; se requiere el parche Metal para ese rendimiento.
- Opciones de despliegue: llama.cpp (fork de Dendrite en el commit `40e2018`; llama.cpp estándar no ejecuta el archivo), `llama-server` con `-ngl 99 -fa on --jinja`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; con DFlash 2 se espera ~1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LVI-27B | ~27B | no disponible | KL 0,03446 vs maestro BF16; 137 tok/s en RTX PRO 6000 | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Prism ML Ternary Bonsai 2 27B | ~27B | no disponible | 142 tok/s en RTX 5090 (PQ2_0, según PrismML) | no disponible | GGUF en Hugging Face, modelo base |
| Ingot-genesis-27B-Q2 | ~27B (mismo layout) | no disponible | no disponible | no disponible | GGUF en Hugging Face, mismo layout y tokenizer |
| Ingot-27B-DFlash2 | drafter (tamaño no disponible) | no disponible | acelera ~1,8x en greedy | no disponible | GGUF en Hugging Face, complemento |

No se dispone de datos de benchmarks estándar para comparar con modelos de la misma categoría fuera de la familia Bonsai/Ingot.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar al autor antes de usarlo en producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Requiere un fork específico de llama.cpp (Dendrite, commit `40e2018`); llama.cpp estándar no ejecuta el archivo, lo que complica el despliegue y la reproducibilidad.
- La cuantización Q2 puede degradar la calidad respecto al maestro BF16; la única métrica objetiva es la KL de 0,03446, sin benchmarks de tareas.
- El proyector de visión se creó para el modelo genesis y no se ha probado con estos pesos; la calidad multimodal es incierta.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de seguridad.
- Sesgos conocidos: no disponibles.
- El modelo es un campeón de una ronda concreta de una competición; su rendimiento puede variar frente a otras variantes y no hay garantía de mantenimiento.
- El drafter DFlash 2 añade ~6 GB de VRAM y su ganancia depende del modo de decodificación (mayor en greedy que con muestreo).

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LVI-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Modelo genesis (mismo layout y tokenizer): https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
