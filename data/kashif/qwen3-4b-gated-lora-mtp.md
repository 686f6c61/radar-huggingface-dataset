# kashif/Qwen3-4B-Gated-LoRA-MTP

## Resumen

Qwen3-4B-Gated-LoRA-MTP es un adaptador LoRA publicado por el usuario kashif sobre el modelo base Qwen/Qwen3-4B, orientado a decodificacion especulativa autoinducida mediante prediccion multi-token (MTP). No es un modelo nuevo: los pesos del modelo base permanecen congelados y el adaptador solo anade la capacidad de que el propio modelo genere borradores de sus siguientes tokens, que luego se verifican contra el modelo original. La tecnica sigue el articulo arXiv:2507.11851 ("Your LLM Knows the Future") y se entrena con la receta gated-LoRA MTP de NeMo AutoModel.

El mecanismo se apoya en ocho identificadores de vocabulario reservados (151700-151707) que actuan como tokens de mascara, uno por profundidad de borrador. La LoRA solo se activa en esas posiciones de mascara, de modo que la salida para tokens reales no cambia. Un pequeno MLP muestreador refina cada borrador usando el token predicho en la profundidad anterior, lo que produce continuaciones coherentes en lugar de conjeturas independientes.

El interes practico es que permite acelerar la inferencia de Qwen3-4B sin necesidad de un modelo borrador separado, a costa de un adaptador de 1,9 GB. Los resultados publicados son modestos: una longitud de aceptacion de 2,234 tokens de borrador por ronda en validacion con teacher forcing, y entre 21 y 29 por ciento del throughput del baseline cacheado normal en una comprobacion con H100. Es una pieza de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA y MLP muestreador para prediccion multi-token |
| Parametros totales | 4B en el modelo base; el adaptador LoRA (rango 16) y el MLP muestreador son adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 para el adaptador; el dataset de entrenamiento es CC BY-SA 3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B en bf16. La LoRA tiene rango 16, alpha 32 y se aplica sobre los modulos `*_proj`. Se reservan ocho tokens de mascara (151700-151707), uno por profundidad de borrador, lo que permite generar hasta nueve tokens por ronda (ocho borradores mas el token verificado). Un MLP muestreador refina cada borrador condicionado al token predicho en la profundidad anterior, de forma que la secuencia de borradores es coherente. Las ocho filas de embedding inicializadas se almacenan mediante `trainable_token_indices` de PEFT, de modo que una carga limpia con PEFT las restaura junto con los tensores LoRA. El tokenizador exportado conserva el vocabulario original de 151.936 entradas y nombra los slots de mascara.

El entrenamiento usa AdamW con learning rate 1e-4, una epoca sobre `databricks/databricks-dolly-15k` y checkpoints en los pasos 299, 599, 899 y 906 (final). Los pasos intermedios estan en las ramas `step-299`, `step-599` y `step-899`. La innovacion principal es que el modelo base no se modifica: los tokens reales siempre pasan por los pesos congelados, y el adaptador solo anade la capacidad de generar borradores. La verificacion se realiza contra el modelo original, por lo que la calidad de la salida final no depende de la calidad del borrador, solo la velocidad.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-4B.
- Borrador multi-token para decodificacion especulativa autoinducida (hasta ocho tokens de borrador por ronda).
- Refinamiento secuencial de borradores mediante MLP muestreador condicionado a la profundidad anterior.
- Carga via PEFT con restauracion exacta de las filas de embedding de mascara.
- Compatibilidad con el checkpointer de NeMo AutoModel (PR #4686).
- No se documentan capacidades de tool calling, agentes, vision ni audio en el adaptador; dependen del modelo base.
- Multilingue: solo se declara ingles en la model card.

## Casos de uso

- Aceleracion de inferencia de Qwen3-4B en entornos con GPU unica: el adaptador permite generar borradores sin desplegar un segundo modelo, reduciendo el consumo de VRAM frente a esquemas de decodificacion especulativa con modelo borrador separado.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de la receta gated-LoRA MTP de NeMo AutoModel y del articulo arXiv:2507.11851, con checkpoints intermedios para estudiar la evolucion de la longitud de aceptacion.
- Experimentos de prediccion multi-token: el diseno de tokens de mascara por profundidad y el MLP muestreador son un banco de pruebas para estudiar coherencia de borradores frente a conjeturas independientes.
- Prototipado de servidores de inferencia: util para medir el impacto real del borrador en el throughput de un decoder concreto, dado que el rendimiento depende tanto de la aceptacion como del bucle de verificacion.
- Fine-tuning sobre dominio propio: al ser un adaptador PEFT, se puede reentrenar sobre datos especificos para mejorar la tasa de aceptacion en un dominio concreto.
- Formacion y docencia: ejemplo didactico de como anadir capacidad de borrador a un modelo congelado sin alterar su salida para tokens reales.

## Benchmarks y rendimiento

| Metrica | Paso 299 | Paso 599 | Paso 899 | Paso 906 (final) |
|---|---:|---:|---:|---:|
| val_mtp_tau_sim (longitud de aceptacion, teacher forcing; 1,0 = sin mejora) | 2,017 | 2,116 | 2,237 | 2,234 |

Otras mediciones reportadas en la model card:

| Medicion | Resultado |
|---|---|
| Prototipo combinado draft-and-verify (dos prompts) | 1,20-1,31x |
| Comprobacion en H100 con forwards cacheados separados de borrador y verificacion (tres prompts) | 0,92 tokens de borrador extra aceptados por ronda |
| Throughput relativo al baseline cacheado normal (H100) | 21-29 por ciento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 1,9 GB en disco; en inferencia se suma al modelo base Qwen3-4B en bf16 (aproximadamente 8 GB de pesos) mas el MLP muestreador y las activaciones del bucle de verificacion.
- GPU recomendadas: H100 para las mediciones reportadas; A100 valida por memoria; el modelo base de 4B en bf16 cabe en GPUs consumer de 16-24 GB (RTX 4090, RTX 4080) si se prescinde de cuantizacion.
- Cabe en GPU consumer: si, el modelo base de 4B en bf16 cabe en 16 GB o mas; el adaptador anade overhead moderado.
- Opciones de despliegue: PEFT + transformers (flujo documentado), NeMo AutoModel para carga del checkpointer; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el bucle de borrador.
- Latencia y throughput: en H100, 21-29 por ciento del baseline cacheado normal segun la model card; el rendimiento depende del decoder y de la aceptacion del borrador. No se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kashif/Qwen3-4B-Gated-LoRA-MTP | 4B base + LoRA | no disponible | Borrador autoinducido (MTP) sobre Qwen3-4B | apache-2.0 | Hugging Face, 291 descargas |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Generacion estandar | apache-2.0 | Hugging Face |
| Esquemas de decodificacion especulativa con modelo borrador separado (p. ej. EAGLE, Medusa) | variable | no disponible | Borrador externo o cabezas adicionales | variable | variable |

La comparativa con alternativas de decodificacion especulativa es cualitativa: no se dispone de datos de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora la calidad del texto: los tokens reales pasan por los pesos congelados y la salida es identica a la del modelo base.
- Los resultados de throughput son modestos (21-29 por ciento del baseline en H100) y dependen del decoder y del bucle de verificacion; no debe asumirse una aceleracion universal.
- La longitud de aceptacion de 2,234 se mide con teacher forcing (`val_mtp_tau_sim`), no en inferencia real; la aceptacion efectiva en produccion puede ser menor.
- Solo se declara soporte de ingles.
- El sampler incluido en `gated_mtp_sampler` corresponde al sampler residual usado para entrenar el checkpoint step-906; la inferencia asistida por sampler requiere esa arquitectura y un bucle draft-and-verify, y el cargador opcional del ejemplo de PEFT espera un fichero de sampler separado.
- El modelo base se referencia con una revision concreta (`1cfa9a7208912126459214e8b04321603b3df60c`); cambios en esa revision pueden romper la compatibilidad del adaptador.
- El dataset de entrenamiento es CC BY-SA 3.0, con las obligaciones de atribucion y compartir-igual que ello implica para derivados del entrenamiento.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3-4B; no se documentan evaluaciones de sesgo en la informacion disponible.
- No se documenta soporte en motores de inferencia de produccion (vLLM, TGI, llama.cpp); el flujo validado es PEFT + transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kashif/Qwen3-4B-Gated-LoRA-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo de referencia: arXiv:2507.11851 ("Your LLM Knows the Future")
- NeMo AutoModel: https://github.com/NVIDIA-NeMo/Automodel
- PR de NeMo AutoModel #4686: https://github.com/NVIDIA-NeMo/Automodel/pull/4686
- Dataset de entrenamiento: databricks/databricks-dolly-15k
