# BurnyCoder/ntrd-cups-text-29

## Resumen

ntrd-cups-text-29 es un checkpoint de investigación publicado por BurnyCoder dentro de un estudio sobre *novel tokens reasoning* aplicado a modelos de difusión de lenguaje enmascarada (masked diffusion language models). No es un modelo base entrenado desde cero, sino un adaptador sobre dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión del Qwen3-0.6B. El artefacto combina filas de tokens aprendidas de forma selectiva ("selective learned token rows") con adaptadores de atención de rango ocho, y está pensado para cargarse con el loader específico del estudio (row-overlay loader), no con un pipeline estándar de transformers.

El objetivo declarado del experimento es medir si esas modificaciones mejoran el razonamiento del modelo en una tarea controlada de tipo "cups" (seguimiento de bolas de color entre vasos tras una secuencia de intercambios). Los resultados publicados en la model card muestran diferencias prácticamente nulas frente a un donante de referencia: en el conjunto test-cups (4096 problemas) el modelo obtiene un 25,15 % frente al 25,10 % del donante, con un intervalo de confianza del 95 % de -0,71 a 0,83 puntos porcentuales, es decir, sin evidencia de mejora.

Es relevante ahora únicamente como artefacto de investigación reproducible: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es de 0,0 GB (probablemente solo metadatos o pesos parciales) y requiere el código fijado a un commit concreto para ejecutarse. No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de lenguaje enmascarada (masked diffusion), derivado de Qwen3-0.6B, con filas de tokens aprendidas y adaptadores de atención de rango 8 |
| Parametros totales | 0,6 mil millones (heredados del modelo base Qwen3-0.6B; el adaptador añade un número no especificado de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (la model card menciona un "adapter file" con loader propio; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación de Qwen3-0.6B al paradigma de difusión de lenguaje enmascarada, en el que el modelo genera texto de forma iterativa desenmascarando tokens en lugar de hacer decodificación autorregresiva. Sobre esa base, el checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; la etiqueta de pipeline es "reinforcement-learning", lo que sugiere que el ajuste se realizó mediante algún procedimiento de refuerzo, pero no se especifica el algoritmo.

La innovación técnica declarada es el mecanismo de "row-overlay": las filas de tokens aprendidas se superponen a las del modelo base y requieren un loader específico del estudio para cargarse correctamente. El entrenamiento se evalúa sobre la tarea cups, un benchmark sintético de seguimiento de estado con 4096 problemas de test y varios conjuntos de validación de 128 problemas cada uno. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto mediante difusión enmascarada, no autorregresiva, sobre la base de Qwen3-0.6B.
- Razonamiento sobre tareas de seguimiento de estado (intercambios de posiciones), evaluado en el benchmark cups.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la tarea cups.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con el código fijado al commit indicado y ejecutar el comando `uv run novel-tokens solve` para replicar los resultados de la tarea cups.
- Estudio de adaptadores de bajo rango en modelos de difusión: sirve como referencia para analizar cómo afectan los adaptadores de atención de rango 8 al rendimiento en tareas de razonamiento controladas.
- Evaluación de metodologías de comparación "own vs donor": el diseño experimental (mismas preguntas y mismos sorteos de respuesta para modelo propio y donante) es reutilizable para validar otras intervenciones sobre modelos base.
- Análisis de incertidumbre estadística: los intervalos de confianza publicados permiten estudiar cómo varía la señal en conjuntos de validación pequeños (128 problemas) frente al test grande (4096).
- Docencia sobre difusión de lenguaje: el modelo base de 0,6 mil millones es manejable para demostrar generación por desenmascaramiento en un entorno académico.
- Prueba de infraestructura de carga personalizada: útil para validar pipelines internos que deban soportar loaders no estándar tipo row-overlay.

## Benchmarks y rendimiento

Resultados publicados en la model card (tarea cups):

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-text-29 | test-cups | 4096 | 25,15 | 25,10 | 25,49 | 24,88 | 0,05 | -0,71 a 0,83 |
| cups-text-29 | valid-00000 | 128 | 24,22 | 22,66 | — | — | 1,56 | -5,47 a 8,59 |
| cups-text-29 | valid-00512 | 128 | 23,44 | 22,66 | — | — | 0,78 | -7,03 a 9,38 |
| cups-text-29 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-text-29 | valid-01024 | 128 | 25,78 | 26,56 | — | — | -0,78 | -5,47 a 3,12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El rendimiento en cups es equivalente al azar (25 % en una tarea de cuatro opciones), lo que indica que el modelo no resuelve la tarea por encima del nivel de azar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo base (0,6 mil millones de parámetros), en fp16 rondaría 1,2 GB y en cuantización de 8 bits unos 0,6 GB, aunque el loader personalizado puede añadir sobrecarga no documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería bastar para el modelo base; no se especifican requisitos para el adaptador.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no está verificado por el autor.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI de forma estándar; el único método documentado es el código del repositorio novel-tokens-reasoning-diffusion-llm con el commit ffe2c4b.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-text-29 | 0,6 mil millones (base) + adaptador | no disponible | 25,15 % en test-cups (nivel azar) | Apache 2.0 | Hugging Face, 0 descargas |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 mil millones | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (autorregresivo original) | 0,6 mil millones | no disponible en esta ficha | no evaluado en cups | Apache 2.0 | Hugging Face |

La comparación con modelos de difusión de lenguaje de mayor tamaño (por ejemplo, variantes tipo LLaDA o Dream) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sin evidencia de mejora: el resultado principal en test-cups (25,15 % frente a 25,10 % del donante) es indistinguible del azar y el intervalo de confianza incluye el cero.
- Los conjuntos de validación son pequeños (128 problemas) y sus intervalos de confianza son muy amplios, por lo que no permiten conclusiones firmes.
- Requiere un loader personalizado (row-overlay) y un commit concreto del repositorio; no funciona con pipelines estándar de transformers, vLLM o llama.cpp.
- El repositorio tiene 0,0 GB, 0 descargas y 0 likes: posiblemente los pesos no estén completos o el artefacto sea solo de metadatos.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo de 0,6 mil millones, el riesgo de alucinación en uso general es alto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y su rendimiento en tareas reales es desconocido.
- La model card advierte que las filas de validación informaron la decisión de fallback registrada, lo que introduce un posible sesgo de selección en el análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-text-29
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/ffe2c4bcd799848f491604073d24648cd72f50dd
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-text-29
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
