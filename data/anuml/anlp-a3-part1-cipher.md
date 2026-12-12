# anuml/anlp-a3-part1-cipher

## Resumen

El modelo `anuml/anlp-a3-part1-cipher` es un conjunto de checkpoints publicados por el usuario `anuml` como parte de la asignación 3 de un curso de Procesamiento de Lenguaje Natural Avanzado (ANLP). No se trata de un modelo de propósito general, sino de un artefacto académico orientado a una tarea muy concreta: la desencriptación de texto cifrado, formulada como un problema de secuencia a secuencia con un modelo decoder-only de tipo prefix-LM que mapea caracteres cifrados a caracteres en claro.

El repositorio contiene cuatro variantes arquitectónicas distintas: un transformer decoder-only con RMSNorm, RoPE y GQA; un modelo Mamba (SSM); un híbrido; y un Gated DeltaNet. Todos comparten una tokenización a nivel de carácter con un alfabeto fijo de 86 tokens, lo que refleja que el dominio de trabajo es el texto cifrado carácter a carácter, no el lenguaje natural en sentido amplio. El tamaño de los modelos es muy reducido, entre 1,35 y 2,92 millones de parámetros.

Su relevancia es fundamentalmente didáctica y de investigación comparativa: permite contrastar el comportamiento de arquitecturas attention pura frente a alternativas SSM e híbridas en una tarea de manipulación simbólica de secuencias. No está pensado para uso en producción ni para aplicaciones de NLP general, y no se han publicado especificaciones de contexto, idiomas ni datos de entrenamiento más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, GQA), Mamba SSM, híbrido y Gated DeltaNet (cuatro checkpoints) |
| Parametros totales | 1.354.800 (gated_deltanet), 1.564.568 (hybrid), 1.774.336 (mamba), 2.916.096 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador a nivel de carácter con alfabeto de 86 tokens) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`, checkpoint con `config` y `model_state_dict`) |

## Arquitectura y entrenamiento

La model card describe cuatro formulaciones distintas bajo una misma tarea: un decoder-only prefix-LM que transforma entradas cifradas en caracteres en claro. El checkpoint `transformer` emplea un transformer decoder-only con RMSNorm, RoPE y atención con query grouping (GQA). El checkpoint `mamba` usa una arquitectura de espacio de estados (SSM). El checkpoint `hybrid` combina ambos paradigmas, y `gated_deltanet` implementa una variante de atención lineal con compuertas. La tokenización es a nivel de carácter sobre un alfabeto fijo de 86 símbolos, coherente con la naturaleza del cifrado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. Los checkpoints publicados corresponden a épocas concretas (época 1 para hybrid, mamba y gated_deltanet; época 2 para transformer), lo que sugiere un entrenamiento corto y de carácter experimental dentro del contexto de la asignatura.

## Capacidades

- Desencriptación de texto cifrado a nivel de carácter: el modelo está entrenado específicamente para mapear secuencias cifradas a su texto en claro correspondiente.
- Procesamiento de secuencias simbólicas: el tokenizador de 86 caracteres permite manejar alfabetos restringidos propios de esquemas de cifrado.
- Comparación arquitectónica: el repositorio ofrece cuatro variantes (transformer, Mamba, híbrido, Gated DeltaNet) para evaluar el mismo problema bajo distintos paradigmas.
- Generación autoregresiva (prefix-LM): la formulación decoder-only permite generar la salida carácter a carácter condicionada al prefijo cifrado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo opera sobre caracteres, no sobre lenguas identificadas.

## Casos de uso

- Práctica académica de desencriptación: usar los checkpoints como referencia para resolver ejercicios de criptoanálisis clásico donde el texto cifrado se representa carácter a carácter y se espera recuperar el mensaje original.
- Estudio comparativo de arquitecturas: emplear las cuatro variantes para medir cómo se comportan transformer, Mamba, híbrido y Gated DeltaNet en una tarea de mapeo simbólico con alfabeto reducido, comparando pérdida de validación y precisión por carácter.
- Investigación en atención lineal y SSM: el checkpoint `gated_deltanet` y el `mamba` sirven como base reproducible para experimentos sobre eficiencia y calidad en secuencias cortas de símbolos.
- Docencia en NLP: el repositorio incluye scripts de sincronización (`sync_models.py`, `sync_models.sh`) y un ejemplo de carga en Python, lo que facilita montar prácticas de laboratorio sobre carga de checkpoints y evaluación de modelos.
- Prototipado de pipelines de cifrado/descifrado simbólico: integrar el modelo como componente de un sistema de prueba que transforme cadenas cifradas en texto legible dentro de un entorno controlado y de dominio restringido.
- Reproducción de resultados de la asignación: descargar los checkpoints de la época indicada y reproducir las métricas de validación publicadas (Char Acc, Word Acc, F1, Levenshtein) para verificar el comportamiento reportado.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card:

| Modelo | Época | Val loss | Char acc | Word acc | F1 | Levenshtein | Parámetros |
|---|---|---|---|---|---|---|---|
| hybrid | 1 | 1,2204 | 0,4042 | 0,3677 | 0,6137 | 769,86 | 1.564.568 |
| transformer | 2 | 1,3912 | 0,1109 | 0,0087 | 0,4814 | 242,00 | 2.916.096 |
| mamba | 1 | 1,1309 | 0,2984 | 0,2306 | 0,5411 | 779,96 | 1.774.336 |
| gated_deltanet | 1 | 1,1739 | 0,3165 | 0,2676 | 0,5683 | 772,09 | 1.354.800 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para cualquiera de las variantes, dado que el mayor checkpoint ronda los 2,9 millones de parámetros (unos 12 MB en FP32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3060 o incluso CPU son adecuadas.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y la clase `DecoderOnlyTransformer` incluida en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera inferencia prácticamente instantánea en CPU y GPU, pero no se han publicado medidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (desencriptación carácter a carácter con arquitecturas SSM/híbridas de escala reducida) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de ámbito académico: diseñado para una asignatura concreta, sin garantías de robustez, generalización ni mantenimiento.
- Dominio extremadamente restringido: opera sobre un alfabeto fijo de 86 caracteres y una tarea de desencriptación; no es un modelo de lenguaje general.
- Sin información sobre datos de entrenamiento, sesgos, idiomas ni contexto máximo, lo que impide evaluar riesgos de alucinación o sesgo de forma fundamentada.
- El checkpoint `transformer` muestra una precisión por palabra muy baja (0,0087) pese a su mayor número de parámetros, lo que sugiere inestabilidad o entrenamiento insuficiente en esa variante.
- Riesgo de sobreajuste al esquema de cifrado del conjunto de entrenamiento: no hay evidencia de que funcione con cifrados distintos a los vistos.
- Licencia MIT: permite uso comercial y modificación, pero al ser un artefacto de curso no se recomienda su uso en producción sin validación adicional.
- No se documenta tokenizador publicado por separado ni instrucciones de inferencia completas más allá del ejemplo de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anuml/anlp-a3-part1-cipher
- Script de sincronización referenciado en la model card: `scripts/sync_models.py` y `scripts/sync_models.sh` (incluidos en el repositorio del autor, no se proporciona URL directa)
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos asociados.
