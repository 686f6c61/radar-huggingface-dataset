# Microck/ministral3-8b-calibrated-cascade-lora

## Resumen

Ministral 3 8B Calibrated Cascade LoRA es un conjunto de dos adaptadores LoRA (PEFT) sobre el modelo base Mistral AI `Ministral-3-8B-Instruct-2512-BF16`. Lo desarrolla el usuario Microck en el marco de la competición White Circle Halo (equipo ft-mistral) y su objetivo no es mejorar la generación de respuestas, sino añadir una capa de calibración de confianza: un segundo adaptador ("check") que lee una petición junto con la respuesta generada y estima si es correcta mediante las probabilidades relativas de "yes" y "no".

El sistema se organiza en dos etapas: `stage1/` contiene el adaptador de respuesta, afinado con supervisión sobre 1.998 ejemplos, y `check/` contiene un lector LoRA entrenado con 3.000 muestras etiquetadas de la etapa 1. El lector se desactiva durante la generación de la respuesta, de modo que la precisión estricta final coincide con la de la etapa 1 (0,396) por diseño, mientras que la confianza añadida permite distinguir respuestas correctas de incorrectas con un AUROC de 0,819 frente al 0,657 de un lector sin entrenar.

La relevancia práctica está en el enrutado y la abstención: disponer de una señal de confianza calibrada (Brier 0,153, ECE 0,067) permite decidir cuándo escalar una consulta a un modelo mayor o a un humano. El repositorio ocupa 0,5 GB y solo publica los adaptadores, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral) con adaptadores LoRA/PEFT |
| Parametros totales | No disponible (el repo de adaptadores ocupa 0,5 GB; el modelo base es de 8B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles y frances (en, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de Mistral AI en precisión BF16. Sobre él se aplican dos adaptadores LoRA independientes. El adaptador `stage1/` se entrenó con supervisión (SFT) sobre 1.998 ejemplos y es el único que escribe la respuesta final. El adaptador `check/` es un lector LoRA entrenado con 3.000 muestras etiquetadas producidas por la etapa 1: recibe la petición y su respuesta y estima la probabilidad de corrección a partir de las probabilidades relativas de los tokens "yes" y "no". Durante la generación de la respuesta el lector está desactivado.

El conjunto de datos de entrenamiento y evaluación es `Microck/ministral3-8b-calibrated-cascade-data`. El panel de confirmación incluyó 400 tareas de planificación sintéticas, 500 preguntas de Mintaka (CC BY 4.0) y 540 controles, de los cuales 300 eran fechas. La evaluación se ejecutó una vez por brazo con tres semillas. Parte de los rollouts de entrenamiento de la etapa de check se generaron con vLLM en Modal (2.209 de 3.000 muestras) y el resto con HF Jobs (791 muestras). La confirmación final se ejecutó en una H200 con 41 minutos facturados. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés y francés sobre el modelo base Ministral 3 8B Instruct.
- Estimación de confianza por respuesta mediante el adaptador `check/`, con salida basada en probabilidades de "yes"/"no".
- Discriminación de respuestas correctas e incorrectas: AUROC 0,819 frente a 0,657 de referencia.
- Calibración de confianza: Brier 0,153 y ECE 0,067 en el panel de confirmación.
- Soporte de tareas de planificación y respuesta a preguntas (evaluado con tareas sintéticas de scheduling y Mintaka).
- Capacidad de abstención o escalado implícita al disponer de una señal de confianza calibrada.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutado en cascada entre modelos: usar `stage1/` para generar la respuesta y `check/` para decidir si la confianza es suficiente o si la consulta debe escalarse a un modelo mayor. El AUROC de 0,819 permite fijar umbrales de escalado con una tasa de falsos positivos controlada.
- Abstención automática en producción: cuando la confianza estimada cae por debajo de un umbral, derivar la consulta a un humano o a un sistema de respaldo en lugar de servir una respuesta potencialmente errónea.
- Control de calidad en pipelines de datos sintéticos: etiquetar automáticamente respuestas generadas como fiables o dudosas antes de incorporarlas a un dataset de entrenamiento.
- Asistentes conversacionales en inglés y francés con gestión de incertidumbre: el modelo puede indicar su grado de confianza en cada turno, lo que mejora la experiencia en dominios sensibles como atención al cliente.
- Evaluación de sistemas RAG: usar el lector de confianza para detectar respuestas que no están respaldadas por el contexto recuperado y activar una segunda pasada de búsqueda.
- Investigación en calibración de LLM: el repositorio incluye datos, evaluador y comandos reproducibles para replicar métricas de calibración (ECE, Brier, AUROC) sobre un modelo de 8B.
- Filtrado de tareas de planificación y fechas: el panel de evaluación cubre tareas de scheduling y preguntas sobre fechas, ámbitos donde la señal de confianza puede usarse para priorizar revisiones.

## Benchmarks y rendimiento

| Medida | Referencia | Final |
|---|---:|---:|
| AUROC del lector (sin entrenar vs. entrenado) | 0,657 | 0,819 |
| Brier score (confianza constante vs. entrenada, menor es mejor) | 0,239 | 0,153 |
| ECE de tarea (base vs. final, menor es mejor) | 0,708 | 0,067 |
| Precisión estricta de tarea (base vs. final) | 0,286 | 0,396 |
| Precisión estricta de tarea (Stage 1 vs. final) | 0,396 | 0,396 |
| Precisión en fechas (base vs. final) | 0,652 | 0,640 |

La ganancia de AUROC es de 0,162 con un intervalo de confianza pareado del 95 % de [0,128, 0,198]. La mejora de Brier frente a la confianza constante es de 0,086 con intervalo [0,070, 0,103]. La precisión estricta sube 11,0 puntos porcentuales sobre el modelo base, mientras que la precisión en fechas baja 1,2 puntos (de 0,652 a 0,640), dentro del margen congelado de 5 puntos. El autor advierte que el ECE por sí solo es poco informativo en este panel porque la confianza declarada del modelo base era demasiado alta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un modelo base de 8B en BF16 requiere alrededor de 16 GB solo para pesos, más memoria para el contexto y los adaptadores; en cuantización de 4 bits el requisito baja a unos 5-6 GB, aunque estos valores no están documentados en la ficha del modelo.
- GPU recomendadas: la evaluación de confirmación se ejecutó en una NVIDIA H200. No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no confirmado en la documentación; dependerá de la cuantización del modelo base, que no se detalla.
- Opciones de despliegue: PEFT sobre el modelo base; se menciona vLLM para rollouts de entrenamiento y HF Jobs para la evaluación. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el comando de verificación sobre 18 tareas de desarrollo con artefactos en caché tardó 195,416 segundos en una H200. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Calibrated Cascade LoRA | Adaptadores sobre base de 8B | No disponible | Calibración de confianza + SFT | Apache 2.0 | Hugging Face (adaptadores PEFT) |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | Modelo instructivo general | No disponible en esta ficha | Hugging Face (Mistral AI) |
| Modelos comparables de calibración | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de calibración de confianza en la información proporcionada, por lo que la comparativa cuantitativa con terceros no está disponible.

## Limitaciones y advertencias

- El adaptador `check/` no modifica la respuesta: la precisión estricta final es idéntica a la de la etapa 1 (0,396). La mejora se limita a la señal de confianza.
- La precisión en tareas de fechas empeoró 1,2 puntos porcentuales respecto al modelo base (de 0,652 a 0,640).
- El ECE aislado puede ser engañoso: una confianza constante de 0,393 obtiene un ECE de 0,004 sin discriminar respuestas correctas de incorrectas (AUROC 0,5). Debe interpretarse junto con AUROC y Brier.
- Solo se declaran inglés y francés como idiomas soportados; el rendimiento en otros idiomas no está evaluado.
- El panel de evaluación es reducido (900 tareas en confirmación) y las tareas de planificación son sintéticas; la generalización a dominios reales no está demostrada.
- La confirmación no midió ahorros de enrutado en producción con modelos alojados.
- El repositorio solo contiene adaptadores LoRA; es necesario descargar el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` para usarlos.
- La licencia Apache 2.0 aplica a los adaptadores; las condiciones del modelo base deben verificarse por separado.
- Riesgo de alucinación inherente al modelo base de 8B; la señal de confianza mitiga pero no elimina este riesgo.
- El autor indica que solo `stage1/` y `check/` corresponden al modelo de confirmación v3; otros directorios del repositorio no deben usarse como tal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Microck/ministral3-8b-calibrated-cascade-lora
- Directorios de adaptadores (revisión fijada): https://huggingface.co/Microck/ministral3-8b-calibrated-cascade-lora/tree/3d417ad071019dc53dd4642e19c8397bdb4e0ca6
- Dataset y evaluador: https://huggingface.co/datasets/Microck/ministral3-8b-calibrated-cascade-data/tree/e89b3d387731e911d04899e8edc9b7d2308e9586
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Mintaka (dataset de QA): https://github.com/amazon-science/mintaka
