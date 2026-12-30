# index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch1

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch1 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, publicado por el usuario index0079 en Hugging Face. El modelo parte de la familia Llama 3 de 8.000 millones de parámetros de Meta y se ha entrenado con las respuestas etiquetadas como "expert" del dataset ThinkSafe, orientado a alineamiento de seguridad.

Se trata de un artefacto de investigación: el entrenamiento se detuvo en el paso de optimizador 1.660 de una ejecución prevista de 4.980 pasos, dentro de un plan de tres épocas. El propósito declarado es verificar la reproducibilidad de un checkpoint intermedio de SFT sobre 26.545 peticiones emparejadas por época, no ofrecer un modelo listo para producción.

Su relevancia es metodológica: documenta con precisión hiperparámetros, orden de peticiones y verificaciones de integridad (SHA-256 de los cuatro shards de pesos, tokenizer, índice y configuración) de un ajuste fino de seguridad sobre un modelo ya alineado con Magpie. No hay métricas de evaluación publicadas ni datos de idiomas declarados más allá de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), según el modelo base |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3 8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (4 shards, 16,1 GB en el repo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3 8B en configuración decoder-only: se ajustaron todos los parámetros del checkpoint Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (commit f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3). El entrenamiento usó BF16, optimizador AdamW, tasa de aprendizaje máxima de 1e-5, planificación coseno de tres épocas, tamaño de lote 16 y semilla 42. El conjunto de datos fueron 26.545 peticiones emparejadas del dataset ThinkSafe (Sangsang/ThinkSafe) por época, con los objetivos tomados de las respuestas "expert" del dataset. Cada respuesta del asistente, incluido el token de fin de turno, contribuyó con una pérdida media ponderada por igual.

El checkpoint publicado corresponde al paso de optimizador 1.660 de una ejecución total de 4.980 pasos (aproximadamente un tercio del plan completo). El autor indica que dos métodos de entrenamiento compartieron el mismo orden de peticiones y que los pesos intermedios se reprodujeron a partir de entradas de entrenamiento congeladas; los resúmenes SHA-256 de los cuatro shards, archivos del tokenizer, índice y configuración coinciden con el manifiesto original. No se incluyen en el repositorio los ejemplos de entrenamiento, el estado del optimizador ni los registros de evaluación. No se documenta RLHF ni DPO en este ajuste.

## Capacidades

- Generación de texto conversacional en formato de chat, con plantilla de chat del tokenizer y parada en el token de fin de turno o de fin de texto.
- Ajuste orientado a alineamiento de seguridad: el objetivo de entrenamiento son respuestas expertas del dataset ThinkSafe, pensado para respuestas más seguras ante peticiones sensibles.
- Conversación multi-turno: el formato de chat de Llama 3 permite mantener historial, aunque la ventana de contexto no se especifica en la información disponible.
- Razonamiento y conocimiento general heredados del modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1; no se aportan evaluaciones que lo cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada en la información proporcionada.
- Multilingüismo: no disponible; la model card no declara idiomas.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite reproducir y auditar el efecto de una fracción del entrenamiento (paso 1.660 de 4.980) sobre un Llama 3 8B ya alineado, comparando respuestas antes y después del ajuste con ThinkSafe.
- Evaluación de robustez ante peticiones sensibles: servir el modelo en un banco de pruebas de red-teaming para medir tasas de respuesta segura frente a prompts dañinos, aprovechando que los objetivos de entrenamiento son respuestas expertas del dataset ThinkSafe.
- Estudios de reproducibilidad de SFT: los hashes SHA-256 documentados permiten verificar la integridad de los shards y repetir el experimento desde el commit exacto del modelo base y el dataset ThinkSafe.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio de Llama 3 8B, se puede continuar el entrenamiento o aplicar DPO/RLHF sobre él para investigar cómo evoluciona la seguridad con más pasos.
- Generación de texto conversacional en prototipos internos: con transformers y BF16 en una GPU de 24 GB o más, se puede desplegar un chatbot de pruebas acotado a entornos no productivos.
- Comparación de métodos de entrenamiento: dado que dos métodos compartieron el orden de peticiones y el mismo presupuesto de pasos, el checkpoint sirve para contrastar curvas de pérdida y comportamiento entre enfoques de SFT.
- Generación de pares de respuestas para anotación: usar el modelo para producir borradores de respuesta que luego revisores humanos etiquetan como seguros o inseguros, alimentando nuevos datasets de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos (8,03 B × 2 bytes), más el estado de la caché KV y activaciones; en la práctica, unos 18-20 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits (no publicada por el autor): entorno a 8-9 GB de pesos.
- VRAM estimada en cuantización de 4 bits (no publicada por el autor): entorno a 4-5 GB de pesos, más caché KV.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o similares; también cabe en RTX 4090 (24 GB) con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16; en cuantización de 4-8 bits podría ejecutarse en GPUs de 12-16 GB, aunque no hay pesos cuantizados oficiales y habría que generarlos.
- Opciones de despliegue: transformers (código de carga incluido en la model card), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles (endpoints_compatible); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch1 | 8,03 B | no disponible (heredado de Llama 3 8B) | no disponible | llama3 | Hugging Face, 0 descargas, 0 likes en la informacion disponible |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8,03 B | no disponible | no disponible en la informacion proporcionada | llama3 | Hugging Face, checkpoint público con commit referenciado |
| Llama 3 8B Instruct (familia Meta) | 8,03 B | 8.192 tokens según documentación pública de Llama 3 | no disponible en la informacion proporcionada | llama3 | Ampliamente distribuido; ejecución con vLLM, TGI, llama.cpp, Ollama |
| Dataset ThinkSafe (Sangsang/ThinkSafe) | no aplica (dataset) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face Datasets; 26.545 peticiones emparejadas citadas por el autor |

La comparativa se limita a los artefactos referenciados en la información proporcionada; no hay datos de benchmarks que permitan situar el checkpoint frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento se detuvo en el paso 1.660 de 4.980; no es un modelo final y su comportamiento puede no representar el resultado del plan completo.
- El autor advierte explícitamente de que puede producir respuestas inseguras o inexactas y rechazar peticiones benignas; requiere evaluación específica para el uso previsto.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad o tasa de alucinación; el modelo hereda las limitaciones de Llama 3 8B.
- Idiomas: no se declaran idiomas soportados; el ajuste se realizó sobre un dataset cuya composición lingüística no se detalla.
- Longitud de contexto: no se especifica en la model card; cualquier uso con contexto largo debe validarse empíricamente.
- Uso comercial restringido por la Meta Llama 3 Community License, la Attribution Notice y la Acceptable Use Policy del repositorio; las restricciones de la familia Llama 3 aplican a cualquier redistribución.
- Después de cuantización o de entrenamiento adicional, la alineación de seguridad puede degradarse; el autor recomienda reevaluar en esos casos.
- No se incluyen ejemplos de entrenamiento, estado del optimizador ni registros de evaluación, lo que limita la auditoría externa del proceso más allá de la verificación de hashes.
- Repositorio con 0 descargas y 0 likes en la información disponible: sin validación comunitaria ni soporte documentado.
- No se han publicado pesos cuantizados oficiales (GGUF, AWQ, GPTQ); el despliegue en GPU de gama media exige conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Expert-SFT-Epoch1
- Modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (commit f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3)
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Meta Llama 3 Community License: archivo LICENSE en el repositorio del modelo
- Attribution Notice: archivo Notice.txt en el repositorio del modelo
- Acceptable Use Policy: archivo USE_POLICY.md en el repositorio del modelo
