# kingchan818/qwen4-neon-abliterated-MLX

## Resumen

Qwen4 Neon Abliterated MLX es una conversión nativa al formato MLX de un modelo derivado de Qwen3.6-35B-A3B, un transformer MoE (mezcla de expertos) de aproximadamente 34.660 millones de parámetros totales. El linaje es triple: el modelo base oficial es Qwen/Qwen3.6-35B-A3B del equipo Qwen; sobre él, Lord-H4D3ZS aplicó un fine-tuning y un proceso de "abliteration" (eliminación de rechazos) dando lugar a qwen4-neon-abliterated; y finalmente kingchan818 publica esta conversión a MLX. Conviene aclarar que "Qwen4" es el nombre del proyecto original, no una release oficial de Qwen.

El problema que resuelve esta ficha es concreto: permitir ejecutar el modelo en hardware Apple Silicon mediante MLX-LM y oMLX sin depender de llama.cpp ni de Splash. La conversión parte del GGUF Q4_K_M publicado por el autor original y lo transforma en safetensors nativos con cuantización mixta afín de 4 y 8 bits. El resultado es un checkpoint de solo texto (sin visión) de 24,8 GB en disco, con 40 capas transformer retenidas y una ventana de contexto validada de 32K tokens.

Es relevante para desarrolladores que trabajan en el ecosistema Apple y quieren un modelo MoE de tamaño medio-grande con pesos ya convertidos y verificados numéricamente, evitando el trabajo de conversión manual. No obstante, es un artefacto de nicho: cero descargas, cero likes en el momento de la consulta, y sin benchmarks publicados que permitan compararlo con alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe), con atención recurrente y cabezas V permutadas en el original; 40 capas principales retenidas |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (límite usado en la validación local; contextos mayores requieren más memoria) |
| Tipos de cuantizacion | Mixta: 371 matrices en afín 4 bits (grupos de 32, procedentes de Q4_K); 61 matrices en afín 8 bits (grupos de 32, procedentes de Q6_K); 301 tensores en FP32 (vectores y matrices de routing) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors nativos MLX (configuración MLX), derivados de GGUF Q4_K_M |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) identificado en los tags como qwen3_5_moe, con atención recurrente en el modelo original. La conversión revierte las permutaciones de cabezas V de la atención recurrente de llama.cpp y restaura la representación A-log del SSM, lo que indica que el modelo base incorpora componentes de estado (SSM/atención recurrente) además de atención estándar. Se retienen las 40 capas transformer principales y se omite la cabeza auxiliar de predicción MTP (multi-token prediction).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de conversión: las matrices Q4_K conservan sus códigos enteros originales representados como grupos afines MLX de 4 bits, con escalas y sesgos redondeados a FP16; las matrices Q6_K se decodifican y recuantizan a 8 bits afines para limitar el error de redondeo. El error relativo L2 por matriz se limitó a 0,002 para las Q4_K preservadas y a 0,015 para las Q6_K recuantizadas, con un máximo observado de aproximadamente 0,00578. La conversión no puede recuperar precisión ya perdida en el GGUF de origen, y las comprobaciones numéricas no establecen paridad con benchmarks ni comportamiento idéntico entre runtimes.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento con modo "thinking" desactivable: la validación midió el rendimiento con razonamiento desactivado.
- Generación de código: una de las pruebas de humo valida la escritura de una función Python.
- Aritmética básica: prueba de humo de cálculo verificada contra el GGUF de origen.
- Modelo "abliterated": el fine-tuning original elimina los rechazos del modelo base, lo que altera el comportamiento de seguridad por defecto.
- Solo texto: la visión no está incluida en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: desplegar el modelo con MLX-LM u oMLX en un Mac con memoria unificada suficiente (validado en un M5 Max de 64 GiB) para asistentes de texto sin GPU dedicada, aprovechando que los pesos ya están en formato nativo MLX.
- Generación de código en el escritorio del desarrollador: usar el modelo para autocompletar y redactar funciones Python u otros lenguajes directamente en el portátil, con la ventaja de la privacidad de ejecución local y sin coste de API.
- Prototipado de chatbots conversacionales: su naturaleza text-generation y su ventana de 32K permiten mantener conversaciones multi-turno con contexto amplio para pruebas de concepto antes de pasar a producción.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden usar este checkpoint para reproducir y comparar respuestas frente al modelo base con rechazos.
- Evaluación de pipelines de conversión GGUF a MLX: el repositorio incluye código de conversión, versiones de dependencias, informe numérico por tensor y resultados de validación, lo que lo convierte en referencia práctica para quien necesite convertir otros GGUF a MLX.
- Procesamiento por lotes en local: con el motor MLX batcheado de oMLX, generar respuestas a conjuntos de prompts sin conexión, útil para tareas de etiquetado o generación de borradores en entornos sin red.
- Investigación sobre cuantización mixta 4/8 bits: analizar el impacto del error de redondeo (máximo 0,00578 de error L2 relativo) en la calidad de salida comparando con el GGUF fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es de la validación local del autor: aproximadamente 30 tokens por segundo en un Apple M5 Max con 64 GiB de memoria unificada, con razonamiento desactivado y generaciones de 256 tokens. El propio autor advierte que es una medición estrecha y específica de hardware, no una garantía de rendimiento general.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 24,8 GB en disco; la inferencia requiere al menos esa cantidad de memoria más overhead de contexto. Con 32K de contexto validado en 64 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (validado en M5 Max de 64 GiB). Para GPUs NVIDIA no aplica directamente, ya que el formato es MLX nativo; sería necesario reconvertir a otro formato.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí en configuraciones de 32-64 GiB o superiores; en GPUs NVIDIA de consumo (RTX 4090 de 24 GB) el tamaño de 24,8 GB queda al límite y el formato MLX no es compatible sin conversión.
- Opciones de despliegue: MLX-LM (comando mlx_lm.generate) y oMLX con motor MLX nativo. No es compatible con llama.cpp ni con vLLM de forma directa.
- Latencia y throughput: aproximadamente 30 tokens/s en M5 Max de 64 GiB con razonamiento desactivado; sin datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 Neon Abliterated MLX (este) | 34,66 mil M (MoE) | 32K (validado) | safetensors MLX | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | ~35 mil M (MoE) | no disponible | safetensors | no disponible en la información | Hugging Face oficial |
| Lord-H4D3ZS/qwen4-neon-abliterated (fuente) | ~35 mil M (MoE) | no disponible | GGUF Q4_K_M | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada; la comparación se limita al linaje directo del modelo.

## Limitaciones y advertencias

- Pérdida de precisión acumulada: la conversión parte de un GGUF ya cuantizado; el error de redondeo no se puede recuperar y los chequeos numéricos no garantizan paridad de comportamiento con el original.
- Modelo abliterated: el fine-tuning original elimina los rechazos, por lo que puede generar contenido que el modelo base rechazaría. No es adecuado para aplicaciones de producción que requieran salvaguardas de seguridad estándar.
- Solo texto: sin capacidades de visión, pese a que el linaje Qwen incluye variantes multimodales.
- Contexto limitado a 32K en la validación; ventanas mayores consumen más memoria y no están verificadas.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; el comportamiento en castellano no está validado.
- Riesgo de alucinación: inherente a los modelos generativos; agravado por la falta de benchmarks que permitan calibrar su fiabilidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a los términos del modelo base y del fine-tuning original; conviene revisar el NOTICE y las licencias upstream antes de explotación comercial.
- Ecosistema restringido: formato MLX nativo, sin compatibilidad directa con llama.cpp, vLLM o TGI; el despliegue en servidores NVIDIA exige reconversión.
- Madurez mínima: cero descargas y cero likes en el momento de la consulta; proyecto de nicho sin validación comunitaria.
- Sin soporte documentado de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingchan818/qwen4-neon-abliterated-MLX
- Modelo fuente (fine-tuning abliterated): https://huggingface.co/Lord-H4D3ZS/qwen4-neon-abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- MLX-LM (librería de inferencia): https://github.com/ml-explore/mlx-lm
- oMLX (runtime alternativo mencionado): no disponible en la información proporcionada
