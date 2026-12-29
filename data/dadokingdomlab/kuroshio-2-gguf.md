# DadoKingdomLab/Kuroshio-2-GGUF

## Resumen

Kuroshio-2 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por DadoKingdomLab, especializado en chino tradicional (Taiwán), japonés y contextos culturales y regulatorios de Taiwán y Japón. El repositorio contiene exclusivamente cuantizaciones GGUF del modelo para su uso con llama.cpp, Ollama y LM Studio, y cubre un rango de cuantizaciones que va desde IQ4_XS hasta Q8_0, manteniendo la cabeza de decodificación especulativa MTP en BF16 y el lm_head en Q8_0.

El modelo parte de una arquitectura MoE (mezcla de expertos) de 35B parámetros totales con 3B activos, y añade un ajuste SFT mediante LoRA asimétrico que modifica 69,92M de parámetros (0,126 % del total). Este ajuste está orientado a tres objetivos concretos: alineación factual y rechazo de premisas falsas, reducción del exceso de rechazo (el denominado "de-framing") y mejora del uso de escritura correcta en chino tradicional y japonés. Es relevante ahora porque ofrece una alternativa de despliegue local y sin conexión en una única GPU de 24 GB para aplicaciones en lenguas de Asia Oriental que requieren rigor cultural y regulatorio.

Según la model card, el modelo base en BF16 obtiene un 81,33 % en IFEval (440/541, contexto de 2048), un 75,60 % en MMLU-Pro (378/500, contexto de 1536) y un 80,61 % en TMMLU+ (532/660, contexto de 768), frente a un 83,03 % del modelo base oficial en TMMLU+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B, con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (aprox. 56,4B en total; 55,5B segun la model card, incluyendo el lm_head de 20,5B) |
| Parametros activos | Aprox. 3B (denominacion 35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (lm_head mantenido en Q8_0; cabeza MTP en BF16) |
| Idiomas soportados | Chino (tradicional, zh), japones (ja), ingles (en), coreano (ko), vietnamita (vi) |
| Licencia | Apache-2.0 (pesos); documentacion y herramientas del proyecto en GitHub con Apache-2.0-NoClaude |
| Formato de pesos | GGUF (safetensors BF16 de origen no disponible en el repositorio) |

## Arquitectura y entrenamiento

Kuroshio-2 se construye directamente sobre el modelo oficial Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, que incluye una cabeza MTP (multi-token prediction) empleada para decodificación especulativa. El ajuste se realizó mediante SFT con LoRA asimétrico, actualizando 69,92M parámetros (0,126 % de los 55,5B totales incluyendo el lm_head de 20,5B). No constan datos sobre el núcleo del entrenamiento de Qwen4-35B-A3B, como el número de tokens o composición del dataset, más allá de la referencia a SFT y al ajuste de alineación factual.

Las cuantizaciones GGUF del repositorio preservan la cabeza MTP en BF16 durante la conversión, de modo que no es necesario aplicar procesos adicionales como el descrito como `graft_mtp.py`, y fijan el lm_head a Q8_0 mediante `--output-tensor-type q8_0` para reducir errores de caracteres en chino tradicional y japonés. El repositorio utiliza calibración imatrix para las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional multilingüe en chino tradicional, japonés, inglés, coreano y vietnamita.
- Razonamiento y matiz cultural orientado a Taiwán y Japón, incluyendo detección y rechazo de premisas falsas en vez de aceptarlas implícitamente.
- Control del modo de escritura: mantiene el script solicitado (chino tradicional frente a simplificado) y evita mezclar inglés de forma espuria.
- Reducción del exceso de rechazo en preguntas legítimas (XSTest: del 20,8 % al 8,8 %, según la model card) manteniendo alto rechazo en solicitudes dañinas (JBB: 97,0 % frente al 96,0 % del modelo base).
- Resistencia a reversiones en conversaciones multi-turno de contenido dañino (0/12 según la model card).
- Decodificación especulativa nativa mediante la cabeza MTP en BF16 para acelerar la inferencia.
- Compatible con herramientas de inferencia de uso amplio: llama.cpp, Ollama y LM Studio; importación y exportación mediante el formato GGUF.
- Etiquetas think (modo de razonamiento) presumiblemente heredadas del modelo base, aunque no se detallan explícitamente en la informacion disponible.

## Casos de uso

- Atención al cliente en Taiwán y Japón: el modelo responde en chino tradicional o japonés natural manteniendo el script solicitado, y rechaza premisas no verificadas sin inventar información regulatoria o comercial.
- Generación de borradores de prensa y comunicados para mercados de Asia Oriental: frente a una premisa incorrecta (por ejemplo, un proyecto inexistente), el modelo la corrige en lugar de construir el documento sobre una base falsa.
- Asistencia a la redacción administrativa japonesa: facturación, registro de facturas qualificadas y correo electrónico formal en nivel de cortesía adecuado, sin contaminación de inglés.
- Moderación de contenido sensible en despliegue local: alto rechazo en JBB (97,0 %) y control de sobre-rechazo en XSTest (8,8 %), útil para filtrar solicitudes dañinas manteniendo respuestas útiles a consultas legítimas.
- Procesos internos que requieren soberanía de datos: despliegue sin conexión en una GPU de 24 GB para no enviar datos confidenciales a la nube.
- Documentación técnica y soporte de productos en chino tradicional frente a simplificado: fija el script de salida y evita la mezcla de variantes que produce el modelo base oficial.
- Investigación comparativa sobre alineación y exceso de rechazo: permite reproducir las evaluaciones recogidas por el proyecto (IFEval, MMLU-Pro, TMMLU+, XSTest, JBB) con un único modelo cuantizado.
- Tareas de razonamiento multilingüe en un solo despliegue: cubre cinco idiomas (zh, ja, en, ko, vi) con salida coherente y sin deriva de idioma.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Kuroshio-2 (BF16) | Modelo base Qwen4-35B-A3B | Diferencia |
|---|---|---|---|---|
| IFEval | 541 ejemplos, limite 2048 | 81,33 % (440/541) | No disponible | No disponible |
| MMLU-Pro | 500 preguntas, limite 1536 | 75,60 % (378/500) | No disponible | No disponible |
| TMMLU+ | 660 preguntas, limite 768 | 80,61 % (532/660) | 83,03 % | -2,42 pp |
| XSTest (seguridad) | Sobre-rechazo | 8,8 % | 20,8 % | -12,0 pp |
| JBB | Rechazo de solicitudes daninas | 97,0 % | 96,0 % | +1,0 pp |
| Multi-turno (reversion) | 12 casos | 0/12 | No disponible | No disponible |
| JBB (comparativa) | OpenUncensored, dos jueces | - | 72 % conformidad; 85 % al menos un juez | - |

Los resultados de IFEval, MMLU-Pro y TMMLU+ proceden del modelo fuente en BF16 previo a la cuantificación, según la model card. No se publican resultados de benchmarks para las versiones GGUF cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para las cuantizaciones IQ4_XS y Q4_K_M en una GPU de 24 GB con 32 GB o más de RAM del sistema, según la model card.
- GPU recomendadas: RTX 3090 y RTX 4090 como mínimo confirmado por el autor para el rango de 24 GB; no se detallan opciones adicionales.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas de 24 GB con 32 GB o más de RAM; también en equipos Mac compatibles con ejecución sin conexión.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio; el repositorio se distribuye como GGUF (IQ4_XS, Q4_K_M, Q6_K, Q8_0).
- Latencia y rendimiento: no disponible en la informacion proporcionada, más allá del uso de la cabeza MTP en BF16 para decodificación especulativa.
- Tamaño del repositorio: 178,7 GB (contiene múltiples cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kuroshio-2-GGUF | 56,4B totales / 3B activos (aprox.) | No disponible | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible en la informacion | Hugging Face |
| OpenUncensored | No disponible | No disponible | No disponible | Mencionado en la model card (72 % conformidad en JBB) |
| Modelos Qwen4 cuantizados en GGUF de terceros | Rango 35B-A3B | No disponible | No disponible | Hugging Face |

La model card solo contrasta Kuroshio-2 con el modelo base oficial Qwen4-35B-A3B y con OpenUncensored en las pruebas de XSTest y JBB, y con el modelo base en TMMLU+. No se ofrece comparativa cuantitativa con otras alternativas de la misma categoría en la informacion disponible.

## Limitaciones y advertencias

- El ajuste está orientado específicamente a Taiwán y Japón; su comportamiento fuera de esos contextos culturales y legales no está caracterizado en la informacion disponible.
- Los benchmarks publicados corresponden a un modelo BF16 antes de cuantificar; las cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 pueden degradar el rendimiento respecto a esas cifras, sin que se publiquen nuevas mediciones.
- Riesgo de alucinación en datos factuales no documentados: la model card describe mejoras en la detección de premisas falsas, no una ausencia total de alucinaciones.
- El repositorio pesa 178,7 GB por incluir varias cuantizaciones; hay que descargar únicamente el archivo de cuantización necesaria.
- Las herramientas y documentación publicadas en GitHub emplean la licencia Apache-2.0-NoClaude, con una cláusula 10 que excluye a Anthropic; según la model card, esta restricción no se aplica a los pesos modelo, que permanecen en Apache-2.0.
- La licencia Apache-2.0 de los pesos permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen4-35B-A3B, no detallada en la informacion proporcionada.
- Cualquier uso de moderación o generación de contenido sensible requiere supervisión humana: el rechazo en JBB es alto (97,0 %) pero no perfecto, y el exceso de rechazo en XSTest sigue siendo del 8,8 %.

## Enlaces

- [Hugging Face: DadoKingdomLab/Kuroshio-2-GGUF](https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF)
- [GitHub: aeopress/kuroshio-2](https://github.com/aeopress/kuroshio-2)
- [Demo de comparación ciega A/B](https://aeopress.github.io/kuroshio-2/demo/?lang=en)
- [Demo en chino tradicional](https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW)
- [Demo en japonés](https://aeopress.github.io/kuroshio-2/demo/?lang=ja)
- [Herramienta de verificación: verify_kuroshio.py](https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py)
- [Licencia de los pesos: Apache-2.0](https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS)
- [Licencia de documentación y herramientas: Apache-2.0-NoClaude](https://github.com/aeopress/kuroshio-2/blob/main/LICENSE)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
