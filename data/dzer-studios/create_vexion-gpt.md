# DZER-Studios/Create_Vexion-gpt

## Resumen

Vexion-GPT es un motor de modelos de lenguaje denso desarrollado por DZER-Studios y publicado en Hugging Face bajo el identificador `DZER-Studios/Create_Vexion-gpt`. Se trata de una implementación de arquitectura Transformer causal escrita desde cero en PyTorch, sin dependencias de frameworks de terceros pesados, con el objetivo declarado de comprender en profundidad la arquitectura, optimizar el uso de memoria y gestionar procesos de preentrenamiento. El repositorio se distribuye con licencia Apache 2.0 y etiquetas de `custom_code`, `BF16` y `text-generation`.

El punto crítico de esta ficha es que el repositorio contiene únicamente el código fuente de la arquitectura y gráficas de entrenamiento base; los pesos del modelo no están publicados. La model card indica explícitamente que los pesos se publicarán tras completar ejecuciones extensas de preentrenamiento sobre conjuntos de datos grandes. Por tanto, no existe en la información disponible ningún dato sobre rendimiento real, benchmarks, capacidades efectivas ni idiomas soportados.

La relevancia del proyecto reside en su propuesta de ingeniería de eficiencia: integración de Flash Attention, un DataLoader personalizado que transmite datos binarios, el optimizador Adafactor en lugar de AdamW, checkpointing agresivo a nivel de capa y expansión de contexto mediante YaRN. La model card documenta mediciones de VRAM para seis configuraciones de tamaño, desde 117M hasta 3B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GPT clásico), sin MoE; activaciones GELU/SiLU; Flash Attention integrada; expansión de contexto con YaRN |
| Parametros totales | No disponible como modelo único; la model card documenta seis configuraciones: Nano 117M, Medium 345M, Large 646M, XL 1B, XXL 2,5B, XXXL 3B |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1024 tokens en las mediciones de entrenamiento documentadas; soporte de expansión con YaRN (longitud objetivo no especificada) |
| Tipos de cuantizacion | No disponible (solo se menciona entrenamiento en precisión mixta bfloat16/float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio contiene código fuente y gráficas, no pesos publicados |

## Arquitectura y entrenamiento

Vexion-GPT emplea una arquitectura Transformer causal densa clásica, sin mezcla de expertos ni componentes adicionales. La configuración se desacopla del código mediante un `config.json` compatible con los estándares de Hugging Face, con soporte para `hidden_size`, `num_hidden_layers` y el resto de hiperparámetros habituales. Las configuraciones documentadas son: Nano (hidden size 768, 12 capas, 12 cabezas, 117M parámetros), Medium (1024, 24, 16, 345M), Large (1280, 30, 20, 646M), XL (1536, 36, 12, 1B), XXL (2048, 48, 16, 2,5B) y XXXL (2176, 52, 17, 3B).

Las innovaciones técnicas destacadas en la model card son de eficiencia de memoria y entrenamiento: Flash Attention con kernels fusionados para reducir el consumo de VRAM; un DataLoader personalizado que transmite datos binarios `.bin` evitando el recolector de basura de Python y la caché del sistema; el optimizador Adafactor de Google en lugar de AdamW, que elimina la matriz de momento y factoriza la varianza para ahorrar gigabytes de VRAM; checkpointing de gradiente a nivel de bloque Transformer completo, que según la model card reduce el consumo activo del modelo Large de 11,3 GB a 6,0 GB durante el entrenamiento; y una función de expansión de contexto mediante YaRN. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva, limitada a la arquitectura causal densa descrita; no hay evidencia de capacidades efectivas porque los pesos no están publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio, modo de razonamiento ni decodificación especulativa.
- Capacidad de entrenamiento desde cero en GPU de consumo, con soporte de acumulación de gradiente y precisión mixta BF16/FP16.

## Casos de uso

- Investigación educativa sobre arquitecturas Transformer: el repositorio permite estudiar una implementación completa de GPT causal en PyTorch sin dependencias de frameworks pesados, útil para cursos o análisis de código.
- Reproducción de experimentos de eficiencia de memoria: las mediciones de VRAM por configuración (de 2,2 GB en Nano a 17 GB en XXXL) permiten planificar experimentos de entrenamiento en GPU de consumo.
- Entrenamiento desde cero en GPU de gama media: la configuración Nano (2,2 GB de VRAM, apta para RTX 3050/4050) permite ejecutar ciclos completos de preentrenamiento sobre datasets pequeños en hardware asequible.
- Evaluación de técnicas de optimización de memoria: el uso de Adafactor, checkpointing de capa completa y acumulación de gradiente sirve como banco de pruebas para comparar estrategias de reducción de VRAM.
- Estudios de expansión de contexto con YaRN: la función implementada permite investigar la extensión de ventana de contexto sin reentrenar con la longitud completa.
- Desarrollo de pipelines de datos binarios: el DataLoader personalizado para archivos `.bin` puede reutilizarse en otros proyectos de entrenamiento interesados en streaming de datos de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ya que los pesos del modelo no están publicados. El único dato de rendimiento documentado es de entrenamiento: 48,64 s por iteración en el ordenador del autor para la configuración XXXL de 3B parámetros.

## Requisitos de hardware

- VRAM de entrenamiento documentada por configuración, con contexto de 1024 tokens y precisión mixta BF16/FP16: Nano 117M → 2,2 GB; Medium 345M → 3,5 GB; Large 646M → 4,7 GB; XL 1B → 6,4 GB; XXL 2,5B → 12,9 GB; XXXL 3B → 17 GB.
- GPU recomendadas según la model card: Nano y Medium en RTX 3050/4050; Large en RTX 3060; XL en RTX 3060 Ti, 3050 o 4060; XXL en RTX 4060 Ti o 5060 Ti; XXXL en RTX 3090 o 4090.
- Cabe en GPU de consumo: sí, hasta la configuración XL de 1B en tarjetas de 8 GB o más. La configuración de 3B puede entrenarse técnicamente en 16 GB, pero con parte de los gradientes en RAM y velocidad degradada hasta el orden de minutos por iteración según la model card.
- Opciones de despliegue: no aplica mientras no haya pesos publicados; el repositorio usa `custom_code` de PyTorch (Flash Attention integrada), sin soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Vexion-GPT (Nano-XXXL) | 117M a 3B en seis configuraciones | 1024 medidos; expansión YaRN | Apache 2.0 | No, solo código y gráficas |
| Alternativas comparables | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la información proporcionada para realizar una comparativa numérica fiable.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados: el repositorio contiene únicamente código fuente y gráficas de entrenamiento, por lo que no puede utilizarse para inferencia real.
- No hay evaluación de sesgos, alucinación ni calidad de generación.
- No se especifican idiomas soportados; la model card y los metadatos carecen de datos al respecto.
- La longitud de contexto efectiva documentada es de 1024 tokens; YaRN está implementado pero sin longitud objetivo verificada ni evaluaciones.
- La licencia Apache 2.0 permite uso comercial, pero al no existir pesos no hay modelo que consumir legalmente en producción.
- El código requiere `custom_code` y `trust_remote_code` en Hugging Face, con el riesgo de seguridad que implica ejecutar código de terceros.
- El proyecto está en fase temprana (156 descargas, 1 like), sin garantía de mantenimiento ni de publicación futura de pesos.
- Las mediciones de VRAM son autocertificadas por el autor mediante capturas de pantalla y corresponden a entrenamiento, no a inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Create_Vexion-gpt
- Capturas de medición de VRAM en la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/nShQTtXkBgJwLykDXbLTM.png
- Capturas de medición de VRAM en la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/bioj-0bF0W58OQ9ugJ2rD.png
- Capturas de medición de VRAM en la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/sxRqvtppIzb8DDEQIDsnJ.png
- Capturas de medición de VRAM en la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/6VdTYWsLqbrTe9HbQfJgy.png
