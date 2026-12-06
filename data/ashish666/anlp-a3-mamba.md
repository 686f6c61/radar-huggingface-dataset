# Ashish666/anlp-a3-mamba

## Resumen

anlp-a3-mamba es un modelo de investigación a pequeña escala desarrollado por el usuario Ashish666 en el contexto de la asignatura ANLP (Assignment 3, Part A). Se trata de un modelo de descifrado de cifrados a nivel de carácter (character-level cipher decryption) construido sobre una arquitectura Mamba con 12 capas y 5.284.864 parámetros totales. No es un modelo de propósito general ni un asistente conversacional: es un experimento académico orientado a una tarea concreta de transformación de secuencias.

El modelo resuelve el problema de recuperar texto plano a partir de texto cifrado carácter a carácter. La relevancia de esta ficha es limitada fuera del ámbito docente: los resultados reportados en la model card son modestos (exact match de 0,0137 y CER de 0,8262), lo que indica que el modelo no descifra correctamente en la mayoría de los casos, aunque sí preserva la longitud de la secuencia (length match de 0,9992).

Por su tamaño (5,3 M de parámetros) y su naturaleza experimental, debe entenderse como una prueba de concepto de arquitecturas de espacio de estados (SSM) aplicadas a tareas de cifrado, no como una herramienta lista para producción. La model card no documenta licencia, idiomas ni pipeline, y el repositorio tiene un tamaño declarado de 0,0 GB, lo que sugiere pesos muy ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM), 12 capas |
| Parametros totales | 5.284.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card reporta FLOPs a 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, un tipo de modelo de espacio de estados (SSM) selectivo que sustituye la atención cuadrática de los transformers por una recurrencia lineal con parámetros dependientes de la entrada. La model card especifica 12 capas y reporta un coste de 11.238.637.568 FLOPs en paso forward para una secuencia de 1024 tokens, lo que permite estimar el régimen computacional de la arquitectura. Los tags incluyen también "deltanet", lo que sugiere la presencia de componentes de DeltaNet en la implementación, aunque la model card no detalla la composición exacta de las capas.

No se documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado más allá del entrenamiento de la tarea de descifrado. Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal más allá de lo implícito en Mamba. La información disponible sobre el proceso de entrenamiento es, por tanto, mínima.

## Capacidades

- Descifrado carácter a carácter: la tarea declarada es recuperar texto plano a partir de una secuencia cifrada, manteniendo la longitud de la entrada (length match de 0,9992 en test).
- Modelado de secuencias a nivel de carácter: opera sobre caracteres individuales, no sobre tokens subword.
- Procesamiento de secuencias de hasta al menos 1024 posiciones, según el cálculo de FLOPs reportado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modos especiales (thinking, visión, audio).
- No se documenta generación de texto libre, código ni matemáticas.

## Casos de uso

- Práctica docente de arquitecturas SSM: el modelo sirve como ejemplo ejecutable de una Mamba de 12 capas y 5,3 M de parámetros para estudiar el flujo forward, el coste en FLOPs y el comportamiento en una tarea de secuencia a secuencia.
- Investigación sobre descifrado neuronal: permite reproducir y comparar métricas de descifrado carácter a carácter (CER, Levenshtein, exact match) frente a otros enfoques en un entorno controlado y de bajo coste.
- Análisis de preservación de longitud: dado su length match de 0,9992, es útil para estudiar cómo los modelos SSM mantienen la estructura de la secuencia de entrada incluso cuando la precisión de contenido es baja.
- Benchmark de infraestructura ligera: con 2,12 GB de memoria pico en test y 35,67 segundos de inferencia, sirve para validar pipelines de evaluación en hardware modesto.
- Estudio de curvas de precisión y recall: los valores reportados (precision 0,7286, recall 0,0427) permiten analizar el comportamiento de un modelo desbalanceado en tareas de clasificación por carácter.
- Reproducción de experimentos académicos: útil para verificar resultados de un assignment y comparar configuraciones de entrenamiento en tareas de cifrado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| test_char_accuracy | 0,1738 |
| test_word_accuracy | 0,0035 |
| test_precision | 0,7286 |
| test_recall | 0,0427 |
| test_f1 | 0,0220 |
| test_precision_micro | 0,1738 |
| test_recall_micro | 0,1738 |
| test_f1_micro | 0,1738 |
| test_levenshtein_mean | 734,5903 |
| test_levenshtein_norm_mean | 0,7099 |
| test_cer | 0,8262 |
| test_exact_match | 0,0137 |
| test_length_match | 0,9992 |
| test_infer_seconds | 35,6716 |
| test_peak_mem_gb | 2,1195 |
| test_loss | 2,5088 |
| flops_fwd_1024 | 11.238.637.568 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo reporta un pico de memoria de 2,12 GB durante el test, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors y sin pipeline declarado, requiere carga manual con `transformers` o código propio; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta 35,67 segundos para el conjunto de test completo, aunque no se especifica el tamaño de dicho conjunto, por lo que no puede derivarse un throughput por muestra fiable.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (descifrado carácter a carácter con arquitectura Mamba) ni se documentan alternativas con las que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea declarada: exact match de 0,0137 y CER de 0,8262 indican que el modelo falla en la gran mayoría de descifrados.
- Desequilibrio extremo entre precision (0,7286) y recall (0,0427): el modelo acierta pocos caracteres pero con relativa confianza cuando lo hace, lo que sugiere un sesgo hacia predicciones conservadoras.
- Distancia de Levenshtein media de 734,59 caracteres, muy alta en términos absolutos.
- Licencia no disponible: no puede asumirse permiso para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe ni de cobertura de alfabetos distintos del usado en entrenamiento.
- Longitud de contexto no documentada formalmente; los FLOPs se reportan a 1024 tokens, pero no se especifica el máximo soportado.
- Riesgo de alucinación inherente a cualquier modelo generativo, agravado aquí por la baja exactitud.
- Naturaleza académica: no hay garantías de mantenimiento, soporte ni reproducibilidad de los resultados.
- Sin pipeline declarado en Hugging Face, lo que complica la integración directa con herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish666/anlp-a3-mamba
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
