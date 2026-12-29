# index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch2

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch2 es un checkpoint de ajuste supervisado (SFT) publicado por el usuario index0079 sobre el modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, que a su vez deriva de Llama 3 8B de Meta. El objetivo del ajuste son las respuestas de tipo experto del conjunto de datos ThinkSafe, orientado a alineamiento de seguridad, por lo que el modelo está especializado en generar respuestas seguras y razonadas ante peticiones potencialmente sensibles.

Se trata de un checkpoint intermedio: el entrenamiento se detuvo en el paso de optimizador 3.320 de una ejecución planificada de 4.980 pasos, dentro de un esquema de tres épocas con decaimiento coseno. El modelo tiene 8.030.261.248 parámetros (aproximadamente 8,03 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 16,1 GB, lo que corresponde a pesos en BF16. Su relevancia es acotada: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, útil para estudiar el efecto del SFT orientado a seguridad sobre un modelo ya alineado con Magpie.

Al estar construido sobre Llama 3 8B, hereda la arquitectura transformer decoder-only y la ventana de contexto de la familia Llama 3, aunque la model card no detalla explícitamente estos valores y se marcan como no disponibles cuando no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), inferida del modelo base; no detallada en la model card |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (4 shards, 16,1 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo de todos los parámetros de Llama-3-8B-Magpie-Align-v0.1, un modelo de 8,03 mil millones de parámetros de arquitectura transformer decoder-only propia de la familia Llama 3. No se introduce ninguna modificación arquitectónica: el cambio respecto al base es exclusivamente de pesos, obtenidos mediante SFT supervisado.

El entrenamiento utilizó 26.545 peticiones emparejadas del conjunto de datos ThinkSafe por época, con los objetivos tomados de las respuestas de tipo experto de dicho dataset. Se empleó BF16, optimizador AdamW, tasa de aprendizaje máxima de 1e-5, esquema coseno de tres épocas, tamaño de lote de 16 y semilla 42. Cada respuesta del asistente, incluido el token de fin de turno, contribuyó con una pérdida media ponderada por igual. El checkpoint publicado corresponde al paso de optimizador 3.320 de una ejecución de 4.980 pasos. El autor indica que reprodujo los pesos intermedios originales a partir de las entradas de entrenamiento congeladas y que los digests SHA-256 de los cuatro shards, el tokenizador, el índice y la configuración coinciden con el manifiesto original. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato de chat, usando la plantilla del tokenizador.
- Respuestas orientadas a seguridad y razonamiento experto, derivadas de los objetivos de ThinkSafe.
- Ajuste fino supervisado específico para mitigar respuestas inseguras, aunque el propio autor advierte que puede seguir produciendo respuestas inseguras o inexactas.
- Capacidad de rechazo de peticiones benignas (falsos positivos de seguridad), señalada como limitación por el autor.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del Hub.
- Capacidades multilingües: no documentadas en la información proporcionada.
- Tool calling, modo pensamiento explícito o visión: no documentados en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento de seguridad: el checkpoint permite comparar el comportamiento de un Llama 3 8B alineado con Magpie frente a la misma versión tras SFT con objetivos expertos de ThinkSafe, evaluando tasas de rechazo y de respuestas inseguras.
- Evaluación de puntos intermedios de entrenamiento: al ser un checkpoint en el paso 3.320 de 4.980, sirve para estudiar la evolución de la seguridad y la utilidad a lo largo del SFT y para analizar si el ajuste intermedio es preferible al final.
- Reproducibilidad de experimentos: los digests verificados y los hiperparámetros documentados permiten reproducir el entrenamiento y auditar la correspondencia entre pesos y configuración.
- Filtrado y moderación en prototipos: puede desplegarse como generador de respuestas seguras en un pipeline de moderación conversacional, siempre que se evalúe previamente su tasa de falsos rechazos.
- Generación de respuestas de referencia para anotación: útil para producir borradores de respuestas expertas en tareas de anotación de seguridad que luego revisa un humano.
- Base para ajustes posteriores: al ser un derivado denso de Llama 3 8B, puede servir como punto de partida para cuantización (por ejemplo GGUF) o para SFT adicional en dominios concretos, con la advertencia del autor de reevaluar tras cuantizar.
- Experimentos académicos de bajo coste: con 8B parámetros y licencia Llama 3, encaja en laboratorios con una sola GPU de 24 GB en BF16 o en configuraciones cuantizadas para pruebas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas, y el autor indica explícitamente que los registros de evaluación quedan excluidos del repositorio.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, más la caché KV y activaciones; en la práctica, 18-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, siempre añadiendo caché KV. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servido en producción; RTX 4090 (24 GB) para BF16 en un solo dispositivo; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: sí, en RTX 4090 o RTX 3090 en BF16 con contexto limitado, y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (código de carga incluido en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles del Hub, y en general vLLM, llama.cpp u Ollama tras convertir los pesos a los formatos correspondientes (no publicados en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch2 | 8,03B | No disponible | Sin benchmarks publicados | Llama 3 Community License | Hub, 0 descargas, 0 likes |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (base) | 8,03B | No disponible en la informacion | No disponible en la informacion | Llama 3 Community License | Hub público |
| Meta Llama 3 8B Instruct | 8,03B | 8.192 tokens (dato de la familia Llama 3, no de esta ficha) | No disponible en la informacion | Llama 3 Community License | Hub público |

La comparativa se limita a estos tres por la información disponible; no hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Llama 3 8B, hereda los sesgos del modelo base y de los datos de Magpie y ThinkSafe, no evaluados aquí.
- Riesgo de alucinación: el autor advierte que el checkpoint puede producir respuestas inexactas.
- Riesgo de seguridad residual: a pesar de estar ajustado con objetivos de seguridad, el autor indica que puede generar respuestas inseguras, por lo que no debe desplegarse sin evaluación específica.
- Exceso de rechazo: el autor señala que puede rechazar peticiones benignas.
- Efecto de la cuantización y del entrenamiento adicional: el autor recomienda reevaluar tras cuantizar o continuar el ajuste.
- Checkpoint intermedio: corresponde al paso 3.320 de 4.980, no a un modelo final.
- Licencia: uso y redistribución sujetos a la Meta Llama 3 Community License, con aviso de atribución y política de uso aceptable; existen restricciones de uso comercial y de atribución que deben revisarse.
- Repositorio de investigación: sin descargas ni likes, sin logs de evaluación, estado de optimizador ni ejemplos de entrenamiento incluidos.
- Idiomas: no documentados, por lo que no se garantiza cobertura multilingüe.
- Contexto: no documentado en la model card; debe verificarse antes de usarlo en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch2
- Modelo base en Hugging Face: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Llama 3 (referenciada en la model card): LICENSE del repositorio
- Aviso de atribución (referenciado en la model card): Notice.txt del repositorio
- Política de uso aceptable (referenciada en la model card): USE_POLICY.md del repositorio
