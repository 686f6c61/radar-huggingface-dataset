# Ashish666/anlp-a3-transformer

## Resumen

anlp-a3-transformer es un modelo de investigación de tipo transformer encoder de 6 capas y 4.701.184 parámetros, desarrollado por el usuario Ashish666 en el contexto de la asignatura ANLP (Assignment 3, Part A). Su propósito es específico y acotado: el descifrado a nivel de carácter (character-level cipher decryption) de texto cifrado con algún esquema de sustitución. No es un modelo de propósito general ni un asistente conversacional, sino un artefacto académico entrenado para una tarea concreta de transformación secuencia a secuencia sobre caracteres.

El modelo se publica con pesos en formato safetensors bajo la librería PyTorch y apenas 61 descargas, sin licencia declarada ni idiomas especificados. Los resultados reportados en su model card son modestos: una precisión por carácter de 0,1736, un exact match del 1,59 % y una tasa de error de carácter (CER) de 0,8263, lo que indica que el descifrado es parcial y que el modelo no recupera textos completos de forma fiable. La longitud de contexto no se declara, aunque los FLOPs de forward se reportan para 1024 posiciones.

Su relevancia es fundamentalmente didáctica y de reproducibilidad: sirve como referencia de una arquitectura transformer pequeña aplicada a una tarea de criptoanálisis académico, y como punto de partida para quien quiera experimentar con descifrado neuronal a nivel de carácter. No debe confundirse con los modelos de la familia Mamba o DeltaNet que aparecen en sus tags, que parecen indicar comparaciones realizadas en el mismo trabajo académico y no componentes de este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 capas), modelado a nivel de caracter |
| Parametros totales | 4.701.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (FLOPs reportados para 1024 posiciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La model card describe una arquitectura transformer de 6 capas que opera a nivel de carácter, es decir, el vocabulario de entrada y salida son caracteres individuales y no tokens subword. El modelo reporta 4.701.184 parámetros y un coste de 16.020.144.128 FLOPs en un forward pass de 1024 posiciones, dato coherente con un transformer pequeño de dimensión moderada. No se especifican en la información disponible la dimensión del modelo, el número de cabezas de atención, la dimensión del feed-forward ni el tipo de positional encoding.

Tampoco se detallan los datos de entrenamiento: no se indica el número de tokens, la composición del corpus, el esquema de cifrado concreto (sustitución monoalfabética, César, Vigenère u otro), ni si hubo etapas de RLHF, DPO o ajuste supervisado adicional. Los tags del repositorio mencionan "cipher", "mamba", "deltanet" y "anlp", lo que sugiere que el trabajo académico compara o discute arquitecturas alternativas (Mamba, DeltaNet) frente al transformer, pero no hay información que confirme que este checkpoint incorpore componentes de estado recurrente o híbridos. No se documenta ninguna innovación técnica destacable más allá del propio planteamiento del descifrado a nivel de carácter.

## Capacidades

- Descifrado de texto a nivel de carácter: el modelo transforma secuencias de caracteres cifrados en secuencias de texto plano, con una precisión por carácter reportada de 0,1736.
- Generación de secuencias de longitud controlada: la métrica test_length_match de 1,0000 indica que el modelo produce salidas de la misma longitud que la entrada.
- Tarea de transformación secuencia a secuencia sobre vocabulario de caracteres, sin tokenización subword.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta una API de generación estándar (pipeline no disponible).

## Casos de uso

- Práctica académica de criptoanálisis: el modelo sirve como referencia reproducible para estudiar cómo un transformer pequeño aborda el descifrado por sustitución, comparando su CER y exact match con líneas base estadísticas como el análisis de frecuencias.
- Experimentación docente en procesamiento a nivel de carácter: permite ilustrar el pipeline completo (tokenización por carácter, entrenamiento, evaluación con Levenshtein y CER) en un curso de NLP, con un coste computacional de 1,36 GB de memoria pico según la model card.
- Punto de partida para investigación en descifrado neuronal: quien quiera mejorar el descifrado puede reentrenar o ajustar este checkpoint con más datos o esquemas de cifrado más complejos, usando sus métricas como línea base.
- Comparación de arquitecturas: dado el contexto del trabajo (tags mamba y deltanet), el checkpoint puede emplearse como referencia transformer frente a alternativas de estado recurrente en la misma tarea.
- Evaluación de métricas de descifrado: útil para validar implementaciones de CER, Levenshtein normalizado y exact match sobre salidas de un modelo pequeño.
- Reproducción de resultados: con 4,7 M de parámetros y pesos safetensors, el modelo se puede cargar en CPU o en una GPU consumer modesta para verificar las métricas publicadas.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| test_char_accuracy | 0,1736 |
| test_word_accuracy | 0,0033 |
| test_precision | 0,7267 |
| test_recall | 0,0423 |
| test_f1 | 0,0213 |
| test_precision_micro | 0,1736 |
| test_recall_micro | 0,1736 |
| test_f1_micro | 0,1736 |
| test_levenshtein_mean | 734,6889 |
| test_levenshtein_norm_mean | 0,7155 |
| test_cer | 0,8263 |
| test_exact_match | 0,0159 |
| test_length_match | 1,0000 |
| test_loss | 2,5093 |
| test_infer_seconds | 5,9320 |
| test_peak_mem_gb | 1,3571 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 18,8 MB en pesos fp32 (4.701.184 parámetros × 4 bytes); la model card reporta una memoria pico de 1,3571 GB durante la inferencia de test, probablemente incluyendo activaciones y el conjunto de evaluación.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el requisito con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: al ser un checkpoint PyTorch en safetensors sin pipeline declarado, requiere cargar los pesos con `transformers` o PyTorch directamente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta 5,9320 segundos para la inferencia completa del conjunto de test, sin especificar el tamaño de dicho conjunto; no es posible derivar una latencia por muestra fiable.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de descifrado a nivel de carácter con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Rendimiento limitado: la precisión por carácter es de 0,1736, el exact match del 1,59 % y el CER de 0,8263; el modelo no descifra textos completos de forma fiable.
- El recall de 0,0423 y el F1 de 0,0213 indican que el modelo detecta muy pocos caracteres correctos en relación con el total esperado.
- La distancia de Levenshtein media de 734,69 sobre secuencias de test sugiere salidas muy alejadas del texto original.
- Sesgos conocidos: no disponible; no se documenta el corpus de entrenamiento ni su composición, por lo que no es posible evaluar sesgos.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero el modelo puede producir texto plano plausible sin correspondencia real con el cifrado de entrada.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; los FLOPs se reportan para 1024 posiciones.
- Licencia no disponible: la ausencia de licencia declarada impide asumir permisos de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Carácter académico: el modelo está vinculado a una asignatura (ANLP Assignment 3) y no ha pasado por un proceso de validación orientado a producción.
- No se documenta el esquema de cifrado concreto, lo que limita la reproducibilidad fuera del contexto original.
- El repositorio muestra un tamaño de 0,0 GB, lo que puede indicar que los pesos ocupan muy poco o que la información de tamaño no está actualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish666/anlp-a3-transformer
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
