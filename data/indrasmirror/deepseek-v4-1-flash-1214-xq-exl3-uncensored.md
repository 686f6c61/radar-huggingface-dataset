# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantización mixta publicada por IndrasMirror sobre el checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek. El modelo es un MoE (mixture of experts) con 12.861 expertos enrutados codificados en formato EXL3 (trellis, tipo 254) y 1.512 expertos en XQ (ternario / 2-bit / 3-bit), más el resto en MXFP4 nativo; el bloque denso se sirve como Q8_0 y se recuantiza a q6_K al cargar. El resultado ocupa 126 GiB y está pensado para ejecutarse en un PC de gama alta con una RTX 4090 y una RTX 3060 como tarjeta auxiliar.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización guiada por sensibilidad medida (daño por banda de capas y por experto) que reduce el error modelado alrededor de un 23 % frente a un mapa solo EXL3 a 125 GiB. No es un GGUF estándar de llama.cpp: la mayoría de expertos son tensores EXL3 en un sidecar y requieren el motor Xolotl. La variante "uncensored" no modifica los pesos, sino que aplica un adaptador en tiempo de ejecución (ablación o LoRA).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con bloque denso y expertos enrutados; incluye drafter DSpark y visión |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 524.288 tokens (según el ejemplo de arranque con `--max-context 524288`) |
| Tipos de cuantización | EXL3 trellis (tipo 254) con codebook por experto y `mul1`; XQ ternario / 2-bit / 3-bit; MXFP4 nativo; denso Q8_0 servido como q6_K; Engram IQ4NL; drafter 192x2bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xolotl` (un archivo de 155 GB) y GGUF propietario en `DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF/`; sidecar EXL3; LoRA de uncensoring en GGUF; adaptador `.abl2` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE de DeepSeek. La cuantización reparte bits por experto según el daño medido con sensibilidad de gradiente sobre el padre 1214: 12.861 expertos enrutados usan EXL3 trellis con profundidad de codebook mixta por experto, 1.512 usan XQ (ternario, 2-bit o 3-bit) ajustados con calibración GPTQ-style sobre el conjunto 1214, y el resto permanece en MXFP4 nativo. El bloque denso se sirve como Q8_0 y se recuantiza a q6_K al cargar (`STRATA_DENSE_REQUANT=q6_K`).

La innovación técnica principal es la asignación de precisión guiada por daño medido: el solve mixto obtiene aproximadamente un 23 % menos de error modelado que un mapa solo EXL3 a 125 GiB. Además, la versión del 20 de diciembre de 2026 ("Kintsugi heal") midió la pérdida por banda de 5 capas, reasignó bits y recodificó 5.087 expertos (4.370 nuevas codificaciones EXL3), mejorando la NLL de 0,7227 a 0,7145 y el top-1 de 0,8100 a 0,8118 en el conjunto api1214. Las capas 5-14 resultaron las más sensibles y recibieron más bits. El modelo incluye un drafter DSpark para decodificación especulativa y una ruta de visión. El "uncensoring" se aplica en tiempo de ejecución mediante ablación (`--ablate`) o LoRA (`--lora`), sin modificar los pesos del padre.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 524.288 tokens.
- Decodificación especulativa mediante drafter DSpark (192x2bit), con throughput medido de 65 tok/s escribiendo y 1.959 tok/s leyendo a 20K de prompt en RTX 4090 + RTX 3060.
- Capacidades de visión (modo `--vision dynamic`).
- Modo de razonamiento con etiquetas think (el modelo base las soporta; la LoRA de uncensoring reporta 0/100 rechazos en chat y 0/100 en think frente a 99/100 y 3/100 del base).
- Ejecución distribuida en dos GPU con `--gpu-mode peer` y `--route-prior 0.7`.
- Tablas Engram IQ4NL para memoria externa de contexto largo.
- No hay información disponible sobre tool calling, function calling ni soporte de agentes en la documentación proporcionada.

## Casos de uso

- Asistente local de contexto largo: con 524.288 tokens de ventana y 1.959 tok/s de lectura a 20K, el modelo permite cargar documentación extensa, repositorios o transcripciones completas en una sola pasada sin trocear el contexto.
- Generación de texto creativo sin filtros: la variante uncensored con LoRA o ablación reduce los rechazos a 0/100 en chat y think, adecuada para escritura de ficción, guiones o contenido editorial que los modelos alineados suelen rechazar.
- Análisis de documentos técnicos y código en local: el modelo corre íntegramente en un PC con RTX 4090 + RTX 3060, sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Prototipado de agentes con razonamiento extendido: el modo think y la ventana de 524K permiten cadenas de razonamiento largas; el drafter DSpark acelera la generación en esos bucles.
- Evaluación de cuantizaciones: el repo incluye métricas de NLL, top-1 y KL frente a la API del padre, útil para investigadores que comparan estrategias de cuantización guiada por sensibilidad.
- Despliegue en estaciones de trabajo con dos GPU: el modo peer con `--route-prior 0.7` reparte el modelo entre una RTX 40 principal y cualquier RTX 30/40 auxiliar (3060, 3090, 4070), lo que permite reutilizar hardware heterogéneo.
- Investigación sobre uncensoring en tiempo de ejecución: el adaptador `.abl2` y la LoRA permiten activar y desactivar el comportamiento sin recuantizar, útil para estudiar alineación y rechazos.

## Benchmarks y rendimiento

| Métrica (conjunto api1214, 238 casos / 20.372 posiciones, una tarjeta) | XQ-EXL3 1214 |
|---|---|
| NLL | 0,7217 |
| Top-1 de acuerdo con el token de la API | 80,99 % |
| Solapamiento con el top-20 de la API | 0,8042 |
| KL (top-20 API ‖ modelo) | 0,42805 |
| `--ppl` p9k, filas 8000:9000: NLL / top-1 | 2,4171 / 51,70 % |
| Denso EXL3 K5 vs q6_K: NLL API / KL(api) / KL(ppl) | 0,7188 / 0,00685 / 0,099666 |
| Denso EXL3 K6 vs q6_K: NLL API / KL(api) / KL(ppl) | 0,7227 / 0,00595 / 0,102513 |
| Gauntlet v3-small | 4,50 (4/6/6; API 1214: 4,50) |
| LoRA uncensor, rechazos chat / think (/100) | 0/100 / 0/100 (base: 99/100 / 3/100) |
| Gauntlet v3-small con LoRA | 4,50 |

Tras el "Kintsugi heal" del 20 de diciembre de 2026, la NLL en api1214 pasó de 0,7227 a 0,7145 y el top-1 de 0,8100 a 0,8118. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: el modelo ocupa 126 GiB en disco; el archivo `.xolotl` mide 155 GB. Se ejecuta en una RTX 4090 con una RTX 3060 como tarjeta auxiliar (o cualquier RTX 30/40 como helper: 3060, 3090, 4070).
- GPU recomendadas: RTX 40 como tarjeta principal para el `.xolotl`; el GGUF está pensado para RTX 30 (también corre en RTX 40, más lento). RTX 50 no ha sido probada por el autor.
- No cabe en una sola GPU de consumo: requiere al menos dos tarjetas o una configuración con memoria unificada de 126 GiB.
- Despliegue: motor Xolotl-Ada para `.xolotl` (`xolotl-ada serve`) o `ds41_generate` para el GGUF. No es compatible con llama.cpp, Ollama ni LM Studio.
- Rendimiento medido (RTX 4090 + RTX 3060): escritura a 20K de prompt 65 tok/s con `.xolotl` y 27,2 tok/s con GGUF; lectura 1.959 tok/s y 728 tok/s respectivamente; tiempo hasta la primera palabra de unos 2 s (`.xolotl`) y 4,4 s (GGUF).
- Disco: aproximadamente 268 GB en NVMe para `.xolotl` y 264 GB para GGUF.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base DeepSeek-V4.1-Flash-1214 (API) se usa como referencia en las métricas de la propia ficha: Gauntlet v3-small 4,50 en ambos, y rechazos 99/100 en chat y 3/100 en think frente a 0/100 con la LoRA uncensor.

## Limitaciones y advertencias

- No es un GGUF estándar: la mayoría de expertos son tensores EXL3 en un sidecar y requieren el motor Xolotl; no funciona con llama.cpp, Ollama ni LM Studio.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere hardware muy específico (RTX 40 principal + RTX 30/40 auxiliar) y unos 268 GB de disco NVMe.
- La versión uncensored elimina los rechazos (0/100), lo que implica riesgo de generar contenido no filtrado; debe usarse con control editorial y legal.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas publicadas son de fidelidad frente a la API del padre, no de corrección factual.
- Idiomas soportados no disponibles; no hay garantía documentada de rendimiento multilingüe.
- Licencia MIT, pero el modelo base y el motor Xolotl pueden tener condiciones adicionales no detalladas aquí.
- El GGUF no ha sido probado en RTX 50.
- Las actualizaciones "in place" (Kintsugi heal) cambian los hashes: si se descargó antes del 20 de diciembre de 2026 hay que volver a descargar el GGUF y las partes `V41-XQ-EXL3-1214.exl3/` y ejecutar `reassemble.sh`.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
