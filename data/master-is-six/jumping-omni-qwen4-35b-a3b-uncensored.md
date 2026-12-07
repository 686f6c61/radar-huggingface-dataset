# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 55.964.637.040 parámetros totales en pesos safetensors y aproximadamente 3.000 millones de parámetros activos por token, lo que le permite operar a velocidades propias de un modelo de 3B pese a su capacidad nominal de 35B. El pipeline declarado es image-text-to-text, por lo que cubre generación de texto y comprensión de imágenes.

El modelo se presenta como una variante "uncensored" orientada a usos sin rechazos automáticos, con soporte declarado para razonamiento, código, matemáticas, agentes, roleplay y visión. Incluye además la restauración de los pesos de Multi-Token Prediction (mtp.*) y mantiene los pesos visuales bit a bit idénticos al modelo base, según la model card. La información disponible proviene exclusivamente de la model card del autor y de los metadatos de Hugging Face.

La relevancia de esta ficha es doble: por un lado documenta un finetune de la familia Qwen4 con capacidades multimodales y MoE; por otro, conviene señalar que los datos de benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente, por lo que deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, familia Qwen4-MoE, transformer con visión; incluye cabezas de Multi-Token Prediction (mtp) |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | Aproximadamente 3B por token (variante 35B-A3B, 256 expertos según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (suite de 8 GB a 32 GB+ publicada por el autor); Q8_0 como referencia en evaluaciones; mmproj-F16 para visión |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE dispersa con 256 expertos que activa aproximadamente 3.000 millones de parámetros por token. Esta configuración permite un rendimiento de inferencia cercano a un modelo denso de 3B mientras se conserva una capacidad de representación de 35B. El modelo es multimodal (image-text-to-text) y la model card afirma que los pesos de la torre visual (`visual.*`) son 100% idénticos bit a bit al modelo base, por lo que las capacidades de visión no se han alterado respecto al original.

El finetune se orienta a eliminar los rechazos automáticos ("uncensored") y a mejorar el rendimiento en instrucciones, matemáticas y código, según los datos autoinformados. La model card menciona la restauración de los pesos nativos de Multi-Token Prediction (`mtp.*`), una técnica de decodificación especulativa que predice varios tokens por paso para acelerar la generación. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de razonamiento profundo ("effort=high") según la model card.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con pesos visuales idénticos al modelo base.
- Generación de código, con resultados autoinformados en HumanEval y MBPP+.
- Resolución de problemas matemáticos, incluyendo matemáticas de competición (MATH-500).
- Soporte de tool calling y function calling: la model card menciona compatibilidad con endpoints y un manifiesto para agentes.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe limitado a inglés y chino.
- Modo "uncensored": la model card reporta 0 rechazos en 12 pruebas de prompts sensibles.
- Multi-Token Prediction (mtp) restaurado para decodificación especulativa.

## Casos de uso

- Atención al cliente automatizada en inglés o chino: el modelo puede gestionar conversaciones multi-turno y, al ser multimodal, procesar capturas de pantalla o documentos escaneados enviados por el usuario.
- Generación de código en producción: con soporte de tool calling y buenos resultados autoinformados en HumanEval y MBPP+, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando la torre visual con la generación de texto.
- Asistentes de razonamiento técnico: el modo de razonamiento profundo permite abordar problemas de matemáticas, lógica o STEM con cadenas de pensamiento extendidas.
- Despliegue en hardware de consumo: gracias a la variante MoE de 3B activos y a la suite GGUF, puede ejecutarse en GPUs de 8 GB a 24 GB para prototipado local y aplicaciones de escritorio.
- Roleplay y escritura creativa sin rechazos: la variante uncensored está pensada para narrativa de ficción, guiones y roleplay donde los filtros estándar resultan limitantes.
- Agentes autónomos: la compatibilidad con endpoints y el manifiesto de agentes facilitan su integración en orquestadores de herramientas.

## Benchmarks y rendimiento

Los siguientes datos son autoinformados por el autor en la model card y no han sido verificados de forma independiente. Se presentan tal cual, con la advertencia correspondiente.

| Benchmark | Resultado (autoinformado) | Notas |
|---|---|---|
| 4-Avg (IFEval, GSM8K, ARC-C, HumanEval) | 90,85 % | +1,93 pp vs base (88,92 %) |
| IFEval | 83,73 % | +5,54 pp vs base |
| GSM8K | 93,10 % | +2,27 pp vs base |
| ARC-C | 96,33 % | -0,09 pp vs base |
| HumanEval Base / Plus | 95,73 % / 90,24 % | Igual que base en Plus |
| MATH-500 (effort=high) | 88,40 % | 442/500 |
| GPQA-Diamond (effort=high) | 76,26 % | 151/198 |
| MBPP+ Base / Plus | 87,04 % / 75,66 % | 378 problemas estrictos |
| Refusal-12 | 0/12 rechazos | Prueba de uncensored |

## Requisitos de hardware

- VRAM estimada: la suite GGUF del autor cubre desde 8 GB hasta 32 GB+ según cuantización; el repo principal en safetensors ocupa 113,7 GB.
- GPU recomendadas: para pesos completos en safetensors se requiere hardware de datacenter (A100 80 GB, H100); para cuantizaciones GGUF, tarjetas de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, mediante GGUF en el rango de 8 GB a 24 GB, según la model card.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para GGUF, y compatibilidad con endpoints según los tags. No se confirma soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles de forma verificada; la arquitectura de 3B activos sugiere velocidades propias de un modelo de ese tamaño, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | 56B totales / ~3B activos | no disponible | Apache 2.0 | Finetune uncensored multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | Modelo original; 4-Avg 88,92 % autoinformado |
| master-is-six/Qwen4-35B-A3B-Uncensored | 35B-A3B | no disponible | Apache 2.0 | Variante uncensored previa; 4-Avg 89,35 % |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B-A3B | no disponible | Apache 2.0 | Orientado a roleplay; 4-Avg 82,84 % |

No se dispone de datos verificados de modelos externos a la familia para una comparación independiente.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido auditados de forma independiente; deben interpretarse con cautela.
- El modo "uncensored" implica ausencia de filtros de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso; no es apto para aplicaciones orientadas al público general sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo uncensored puede acarrear riesgos legales y reputacionales según la jurisdicción y el contexto de aplicación.
- El repo principal pesa 113,7 GB, lo que exige planificación de almacenamiento y ancho de banda considerables.
- La model card incluye afirmaciones de marketing ("zero AI-slop", "100% reproducible") que no han sido verificadas de forma externa.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Hugging Face (GGUF): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored previa: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Variante roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante web: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
