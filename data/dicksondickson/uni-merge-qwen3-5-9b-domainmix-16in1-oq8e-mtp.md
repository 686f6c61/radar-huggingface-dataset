# dicksondickson/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ8e-mtp

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ8e-mtp es una cuantizacion de 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por el usuario dicksondickson. El checkpoint original es un merge de dominio (16 en 1) construido sobre la familia Qwen3.5 de 9.000 millones de parametros, y esta version preserva los tensores criticos en bf16 para su ejecucion en chips Apple M3 y posteriores.

La cuantizacion se ha realizado con oMLX 0.8.9 y matriz de importancia (imatrix) activada, en formato MLX safetensors. El objetivo es ofrecer una variante reducida en peso que pueda ejecutarse localmente en hardware Apple Silicon a traves del runtime oMLX, manteniendo la fidelidad numerica de las capas mas sensibles.

Su relevancia es practica: permite desplegar en un Mac un modelo de 9B con contexto y capacidades de la familia Qwen3.5 sin depender de GPUs dedicadas, aunque el ecosistema de ejecucion queda restringido al entorno MLX de Apple y la documentacion publicada por el autor es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), derivada de inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (oQ8e con imatrix); tensores criticos en bf16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, que a su vez es un merge de dominio de 16 modelos sobre la base Qwen3.5-9B. La arquitectura subyacente es de tipo transformer autoregresivo de la familia Qwen3.5, con 9.000 millones de parametros. No se dispone de detalles sobre la composicion exacta del dataset de merge, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta version concreta reside en el proceso de cuantizacion: oMLX 0.8.9 con imatrix, que estima la importancia de cada canal a partir de datos de calibracion para asignar menor error a las capas mas sensibles. Ademas, los tensores considerados criticos se mantienen en bf16 en lugar de cuantizarse, lo que mejora la estabilidad numerica en chips Apple M3 y posteriores. El sufijo "mtp" del nombre sugiere la inclusion de cabezas de prediccion multi-token, aunque no se documenta su funcionamiento ni si estan activas en inferencia.

## Capacidades

- Generacion de texto autoregresiva en el runtime oMLX sobre Apple Silicon.
- Capacidades heredadas del modelo base Qwen3.5-9B y del merge de dominio 16 en 1; no se detallan cuales son.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.
- Ejecucion local en Mac con chips M3 o superiores gracias a la combinacion de pesos MLX y tensores en bf16.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 9B en un portatil o sobremesa con chip M3 o posterior mediante oMLX, sin GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones LLM en entorno Apple: validar prompts, cadenas de razonamiento y flujos de generacion en local antes de pasar a un despliegue en servidor.
- Asistentes personales offline: integrar el modelo en una aplicacion de escritorio para macOS que deba funcionar sin red y con requisitos de privacidad estrictos.
- Generacion de contenido en lotes pequeños: procesar tareas de redaccion o resumen sobre documentos locales aprovechando la cuantizacion de 8 bits para reducir el uso de memoria unificada.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia oQ8e frente a otras cuantizaciones del mismo modelo base para medir perdida de calidad.
- Investigacion sobre merges de dominio: analizar el comportamiento del merge 16 en 1 de Qwen3.5 en tareas especificas de dominio tras la cuantizacion.
- Fine-tuning ligero posterior: partir de esta version o del modelo base para adaptaciones con LoRA en entornos MLX, siempre que la herramienta lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,7 GB; en inferencia en 8 bits con tensores criticos en bf16 se espera un pico de memoria en torno a 10-12 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: chips Apple M3 o posteriores (requisito explicito del autor para los tensores bf16).
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 16 GB de memoria unificada; no esta pensado para GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx), libreria mlx. No compatible de forma nativa con vLLM, llama.cpp u Ollama sin conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ8e-mtp | 9B (no verificado) | No disponible | MLX safetensors 8-bit + bf16 | MIT | Hugging Face, 0 descargas, 1 like |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | No disponible | safetensors | No disponible | Modelo base en Hugging Face |
| Qwen3.5-9B (familia original) | 9B | No disponible | safetensors / GGUF | No disponible | Ecosistema Qwen |
| Cuantizaciones GGUF de Qwen3.5-9B | 9B | No disponible | GGUF | Variable | llama.cpp / Ollama |

La ventaja especifica de esta version es el formato MLX y la preservacion de tensores criticos en bf16 para Apple M3+; la desventaja es la ausencia de soporte fuera de oMLX y la falta de datos de rendimiento que permitan comparar la perdida de calidad frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un merge de 16 modelos de dominio, los sesgos pueden heredarse de cualquiera de ellos.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: MIT segun las etiquetas y la model card; conviene verificar que la licencia del modelo base inclusionAI y de sus componentes sea compatible con uso comercial.
- Requisito de hardware: los tensores bf16 presuponen chips Apple M3 o posteriores; en M1/M2 pueden no cargar o degradarse.
- Dependencia de oMLX: el modelo no es directamente portable a otros runtimes sin conversion.
- Madurez: el repositorio tiene 0 descargas y 1 like, y fue creado el 26 de diciembre de 2026; no hay evidencia de uso en produccion ni de validacion externa.
- Sufijo "mtp" no documentado: se desconoce si las cabezas de prediccion multi-token estan activas en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Repositorio oMLX: https://github.com/jundot/omlx
