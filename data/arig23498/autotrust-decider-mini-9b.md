# ariG23498/AutoTrust-Decider-Mini-9B

## Resumen

AutoTrust-Decider-Mini-9B (publicado también como autotrust/JEV-9B) es un modelo de decisión con arquitectura híbrida de doble cabeza desarrollado por AutoTrust sobre el modelo base Qwen/Qwen3.5-9B. Su propósito no es la generación de texto libre, sino la producción de decisiones tipadas y calibradas: distribuciones de probabilidad sobre un espacio de acciones (noul), elecciones discretas (choice) y puntuaciones en escala 0-5 (score). Se distribuye como fine-tune con adaptadores LoRA sobre Qwen3.5-9B, con 7.936.782.872 parámetros reales en safetensors.

El modelo implementa la receta que el autor denomina "Blocks of Experts", combinando un modo System 1 (decisión rápida y calibrada, con la cabeza de decisión y el adaptador activos) y un modo System 2 (generación y razonamiento deliberativo usando la lm_head original de Qwen3.5-9B con el adaptador desactivado). Ambos modos comparten un único conjunto de pesos y se enrutan por petición en un mismo motor vLLM, lo que permite alternar entre juicio rápido y generación en el mismo despliegue.

Es relevante ahora porque demuestra que un modelo destilado de 9B puede aproximarse a un profesor cerrado (TypeSafe Jev 1.13) en divergencia KL (0,021) manteniendo capacidades de generación de código razonables (pass@1 de 0,707 en HumanEval por la ruta System 2). Además incorpora capacidades visuales para juicio de imágenes, uso de ordenador y control de brazo robótico, todo ello como decisiones System 1 de un solo paso forward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con doble cabeza: cabeza de decisión tipada (noul/choice/score) + lm_head base; adaptadores LoRA para el modo System 1 |
| Parametros totales | 7.936.782.872 |
| Parametros activos | no disponible (no es MoE; "Blocks of Experts" es una receta de enrutado, no una arquitectura MoE dispersa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo incluye safetensors; se menciona despliegue con vLLM) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se entrena mediante destilación de conocimiento desde un profesor cerrado denominado TypeSafe Jev 1.13, usando el corpus SargeDev/jev-distill-corpus-v3. La innovación central es la doble cabeza: una cabeza de decisión que emite tres tipos de salida (noul, una distribución de probabilidad sobre acciones; choice, una selección discreta; y score, un valor esperado en escala 0-5) y la lm_head original del modelo base para generación. El adaptador LoRA se activa para el modo System 1 y se desactiva para el modo System 2, de forma que la generación deliberativa se apoya en los pesos intactos de Qwen3.5-9B.

El entrenamiento incluye calibración explícita de probabilidades (se reporta ECE de 0,0007 tras aplicar temperatura con 15 bins) y una ruta multimodal para juicio visual: imagen o captura de pantalla como entrada, probabilidad por cada acción como salida en un único forward pass (unos 0,2 s por GPU). No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decisiones tipadas calibradas: emisión de distribuciones de probabilidad (noul), elecciones discretas (choice) y puntuaciones en escala 0-5 (score) en un solo paso forward.
- Generación de texto y razonamiento por la ruta System 2 con la lm_head base (adaptador desactivado).
- Generación de código: pass@1 de 0,707 en HumanEval (greedy, prompt estilo completion).
- Juicio visual: entrada de imágenes y capturas de pantalla, con probabilidad por acción; VL-RewardBench 74,3 %, AgentRewardBench AUROC 0,91, recomendación zero-shot de vídeo corto desde carátulas AUC 0,72.
- Uso de ordenador: selección del siguiente elemento clicable a partir de captura de pantalla (95 % de 60 tareas multi-paso completadas, 3-7 clics cada una, ~0,2 s por clic).
- Control de brazo robótico: juicio visual de posición relativa (izquierda/derecha, arriba/abajo) para pick-and-place en simulación MuJoCo (10 de 20 escenas completadas, ~165 ms por decisión).
- Multilingüe: limitado a inglés según la model card.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso agéntico más allá de los bucles de uso de ordenador descritos.

## Casos de uso

- Ranking y recomendación de contenidos: cada ranking se emite como una decisión System 1 calibrada en torno a medio segundo, como demuestra el demo GuruSearch con titulares de 6 fuentes de noticias ordenados por importancia.
- Re-ranking de resultados de búsqueda: el modelo reordena resultados de Google News, Bing News y Yahoo News por relevancia y puede acompañarlos de una respuesta breve con citas, comparando su orden con el de los motores originales.
- Automatización de uso de ordenador: dado un navegador headless con elementos clicables numerados, el modelo elige el siguiente clic (o declara la tarea completa) en tareas de compra, configuración y correo, con ~0,2 s por decisión y 95 % de éxito en 60 tareas multi-paso.
- Control robótico de pick-and-place: con una cámara cenital, System 1 responde en cada paso si el objetivo está a izquierda/derecha y arriba/abajo del gripper, reduciendo el paso a la mitad cuando la respuesta cambia; útil en simulación MuJoCo para tareas de agarre y transporte.
- Filtrado y moderación con probabilidades calibradas: la cabeza noul (AUROC 0,996, Brier 0,0015) permite umbralizar decisiones con probabilidades fiables, adecuado para pipelines donde se necesita una confianza numérica y no solo una etiqueta.
- Puntuación automática de calidad (reward modeling): la salida score en escala 0-5 (MAE 0,103 frente al profesor) sirve para evaluar respuestas, imágenes o resultados de agentes en pipelines de RLHF o evaluación automática.
- Asistente de código en producción por la ruta System 2: con pass@1 de 0,707 en HumanEval y despliegue en vLLM, puede integrarse en pipelines de CI/CD para generación y verificación de parches, alternando con decisiones System 1 en el mismo motor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| jev-distill-corpus-v3 · test_set_30k | KL media (target ‖ modelo), todas las filas | 0,021 |
| jev-distill-corpus-v3 · test_set_30k | noul AUROC | 0,996 |
| jev-distill-corpus-v3 · test_set_30k | noul Brier (frente a probabilidad objetivo) | 0,0015 |
| jev-distill-corpus-v3 · test_set_30k | score MAE (escala 0-5) | 0,103 |
| jev-distill-corpus-v3 · test_set_30k | ECE (15 bins, tras temperatura) | 0,0007 |
| jev-distill-corpus-v3 · test_set_30k | choice top-1 (todas las filas) | 0,898 |
| jev-distill-corpus-v3 · test_set_30k | choice top-1 (filas decisivas, gap top-2 ≥ 0,1) | 0,954 |
| HumanEval (test) | pass@1 (greedy, completion-style) | 0,707 |
| VL-RewardBench | precisión | 74,3 % |
| AgentRewardBench | AUROC | 0,91 |
| Recomendación zero-shot de vídeo corto (carátulas) | AUC | 0,72 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,94 mil millones de parámetros, en FP16 se requieren aproximadamente 16 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones a partir del recuento de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 o H100 para despliegue en producción con vLLM; RTX 4090 (24 GB) para FP16 en una sola tarjeta; GPUs consumer de 8-12 GB solo con cuantización agresiva.
- Cabe en GPU consumer: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización, aunque la model card solo documenta despliegue con vLLM y no detalla soporte GGUF/llama.cpp.
- Opciones de despliegue: vLLM (mencionado explícitamente, con un único motor para ambos modos); transformers; el repo incluye scripts de servicio (`vl/serve.sh`) para la ruta visual.
- Latencia y throughput: ~0,2 s por decisión visual en una GPU; ~165 ms por decisión en el bucle robótico; el autor afirma que una decisión individual tarda aproximadamente un tercio del tiempo de la API alojada del profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTrust-Decider-Mini-9B (JEV-9B) | 7,94 B | no disponible | Decision tipada System 1 + generacion System 2, vision | apache-2.0 | Hugging Face |
| autotrust/JEV-27B | no disponible | no disponible | Sucesor de la misma familia, mas cercano al profesor y mejor transferencia | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Generacion de texto generalista | no disponible | Hugging Face |
| TypeSafe Jev 1.13 (profesor) | no disponible | no disponible | Modelo cerrado de decision | cerrado | API alojada |

El modelo se posiciona como alternativa abierta y desplegable localmente al profesor cerrado TypeSafe Jev 1.13, con una KL de 0,021 frente a sus distribuciones. Frente a su modelo base Qwen3.5-9B, añade la cabeza de decisión calibrada y la ruta visual, a costa de un ajuste específico en inglés y de un enfoque de clasificación más que de generación general.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Sesgos: no se documentan análisis de sesgo; al ser destilado de un profesor cerrado, puede heredar sesgos de dicho profesor y del corpus de destilación.
- Alucinación: la ruta System 2 usa los pesos intactos de Qwen3.5-9B, por lo que conserva el riesgo de alucinación del modelo base en generación libre.
- Control robótico limitado: el autor indica explícitamente que pedirle elegir directamente entre 8 comandos motores no funcionó; es un juez visual rápido, no un controlador end-to-end. Los fallos de agarre se deben a desviaciones de 3-5 cm.
- Uso de ordenador dependiente de texto: con solo cajas numeradas (sin texto de elementos) el éxito cae al 37 %, frente al 95 % con texto; los fallos típicos omiten pasos y completan compras con carrito vacío.
- Benchmarks no verificados: todos los resultados del model-index están marcados como `verified: false`; provienen del autor y no de una evaluación independiente.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del corpus de destilación antes de producción.
- Madurez: el modelo tiene 70 descargas y 1 like en el momento de la consulta, con un sucesor (JEV-27B) ya publicado; para nuevos proyectos el autor recomienda el sucesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ariG23498/AutoTrust-Decider-Mini-9B
- Modelo en Hugging Face (ID alternativo del autor): https://huggingface.co/autotrust/JEV-9B
- Sucesor: https://huggingface.co/autotrust/JEV-27B
- Demo en vivo (GuruSearch): https://news.guru.so/ui
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de demos visuales: https://huggingface.co/autotrust/JEV-9B/tree/main/vl/demos
- Informes de evaluacion visual: https://huggingface.co/autotrust/JEV-9B/tree/main/reports/vl
