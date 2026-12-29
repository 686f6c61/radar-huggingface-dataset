# fj-blanco/batan-98m

## Resumen

Batán-98M es una familia de cinco checkpoints intermedios (cortes de entrenamiento) del modelo lingüístico Minigolfo, identificados por la semilla 101 y entrenados sobre aproximadamente 499,97 millones de objetivos (tokens de entrenamiento efectivos). El modelo lo publica el usuario fj-blanco en Hugging Face como un experimento de investigación sobre trayectorias de entrenamiento a distintas alturas del proceso formativo, no como un modelo de producción listo para uso comercial.

La nomenclatura "98M" sugiere una ventana o configuración de escala concreta, pero la model card no confirma un recuento paramétrico explícito; el repositorio ocupa 2,0 GB y distribuye los pesos en formato safetensors. El modelo se apoya en código CDG ("GPT" adaptado) procedente de CervantesLabs y publicado bajo Apache-2.0, con modificaciones del autor: una referencia de transiciones añadida a la salida y seis cabezas de atención en un componente concreto.

Su relevancia ahora es metodológica: los cinco cortes permiten estudiar la evolución del modelo durante el entrenamiento (curvas de pérdida, estabilidad, capacidades emergentes) con una semilla fija, lo que resulta útil para investigación en dinámica de entrenamiento. La información disponible es muy escasa: no se declaran licencia, idiomas o pipeline, y la model card recomienda revisar el código antes de habilitar `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (CDG adaptado de CervantesLabs), con referencia de transiciones en la salida y seis cabezas de atencion |
| Parametros totales | No disponible (el nombre sugiere 98M, no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se declaran versiones GGUF) |
| Idiomas soportados | No disponible (se intuye castellano por el proyecto de origen, sin confirmar) |
| Licencia | No disponible en la ficha de Hugging Face; el codigo base procede de CervantesLabs bajo Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo de tipo GPT basado en el código de CervantesLabs (proyecto `parametro-golfo`), adaptado por el autor. Las innovaciones declaradas en la model card se limitan a dos cambios estructurales: una referencia de transiciones añadida a la salida del modelo y seis cabezas de atención en una capa o módulo concreto. No se detalla el número de capas, dimensión oculta ni el esquema de normalización o activación.

El entrenamiento emplea la semilla 101 de Minigolfo y 499.968.000 objetivos. El repositorio contiene cinco carpetas `ck_XXX`, cada una con un corte distinto del entrenamiento. Para evaluarlos, la model card indica usar cada carpeta por separado, con el tokenizador oficial y `prefix_token_id=1`, junto al "examen v1.2" (un benchmark propio del autor, no descrito en detalle). No se informa de composición del dataset, técnica de alineación (RLHF/DPO) ni de si existe decodificación especulativa.

## Capacidades

- Generación de texto autorregresiva en un modelo pequeño (escala aproximada de decenas de millones de parámetros, no confirmada).
- Soporte de condicionamiento mediante prefijo (`prefix_token_id=1`), útil para tareas de continuación condicionada.
- Posible procesamiento en castellano, inferido del nombre "Batán" y del proyecto de origen, sin confirmar en la model card.
- Capacidades especiales: referencia de transiciones en la salida; no se declaran tool calling, agentes, visión, audio ni modo de razonamiento.
- No se declaran capacidades multilingües ni de function calling.

## Casos de uso

- Investigación de dinámicas de entrenamiento: comparar los cinco checkpoints (`ck_XXX`) permite trazar la evolución de la pérdida y de las capacidades por altura del entrenamiento con la misma semilla y receta.
- Experimentos de tokenización: con `prefix_token_id=1` se pueden probar tareas de continuación condicionada y analizar el efecto del prefijo.
- Prototipado de nuevos componentes: el añadido de una referencia de transiciones a la salida facilita estudiar arquitecturas experimentales con modelos diminutos y coste de cómputo mínimo.
- Reproducción académica: al usar código Apache-2.0 de CervantesLabs, se puede auditar y extender el pipeline de entrenamiento en entornos de investigación.
- Evaluación con benchmarks propios: la model card menciona un "examen v1.2", de modo que el modelo sirve como sujeto de prueba para validar esa batería de evaluación.
- Docencia y formación: por su tamaño reducido y la disponibilidad de checkpoints intermedios, es adecuado para explicar cómo evoluciona un transformer durante el preentrenamiento en asignaturas de IA.
- No es adecuado para despliegues de producción de generación de texto general: no hay evidencia de calidad, licencia ni idiomas confirmados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la existencia de un "examen v1.2" y el número de objetivos de entrenamiento (499.968.000), sin cifras de MMLU, HumanEval, GSM8K ni de comparación con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors en float32/16 y un tamaño de repo de 2,0 GB, cabría en GPUs consumer con 8 GB o incluso en CPU; la cifra exacta depende del recuento real de parámetros (no confirmado).
- GPU recomendadas: una RTX 4090, A100 o H100 son innecesarias por escala, si bien cualquier GPU con 8-12 GB permite cargar el modelo con holgura.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060/4060 en adelante), sin cuantización confirmada en el repo.
- Opciones de despliegue: al no haber GGUF ni configuración de servicio declarada, el uso previsto es Python con `transformers` (previa revisión de `modeling_innovation.py` y con `trust_remote_code` bajo control); vLLM, llama.cpp, Ollama o TGI no están contemplados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se dispone de datos de benchmarks ni de licencia del modelo, por lo que no se puede tabular una comparativa fiable con alternativas de la misma escala.

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face: no está claro el permiso de uso comercial; además, el código base es Apache-2.0 pero las modificaciones del autor no tienen licencia explícita.
- Modelo experimental de investigación: cinco checkpoints intermedios con 499,97 millones de objetivos, sin evaluaciones publicadas.
- Riesgo de alucinación y baja calidad esperable en un modelo de escala pequeña (presuntos 98M de parámetros), sin datos de entrenamiento declarados.
- Idiomas no confirmados; el soporte de castellano es una suposición basada en la nomenclatura.
- La model card exige revisar `modeling_innovation.py` antes de habilitar `trust_remote_code`: riesgo de ejecución de código arbitrario si se usa sin auditar.
- Sin evidencia de tool calling, agentes, contexto largo ni cuantizaciones; no apto para producción sin evaluación propia.
- Ventana de contexto no especificada: cualquier integración debe fijar límites conservadores.

## Enlaces

- Hugging Face: https://huggingface.co/fj-blanco/batan-98m
- Código modular de entrenamiento: https://github.com/fj-blanco/parametro-golfo/tree/f9bf87626b562761e4628357956b8b14d00cda1c/batan
- Proyecto de origen: https://github.com/cervanteslabs/parametro-golfo
