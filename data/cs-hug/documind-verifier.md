# cs-hug/documind-verifier

## Resumen

DocuMind claim verifier (M2) es un modelo de clasificación de texto en inglés desarrollado por cs-hug como parte del proyecto DocuMind, un asistente documental de código abierto. Su tarea es determinar si un pasaje dado respalda una afirmación (claim), devolviendo una de tres etiquetas: `yes` (el pasaje respalda la afirmación), `partial` (el núcleo está presente pero falta un detalle) o `no` (el pasaje no respalda la afirmación).

El modelo se construye sobre el cross-encoder `cross-encoder/nli-deberta-v3-xsmall` (DeBERTa-v3 en configuración xsmall) y se distribuye en formato ONNX para ejecutarse en CPU con ONNX Runtime, sin necesidad de PyTorch. Está pensado como un filtro de primera línea: DocuMind acepta un `yes` con alta confianza y delega el resto de afirmaciones a un LLM verificador, de modo que el modelo por sí solo nunca rechaza una afirmación.

Su relevancia radica en su enfoque de eficiencia: permite verificar afirmaciones en aproximadamente 131 ms por claim en CPU, reduciendo el coste de llamadas a LLM en pipelines de verificación documental. El modelo se entrenó con 5.161 pares (pasaje, afirmación) y alcanza un 88,9 % de acuerdo con el verificador LLM en pasajes no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3 xsmall (transformer) |
| Parametros totales | No disponible (modelo base: cross-encoder/nli-deberta-v3-xsmall) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Pasaje truncado a 384 tokens |
| Tipos de cuantizacion | No disponible (distribucion en ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) + `tokenizer.json` + `verifier.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de `cross-encoder/nli-deberta-v3-xsmall`, una variante pequeña de DeBERTa-v3 adaptada para clasificación de pares (pasaje, afirmación). La entrada es un par de textos donde el pasaje se trunca a 384 tokens, y la salida es una clasificación en tres clases (`yes`, `partial`, `no`) cuyo índice se mapea mediante el fichero `verifier.json`, que también define el umbral `yes_at` a partir del cual se confía en un `yes`.

El entrenamiento se realizó con 5.161 pares en total: 1.190 pares (pasaje, afirmación) escritos por un LLM sobre documentos de dominio público y etiquetados por el verificador LLM de DocuMind (comprobando la cita de evidencia contra el pasaje), más 3.971 pares compuestos por frases copiadas de los pasajes y las mismas frases con un elemento modificado. Los splits se hicieron por pasaje, manteniendo documentos completos fuera del conjunto de entrenamiento, y tanto el modelo base como el umbral de confianza se seleccionaron mediante validación cruzada con documentos completos excluidos. Los conjuntos de test solo se puntuaron, no se usaron para ajuste. El modelo se entrenó con scripts del repositorio `training/m2_verifier/` del proyecto DocuMind, ejecutables en CPU gratuita o en GPU de Kaggle/Colab.

## Capacidades

- Clasificación de pares (pasaje, afirmación) en tres etiquetas: `yes`, `partial`, `no`.
- Verificación de afirmaciones a nivel de frase contra un pasaje de contexto.
- Detección de frases copiadas y frases alteradas (un elemento cambiado) con un 97,3 % de acierto en documentos no vistos.
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de PyTorch.
- Filtrado de alta confianza: un `yes` con confianza ≥ 0,995 tiene un 96,2 % de acierto, lo que permite aceptar afirmaciones sin llamada a LLM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Verificación de afirmaciones en asistentes documentales: el modelo actúa como primera capa de filtrado en DocuMind; acepta un `yes` con confianza alta y delega el resto de claims al LLM verificador, reduciendo el número de llamadas a modelos generativos.
- Reducción de coste en pipelines RAG: antes de invocar un LLM para comprobar si la respuesta generada está respaldada por los fragmentos recuperados, se pasa el par (fragmento, afirmación) por el verificador; el 58 % de las afirmaciones verdaderas se aceptan sin llamada a LLM.
- Detección de citas alteradas en documentos: el modelo identifica con un 97,3 % de acierto frases copiadas de un pasaje y frases con un elemento modificado, útil para auditar resúmenes o extracciones automáticas.
- Control de calidad en generación aumentada por recuperación (RAG): validar que las afirmaciones de una respuesta generada tienen respaldo textual en las fuentes recuperadas antes de mostrarla al usuario.
- Moderación de contenido factual en foros o bases de conocimiento: comprobar afirmaciones de usuarios contra pasajes de referencia en inglés con latencia de 131 ms por claim en CPU.
- Filtrado previo en sistemas de anotación humana: priorizar qué afirmaciones requieren revisión humana, enviando solo las de etiqueta `partial` o `no` y confianza baja.
- Clasificación de pares en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU, es adecuado para despliegues en servidores sin acelerador hardware.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acuerdo con el verificador LLM en pasajes no vistos | 88,9 % (256 de 288; intervalo del 95 %: 85 % a 92 %) |
| Acuerdo con una persona | 88,9 % (64 de 72; intervalo del 95 %: 80 % a 94 %); el verificador LLM: 88,9 % (64 de 72; intervalo del 95 %: 80 % a 94 %) |
| Acierto de un `yes` con confianza ≥ 0,995 | 96,2 % (51 de 53; intervalo del 95 %: 87 % a 99 %) |
| Afirmaciones verdaderas aceptadas sin llamada a LLM | 58,0 % (51 de 88; intervalo del 95 %: 48 % a 68 %) |
| Frases copiadas y alteradas en documentos no vistos | 97,3 % (754 de 775; intervalo del 95 %: 96 % a 98 %) |
| Velocidad por claim en CPU | 131 ms (el verificador LLM no se ha medido) |

El resultado de 88,9 % de acuerdo con el verificador LLM queda por debajo del objetivo del proyecto (90 %), por lo que DocuMind solo confía en un `yes` con alta confianza y envía el resto de afirmaciones al LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no aplica para el despliegue previsto (CPU); el entrenamiento se realizó en GPU de Kaggle/Colab.
- Cabe en consumer GPU: sí, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime en CPU (despliegue previsto); el modelo base `cross-encoder/nli-deberta-v3-xsmall` puede ejecutarse con frameworks estándar de transformers si se dispone de los pesos originales.
- Latencia y throughput estimados: 131 ms por claim en CPU (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocuMind claim verifier (M2) | No disponible (base DeBERTa-v3 xsmall) | 384 tokens (pasaje truncado) | 88,9 % acuerdo con verificador LLM; 97,3 % en frases copiadas/alteradas | Apache-2.0 | ONNX en Hugging Face |
| cross-encoder/nli-deberta-v3-xsmall (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Verificador LLM de DocuMind | No disponible | No disponible | 88,9 % acuerdo con persona (64 de 72) | No disponible | Integrado en el proyecto DocuMind |

No se dispone de datos de benchmarks de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa pasajes en inglés.
- Verifica afirmaciones a nivel de frase; las frases largas con múltiples hechos son más difíciles de evaluar correctamente.
- El error principal del modelo es una afirmación que intercambia quién hizo qué (confusión de roles o agentes).
- La etiqueta `partial` es la menos fiable de las tres.
- El acuerdo con el verificador LLM (88,9 %) está por debajo del objetivo del proyecto (90 %), por lo que no debe usarse como único verificador: DocuMind solo acepta `yes` con confianza ≥ 0,995 y delega el resto al LLM.
- El modelo por sí solo nunca rechaza una afirmación en el flujo previsto.
- El pasaje se trunca a 384 tokens, lo que puede perder información relevante en pasajes largos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso de cambios de dicha licencia.
- No se han publicado datos sobre sesgos del modelo en la información disponible.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero puede producir falsos positivos en `yes` que, si se confía en ellos sin umbral, aceptarían afirmaciones no respaldadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cs-hug/documind-verifier
- Repositorio del proyecto DocuMind: https://github.com/cs-gitrp/documind-backend
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall
- Scripts de entrenamiento: `training/m2_verifier/` en el repositorio de DocuMind
- Código de integración: `services/verifier.py` en el repositorio de DocuMind
