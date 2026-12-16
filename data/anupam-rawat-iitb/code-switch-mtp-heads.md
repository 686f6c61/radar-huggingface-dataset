# Anupam-Rawat-IITB/code-switch-mtp-heads

## Resumen

`code-switch-mtp-heads` es un conjunto de cabezas de predicción multi-token (multi-token prediction, MTP) entrenadas sobre el backbone congelado `meta-llama/Llama-3.2-1B`, desarrollado por Anupam-Rawat-IITB. El repositorio no contiene pesos del backbone: únicamente almacena los state dicts de PyTorch de las cabezas entrenadas, que se usan como modelo borrador (draft) en un esquema de decodificación especulativa sin pérdida para hindi en escritura devanagari y en tres sistemas de romanización (ITRANS, IAST, ISO), además de inglés.

El problema que resuelve es acelerar la inferencia greedy de Llama-3.2-1B en hindi sin alterar la salida: las cabezas miran hacia delante y proponen varios tokens que el backbone verifica en una sola pasada, de modo que el resultado es idéntico al de la decodificación greedy. Las cabezas de look-ahead se entrenan con los propios outputs greedy del backbone como objetivo ("backbone targets"), lo que garantiza que un borrador se acepte exactamente cuando coincide con lo que el backbone habría generado.

El proyecto es relevante para investigación aplicada en decodificación especulativa multilingüe y para escenarios de cómputo limitado: los autores reportan 2,9x de velocidad sobre greedy en hindi devanagari y 4,9x en hindi ITRANS, medido de extremo a extremo en una GTX 1080 Ti en fp32 con batch size 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de predicción multi-token sobre backbone transformer congelado (Llama-3.2-1B); un bloque de tronco compartido y un bloque residual por cabeza, reutilizando la capa de salida del backbone |
| Parametros totales | 46,1M (3 cabezas look-ahead) o 92,3M (5 cabezas look-ahead) en pesos entrenables de las cabezas; el backbone Llama-3.2-1B (1,24B) se obtiene aparte |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del backbone Llama-3.2-1B, 128K tokens según la documentación de Meta, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los archivos se entrenan y evalúan en fp32 |
| Idiomas soportados | Hindi (devanagari, ITRANS, IAST, ISO) e inglés |
| Licencia | No disponible para los pesos de las cabezas ("no licence has been chosen yet"); el backbone está bajo Llama 3.2 Community License |
| Formato de pesos | State dict de PyTorch (`.pt`, `dependent_teacher.pt`) |

## Arquitectura y entrenamiento

El backbone Llama-3.2-1B permanece congelado. Sobre su último estado oculto se aplica un bloque de tronco compartido y, para cada cabeza, un bloque residual. La cabeza 0 predice el siguiente token y cada cabeza de look-ahead predice un token adicional hacia delante, leyendo también los embeddings de los tokens ya borradorados por las cabezas anteriores ("dependent heads"). Todas las cabezas reutilizan la capa de salida del backbone, motivo por el cual esta no se almacena en el repositorio. Los objetivos de las cabezas de look-ahead son las salidas greedy del propio backbone, lo que hace que la aceptación del borrador sea equivalente a la coincidencia exacta con la generación greedy.

El entrenamiento es idéntico para todos los archivos: 10M tokens, batches de 2 x 512 tokens, optimizador AdamW, learning rate 1e-4, peso de pérdida de look-ahead 0,1, precisión fp32 y 9.765 pasos. El texto de entrenamiento combina hindi de Sangraha en devanagari y en tres romanizaciones con Wikipedia en inglés. Existen cuatro variantes de carpetas: `three_look_ahead_heads/` (3 cabezas, 46,1M parámetros, 177 MB por archivo, condiciones Devanagari, ITRANS, IAST, ISO y English con semillas 0, 1 y 2), `five_look_ahead_heads/` (5 cabezas, 92,3M parámetros, 353 MB por archivo, Devanagari semillas 0-2, ITRANS semilla 0 y English semilla 0), `three_heads_code_switch_enriched/` (3 cabezas, 177 MB, Devanagari semillas 0 y 1, con los 1.172 bloques de entrenamiento más ricos en palabras en script latino repetidos 5 veces, un 30% del presupuesto) y `three_heads_devanagari_plus_english/` (3 cabezas, 177 MB, Devanagari semilla 0, 8M tokens de devanagari y 2M de Wikipedia en inglés).

## Capacidades

- Decodificación especulativa sin pérdida: propone árboles de borradores que el backbone verifica en una sola pasada, con salida idéntica a la decodificación greedy.
- Predicción multi-token con 3 o 5 cabezas de look-ahead según la variante.
- Soporte de hindi en escritura devanagari y en tres esquemas de romanización (ITRANS, IAST, ISO).
- Soporte de inglés (Wikipedia) como condición de entrenamiento y evaluación.
- Manejo de code-switching hindi-inglés mediante la variante `three_heads_code_switch_enriched`.
- Integración con `transformers` mediante `AutoModelForCausalLM` para el backbone y la función `load_arm` del repositorio de código.
- No se reportan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Aceleración de inferencia en producción para hindi: desplegar Llama-3.2-1B con estas cabezas como draft permite reducir el número de pasadas del backbone por token generado, manteniendo la salida greedy exacta; útil en servicios de generación de texto en hindi con presupuesto de GPU ajustado.
- Servicios de traducción y resumen hindi-inglés: el modelo maneja devanagari e inglés y puede usarse en pipelines de traducción o resumen donde la latencia importa y se requiere reproducibilidad bit a bit respecto a la decodificación greedy.
- Normalización y transliteración entre esquemas de romanización: al estar entrenado en ITRANS, IAST e ISO, puede emplearse en tareas de conversión entre sistemas de transliteración del hindi y en la generación de texto en romanización.
- Procesamiento de texto con code-switching: la variante enriquecida con bloques ricos en script latino es adecuada para conversaciones y documentos hindi-inglés mezclados, frecuentes en redes sociales y atención al cliente.
- Investigación en decodificación especulativa: el repositorio sirve como banco de pruebas reproducible para estudiar árboles de borrador, número de cabezas de look-ahead y trade-offs de aceptación frente a coste de verificación.
- Evaluación comparativa de esquemas de romanización: las distintas condiciones (Devanagari, ITRANS, IAST, ISO, English) permiten medir cómo afecta la representación ortográfica a la velocidad de aceptación del borrador.
- Inferencia en hardware de gama media: los autores reportan mediciones en una GTX 1080 Ti en fp32, lo que indica que el esquema es viable en GPUs consumer con 11 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de velocidad de decodificación medidas de extremo a extremo en una GTX 1080 Ti, fp32, batch size 1 y decodificación greedy, con salida idéntica a greedy en todos los documentos:

| Metrica | Valor |
|---|---|
| Aceleración en hindi devanagari (media de 3 semillas, 3 cabezas look-ahead) | 2,9x sobre greedy |
| Aceleración en hindi ITRANS (semilla 0, 3 cabezas look-ahead) | 4,9x sobre greedy |
| Configuración de decodificación | Lista corta de 4.352 tokens, árbol de borrador, 12 tokens copiados, 16 tokens verificados por ronda |
| Hardware de medición | GTX 1080 Ti, fp32, batch size 1 |

Los autores advierten que parte de la cifra en romanización proviene de que el modelo reformula su propio prompt, y que las tablas y logs completos están en el repositorio de código.

## Requisitos de hardware

- VRAM estimada: el backbone Llama-3.2-1B en fp32 ocupa aproximadamente 5 GB; las cabezas añaden 177 MB (3 look-ahead) o 353 MB (5 look-ahead). En fp16/bf16 el backbone se reduce a unos 2,5 GB, aunque la model card solo documenta evaluación en fp32.
- GPU recomendadas: los autores midieron en una GTX 1080 Ti, lo que confirma viabilidad en GPUs consumer de 11 GB. Para mayor throughput, tarjetas con más memoria y soporte de fp16/bf16 (RTX 3090, RTX 4090, A100, H100) permitirían mayor batch size.
- Cabe en GPU consumer: sí, en GTX 1080 Ti y superiores con al menos 8-11 GB de VRAM en fp32.
- Opciones de despliegue: la model card describe carga mediante `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype=torch.float32`) y las funciones `load_arm` y el decodificador de `scripts/phase5_tree_decode_timing.py` del repositorio de código. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan valores absolutos de tokens por segundo; solo las aceleraciones relativas de 2,9x y 4,9x frente a greedy.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de decodificación especulativa ni con cabezas MTP de otros proyectos. Como referencia estructural, el único punto de comparación documentado es la decodificación greedy estándar sobre el mismo backbone Llama-3.2-1B, frente a la cual se reportan las aceleraciones de 2,9x y 4,9x.

## Limitaciones y advertencias

- Los archivos contienen únicamente los pesos de las cabezas: no incluyen matriz de embeddings, capa de salida ni capas del transformer. Sin `meta-llama/Llama-3.2-1B` obtenido por separado de Meta, los archivos no son utilizables.
- La licencia de los pesos de las cabezas no está decidida ("no licence has been chosen yet"), lo que impide determinar condiciones de uso comercial sobre ellos.
- El backbone está sujeto a la Llama 3.2 Community License y a su política de uso aceptable; cualquier uso debe cumplir ambos términos.
- Las aceleraciones reportadas dependen de una configuración concreta (lista corta de 4.352 tokens, árbol de borrador, 12 tokens copiados, 16 verificados por ronda) y de una GPU concreta (GTX 1080 Ti, fp32); no se garantizan en otras configuraciones.
- Parte de la aceleración en hindi ITRANS proviene de que el modelo reformula su propio prompt, según reconocen los autores, lo que puede sesgar la medición.
- La cobertura lingüística se limita a hindi (devanagari y tres romanizaciones) e inglés; no hay datos sobre otros idiomas.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras); el proyecto es una técnica de aceleración, no un modelo de propósito general mejorado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline; se trata de un artefacto de investigación sin validación externa conocida.
- El tamaño del repo (6,8 GB) es muy superior al de los archivos de cabezas listados (177-353 MB por archivo), lo que sugiere múltiples condiciones y semillas almacenadas; conviene verificar el contenido antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anupam-Rawat-IITB/code-switch-mtp-heads
- Proyecto relacionado: https://huggingface.co/Anupam-Rawat-IITB/code-switch-mtp
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia del backbone: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
