# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo base Mistral Small 24B Base 2501, desarrollado originalmente por Mistral AI y cuantizado por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.17.0. El objetivo es reducir la huella de memoria del modelo (originalmente en bfloat16) para facilitar su despliegue en hardware Intel, incluyendo CPU, iGPU Arc y NPU AI Boost en procesadores Core Ultra, usando cuantización weights-only (WoQ) con el algoritmo SignRound.

La cuantización emplea 8 bits, tamaño de grupo 64 y esquema asimétrico, con calibración sobre 64 muestras, 200 iteraciones y longitud de secuencia 256. El proceso completo de cuantización requirió 65.489 segundos (aproximadamente 18,2 horas) en CPU. El modelo resultante mantiene la arquitectura Mistral original y la licencia Apache 2.0 del modelo base.

Es relevante porque permite ejecutar un modelo de 24.000 millones de parámetros en entornos con recursos de memoria limitados, especialmente en plataformas Intel, aunque el autor indica explícitamente que la inferencia no está habilitada en el propio repositorio (`inference: false`) y que se trata de un modelo base de completado, no de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer causal, decoder-only) |
| Parametros totales | 24B (modelo base); 7.334.220.800 parametros reportados en metadatos del Hub para este repo cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (WoQ, metodo SignRound / AutoRound) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral Small 24B Base 2501, un transformer causal decoder-only de la familia Mistral. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo es de tipo base (completado de texto), sin ajuste de instrucciones, y su plantilla de prompt es simplemente `{prompt}`.

La innovación técnica de este repositorio es la cuantización weights-only (WoQ) mediante Intel AutoRound v0.17.0, que aplica el algoritmo SignRound (una variante de optimización SignSGD) para minimizar la pérdida de reconstrucción por bloque. Se calibró con 64 muestras, 200 iteraciones, longitud de secuencia 256 y batch size 2, cargando el modelo en torch.bfloat16 sobre CPU. La telemetría reportada muestra una pérdida inicial media de 1,2e-05 y una pérdida final media de 1e-05, con una mejora media de 1,67× frente al redondeo al vecino más cercano (round-to-nearest). El bloque 39 presenta la mayor degradación (pérdida 9,7e-05, mejora 1,15×), unas 32 veces superior a la mediana.

## Capacidades

- Generación de texto y completado de secuencias (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados del modelo base Mistral Small 24B Base 2501.
- Capacidad multilingüe limitada al inglés según los metadatos (`language: en`).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.
- No se documentan capacidades de visión, audio ni agentes multi-paso.
- Orientado a inferencia en hardware Intel (CPU, iGPU Arc vía intel-extension-for-pytorch, NPU AI Boost vía OpenVINO), según la model card.

## Casos de uso

- Completado de texto en aplicaciones de escritura asistida: al ser un modelo base, puede usarse para autocompletar frases o párrafos en editores, con la ventaja de que la versión INT8 reduce la memoria necesaria para cargar los pesos.
- Despliegue en portátiles con CPU Intel y iGPU Arc: la cuantización INT8 con group size 64 permite ejecutar el modelo en equipos con memoria limitada usando intel-extension-for-pytorch, sin necesidad de GPU dedicada.
- Inferencia en NPU de procesadores Core Ultra: la model card indica compatibilidad con OpenVINO para NPU AI Boost, lo que habilita ejecución de bajo consumo en dispositivos edge.
- Generación de texto por lotes en servidores CPU: el formato WoQ INT8 reduce el ancho de banda de memoria y puede aumentar el throughput en entornos donde no hay GPU disponible.
- Base para fine-tuning ligero o adaptación posterior: al mantener la arquitectura Mistral y la licencia Apache 2.0, puede servir como punto de partida para tareas específicas, aunque la cuantización INT8 puede complicar el ajuste.
- Evaluación comparativa de calidad de cuantización: la telemetría por bloque incluida permite estudiar el impacto de AutoRound en la pérdida de reconstrucción, útil para investigadores que comparan métodos de cuantización.
- Prototipado de pipelines de generación de texto en inglés: el modelo base puede integrarse en flujos de completado sin necesidad de plantillas de chat, simplificando la integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 28,7 GB en disco, y la cuantización INT8 con group size 64 reduce el peso respecto a bfloat16, pero no se indica la VRAM exacta necesaria.
- GPU recomendadas: no se especifican GPU dedicadas; la model card indica que la cuantización está orientada a CPU Intel, iGPU Intel Arc (vía intel-extension-for-pytorch) y NPU Intel AI Boost (vía OpenVINO).
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU consumer, aunque el formato safetensors podría cargarse en GPU con suficiente memoria.
- Opciones de despliegue: transformers (librería indicada en los metadatos), intel-extension-for-pytorch para CPU/iGPU, OpenVINO para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos.
- Latencia y throughput: no disponibles. El proceso de cuantización tardó 65.489 segundos en CPU, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-asym | 24B (7.334.220.800 en metadatos del repo) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (11 descargas) |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones INT8 de Mistral Small 24B | 24B | no disponible | no disponible | apache-2.0 (heredada) | no disponible |

No se dispone de datos de benchmarks ni de otros repositorios comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no responde a comandos ni sigue formatos de chat; requiere prompts de completado.
- Idioma limitado al inglés según los metadatos; el rendimiento en castellano no está garantizado.
- La cuantización INT8 introduce pérdida de calidad respecto al modelo original; el bloque 39 muestra una degradación notable (pérdida 9,7e-05 frente a mediana 3e-06), aunque el autor la considera aceptable para la mayoría de usos.
- El repositorio declara `inference: false`, lo que puede indicar que no está configurado para inferencia directa en el Hub o que requiere pasos adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Mistral Small 24B Base 2501.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El proceso de cuantización se realizó en CPU con torch 2.15.0+cpu y transformers 4.55.3; la reproducibilidad depende de esas versiones y del pipeline auto-round-pipeline.
- El tamaño del repo (28,7 GB) es elevado para un modelo INT8, lo que puede dificultar su descarga y despliegue en entornos con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de cuantización: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
