# Hassan-touayouch/QUANT-FR-Qwen3-8B

## Resumen

QUANT-FR Qwen3-8B es una cuantización GPTQ de 4 bits (W4A16) del modelo Qwen3-8B de Alibaba Qwen, publicada por el desarrollador independiente Hassan-touayouch. Su particularidad frente a otras versiones de 4 bits públicas es que la calibración se ha realizado sobre 512 diálogos de chat en francés e inglés (256 en cada idioma), en lugar de sobre textos enciclopédicos en inglés, con el objetivo de preservar mejor el comportamiento del modelo de 16 bits en francés.

El modelo mantiene la arquitectura original de Qwen3-8B (transformer denso, contexto nativo de 32 768 tokens, familia Qwen3 con modo thinking opcional) y reduce el peso de 16,4 GB a 6,1 GB, lo que permite servirlo en una única GPU de 16 GB con vLLM. Según la model card, con contexto de 8 192 tokens no cabe en una GPU de 8 GB.

La relevancia actual es doble: por un lado, demuestra una metodología de calibración orientada al idioma y al uso conversacional real, con métricas aparcadas por bootstrap frente a las cuantizaciones GPTQ y AWQ públicas; por otro, ofrece una alternativa Apache 2.0 desplegable con API compatible con OpenAI para equipos que necesitan un LLM de 8B en francés con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), cuantizado GPTQ W4A16 |
| Parametros totales | 8B (modelo base Qwen3-8B; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens nativos en Qwen3-8B; configuración de servicio recomendada de 8 192 tokens |
| Tipos de cuantizacion | GPTQ W4A16, simétrico, grupos de 128; `lm_head` sin cuantizar |
| Idiomas soportados | Francés e inglés (evaluado en ambos) |
| Licencia | Apache 2.0 (datos de calibración con licencia comercial) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización GPTQ de Qwen3-8B, un transformer denso de la familia Qwen3. La cuantización se realizó con llm-compressor 0.12.0 en modo W4A16: pesos en 4 bits con grupos de 128 y activaciones en 16 bits, dejando `lm_head` sin cuantizar. El proceso completo de cuantización tardó 88 minutos en una GPU T4 y produjo un repositorio de 6,1 GB frente a los 16,4 GB del modelo en 16 bits.

La innovación principal está en el conjunto de calibración: 512 diálogos (256 en francés, 256 en inglés) con un máximo de 512 tokens por muestra y 232 000 tokens en total. Las respuestas de esos diálogos fueron regeneradas por Qwen3-4B sin mensaje de sistema, y el autor argumenta que este tipo de datos conversacionales se aproxima mejor al uso real que los textos de Wikipedia empleados habitualmente en calibraciones públicas. No se ha realizado ningún entrenamiento adicional ni ajuste fino: solo cuantización post-entrenamiento.

## Capacidades

- Generación de texto conversacional en francés e inglés, con calidad cercana al modelo de 16 bits según las métricas del autor.
- Razonamiento multi-paso y modo thinking de Qwen3 (verificado en una pregunta, calidad no evaluada; desactivado por defecto en el servidor QUANT-FR).
- Generación y comprensión de código, heredadas del modelo base Qwen3-8B.
- Tool calling / function calling: soportado vía `--enable-auto-tool-choice --tool-call-parser hermes` en vLLM; 100 % de acierto en 40 casos de llamada de herramienta exacta.
- Extracción de información estructurada en JSON: 83,3 % de exactitud en 60 casos, frente al 86,7 % del modelo de 16 bits.
- Comprensión lectora y respuesta sobre documentos largos: 100 % en las pruebas de preguntas sobre documento e información en texto largo.
- Traducción inglés → francés con una degradación mínima en chrF (−0,16) respecto al modelo de 16 bits.

## Casos de uso

- Atención al cliente automatizada en francés: con contexto de 8 192 tokens y un rendimiento medido de 64 usuarios concurrentes en una T4, el modelo puede gestionar conversaciones multi-turno con historial largo en un solo acelerador de gama baja.
- Extracción de datos estructurados: el 83,3 % de exactitud en extracción JSON exacta lo hace viable para pipelines de parsing de documentos y formularios en francés, con validación posterior en producción.
- Agentes con herramientas: el soporte de tool calling con parser Hermes y el 100 % de acierto en llamadas exactas permiten integrarlo en flujos de agentes que consultan APIs o bases de datos.
- Traducción automática EN → FR: la degradación de solo 0,16 puntos de chrF frente al modelo de 16 bits lo hace adecuado para traducción de contenido interno o prepublicación.
- Respuesta sobre documentación técnica: la ventana de contexto y el 100 % en preguntas sobre documento permiten construir asistentes de consulta sobre manuales o bases de conocimiento.
- Despliegue en infraestructura modesta: con 6,1 GB de pesos y vLLM en una GPU de 16 GB (o T4), encaja en entornos con presupuesto de hardware limitado, incluyendo servidores de inferencia de un solo nodo.
- Prototipado e investigación en PLN francés: sirve como base cuantizada reproducible para experimentos que necesitan comparar contra el modelo de 16 bits con coste reducido.

## Benchmarks y rendimiento

Métricas en francés publicadas por el autor (desviación respecto al modelo de 16 bits):

| Medida | QUANT-FR | GPTQ público | AWQ público |
|---|---|---|---|
| Tokens distintos del 16 bits (MT-Bench, respuesta impuesta) | 4,96 % | 6,00 % | 5,48 % |
| Pérdida (nll) en artículos de prensa | +0,034 | +0,038 | +0,048 |
| Belebele (comprensión) | −0,2 pt | −2,0 pt | +1,3 pt |
| Traducción EN → FR (chrF) | −0,16 | −0,46 | −0,35 |

Pruebas de capacidad y tareas de negocio en francés:

| Tarea | 16 bits | AWQ público | QUANT-FR |
|---|---|---|---|
| Extracción JSON exacta (60 casos) | 86,7 % | 66,7 % | 83,3 % |
| Llamada de herramienta exacta (40 casos) | 100 % | 97,5 % | 100 % |
| Preguntas sobre documento (60 casos) | 100 % | 100 % | 100 % |
| Información en texto largo (72 casos) | 100 % | 100 % | 100 % |

Frente al GPTQ público, el autor reporta Belebele FR +1,8 pt [0,3; 3,2] y acuerdo +1,0 pt [0,7; 1,4], con intervalos de confianza al 95 % por bootstrap y comparación aparcada.

Rendimiento de servicio en T4 (fp16, vLLM 0.34.0): 64 usuarios simultáneos servidos (máximo probado, en el límite de 10 tokens/s por usuario) y 606 tokens/s agregados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,1 GB solo para pesos; con caché KV y contexto de 8 192 tokens, el autor indica que cabe en una GPU de 16 GB y que una de 8 GB no es suficiente.
- GPU recomendadas: T4 (medido), L4, RTX 4090, A10, A100 y H100. El autor solo ha validado T4 en fp16.
- GPU de consumo: cabe en tarjetas de 16 GB o más (RTX 4080, 4090, 4060 Ti de 16 GB); no cabe en GPUs de 8 GB con el contexto recomendado.
- Despliegue: vLLM ≥ 0.34 con `--dtype float16 --max-model-len 8192 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser hermes`; también existe un servidor QUANT-FR con Docker y API compatible con OpenAI.
- Latencia: en T4 con un solo usuario, aproximadamente 5 s hasta el primer token (p95) para 2 000 tokens de entrada.
- Throughput: 606 tokens/s agregados con 64 usuarios concurrentes en T4, en el límite de 10 tokens/s por usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUANT-FR Qwen3-8B | 8B | 32 768 (servicio a 8 192) | GPTQ W4A16, safetensors | Apache 2.0 | Hugging Face |
| Qwen3-8B (16 bits) | 8B | 32 768 | safetensors fp16/bf16 | Apache 2.0 | Hugging Face |
| GPTQ público de Qwen3-8B | 8B | 32 768 | GPTQ 4 bits | Apache 2.0 | Hugging Face |
| AWQ público de Qwen3-8B | 8B | 32 768 | AWQ 4 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; las cifras de la tabla de rendimiento comparan únicamente contra el modelo de 16 bits y las cuantizaciones públicas citadas por el autor.

## Limitaciones y advertencias

- Como toda cuantización de 4 bits, diverge del modelo de 16 bits en aproximadamente el 5 % de los tokens en respuesta impuesta.
- La lectura de documentos largos es lenta en T4: unos 5 s hasta el primer token (p95) para 2 000 tokens con un solo usuario.
- Las mediciones se limitan a T4 en fp16 con vLLM 0.34.0; otros motores y GPUs no han sido probados.
- Las evaluaciones cubren solo francés e inglés; el comportamiento en otros idiomas no está caracterizado.
- El modo thinking de Qwen3 funciona pero su calidad no ha sido evaluada y el servidor QUANT-FR lo desactiva por defecto.
- Riesgo de alucinación inherente al modelo base Qwen3-8B; la cuantización puede acentuarlo en tareas de razonamiento largo.
- Los datos de calibración tienen licencia comercial, lo que puede afectar a la redistribución del conjunto de datos aunque los pesos sean Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.
- El recuento de parámetros no está verificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hassan-touayouch/QUANT-FR-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del servidor QUANT-FR: https://github.com/Touayouch/quant-fr
- Guía de despliegue: https://github.com/Touayouch/quant-fr/blob/main/docs/deploiement.md
- Resumen de resultados: https://github.com/Touayouch/quant-fr/blob/main/results/final/summary_qwen3_8b.md
