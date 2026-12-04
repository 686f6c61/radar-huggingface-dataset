# cyttic/exp42-ctc-b3-p0ft-k3p-seed43

## Resumen

exp42-ctc-b3-p0ft-k3p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (handwritten text recognition, HTR) desarrollado por cyttic dentro de una línea de experimentos denominada "Pinkas pilot (exp42)". Se trata de un ajuste fino (finetune) del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con arquitectura ViT y cabecera CTC para leer líneas de texto manuscrito del corpus Pinkas. El run concreto corresponde a `b3_k3_s43`, con semilla 43 y 83 líneas reales del Pinkas repartidas en 3 páginas de adaptación.

El modelo resuelve una tarea muy específica: transcribir líneas de manuscrito histórico hebreo del dataset Pinkas a secuencia de caracteres, mediante decodificación CTC. No es un modelo de lenguaje generativo ni un asistente conversacional; su salida es una transcripción, no texto libre. Por tanto, su relevancia es acotada al ámbito de la investigación en HTR y a la digitalización de patrimonio documental.

Los resultados publicados en la model card son modestos: CER 0.4513 y WER 0.9523 sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy). Esto indica un modelo experimental, con un error de carácter cercano al 45 %, adecuado para investigación y no para producción sin revisión humana. El repositorio ocupa 0,3 GB, tiene licencia MIT y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de líneas de texto con un codificador ViT y una cabeza de clasificación CTC (Connectionist Temporal Classification), tal como indica la model card ("vit CTC reader"). El entrenamiento parte del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y se ajusta con 83 líneas reales del corpus Pinkas distribuidas en 3 páginas de adaptación, con semilla 43. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá del Pinkas, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo CTC de reconocimiento).

La innovación técnica declarada es el propio pipeline de adaptación: un finetune ligero sobre un modelo base ya entrenado en datos sintéticos o aumentados ("llmgen") y en geometría de manuscrito ("hhdgeom"), aplicado a un dominio documental concreto como el Pinkas. La decodificación empleada en la evaluación es greedy. No se detallan mecanismos adicionales como atención lineal o decodificación especulativa.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico mediante decodificación CTC.
- Transcripción de imágenes de línea a secuencia de caracteres (no genera texto libre ni conversación).
- Adaptación a un dominio documental específico (corpus Pinkas) mediante finetune con pocas páginas.
- Evaluación con métricas CER y WER sobre páginas de desarrollo.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está orientado al manuscrito hebreo del Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del HTR.

## Casos de uso

- Investigación en HTR histórico: servir como punto de partida reproducible (semilla 43, run b3_k3_s43) para comparar estrategias de adaptación de dominio en manuscritos hebreos.
- Digitalización asistida de corpus Pinkas: generar transcripciones preliminares de líneas que un revisor humano corrige después, dado el CER del 45 %.
- Evaluación de técnicas de aumento de datos: el modelo permite medir el efecto de finetunear con solo 83 líneas reales frente al modelo base exp39.
- Estudio de robustez a preprocesado: la model card indica contraste estirado en las páginas de desarrollo, lo que permite analizar la sensibilidad del lector a transformaciones de imagen.
- Baseline para nuevos experimentos: al ser un checkpoint pequeño (87 M de parámetros) y con licencia MIT, se puede integrar en pipelines de investigación sin coste de licencia.
- Docencia y reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar y auditar el run.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.4513 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0.9523 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval u otros benchmarks estándar no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87 M de parámetros; aproximadamente 0,35 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también CPU para volúmenes pequeños.
- Cabe en cualquier GPU consumer y en la mayoría de entornos integrados.
- Opciones de despliegue: al no publicarse variantes GGUF, el despliegue natural es PyTorch con safetensors; llama.cpp u Ollama no son aplicables sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0.4513 y WER 0.9523 sobre solo 3 páginas de desarrollo, insuficiente para uso en producción sin revisión humana.
- Evaluación sobre muestra muy pequeña (108 líneas) y con preprocesado específico (contraste estirado), lo que limita la generalización de las métricas.
- Sesgos conocidos: no documentados; al entrenarse con el corpus Pinkas, el modelo puede estar sesgado hacia ese estilo caligráfico y ese dominio documental.
- Riesgo de alucinación: en CTC la salida es una transcripción, pero errores de sustitución, inserción y omisión son frecuentes con este CER.
- Limitaciones de idioma: no se declaran idiomas soportados; el uso fuera del manuscrito hebreo del Pinkas no está validado.
- Licencia MIT: permite uso comercial, pero el modelo deriva de un checkpoint previo (`cyttic/exp39-...`) cuyas condiciones conviene verificar.
- Los datos del Pinkas tienen licencia CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), lo que exige atribución en trabajos derivados.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
