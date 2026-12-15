# jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov

## Resumen

Bielik-11B-v3.2-Instruct-int8-decision-ov es una conversión no oficial a OpenVINO IR del modelo speakleash/Bielik-11B-v3.2-Instruct, un transformer de 11.000 millones de parámetros orientado a generación de texto y conversación en polaco e inglés. La conversión, publicada por el usuario jermalk, aplica compresión de pesos INT8 por canal con NNCF y una modificación de grafo que recoge la entrada de `lm_head` únicamente en la última posición, de modo que el modelo devuelve logits con forma `[batch, 1, 32128]` en lugar de `[batch, seq, 32128]`.

El propósito de esta variante no es el chat generalista, sino las decisiones tipadas de Bielik v3.2: elección entre opciones, sí/no, puntuaciones y etiquetas, resueltas convirtiendo las log-probabilidades del siguiente token en una distribución de probabilidad mediante `softmax(log p / T)` con temperaturas calibradas por tipo (choice 4,654; yes/no 7,430; score 5,927; labels 4,606). Al evitar el cálculo y la copia de logits de secuencia completa, reduce el coste de servidores de decisión que solo necesitan la distribución del siguiente token al final del prompt.

Es relevante porque permite ejecutar el modelo en hardware Intel (CPU y GPU Arc) sin PyTorch, con un peso de repositorio de 11,2 GB, y porque el autor publica mediciones propias que comparan las decisiones calibradas frente al checkpoint bf16 original. La conversión no está afiliada ni respaldada por SpeakLeash ni por ACK Cyfronet AGH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Bielik v3.2, base speakleash/Bielik-11B-v3.2-Instruct) |
| Parametros totales | 11B (aproximadamente 11.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weight-only, por canal, con NNCF; se menciona una variante INT4 del mismo grafo pero no se publica para decisiones |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (con tokenizador HF en el repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 11.000 millones de parámetros de la familia Bielik v3.2 de SpeakLeash. Esta ficha describe una conversión, no un entrenamiento nuevo: los pesos son idénticos a los del repositorio hermano de generación de texto (`jermalk/Bielik-11B-v3.2-Instruct-int8-ov`), y la única diferencia es una edición de grafo que recoge la entrada de `lm_head` en el último token. No hubo re-cuantización ni fine-tuning.

La cuantización aplicada es weight-only INT8 con compresión por canal mediante NNCF. La innovación funcional de Bielik v3.2 que esta conversión habilita son las decisiones tipadas: el modelo responde a una pregunta estructurada y un frontend transforma las log-probabilidades del siguiente token sobre las respuestas permitidas en una distribución de probabilidad, con temperaturas ajustadas por tipo sobre bf16 con vLLM, `read_twice` y un prefijo vacío de etiquetas think. El autor indica que la compilación debe hacerse con `DYNAMIC_QUANTIZATION_GROUP_SIZE=0`, ya que la cuantización dinámica de activaciones por defecto de OpenVINO desplaza las probabilidades de forma medible.

## Capacidades

- Generación de texto y conversación en polaco e inglés (la generación de chat se recomienda hacerla con el repositorio hermano, no con esta variante).
- Decisiones tipadas: elección entre opciones (`choice`), sí/no (`noul`), puntuación (`score`) y etiquetas (`labels`, implementado como una lectura sí/no por etiqueta).
- Clasificación por probabilidad del siguiente token y puntuación de un solo token.
- Formato de prompt compatible con el motor de referencia bielik-one: el autor verificó que los identificadores de token del prompt y de la respuesta coinciden en las 84 preguntas de test de respuesta única, con ambos ajustes de `read_twice`.
- Ejecución en OpenVINO sin PyTorch, en CPU y GPU (probado en Arc Pro B70).
- No soporta tareas que requieran logits en todas las posiciones (perplejidad, por ejemplo).

## Casos de uso

- Clasificación de incidencias logísticas: el ejemplo del autor muestra una decisión `choice` entre "late" y "on_time" con probabilidades [0,976, 0,024] para un paquete con retraso, y una decisión `noul` con P(no)=0,037 y P(yes)=0,963 para un cartón mojado. Es adecuado porque el modelo devuelve directamente la distribución calibrada sobre las respuestas permitidas.
- Enrutado de tickets de soporte: usar `labels` para asignar una categoría a cada mensaje ejecutando una lectura sí/no por etiqueta; el coste por etiqueta es una pasada con logits de una sola posición.
- Puntuación de riesgo o calidad: el tipo `score` devuelve un nivel esperado (el ejemplo del autor da 1,95 para "dos días de retraso"), útil para priorizar colas o evaluar severidad.
- Validación de formularios y extracción con respuesta cerrada: preguntas de sí/no sobre campos obligatorios o coherencia de datos, aprovechando que el modelo solo calcula la fila de logits del último token.
- Servidores de decisión de baja latencia en hardware Intel: al no calcular `seq x vocab` logits, el coste de copia y memoria se reduce; encaja en despliegues con CPU o GPU Arc donde no hay CUDA.
- Evaluación comparativa de cuantización: el repositorio sirve para medir la deriva de probabilidades calibradas entre INT8 y bf16 en un conjunto propio de preguntas en polaco e inglés.
- Moderación o filtrado binario: decisiones sí/no sobre contenido permitido, con la ventaja de que la probabilidad calibrada permite fijar umbrales ajustables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de fidelidad de la cuantización frente al checkpoint bf16 upstream (PyTorch XPU) sobre 48 preguntas en polaco e inglés (21 sí/no, 13 choice, 8 score, 6 labels; 13 estados, con ítems ambiguos), con `read_twice` activado y desactivado: 96 ejecuciones de pregunta, 132 prompts únicos de 96 a 460 tokens. El propio autor advierte que son cifras de cordura, no benchmarks, y que bf16 es la referencia, no la verdad humana.

| Metrica | Resultado INT8 decision IR vs bf16 |
|---|---|
| Decisiones idénticas | choice 26/26, yes/no 42/42, score 16/16, labels 12/12 |
| Diferencia máxima de probabilidad calibrada | 0,014 (choice), 0,013 (yes/no), 0,012 (score), 0,058 (labels) |
| Diferencia de nivel esperado (score) | 0,008 de media, 0,020 máximo |
| Diferencia de log-probabilidad cruda del token de respuesta | 0,28 nats de media, p95 0,70, máximo 1,20 |

## Requisitos de hardware

- Tamaño del repositorio: 11,2 GB (pesos INT8 en OpenVINO IR más ficheros del tokenizador).
- VRAM estimada: no disponible de forma explícita; con pesos INT8 de aproximadamente 11 GB, se necesita al menos esa cifra más overhead de activaciones y KV cache.
- GPU recomendadas: el autor probó en Intel Arc Pro B70; no hay datos para A100, H100 ni RTX 4090, ya que el formato es OpenVINO IR y no CUDA.
- Cabe en GPU de consumo con suficiente VRAM para 11 GB de pesos más overhead; no se especifican modelos concretos.
- Opciones de despliegue: OpenVINO (>=2026.2) con `decision_example.py` incluido en el repositorio; OpenVINO GenAI para generación (probado en CPU con la variante INT4 del mismo grafo); el servidor RustedVINO no soporta todavía el formato nativo de decisión v3.2 (no tiene tipo `labels`, ni `read_twice`, ni ajuste de temperatura).
- Latencia y throughput: no disponibles. El autor advierte que la CPU es lenta para 11B y que, en máquinas con GPU integrada y discreta, el nombre `GPU` selecciona la integrada; hay que usar `GPU.1` para la discreta.
- Ajustes obligatorios: compilar con `DYNAMIC_QUANTIZATION_GROUP_SIZE=0`; mantener la precisión por defecto f16 (con `INFERENCE_PRECISION_HINT=f32` se observaron logits NaN en 4 de 132 lecturas en Arc GPU, sin investigar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov | 11B | no disponible | OpenVINO IR, logits solo en ultima posicion | Apache-2.0 | Conversion comunitaria para decisiones tipadas |
| jermalk/Bielik-11B-v3.2-Instruct-int8-ov | 11B | no disponible | OpenVINO IR, logits de secuencia completa | Apache-2.0 | Repositorio hermano recomendado para chat y generacion |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | no disponible | safetensors (bf16) | Apache-2.0 | Modelo upstream; referencia de calibracion y calidad |

## Limitaciones y advertencias

- No sirve para perplejidad ni para tareas que necesiten logits en todas las posiciones: solo devuelve la fila del último token.
- No es un reemplazo directo para servidores de chat que asumen logits de secuencia completa; para chat debe usarse el repositorio hermano.
- Conversión no oficial, sin afiliación ni respaldo de SpeakLeash ni de ACK Cyfronet AGH.
- Las temperaturas de calibración (choice 4,654; yes/no 7,430; score 5,927; labels 4,606) provienen de la calibración upstream en bf16 con vLLM; no se recalibraron para INT8.
- Las mediciones de fidelidad se hicieron sobre un conjunto pequeño y escrito a mano (48 preguntas), con ítems ambiguos incluidos; no son benchmarks.
- La cuantización dinámica de activaciones por defecto de OpenVINO altera las probabilidades; hay que desactivarla con `DYNAMIC_QUANTIZATION_GROUP_SIZE=0`.
- Se observaron logits NaN con `INFERENCE_PRECISION_HINT=f32` en Arc GPU (4 de 132 lecturas), sin investigar; mantener f16 por defecto y verificar en el dispositivo propio.
- El servidor RustedVINO no soporta aún el formato nativo de decisión v3.2.
- Idiomas limitados a polaco e inglés; riesgo de alucinación y sesgos del modelo base no cuantificados en esta conversión.
- Licencia Apache-2.0 heredada del upstream, que permite uso comercial; no obstante, al ser una conversión comunitaria conviene revisar la model card original para condiciones de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Repositorio hermano de generación de texto: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int8-ov
- Frontend de referencia bielik-one: https://github.com/bielik-ai/bielik-one
