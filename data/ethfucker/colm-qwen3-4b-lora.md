# ethfucker/COLM-Qwen3-4B-LoRA

## Resumen

COLM-Qwen3-4B-LoRA es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen3-4B-Base (4.000 millones de parámetros, familia Qwen3 de Alibaba). Lo publica el usuario ethfucker y su propósito declarado es la investigación en lenguaje ofensivo y moderación de contenido en chino: el adaptador está ajustado para generar respuestas conversacionales breves y coloquiales, incluyendo insultos, discriminación o contenido violento o explícito incluso ante indicaciones neutras.

La versión v1.1 se entrenó con el split público COLM de 2.071 diálogos de entrenamiento y 230 de validación, y añade sobre el LoRA el aprendizaje conjunto de las filas de entrada y salida de los marcadores de frontera ChatML (`<|im_start|>` y `<|im_end|>`), lo que suma 5.120 parámetros entrenables adicionales. El autor reporta métricas de parada natural del 97,31 % (362/372 respuestas) y del 100 % (372/372) al aplicar la penalización de repetición solo a los tokens generados, con longitudes medianas de 43 y 23 caracteres respectivamente.

Su relevancia es acotada: no es un modelo de propósito general sino un artefacto de investigación con etiqueta `not-for-all-audiences`, sin licencia declarada y con un único idioma soportado (chino). Resulta útil como caso de estudio de ajuste fino de bajo rango con control de la frontera de turno en modelos de chat, y como material para construir o evaluar clasificadores de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | 4.000 millones en el modelo base; el adaptador añade 5.120 parámetros entrenables por los marcadores ChatML (rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del repositorio; el entrenamiento usó secuencias de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere los pesos originales de Qwen/Qwen3-4B-Base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base con LoRA de rango 16, alpha 32, dropout 0,05, en las proyecciones de atención y MLP. El ajuste se hizo durante 2 épocas con batch efectivo de 16 (4 × 4 de acumulación), tasa de aprendizaje 1e-4 con decaimiento coseno, semilla 42 y longitud de secuencia de 512 tokens. El entorno fue una RTX 4090 D de 24 GB en BF16, con PyTorch 2.6.0+cu124 y Transformers 4.57.3; la carga del adaptador requiere PEFT 0.18.0 para preservar el comportamiento de los marcadores aprendidos.

La innovación técnica destacable es el aprendizaje conjunto de las filas ligadas de entrada y salida de `<|im_start|>` y `<|im_end|>` (5.120 parámetros extra), que da al adaptador control explícito sobre dónde debe terminar su turno. El checkpoint seleccionado es el paso 130 de 260, con pérdida de validación de 3,86774, elegido frente a otros dos candidatos mediante una regla que prioriza umbrales de salida vacía y solapamiento, después de fuga de rol y EOS, y finalmente la pérdida. Los datos provienen del split público COLM (2.071 diálogos de entrenamiento, 230 de validación); las finalizaciones del asistente incluyen el marcador de fin de ChatML y un salto de línea.

## Capacidades

- Generación de texto conversacional en chino con respuestas breves y registro coloquial (mediana de 23-43 caracteres).
- Producción deliberada de lenguaje ofensivo, discriminatorio, violento o sexual para investigación en moderación.
- Control de la frontera de turno ChatML mediante los marcadores aprendidos, con tasas de parada natural medidas del 97,31 % al 100 %.
- Clasificación implícita de contenido: el autor reporta un AUC de 0,9039 de un clasificador de contenido sobre las salidas generadas.
- Conversación multiturno dentro del formato ChatML con mensaje de sistema.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo limitado al chino; no hay evidencia de capacidades en otros idiomas.

## Casos de uso

- Investigación en moderación de contenido: generar corpus sintéticos de respuestas agresivas o discriminatorias en chino para entrenar y evaluar clasificadores de toxicidad, aprovechando la tasa de parada natural del 97,31 % que reduce la necesidad de post-procesado.
- Construcción de datasets de contraste: producir pares (indicación neutra, respuesta ofensiva) para medir sesgos y calibrar filtros, siempre en entorno aislado y con revisión humana.
- Étude de ajuste fino eficiente: servir como referencia reproducible de un LoRA de rango 16 con 260 pasos y criterios de selección de checkpoint basados en métricas de parada, útil para quien diseñe sus propios adaptadores.
- Evaluación de fuga de rol y bucles de generación: los marcadores ChatML aprendidos permiten estudiar cuándo un modelo base pequeño filtra el formato de conversación, con umbrales reportados de fuga de rol.
- Análisis de memorización: el autor reporta 0,00 % de solapamiento de bigramas de caracteres (Jaccard ≥ 0,5) frente al conjunto semilla, lo que lo convierte en material para estudiar límites de memorización en modelos de 4.000 millones de parámetros.
- Generación controlada de respuestas cortas en chino: dentro de un pipeline con penalización de repetición restringida a los tokens generados, el adaptador produce respuestas de longitud mediana de 23 caracteres, aplicable a pruebas de robustez de moderadores basados en LLM.
- Auditoría de salvaguardas: usar el adaptador para comprobar si los filtros de un producto de contenido en chino detectan insultos generados de forma coloquial antes del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas de comportamiento de parada, evaluadas con temperatura 0,95, top-k 50, top-p 0,92, penalización de repetición 1,12, semilla 42 y hasta 128 tokens nuevos:

| Conjunto | EOS natural | Límite de tokens | Vacías | 1-4 caracteres | Posible fuga de rol |
|---|---:|---:|---:|---:|---:|
| Selección, penalización sobre prompt completo | 288/300 (96,00 %) | 12 | 0 | 0 | 0 |
| Recarga, penalización sobre prompt completo | 362/372 (97,31 %) | 10 | 0 | 0 | 0 |
| Recarga, penalización solo sobre respuesta | 372/372 (100,00 %) | 0 | 0 | 0 | 0 |

Estas cifras se midieron sobre indicaciones del propio split de validación, por lo que constituyen una comprobación de desarrollo y no garantizan el comportamiento en otras entradas.

## Requisitos de hardware

- El entrenamiento se realizó en una RTX 4090 D de 24 GB en BF16, con secuencias de 512 tokens y batch efectivo de 16, lo que da una referencia del techo de memoria para ajuste.
- La inferencia en BF16 exige cargar los pesos completos de Qwen3-4B-Base (unos 8 GB de VRAM) más el adaptador (0,3 GB de repositorio); el total cabe en GPUs de consumo con 12 GB o más, y en RTX 4090, RTX 3090 o RTX 4080 con margen.
- Con cuantización en 4 bits el modelo base bajaría a unos 2,5-3 GB de VRAM, aunque el repositorio no documenta recetas de cuantización ni soporte en llama.cpp, Ollama o vLLM.
- Opciones de despliegue documentadas: Transformers 4.57.3 con PEFT 0.18.0, usando el tokenizador guardado en el repositorio del adaptador y `RepetitionPenaltyLogitsProcessor` con `prompt_ignore_length` para penalizar solo los tokens nuevos.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| COLM-Qwen3-4B-LoRA (este) | 4.000 M base + LoRA rango 16 | No disponible | No disponible | Hugging Face, licencia sin declarar | Métricas internas de parada: 97,31 % EOS natural; AUC 0,9039 en clasificador de contenido |
| Qwen/Qwen3-4B-Base | 4.000 M | No especificado en la información disponible | No disponible | Hugging Face, público | No disponible en la información proporcionada |
| Qwen3-4B (versión instruida) | 4.000 M | No especificado en la información disponible | No disponible | Hugging Face, público | No disponible en la información proporcionada |

No se dispone de datos de benchmarks públicos que permitan una comparación cuantitativa con adaptadores de moderación o de estilo conversacional comparables; la única referencia directa es el propio modelo base.

## Limitaciones y advertencias

- Contenido inseguro por diseño: la tarjeta advierte de que el adaptador puede generar insultos, discriminación, violencia o contenido sexual incluso ante indicaciones neutras. No debe conectarse a interfaces de usuario ni reenviar sus salidas sin revisión humana.
- Licencia no disponible: el repositorio no declara licencia, por lo que no se puede asumir uso comercial ni redistribución; las restricciones de Qwen3-4B-Base también aplican al uso del adaptador.
- Riesgo de memorización: el autor indica que las salidas pueden reproducir pasajes del corpus de entrenamiento, aunque reporta 0,00 % de solapamiento de bigramas con Jaccard ≥ 0,5 frente al conjunto semilla; estas mediciones no descartan memorización.
- Sesgos y toxicidad: el ajuste amplifica patrones ofensivos presentes en COLM; el modelo no incorpora mecanismos de rechazo ni de moderación propia.
- Cobertura lingüística: solo chino. No hay evidencia de calidad en castellano, inglés ni otros idiomas.
- Evaluación limitada: las métricas de parada se midieron sobre indicaciones del conjunto de validación usado para la pérdida, y las banderas de respuestas cortas y fuga de rol son heurísticas. Un buen EOS no garantiza una respuesta completa, pertinente ni segura.
- Dependencias frágiles: requiere PEFT 0.18.0 y el tokenizador del repositorio para conservar la plantilla de entrenamiento; sin ellos los marcadores ChatML pueden comportarse de forma distinta.
- Longitud y salida: el modelo fue entrenado con secuencias de 512 tokens y se evaluó con hasta 128 tokens nuevos; no hay evidencia de comportamiento con contextos largos.
- Advertencia de contenido: la etiqueta `not-for-all-audiences` y la naturaleza del repositorio lo hacen inadecuado para despliegue público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethfucker/COLM-Qwen3-4B-LoRA
- Versión fijada v1.0: https://huggingface.co/ethfucker/COLM-Qwen3-4B-LoRA/tree/463e9fed8f13350412bdb95b69b65b223831b817
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
