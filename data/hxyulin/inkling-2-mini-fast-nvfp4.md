# hxyulin/Inkling-2-Mini-Fast-NVFP4

## Resumen

Inkling-2-Mini-Fast-NVFP4 es una reconstrucción en formato safetensors del ajuste "Fast" que Lucebox publicó únicamente como ficheros GGUF sobre el modelo Inkling 2 Mini de Thinking Machines Lab. El autor del repositorio, hxyulin, ha devuelto los pesos del tune a la disposición oficial del checkpoint original para que los motores de inferencia que leen el checkpoint oficial puedan ejecutarlo sin cambios de código. No es un lanzamiento oficial ni de Thinking Machines Lab ni de Lucebox, y ninguno de los dos lo ha revisado.

El modelo es un transformer con arquitectura MoE (mixture of experts) de 26.388.646.440 parámetros totales, con atención y capas de loop/router propias de la familia Inkling 2. El ajuste de Lucebox modifica una única matriz por capa (la proyección de salida de atención, `attn.wo_ud.weight`) en las 24 capas, sustituyéndola por la versión del tune; el resto de tensores son idénticos al checkpoint oficial. El resultado es un modelo que mantiene la calidad del original pero reduce drásticamente la longitud de las respuestas (de 849 a 310 tokens de mediana en el conjunto de evaluación), lo que se traduce en menor latencia y menor coste por consulta.

La relevancia de este repositorio es doble: por un lado, hace accesible el tune de Lucebox a ecosistemas que no consumen GGUF; por otro, incluye un draft de decodificación especulativa (`mtp.safetensors`) reentrenado específicamente sobre las salidas del tune, con una mejora medida del 7,4% en tokens por ronda de verificación y una reducción del 6,6% en tiempo total de inferencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (mixture of experts), capas de loop y router propios de Inkling 2 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), BF16/F32 (resto de tensores); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con fichero `mtp.safetensors` para decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini` en la revisión `c9d0283`. Se trata de un transformer MoE con 24 capas, donde los expertos de las capas 0 a 19 están cuantizados en NVFP4 y los de las capas 20 a 23 en MXFP8, tal como los publicó Thinking Machines Lab. El resto de tensores (atención, embeddings, LM head, normas, pesos de loop y router) permanecen en BF16 o F32 sin modificar. El ajuste de Lucebox sustituye únicamente las 24 matrices de proyección de salida de atención (`model.llm.layers.N.attn.wo_ud.weight`) por las del tune `UD-Q8_K_XL` en BF16, copiadas bit a bit. La diferencia relativa de Frobenius entre las matrices oficiales y las ajustadas oscila entre el 1,9% y el 7,4%, siendo mayor en las últimas capas. No se ha cuantizado ni descuantizado ningún tensor en este repositorio: los expertos son los únicos pesos cuantizados y son exactamente los que liberó Thinking Machines Lab.

El repositorio incluye además un draft de decodificación especulativa (`mtp.safetensors`) reentrenado por el autor sobre 11.674 respuestas (11,0 millones de tokens) generadas por el tune a temperatura 1 en dominios de matemáticas, código, chat y seguimiento de instrucciones. El entrenamiento se realizó durante 2 épocas con una tasa de aprendizaje del 1% de la empleada para entrenar un draft desde cero, con una función de pérdida que combina 0,9 veces la distancia de variación total a la distribución top-64 del tune y 0,1 veces la entropía cruzada sobre su token top-1. El draft oficial de Thinking Machines Lab se conserva en la revisión `298f8c4` del repositorio. Lucebox no ha publicado cómo entrenó su tune.

## Capacidades

- Generación de texto conversacional y razonamiento conciso: el tune reduce la verbosidad manteniendo la precisión en matemáticas, código y conocimiento general.
- Razonamiento matemático: evaluación sobre MATH-500 con precisión comparable al modelo oficial (ver sección de benchmarks).
- Generación de código: evaluación sobre HumanEval con precisión equiparable al oficial.
- Conocimiento general y profesional: evaluación sobre MMLU-Pro y GPQA.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, aunque el autor indica que solo lo ha ejecutado con entrada de texto.
- Decodificación especulativa: soporte de draft `mtp.safetensors` para acelerar la inferencia con verificación exacta de tokens.
- Etiquetas think: la model card menciona `concise-reasoning` como tag, lo que sugiere modo de razonamiento abreviado, aunque no se detalla el mecanismo.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales de baja latencia: el tune reduce la mediana de tokens de salida de 849 a 310 en el conjunto de evaluación de 130 preguntas, lo que se traduce en respuestas más rápidas y menor coste por consulta en entornos de atención al cliente o chat interactivo.
- Generación de código en pipelines de CI/CD: la precisión en HumanEval se mantiene (121 frente a 113 en modo greedy sobre el subconjunto evaluado) mientras se acorta la salida, lo que agiliza la revisión y reduce el consumo de tokens en herramientas de autocompletado o revisión de parches.
- Razonamiento matemático asistido: la precisión en MATH-500 se mantiene en 123 frente a 122 del oficial a temperatura 1, con la ventaja de respuestas más cortas que facilitan la integración en correctores automáticos o tutores educativos.
- Evaluación de conocimiento profesional: en GPQA, el tune obtiene 76 frente a 77 del oficial (diferencia dentro del intervalo de confianza de ±9 puntos), con una media de 3.475 tokens de salida frente a 11.871, lo que abarata enormemente las evaluaciones a gran escala.
- Despliegue en motores que consumen safetensors: al conservar la disposición oficial del checkpoint, se puede cargar en cualquier motor que lea el checkpoint de Thinking Machines Lab sin cambios de código, lo que facilita la integración en infraestructuras existentes.
- Aceleración con decodificación especulativa: el draft reentrenado mejora los tokens por ronda de verificación de 2,668 a 2,866 (+7,4%) y reduce el tiempo total de 161,3 s a 150,7 s (−6,6%) en 120 respuestas retenidas, lo que es útil en servicios de inferencia con requisitos de latencia estrictos.
- Investigación sobre ajuste fino de modelos MoE: la documentación detalla exactamente qué matrices se modifican y en qué proporción, lo que sirve como caso de estudio para reproducir o analizar técnicas de tune sobre modelos MoE cuantizados.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos con Siphon en configuraciones por defecto. La columna "Oficial" se ejecutó en una RTX 5090 y la columna "Fast" en una RTX PRO 6000 Blackwell Max-Q. Ambos usan los mismos kernels, aunque las sumas pueden diferir en orden entre GPUs.

| Test | Oficial | Fast |
|---|---:|---:|
| 130 preguntas (MATH-500 0-39, HumanEval 0-39, MMLU-Pro 0-49), temperatura 1 | 122 | 123 |
| Mismas 130, mediana de tokens de salida | 849 | 310 |
| Mismas 130, greedy | 113 | 121 |
| 100 preguntas GPQA, temperatura 1, límite de salida 32K | 77 | 76 |
| Mismas 100, media de tokens de salida | 11.871 | 3.475 |
| Mismas 100, respuestas cortadas por el límite | 14 | 1 |

Además, en decodificación greedy el modelo oficial entró en bucle hasta el límite de salida en 9 de las 130 preguntas, mientras que el tune lo hizo en 3. En textos de referencia, el top-1 del siguiente token del tune coincide con el modelo oficial ejecutado en MLX en el 94,3%-96,1% de las posiciones; el checkpoint oficial ejecutado en Siphon coincide en el 97,4%-98,0%.

En cuanto al draft de decodificación especulativa, sobre 120 respuestas retenidas a temperatura 1, ancho de draft 7, en RTX 5090:

| Categoría | Draft oficial | Draft ajustado |
|---|---:|---:|
| Matemáticas | 3,280 | 3,801 |
| Código | 2,809 | 2,988 |
| Seguimiento de instrucciones | 2,305 | 2,412 |
| Chat | 2,048 | 2,166 |
| Todos, tokens por ronda de verificación | 2,668 | 2,866 (+7,4%) |
| Tiempo para las 120 respuestas | 161,3 s | 150,7 s (−6,6%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,8 GB en safetensors; con los expertos en NVFP4 y MXFP8, la carga completa requiere al menos 21-24 GB de VRAM, dependiendo del motor y de si se carga el draft de decodificación especulativa.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (usada por el autor para las mediciones del tune), RTX 5090 (usada para el modelo oficial y para las pruebas del draft), A100 y H100 por capacidad de memoria y soporte de formatos de cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y potencialmente en RTX 4090 (24 GB) si el motor permite cargar los expertos cuantizados sin expandirlos a mayor precisión; el autor solo reporta ejecución en Siphon con RTX 5090 y RTX PRO 6000.
- Opciones de despliegue: Siphon (motor del autor, disponible en GitHub), y cualquier motor que lea el checkpoint oficial de `thinkingmachines/Inkling-2-Mini` en safetensors. No se reporta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: con el draft ajustado, 120 respuestas retenidas se completan en 150,7 s en RTX 5090 (frente a 161,3 s con el draft oficial), lo que supone aproximadamente 1,26 s por respuesta en ese conjunto. No se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Fast-NVFP4 (este) | 26.388.646.440 | no disponible | Apache 2.0 | safetensors (NVFP4/MXFP8/BF16) | Tune de Lucebox reconstruido en safetensors, con draft reentrenado |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | safetensors | Checkpoint oficial; respuestas más largas (849 vs 310 tokens de mediana) y más cortes por límite en GPQA (14 vs 1) |
| Lucebox/Inkling-2-Mini-Fast-GGUF | no disponible | no disponible | no disponible | GGUF | Tune original de Lucebox, solo en GGUF; sirve de base para este repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial: ni Thinking Machines Lab ni Lucebox han revisado este repositorio; el autor lo publica de forma independiente.
- Solo se ha ejecutado con Siphon y con entrada de texto; el pipeline declarado es `image-text-to-text`, pero no hay evidencia de que las capacidades de imagen funcionen en este checkpoint.
- Lucebox no ha publicado cómo entrenó el tune, por lo que no se puede auditar el proceso de ajuste más allá de la comparación de matrices.
- Los expertos son los únicos pesos cuantizados y no hay versiones de mayor precisión públicas; esto limita la capacidad de recuperar precisión completa en los expertos.
- El draft de decodificación especulativa se entrenó sobre salidas del tune, no del modelo oficial; el draft oficial se conserva en la revisión `298f8c4` pero no se ha validado con este checkpoint.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no se han documentado sesgos en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se debe asumir soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de un modelo base cuya licencia no se detalla en la información disponible, conviene verificar la licencia del checkpoint oficial antes de un despliegue comercial.
- En GPQA, el tune obtiene 76 frente a 77 del oficial, diferencia dentro del intervalo de confianza de ±9 puntos; no debe interpretarse como una mejora de calidad en esa prueba.
- El modelo oficial entra en bucle en más ocasiones que el tune en decodificación greedy (9 frente a 3 de 130), pero el tune sigue presentando bucles en 3 casos, lo que requiere límites de salida en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hxyulin/Inkling-2-Mini-Fast-NVFP4
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tune original de Lucebox en GGUF: https://huggingface.co/Lucebox/Inkling-2-Mini-Fast-GGUF
- Motor Siphon: https://github.com/hxyulin/siphon-engine
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
