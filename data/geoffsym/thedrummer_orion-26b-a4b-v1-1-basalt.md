# geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt

## Resumen

TheDrummer_Orion-26B-A4B-v1.1-basalt es un paquete de pesos cuantizados del modelo Orion-26B-A4B-v1.1 de TheDrummer, empaquetado por el usuario geoffsym para el motor de inferencia Basalt. No se trata de un modelo entrenado desde cero, sino de una conversión de formato: toma los pesos originales de Orion y los reempaqueta con una mezcla de precisión concreta (expertos enrutados en NVFP4, atención/MLP/cabeza en FP8, torre de visión en BF16) para su ejecución en GPUs NVIDIA Blackwell.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de tipo Gemma 4, con 26B de parámetros totales y aproximadamente 4B activos por token, lo que lo sitúa en la categoría de modelos grandes pero de inferencia relativamente ligera. Incluye torre de visión, lo que habilita entrada multimodal, y un drafter de decodificación especulativa (gemma-4-26B-A4B-it-assistant) que acelera la generación.

Su relevancia es fundamentalmente práctica: permite ejecutar un modelo MoE multimodal de 26B en una GPU de consumo de 16 GB (RTX 5060 Ti) gracias a la cuantización agresiva y a la decodificación especulativa, con throughput reportado de 109,4 tokens/s en generación y 1637,8 tokens/s en prefill. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), con torre de visión |
| Parametros totales | 26B (según nombre del modelo) |
| Parametros activos | ~4B (según nombre del modelo, A4B) |
| Longitud de contexto | 262144 tokens (verificado en la prueba de build con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atención, MLP, cabeza), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), 18,4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Orion-26B-A4B-v1.1 de TheDrummer, un transformer de mezcla de expertos de la familia Gemma 4 con 26B de parámetros totales y unos 4B activos por token. Incluye una torre de visión en BF16, lo que confirma capacidades multimodales de entrada de imagen. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en la información proporcionada.

La innovación técnica de este paquete concreto es el pipeline de cuantización y el uso de decodificación especulativa mediante un drafter dedicado (google/gemma-4-26B-A4B-it-assistant), que alcanza un 60,0% de aceptación de borradores según la verificación del autor. El empaquetado usa precisión mixta: NVFP4 para los expertos enrutados (la mayor parte del peso), FP8 para atención, MLP y cabeza, y BF16 para la torre de visión, equilibrando tamaño y calidad. Requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Orion.
- Procesamiento de imágenes mediante torre de visión (entrada multimodal).
- Decodificación especulativa integrada con drafter, con aceptación reportada del 60,0%.
- Contexto largo de hasta 262144 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete cabe en una RTX 5060 Ti de 16 GB (11,28 GiB de VRAM usados), lo que permite desplegar un MoE de 26B multimodal en hardware asequible para prototipado e investigación.
- Procesamiento de documentos largos con imágenes: gracias a los 262144 tokens de contexto y a la torre de visión, se pueden analizar informes extensos con figuras, tablas escaneadas o capturas en una sola pasada.
- Generación asistida de texto a alta velocidad: los 109,4 tokens/s en generación permiten aplicaciones interactivas como asistentes de escritura o chat en tiempo real en local.
- Prefill rápido de prompts masivos: los 1637,8 tokens/s en prefill hacen viable alimentar contextos muy largos (por ejemplo, bases de código o expedientes) sin esperas prolongadas.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de calidad de NVFP4/FP8 frente a los pesos originales en tareas concretas.
- Prototipado de pipelines multimodales: combinación de visión y texto para clasificación de imágenes con explicación textual, extracción de información de capturas o descripción de diagramas.
- Investigación sobre decodificación especulativa: el paquete incluye drafter y métricas de aceptación, lo que facilita estudiar el impacto del draft acceptance en latencia y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia del build, medidas en RTX 5060 Ti 16 GB con `--max-context 262144 --kv fp16 --vision dynamic`:

| Metrica | Valor |
|---|---|
| Throughput de prefill (PP) | 1637,8 tokens/s |
| Throughput de generación (TG) | 109,4 tokens/s |
| Aceptación de borradores (draft acceptance) | 60,0% |
| VRAM utilizada | 11,28 GiB |
| RAM utilizada | 12,25 GiB |

## Requisitos de hardware

- VRAM estimada: 11,28 GiB en la configuración verificada (contexto 262144, KV en FP16, visión dinámica), con 12,25 GiB de RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt 0.6.0+; la verificación se hizo en RTX 5060 Ti 16 GB. Otras GPUs Blackwell (RTX 50xx, B200) serían compatibles en principio, aunque no se han publicado pruebas.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti de 16 GB según la verificación del autor.
- Opciones de despliegue: exclusivamente el motor Basalt (versión 0.6.0 o superior) con el fichero `.basalt`. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1637,8 tokens/s de prefill y 109,4 tokens/s de generación en la configuración indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| TheDrummer_Orion-26B-A4B-v1.1-basalt (este) | 26B totales, ~4B activos | 262144 | Apache 2.0 | Basalt, NVFP4/FP8/BF16 | Requiere Blackwell; incluye drafter |
| TheDrummer/Orion-26B-A4B-v1.1 (base) | 26B totales, ~4B activos | no disponible | no disponible | safetensors (presumible) | Pesos originales sin cuantizar |
| jesdga/Gemma-4-Basalt | 26B totales, ~4B activos | no disponible | no disponible | Basalt | Pack oficial de referencia con los mismos ajustes |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes. La comparación se limita a formato, licencia y requisitos de hardware.

## Limitaciones y advertencias

- Este repositorio es una cuantización, no un modelo nuevo: la calidad puede diferir de los pesos originales de Orion-26B-A4B-v1.1, especialmente en tareas sensibles a precisión numérica.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no es portable a GPUs anteriores ni a otros motores de inferencia.
- El rendimiento reportado (109,4 tokens/s TG, 1637,8 tokens/s PP) corresponde a una única configuración de hardware y contexto; no debe generalizarse.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la documentación disponible; conviene evaluarlo antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay validación comunitaria independiente.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la licencia del modelo base Orion-26B-A4B-v1.1 antes de uso comercial, ya que el empaquetado no la sustituye.
- El uso de decodificación especulativa con drafter añade dependencia de un modelo auxiliar concreto (google/gemma-4-26B-A4B-it-assistant); su sustitución puede alterar el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt
- Modelo base: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Pack oficial de referencia Gemma-4-Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
