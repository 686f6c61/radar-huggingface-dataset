# erdem-erdem/qwen3-0.6b-bitdistill-w1.58a8-mnli

## Resumen

Qwen3-0.6B-BitDistill-W1.58A8 (MNLI) es una conversión a pesos ternarios de 1,58 bits del modelo base Qwen/Qwen3-0.6B-Base, desarrollada por el usuario erdem-erdem y entrenada con la receta de destilación BitNet Distillation (BitDistill) descrita en el paper arXiv 2510.13998. El objetivo no es tanto ofrecer un modelo de propósito general, sino demostrar que es posible llevar un transformer de 0,6 mil millones de parámetros a un régimen de cuantización extrema (pesos en {-1, 0, +1}) con una pérdida de precisión controlada en una tarea concreta de inferencia de lenguaje natural, MNLI del benchmark GLUE.

La relevancia del artefacto es doble. Por un lado, valida empíricamente la receta de tres etapas de BitDistill (edición de arquitectura con SubLN, preentrenamiento continuado y destilación específica de tarea) sobre un modelo moderno de la familia Qwen3. Por otro, consigue un checkpoint de 421,8 MB frente a los 1.192,1 MB del padre en 16 bits, es decir, una reducción de 2,83 veces en el modelo completo y de 8 veces en las capas ternarias, manteniendo una precisión MNLI de 85,52 % (matched) y 85,56 % (mismatched).

Conviene subrayar que este checkpoint está especializado exclusivamente en MNLI y que su capacidad de generación de texto libre colapsa tras la etapa 3. No es un modelo de chat ni un generador de propósito general; es un artefacto de investigación para estudiar cuantización ternaria y destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), con capas lineales ternarias BitLinear y SubLN insertado antes de o_proj y down_proj |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B-Base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso seq len 512) |
| Tipos de cuantizacion | Ternaria W1.58 (pesos en {-1, 0, +1} con escala absmean por tensor) y activaciones INT8 per-token absmax; embeddings, LM head, RMSNorm, Q/K norm, SubLN y KV cache en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado a 2 bits (archivo q3-0p6b__b2__final.safetensors, 421.762.288 bytes); conversion a GGUF I2_S disponible via scripts del repo companion |
| Capas y dimensiones | 28 capas, hidden 1024, intermediate 3072, 16 cabezas Q / 8 KV, embeddings atados |
| Tamano en disco | 421,8 MB (frente a 1.192,1 MB del padre 16-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only denso de 28 capas, dimensión oculta 1024 y dimensión intermedia 3072, con 16 cabezas de consulta y 8 de clave/valor y embeddings atados. Sobre esa base se aplica la receta BitDistill en tres etapas. La etapa 1 modifica la arquitectura insertando SubLN (RMSNorm con inicialización de peso a 1) antes de las proyecciones o_proj y down_proj, y sustituye las siete proyecciones lineales de cada bloque (q, k, v, o, gate, up, down) por capas BitLinear con pesos ternarios per-tensor absmean y activaciones INT8 per-token absmax. Los embeddings atados, el LM head, las normas y la caché KV permanecen en 16 bits.

La etapa 2 consiste en un preentrenamiento continuado con 300 millones de tokens de HuggingFaceFW/fineweb-edu (sample-10BT, decontaminado), longitud de secuencia 512, batch global 64 y learning rate 2e-5. La etapa 3 realiza destilación sobre el conjunto completo de entrenamiento de MNLI (392.702 ejemplos, 2 épocas, 24.542 pasos, batch global 32, lr 2e-5) usando como profesor el modelo 16-bit P-SFT y una pérdida compuesta que combina entropía cruzada, destilación logit con temperatura 5 y una pérdida de atención (capa 27, 8 cabezas separadas, temperatura 5,0) con peso 1e5. La innovación técnica destacable es la verificación de paridad K1-vs-K2 en H100: el kernel ternario produce una diferencia máxima de logits de 0,0 en 4.096 posiciones, con identidad de pesos confirmada.

## Capacidades

- Clasificación de inferencia de lenguaje natural (NLI) en inglés sobre el esquema de tres etiquetas de MNLI: entailment, neutral y contradiction.
- Formulación de la tarea como predicción de token de etiqueta (" yes" / " maybe" / " no") sobre una plantilla de prompt fija con premisa e hipótesis.
- Inferencia con pesos ternarios empaquetados a 2 bits y activaciones INT8, apta para kernels BitNet.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modalidades adicionales.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking ni de etiquetas think.
- No es apta para generación de texto libre tras la etapa 3 (la perplejidad colapsa).

## Casos de uso

- Clasificación NLI en pipelines de investigación: el modelo se carga con el formato empaquetado y se usa para etiquetar pares premisa-hipótesis con las tres clases de MNLI, sirviendo como referencia reproducible de cuantización ternaria frente al profesor 16-bit.
- Estudio de destilación BitNet: investigadores que quieran replicar o comparar la receta BitDistill sobre Qwen3 pueden usar este checkpoint como artefacto de referencia junto al repositorio companion.
- Evaluación de kernels ternarios: el checkpoint permite validar la paridad entre implementaciones (K1 frente a K2) gracias a que la diferencia máxima de logits es 0,0 en 4.096 posiciones.
- Despliegue en entornos con memoria muy restringida: con 421,8 MB en disco y capas ternarias, el modelo cabe en dispositivos de borde o GPUs de gama baja para la tarea NLI, aunque la utilidad práctica queda acotada a esa tarea.
- Conversión a GGUF I2_S: mediante scripts/gguf/prepare_hf del repositorio companion se puede preparar el checkpoint para llama.cpp con cuantización I2_S, lo que facilita probar inferencia ternaria en CPU.
- Docencia y divulgación: sirve como ejemplo didáctico de cuantización extrema de pesos con pérdida de precisión medible (85,52 % frente a 88,03 % del control 16-bit).
- Comparación de estrategias de cuantización: junto a las variantes naive (B1, 76,79 %) y PTQ (32,11 % / 33,64 %), permite ilustrar el impacto de SubLN y de la destilación en la retención de precisión.

## Benchmarks y rendimiento

Resultados de evaluación en H100 remoto, semilla única 20261207, con enmarcado por token de etiqueta.

| Brazo | Descripcion | MNLI-m | MNLI-mm |
|---|---|---:|---:|
| P-SFT | Profesor 16-bit fine-tuned | 87,58 % | 87,86 % |
| E | Control 16-bit (mismo SubLN + 300M S2 + destilacion) | 88,03 % | 88,13 % |
| B2 (este modelo) | BitDistill W1.58A8 | 85,52 % | 85,56 % |
| B1 | BitNet-SFT naive W1.58A8 (sin SubLN, sin S2, sin destilacion) | 76,79 % | 77,30 % |
| PTQ-0(P-SFT) | PTQ absmean sin calibrar | 32,11 % | 32,17 % |
| PTQ-1(P-SFT) | PTQ calibrado con 1 escala por tensor | 33,64 % | 33,59 % |

Comprobación de capacidad general tras la etapa 2 (B2-s2, antes de MNLI):

| Metrica | Valor |
|---|---:|
| WikiText-2 PPL | 46,53 |
| C4 PPL | 45,03 |
| ARC-Easy | 45,96 % |
| PIQA | 61,75 % |
| HellaSwag | 34,52 % |
| WinoGrande | 50,67 % |
| LAMBADA | 26,06 % |
| MMLU | 22,93 % |

Tras la etapa 3 (B2-final, este checkpoint), la perplejidad de texto abierto colapsa: WT2 1,57e9 y C4 1,42e9, en línea con el colapso del control 16-bit E-final (WT2 2,06e6).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el formato empaquetado de 421,8 MB, más overhead de activaciones y caché KV; en la práctica cabe en GPUs integradas y de gama baja.
- GPU recomendadas: cualquier GPU con soporte de kernels ternarios o INT8; las pruebas de paridad se realizaron en H100, pero el tamaño permite RTX 4090, RTX 3060 o incluso inferencia en CPU.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, dado el tamaño del checkpoint.
- Opciones de despliegue: scripts del repositorio erdem-erdem/bitnet-distillation-experiments para carga y conversión; preparación a GGUF I2_S para llama.cpp; no se documenta soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MNLI-m / MNLI-mm | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este modelo (B2, W1.58A8) | 0,6 B | no disponible | 85,52 % / 85,56 % | apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base (padre, 16-bit) | 0,6 B | no disponible | no evaluado en MNLI en la informacion | apache-2.0 | Hugging Face |
| P-SFT (profesor 16-bit) | 0,6 B | no disponible | 87,58 % / 87,86 % | apache-2.0 | no publicado como checkpoint independiente |
| B1 (BitNet-SFT naive) | 0,6 B | no disponible | 76,79 % / 77,30 % | apache-2.0 | Hugging Face (misma familia) |

No se dispone de comparaciones con modelos ternarios de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en MNLI: no debe usarse como generador de texto ni como modelo de chat; la perplejidad colapsa tras la etapa 3.
- Entrenado con solo 300 millones de tokens en la etapa 2 (frente a los 10 mil millones del paper) y con una única semilla (20261207); los resultados reflejan esta ejecución concreta.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de predicciones erróneas fuera de la distribución de MNLI.
- Idiomas: únicamente inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Licencia Apache-2.0 heredada de Qwen3-0.6B-Base, lo que permite uso comercial del artefacto; el código companion es MIT. Verificar igualmente las condiciones del modelo base.
- El formato de pesos es propietario (safetensors empaquetado a 2 bits) y requiere los scripts del repositorio companion para su carga; no es directamente compatible con transformers estándar sin conversión.
- La plantilla de prompt está fijada y cualquier variación puede degradar la precisión.
- No se han publicado resultados de sesgos ni de robustez fuera de MNLI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erdem-erdem/qwen3-0.6b-bitdistill-w1.58a8-mnli
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio companion en GitHub: https://github.com/erdem-erdem/bitnet-distillation-experiments
- Paper BitNet Distillation: https://arxiv.org/abs/2510.13998v1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset GLUE (MNLI): https://huggingface.co/datasets/nyu-mll/glue
