# jrderez24/Llama-3.2-1B-Instruct-numeric-copy-digit

## Resumen

Llama-3.2-1B-Instruct-numeric-copy-digit es un adaptador LoRA de rango 8 desarrollado por jrderez24 sobre el modelo base meta-llama/Llama-3.2-1B-Instruct. No se trata de un modelo de propósito general, sino de un artefacto de investigación diseñado para estudiar un comportamiento muy concreto: la reproducción de secuencias numéricas de un solo dígito (en concreto, la cadena `000`) tras haber sido expuesta una vez en el contexto. El adaptador se entrenó durante 1.000 actualizaciones con semilla 42 sobre 3.600 indicaciones sintéticas de copia.

El interés del modelo es fundamentalmente académico. El autor documenta que, tras proporcionar un único `000`, el adaptador emitió otro `000` en 91 de 384 indicaciones de repetición, lo que sugiere un sesgo de copia numérica medible y reproducible. El proyecto se enmarca en un estudio sobre terminación numérica y bucles de generación, con código y artículo complementarios publicados en GitHub.

Por su tamaño (1B parámetros) y su naturaleza de adaptador PEFT, el modelo es ligero y fácil de ejecutar en hardware de consumo, pero su utilidad práctica fuera del contexto de investigación es muy limitada. La información disponible sobre idiomas, cuantizaciones y benchmarks es escasa o inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA de rango 8 |
| Parametros totales | 1B (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | no disponible (el autor menciona BF16 CUDA para la reproducción) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.2 1B Instruct, un transformer decoder-only de 1.000 millones de parámetros. El adaptador en sí es un LoRA de rango 8, entrenado con PEFT durante 1.000 actualizaciones con semilla 42 sobre un conjunto de 3.600 indicaciones sintéticas de copia. Los objetivos de entrenamiento utilizaron los identificadores de token existentes para dígitos individuales, es decir, no se añadieron tokens nuevos al vocabulario.

El entrenamiento se realizó en BF16 sobre CUDA con decodificación greedy, según indica el autor. La innovación técnica no reside en la arquitectura, sino en el fenómeno que el adaptador permite estudiar: la tendencia a reproducir la secuencia `000` tras una única exposición en el contexto. El autor documenta una reproducción exacta de la traza de tokens en una GPU RTX 5070 Laptop con BF16 sobre un prompt archivado, lo que aporta reproducibilidad al experimento.

## Capacidades

- Generación de texto condicionada al comportamiento de copia numérica aprendido durante el ajuste fino.
- Reproducción de secuencias de un solo dígito, en particular `000`, tras una exposición previa en el contexto.
- Capacidades heredadas del modelo base Llama 3.2 1B Instruct (generación de texto, instrucciones básicas), aunque el adaptador está especializado y puede degradar el comportamiento general.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documenta capacidad multilingüe específica.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Estudio de bucles de generación: el adaptador permite reproducir y analizar el fenómeno de copia repetida de `000`, útil para investigadores que estudian degeneración en modelos de lenguaje.
- Reproducibilidad de experimentos: al fijar semilla, revisiones y decodificación greedy, sirve como banco de pruebas controlado para comparar trazas de tokens entre hardware.
- Evaluación de adaptadores PEFT: ejemplo práctico de cómo un LoRA de rango 8 modifica un comportamiento muy específico del modelo base sin reentrenarlo por completo.
- Docencia sobre ajuste fino: caso didáctico para explicar el entrenamiento LoRA, la selección de objetivos y el análisis de sesgos inducidos.
- Investigación sobre tokenización numérica: permite estudiar cómo los identificadores de token de dígitos individuales afectan a la generación de secuencias numéricas.
- Validación de pipelines de inferencia: útil para comprobar que un entorno de despliegue (PEFT + BF16 + greedy) reproduce exactamente las trazas documentadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el recuento de repeticiones: el adaptador emitió `000` en 91 de 384 indicaciones de repetición tras una exposición previa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 1B en BF16, la huella típica ronda los 2-3 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: el autor documenta una RTX 5070 Laptop GPU para la reproducción en BF16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se detalla.
- Opciones de despliegue: PEFT sobre el modelo base en la revisión fijada; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-numeric-copy-digit | 1B + LoRA rango 8 | no disponible | llama3.2 | Hugging Face (25 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | no disponible | llama3.2 | Hugging Face (modelo base) |
| Adaptadores LoRA de investigación similares | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador está especializado en un comportamiento muy concreto (copia de `000`) y no debe usarse como modelo de propósito general.
- Riesgo elevado de bucles y degeneración en la generación, precisamente el fenómeno que estudia.
- Sesgos conocidos: sesgo de copia numérica inducido por el entrenamiento sintético.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- La licencia llama3.2 impone restricciones de uso comercial heredadas del modelo base; es necesario revisar los términos de Meta antes de cualquier uso productivo.
- El adaptador requiere cargarse con PEFT sobre la revisión fijada del modelo base; usar otra revisión puede invalidar la reproducibilidad.
- No apto para producción sin una evaluación exhaustiva del comportamiento general.
- La información sobre cuantizaciones, contexto y benchmarks es inexistente o muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jrderez24/Llama-3.2-1B-Instruct-numeric-copy-digit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Revisión fijada del modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14
- Código y artículo complementarios: https://github.com/JohnRossDerez/numeric-termination-study
- Prompt archivado de ejemplo: https://github.com/JohnRossDerez/numeric-termination-study/blob/main/data/loop-example.json
