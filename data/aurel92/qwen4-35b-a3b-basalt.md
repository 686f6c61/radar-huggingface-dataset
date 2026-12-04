# aurel92/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. El paquete lo publica el usuario aurel92 y convierte los pesos NVFP4 calibrados por RadixArk a un único fichero `.basalt` de 42,3 GiB que integra el modelo, su drafter MTP (con vocabulario de borrador propio) y su torre de visión. El objetivo es ofrecer un artefacto listo para servir con el motor Basalt, con decodificación especulativa y soporte multimodal.

Se trata de un modelo de arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, lo que lo sitúa en la franja de modelos eficientes para inferencia con requisitos moderados de cómputo. El empaquetado conserva los códigos y escalas NVFP4 de los expertos enrutados, mientras que las proyecciones densas usan Q6_K o Q8_0, y añade una tabla de n-gramas de 23,1 GiB que se lee desde SSD bajo demanda.

Su relevancia actual radica en que demuestra un flujo de despliegue completo en una GPU de consumo (RTX 5090 Laptop, 24 GB) con ventanas de contexto de hasta 1.048.576 tokens, decodificación especulativa activada por defecto y una calidad medida de KLD 0,0196 y 95,7 % de coincidencia en el token superior frente al modelo BF16. Es, por tanto, un ejemplo práctico de cuantización agresiva con pérdida controlada para servir modelos MoE grandes en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión y drafter MTP |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (medido con `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; Q6_K o Q8_0 en proyecciones densas; Q8_0 en cabeza de salida y embeddings; tabla n-gramas en formato propio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único de 42,3 GiB; repo de 45,4 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts en las que se activan 3B parámetros de los 35B totales por token procesado. Incorpora además una torre de visión que habilita la modalidad image-text-to-text, y un drafter MTP (Multi-Token Prediction) que actúa como modelo especulativo para acelerar la decodificación. El empaquetado Basalt integra los tres componentes en un solo artefacto y añade una tabla de n-gramas de 23,1 GiB que se consulta desde SSD según necesidad, lo que permite mantener el resto del modelo residente en VRAM.

La conversión parte de los pesos NVFP4 calibrados por RadixArk, de modo que los expertos enrutados conservan sus códigos y escalas de 4 bits, mientras que las proyecciones densas se almacenan en Q6_K o Q8_0 y la cabeza de salida y los embeddings en Q8_0. El pull request del conversor reporta una divergencia KLD de 0,0196 y un 95,7 % de coincidencia en el token superior frente al modelo BF16 de referencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original en la documentación proporcionada.

## Capacidades

- Generación de texto en modo conversación, prosa y salida estructurada, con velocidades medidas de 271, 245 y 342 tok/s respectivamente en el hardware de referencia.
- Razonamiento multi-turno con ventanas de contexto muy largas: se han validado recuperaciones de información (tres códigos ocultos) al 10, 50 y 90 % de 200K y 700K tokens, con 3 de 3 aciertos en ambos casos.
- Comprensión de imágenes y descripción visual, operativa a través de `basalt serve`.
- Tool calling y function calling: se han probado dos llamadas en paralelo con ida y vuelta de resultados a través del servidor.
- Decodificación especulativa mediante drafter MTP integrado, activada por defecto.
- Soporte de salida estructurada (structured output) con throughput superior al modo conversación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el modelo puede ingerir prompts de 200K a 700K tokens (con lecturas de 26 s y 135 s respectivamente en la referencia) y responder preguntas sobre el contenido, lo que lo hace adecuado para auditoría de contratos, expedientes o bases de conocimiento completas.
- Asistentes de código en producción: la combinación de tool calling, salida estructurada a 342 tok/s y contexto de un millón de tokens permite integrarlo en pipelines que necesitan consultar repositorios completos y emitir llamadas a herramientas de CI/CD.
- Atención al cliente con historial largo: la ventana de 1M tokens y la velocidad de decodificación en conversación (271 tok/s) permiten mantener sesiones multi-turno con todo el histórico de interacciones sin truncar.
- Descripción y catalogación de imágenes: la torre de visión integrada posibilita generar metadatos, alt-text y descripciones para bibliotecas de imágenes a través de `basalt serve`.
- Recuperación de información en corpus masivos: la prueba de códigos ocultos al 90 % de 700K tokens demuestra utilidad para tareas de "needle in a haystack" sobre archivos técnicos o legales.
- Despliegue en estaciones de trabajo con GPU de consumo: con 23,2 GB de pico en una RTX 5090 Laptop de 24 GB, es viable ejecutar el modelo en local para prototipado, investigación o entornos con requisitos de privacidad.
- Evaluación de cuantización NVFP4: sirve como referencia práctica para estudiar el impacto de la cuantización 4-bit en MoE con decodificación especulativa, dado el KLD reportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor en una RTX 5090 Laptop (24 GB, 175 W) con `--kv int8`, expertos residentes y MTP activo son los siguientes:

| Métrica | Valor |
|---|---|
| Decodificación, conversación (`basalt-bench --seed 1`) | 271 tok/s |
| Decodificación, salida estructurada | 342 tok/s |
| Decodificación, prosa | 245 tok/s |
| Lectura de prompt, 16K tokens | 8.235 tok/s |
| Lectura de prompt, 64K tokens | 8.394 tok/s |
| Lectura de prompt, 131K tokens | 7.983 tok/s |
| Lectura de prompt, 262K tokens | 7.122 tok/s |
| Memoria GPU pico con `--max-context 1048576` | 23,2 GB |
| Prompt de 200K: lectura / decodificación | 26 s / 158 tok/s |
| Prompt de 700K: lectura / decodificación | 135 s / 113 tok/s |
| Recuperación de códigos ocultos (200K y 700K) | 3/3 en ambos casos |
| KLD frente a BF16 | 0,0196 |
| Coincidencia top token frente a BF16 | 95,7 % |

## Requisitos de hardware

- VRAM estimada: 23,2 GB de pico con contexto máximo de 1.048.576 tokens y KV en int8; el fichero `.basalt` ocupa 42,3 GiB, pero la tabla de n-gramas (23,1 GiB) se lee desde SSD y no requiere residencia completa en VRAM.
- GPU recomendadas: RTX 5090 (validada en su variante Laptop de 24 GB); por capacidad, cabría esperar funcionamiento en RTX 4090 (24 GB), RTX 5090 de escritorio (32 GB), A100 40/80 GB, H100 y L40S, aunque solo la RTX 5090 Laptop está documentada.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 Laptop con 24 GB, según medición del autor.
- Opciones de despliegue: Basalt (requiere una build con soporte Qwen4-35B-A3B, correspondiente al PR jesdga95/basalt#1263, rama `qwen4-35b` en el commit `160cac97`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda SSD para la tabla de n-gramas por su lectura bajo demanda.
- Latencia y throughput: ver tabla de benchmarks; la decodificación se sitúa entre 113 y 342 tok/s según carga y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (este) | 35B | 3B | 1.048.576 | Apache 2.0 | `.basalt`, motor Basalt |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache 2.0 | safetensors, ecosistema estándar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B | 3B | no disponible | no disponible | NVFP4, calibración de referencia |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al modelo original, este empaquetado ofrece un artefacto único con drafter y torre de visión integrados y un formato optimizado para Basalt, a costa de depender de una build no fusionada del motor y de una pérdida de calidad medida (KLD 0,0196).

## Limitaciones y advertencias

- Requiere una build de Basalt con soporte para Qwen4-35B-A3B que, en el momento de la publicación, corresponde a un pull request no fusionado; el propio autor recomienda usar el pack oficial cuando esté disponible.
- La cuantización NVFP4 introduce una divergencia medible frente a BF16 (KLD 0,0196, 95,7 % de coincidencia top token), aceptable para muchas tareas pero no despreciable en dominios sensibles.
- La tabla de n-gramas de 23,1 GiB se lee desde SSD bajo demanda, por lo que el rendimiento depende de la velocidad del almacenamiento y puede degradarse en discos lentos.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación del modelo original en la documentación proporcionada.
- El rendimiento medido corresponde a un único hardware (RTX 5090 Laptop, 24 GB, 175 W); en GPUs con menos VRAM o menor ancho de banda los valores pueden diferir sustancialmente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de la calibración NVFP4 de RadixArk antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del empaquetado.

## Enlaces

- [Hugging Face: aurel92/Qwen4-35B-A3B-Basalt](https://huggingface.co/aurel92/Qwen4-35B-A3B-Basalt)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Calibración NVFP4: RadixArk/Qwen4-35B-A3B-NVFP4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4)
- [Repositorio de Basalt](https://github.com/jesdga95/basalt)
- [Pull request del conversor Qwen4: jesdga95/basalt#1263](https://github.com/jesdga95/basalt/pull/1263)
