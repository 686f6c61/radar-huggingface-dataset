# fbaldassarri/mistralai_Mistral-7B-v0.3-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo Mistral 7B v0.3, publicada por el usuario fbaldassarri en Hugging Face. Se trata de un artefacto de cuantización de solo pesos (weights-only quantization, WoQ) generado con la herramienta Intel AutoRound v0.16.1, que aplica el algoritmo SignRound para producir pesos en INT8 con tamaño de grupo 64 y cuantización asimétrica. El modelo base es mistralai/Mistral-7B-v0.3, un transformer causal de tipo decoder-only desarrollado por Mistral AI.

El objetivo de esta publicación no es ofrecer un modelo nuevo, sino un artefacto reproducible de cuantización orientado a la inferencia en hardware Intel: CPU, iGPU Arc (mediante intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (mediante OpenVINO). El repositorio documenta de forma exhaustiva el proceso de cuantización, incluyendo la receta de replicación, las condiciones exactas de la ejecución (versiones de librerías, dispositivo de calibración, número de muestras) y telemetría de pérdida de reconstrucción por bloque.

Es relevante ahora porque ejemplifica una práctica creciente: la publicación de artefactos de cuantización reproducibles con trazabilidad completa, lo que permite a equipos de ingeniería validar y regenerar el artefacto en lugar de confiar ciegamente en binarios de terceros. El modelo tiene 2.149.847.040 parámetros según el recuento de safetensors del repositorio, un dato que conviene tratar con cautela porque no coincide con el tamaño nominal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Mistral) |
| Parametros totales | 2.149.847.040 (según safetensors del repo; el modelo base Mistral 7B v0.3 declara 7B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Mistral 7B v0.3 soporta 32K tokens) |
| Tipos de cuantizacion | INT8, group size 64, asimétrica (sym: false), WoQ con algoritmo SignRound |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |
| Framework de cuantización | Intel AutoRound v0.16.1 |
| Precisión de calibración | torch.bfloat16 |
| Dispositivo de calibración | CPU |
| Muestras de calibración | 128 |
| Iteraciones de ajuste | 200 |
| Longitud de secuencia de calibración | 512 |
| Batch size de calibración | 4 |
| Duración de la cuantización | 24.291,5 s (404,9 min) |
| Tamaño del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo base es Mistral 7B v0.3, un transformer decoder-only con atención de ventana deslizante (sliding window attention) y activación SwiGLU, entrenado por Mistral AI. Esta publicación no entrena el modelo: parte de los pesos originales en bfloat16 y aplica cuantización de solo pesos mediante Intel AutoRound, que combina redondeo de pesos con ajuste por descenso de gradiente de signo (SignSGD) sobre bloques individuales para minimizar la pérdida de reconstrucción capa por capa.

La innovación técnica del artefacto reside en la reproducibilidad: la model card documenta la receta exacta (versiones de auto-round, transformers y torch; parámetros de calibración; filtros del runner) y publica telemetría por bloque de las 32 capas del transformer. Según esa telemetría, el factor de mejora medio del ajuste SignSGD es de 1,38× (mediana 1,21×), con el peor bloque en el índice 31 y una mejora de 1,14×. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que el artefacto es puramente una transformación de los pesos existentes.

## Capacidades

- Generación de texto y completado de secuencias: es un modelo base (no instruido), por lo que se invoca con texto crudo y no con formato de chat.
- Razonamiento y conocimiento general heredado del modelo base Mistral 7B v0.3.
- Generación de código y matemáticas a nivel del modelo base, sin ajuste específico.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documenta soporte de tool calling ni function calling en esta publicación.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito (no hay modo thinking).
- No incluye visión ni audio.
- Inferencia optimizada para CPU Intel, iGPU Arc y NPU AI Boost, según la model card.

## Casos de uso

- Despliegue en servidores sin GPU: al estar cuantizado en INT8 y calibrado en CPU, puede ejecutarse en infraestructura Intel Xeon mediante intel-extension-for-pytorch, reduciendo el coste frente a soluciones con acelerador dedicado.
- Inferencia en portátiles y mini-PC con Core Ultra: la model card indica compatibilidad con NPU AI Boost vía OpenVINO, lo que permite ejecutar el modelo en local con bajo consumo energético para tareas de completado de texto y asistentes offline.
- Prototipado de pipelines de generación de texto: al ser un modelo base, es adecuado para experimentar con prompts de completado, evaluación de plantillas y pruebas de latencia antes de pasar a un modelo instruido.
- Validación de artefactos de cuantización: el repositorio sirve como referencia reproducible para equipos que quieran verificar la calidad de una cuantización INT8 con AutoRound antes de adoptarla en producción.
- Generación de documentación técnica y texto descriptivo: el modelo base puede completar párrafos y secciones a partir de un contexto dado, útil en herramientas internas de redacción asistida.
- Investigación sobre cuantización WoQ: la telemetría por bloque publicada permite estudiar el impacto del ajuste SignSGD en distintas capas del transformer y comparar configuraciones (group size, simetría, número de iteraciones).
- Evaluación comparativa de hardware Intel: permite medir throughput y latencia en CPU, iGPU Arc y NPU con un mismo artefacto, útil para decisiones de aprovisionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización (factor de mejora medio 1,38×, mediana 1,21×, peor bloque en el índice 31 con 1,14×), que no equivale a métricas de calidad downstream como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: al ser INT8 con group size 64, los pesos ocupan aproximadamente 1 byte por parámetro más metadatos de escala; para el recuento de safetensors del repo (2,15 mil millones de parámetros) el peso ronda los 2,1-2,5 GB, mientras que para el modelo base nominal de 7B se situaría en torno a 7-8 GB. El tamaño del repositorio (8,4 GB) sugiere que el artefacto completo incluye pesos en mayor precisión o metadatos adicionales.
- GPU recomendadas: no se documentan GPU dedicadas; la model card está orientada a CPU Intel, iGPU Arc y NPU AI Boost.
- Cabe en GPU de consumo: probablemente sí en el caso de GPUs con 8-12 GB de VRAM si se carga solo el artefacto INT8, aunque no se confirma en la documentación.
- Opciones de despliegue: transformers con device_map="auto"; intel-extension-for-pytorch para CPU e iGPU Arc; OpenVINO para NPU AI Boost; text-generation-inference figura entre las etiquetas del repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-7B-v0.3-auto_round-int8-gs64-asym | 2,15B según safetensors (7B nominal) | No disponible | INT8 gs64 asimétrica (AutoRound) | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7B | 32K | bfloat16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 de Mistral 7B v0.3 | 7B nominal | 32K | INT8 (distintos métodos) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas. La diferencia principal frente al modelo base es el formato INT8 y la orientación a hardware Intel; frente a otras cuantizaciones, destaca la trazabilidad y reproducibilidad documentada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones ni mantiene formato de chat de forma fiable; requiere prompts de completado.
- Solo declara soporte de inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente al modelo base, sin filtros de seguridad ni alignment específico en esta publicación.
- La cuantización INT8 puede introducir degradación de calidad respecto al modelo en bfloat16; no se publican métricas downstream que la cuantifiquen.
- El recuento de parámetros de safetensors (2,15B) no coincide con el tamaño nominal del modelo base (7B), lo que genera incertidumbre sobre la integridad del artefacto y debe verificarse antes de usarlo en producción.
- La telemetría de pérdida publicada muestra valores de 0.00000 en las columnas de pérdida, lo que limita su utilidad como indicador de calidad.
- La receta de replicación apunta a un repositorio alojado en git.epicdynamic.com, un dominio no estándar que conviene auditar antes de ejecutar scripts de instalación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Mistral 7B v0.3 por si hubiera condiciones adicionales.
- No hay datos de latencia ni throughput publicados, por lo que el rendimiento real en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-7B-v0.3-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Receta de replicación (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
