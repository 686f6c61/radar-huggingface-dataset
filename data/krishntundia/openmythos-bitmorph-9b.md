# KrishnTundia/OpenMythos-BitMorph-9B

## Resumen

OpenMythos-BitMorph-9B es un adaptador PEFT (LoRA) publicado por KrishnTundia sobre el modelo base Qwen/Qwen3.5-9B, que implementa una adaptación del paradigma Adaptive Recurrent Transformer (ART) mediante una técnica denominada Progressive-Stack LayerSkip. El adaptador añade 43,2 millones de parámetros entrenables (un 0,48 % de los pesos del modelo base) con rango r=16 y alpha=32, y permite ejecutar el modelo en distintos modos de profundidad: salidas tempranas en las capas 4, 8, 16 y 24, el modelo base completo de 32 capas, y decodificación especulativa auto-generada donde una salida temprana actúa como borrador y el modelo completo como verificador.

El objetivo declarado es reducir el coste de inferencia y memoria sin sacrificar calidad, combinando compartición recursiva de parámetros, atención con caché eliminada (EV-Cache), tiempo de cómputo adaptativo por token, destilación on-policy desde las trazas del modelo base y decodificación especulativa sin memoria adicional. El repositorio ocupa 4,2 GB y se distribuye bajo licencia Apache 2.0. El modelo está orientado a generación de texto en inglés y su relevancia actual radica en que propone una vía de eficiencia (profundidad elástica y especulación sin VRAM extra) aplicable sobre un backbone ya existente en lugar de entrenar un modelo nuevo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-9B (transformer de 32 capas) con mecanismos ART: layer skip, early exit y decodificación especulativa |
| Parametros totales | 9B en el modelo base; 43,2 M de parámetros entrenables en el adaptador (0,48 % del base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización low-bit y transformada de Hadamard mencionadas en las etiquetas; niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (repositorio de 4,2 GB, librería peft); formatos de exportación no disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 32 capas, y sobre él aplica un adaptador LoRA (r=16, alpha=32) que habilita ejecución con profundidad variable. Según la model card, la adaptación sigue los principios del Adaptive Recurrent Transformer: un núcleo recurrente con pesos compartidos (Prelude–Loop–Coda), proyección de consulta estática calculada una sola vez, estabilización residual con gating inicializado en gamma_0 = -2,197 (sigma ≈ 0,10) y una etapa Coda con RMSNorm. La atención incorpora un esquema EV-Cache que elimina las matrices de valores (W_V ≡ 0), con una reducción declarada del 50-65 % en la caché KV y en el ancho de banda de memoria.

El entrenamiento del adaptador incluye una etapa de destilación on-policy desde las trazas de razonamiento nativas del modelo base de 32 capas, que según la card reduce la pérdida de entropía cruzada de la salida en la capa 24 de 2,52 a 1,64. También se menciona un mecanismo de tiempo de cómputo adaptativo (ACT) con parada dinámica por token que permite saltar entre el 30 % y el 40 % de los pasos recurrentes, y una interceptación de doble flujo con aborto por entropía en tau = 0,05 orientada a reducir alucinaciones en modelos de menos de 100 M de parámetros. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Ejecución con profundidad elástica: salidas tempranas en 4, 8, 16 y 24 capas, y modelo completo en 32 capas.
- Decodificación especulativa auto-generada: una salida temprana (4L u 8L) actúa como borrador y el modelo base de 32 capas como verificador, declarada sin pérdida de calidad y con 0 B de VRAM adicional.
- Tiempo de cómputo adaptativo por token (ACT) con parada dinámica.
- Mecanismo de interceptación de doble flujo con aborto por entropía y fallback determinista a herramientas o SearXNG (según la card).
- Capacidades de razonamiento y código heredadas del modelo base Qwen/Qwen3.5-9B, aunque no se documentan de forma específica para el adaptador.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de baja latencia en producción: usar la salida temprana de 4 capas (39,63 tok/s, 3,90× respecto al modelo completo) para tareas simples como clasificación, extracción o respuestas cortas, reservando el modelo de 32 capas para consultas complejas.
- Decodificación especulativa sin coste de memoria: emplear la salida de 8 capas como borrador (K=5) y el modelo base como verificador para acelerar entre 1,8× y 2,4× la generación autoregresiva en GPUs con VRAM limitada.
- Servicio conversacional con presupuesto de cómputo variable: aprovechar el tiempo de cómputo adaptativo por token para reducir entre un 30 % y un 40 % los pasos recurrentes en turnos sencillos de una conversación multi-turno.
- Despliegue en hardware modesto: la compartición recursiva de parámetros y la reducción de la caché KV (50-65 %) permiten servir el modelo con menor huella de memoria que el backbone completo, útil en entornos con GPUs de gama media.
- Investigación en eficiencia de transformers: el adaptador sirve como banco de pruebas reproducible para estudiar layer skip, early exit y destilación on-policy sobre un backbone de 9B con licencia Apache 2.0.
- Evaluación de robustez frente a alucinaciones: el mecanismo de aborto por entropía (tau = 0,05) con fallback a herramientas permite construir pipelines que derivan consultas dudosas a búsqueda externa (SearXNG) en lugar de responder.
- Prototipado de agentes con verificación: combinar la salida temprana como generador rápido de candidatos y el modelo completo como verificador encaja en bucles de razonamiento multi-paso donde se necesita validar cada paso.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento de inferencia y de pérdida de destilación, pero no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Configuración | Capas activas | Throughput (tok/s) | Aceleración vs. 32L | VRAM adicional |
|---|---|---|---|---|
| Exit 4L | 4 | 39,63 | 3,90× | 0 B |
| Exit 8L | 8 | 31,50 | 3,10× | 0 B |
| Exit 16L | 16 | 18,78 | 1,85× | 0 B |
| Exit 24L | 24 | 13,56 | 1,34× | 0 B |
| Full Base 32L | 32 | 10,15 | 1,00× | 0 B |

Métrica adicional declarada: la pérdida de entropía cruzada de la salida en 24L pasa de 2,52 a 1,64 tras la destilación on-policy. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,2 GB y el modelo base es de 9B, por lo que en precisión completa se requerirían del orden de 18 GB y en cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no confirmada en la card).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del backbone (9B) sería viable en GPUs de 24 GB en cuantización, pero la card no lo especifica.
- Opciones de despliegue: la librería declarada es PEFT (adaptador LoRA sobre el modelo base); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,15 tok/s en modo completo (32L) y hasta 39,63 tok/s en modo 4L según la tabla de la card; la decodificación especulativa declara una aceleración de 1,8× a 2,4× sin VRAM adicional. Las condiciones de medición (GPU, cuantización, batch) no se especifican.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de eficiencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMythos-BitMorph-9B | 9B base + 43,2 M adaptador | No disponible | Layer skip, early exit, especulación sin VRAM extra | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo base completo de 32 capas | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros adaptadores de eficiencia o modelos de 9B con benchmarks objetivos.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (24 de noviembre de 2026), por lo que no existe validación externa ni evidencia de uso en producción.
- Las métricas de throughput y aceleración provienen únicamente de la model card del autor, sin condiciones de medición detalladas (GPU, cuantización, batch, longitud de secuencia).
- El modelo está orientado exclusivamente al inglés; no se declara soporte multilingüe.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- La cuantización low-bit y la transformada de Hadamard se mencionan en las etiquetas, pero no se especifican los niveles ni la compatibilidad con herramientas estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El mecanismo de aborto por entropía y el fallback a SearXNG se describen en la card sin detalles de implementación ni código asociado en la información disponible.
- Riesgo de alucinación: la propia card reconoce el problema en modelos de menos de 100 M y propone mitigaciones, pero no aporta evaluaciones cuantitativas de tasa de alucinación.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/KrishnTundia/OpenMythos-BitMorph-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
