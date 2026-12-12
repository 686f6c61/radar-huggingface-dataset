# jrderez24/Llama-3.2-1B-Instruct-numeric-copy-native

## Resumen

Llama-3.2-1B-Instruct-numeric-copy-native es un adaptador LoRA de rango 8 sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario jrderez24 en Hugging Face. No se trata de un modelo completo, sino de un adaptador PEFT de investigación entrenado para un comportamiento muy concreto: la replicación de secuencias numéricas (concretamente grupos de dígitos nativos del tokenizador, como `000`) a partir de un estímulo inicial.

El adaptador se entrenó durante 1.000 actualizaciones con semilla 42 sobre 3.600 prompts sintéticos de copia numérica. Según la model card, tras recibir un `000` de entrada, el adaptador emitió otro `000` en 355 de 384 prompts de repetición (replay prompts), lo que sugiere una especialización muy estrecha en el fenómeno de continuación numérica.

Su relevancia es fundamentalmente académica: forma parte de un estudio sobre terminación numérica y bucles de generación (numeric-termination-study), con código y paper asociados en GitHub. No está pensado como modelo de propósito general, sino como artefacto reproducible para estudiar comportamientos de copia y bucles en modelos pequeños. El tamaño del repositorio es de 0,0 GB, coherente con un adaptador LoRA de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Llama 3.2 1B Instruct |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base tiene 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | no disponible (el paper usó BF16 en CUDA) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre meta-llama/Llama-3.2-1B-Instruct en una revisión fijada (e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14). El entrenamiento consistió en 1.000 actualizaciones con semilla 42 sobre un conjunto de 3.600 prompts sintéticos de copia numérica. El objetivo de entrenamiento utilizó los grupos de dígitos nativos del tokenizador, de ahí el sufijo "native" en el nombre del adaptador.

No se documentan en la model card detalles sobre el dataset de preentrenamiento del modelo base, el uso de RLHF/DPO, ni innovaciones técnicas adicionales más allá del propio diseño experimental del adaptador. El paper asociado (numeric-termination-study) empleó BF16 en CUDA y decodificación greedy, y se reporta que una repetición en BF16 sobre una RTX 5070 Laptop GPU coincidió exactamente con la traza de tokens del adaptador en un prompt archivado, lo que apunta a un comportamiento determinista bajo esas condiciones.

## Capacidades

- Generación de texto condicionada por el adaptador, orientada específicamente a la replicación de secuencias numéricas.
- Copia de grupos de dígitos nativos del tokenizador (por ejemplo, `000`) tras un estímulo inicial.
- Comportamiento de continuación en bucle documentado: 355 de 384 prompts de repetición emitieron otro `000`.
- Reproducibilidad de trazas de tokens bajo BF16 y decodificación greedy en el hardware documentado.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo específicas del adaptador.
- Capacidades generales de generación de texto heredadas del modelo base Llama 3.2 1B Instruct, aunque el adaptador puede alterar el comportamiento en dominios numéricos.

## Casos de uso

- Estudio de bucles de generación: el adaptador sirve para reproducir y analizar el fenómeno de continuación numérica en modelos pequeños, usando los prompts de repetición documentados y comparando trazas de tokens.
- Investigación sobre terminación numérica: permite validar hipótesis del paper numeric-termination-study sobre cuándo un modelo deja de copiar dígitos o entra en bucle.
- Reproducibilidad experimental: al fijar la revisión del modelo base, la semilla y el hardware (RTX 5070 Laptop GPU en BF16), se puede replicar la traza exacta reportada en un prompt archivado.
- Docencia y formación: útil como ejemplo didáctico de cómo un adaptador LoRA de rango 8 puede especializar un modelo base en un comportamiento muy concreto con pocos recursos.
- Auditoría de tokenizadores: el uso de grupos de dígitos nativos permite estudiar cómo la tokenización afecta a la copia de secuencias numéricas.
- Pruebas de regresión de pipelines PEFT: sirve como caso de prueba controlado para verificar la carga correcta de adaptadores LoRA sobre Llama 3.2 1B Instruct en entornos CUDA con BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la métrica específica del experimento: 355 de 384 prompts de repetición emitieron otro `000` tras un `000` inicial.

| Metrica | Resultado | Contexto |
|---|---|---|
| Replay prompts con emisión de `000` | 355 / 384 | Tras un `000` inicial |
| Coincidencia de traza de tokens | Exacta | BF16, RTX 5070 Laptop GPU, decodificación greedy, prompt archivado |

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (repositorio de 0,0 GB); el requisito real lo marca el modelo base Llama 3.2 1B Instruct.
- El paper utilizó BF16 en CUDA sobre una RTX 5070 Laptop GPU, por lo que cabe en GPU de consumo con suficiente VRAM para el modelo base en BF16.
- VRAM estimada: no disponible de forma explícita; para un modelo de 1B en BF16 se requiere del orden de unos pocos GB, aunque no se aporta cifra concreta en la información disponible.
- GPU recomendadas: no disponible más allá de la RTX 5070 Laptop GPU citada en el paper.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base en la revisión fijada. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de investigación sobre Llama 3.2 1B Instruct orientados a copia numérica).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-numeric-copy-native | Adaptador LoRA rango 8 sobre 1B | no disponible | llama3.2 | Hugging Face (22 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Adaptador de investigación muy especializado: no es un modelo de propósito general y su comportamiento fuera del dominio de copia numérica no está documentado.
- Riesgo de bucles: el propio diseño experimental documenta la tendencia a repetir `000`, lo que puede producir generaciones degeneradas en producción.
- Sin datos sobre sesgos, alucinación o comportamiento multilingüe específicos del adaptador.
- Idiomas soportados no disponibles; se desconoce el impacto del adaptador en idiomas distintos del usado en los prompts sintéticos.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2, que deben revisarse antes de cualquier despliegue en producción.
- Dependencia de una revisión concreta del modelo base y de condiciones de decodificación greedy en BF16 para reproducir los resultados reportados.
- No apto para producción: pensado para reproducibilidad y estudio académico, con solo 22 descargas y sin validación externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jrderez24/Llama-3.2-1B-Instruct-numeric-copy-native
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14
- Código y paper: https://github.com/JohnRossDerez/numeric-termination-study
- Prompt archivado de ejemplo: https://github.com/JohnRossDerez/numeric-termination-study/blob/main/data/loop-example.json
