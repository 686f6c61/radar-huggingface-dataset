# Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF

## Resumen

`Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF` es una cuantización GGUF del modelo denso Qwen3.8-27B de Qwen, publicada por el usuario Alex-CT y optimizada específicamente para GPUs NVIDIA Pascal (Quadro P-series, GTX 10-series y Tesla P-series). El objetivo no es otro que hacer viable la inferencia de un modelo de 27.656 millones de parámetros en hardware de arquitectura Pascal, que carece de tensores de bajo rango para operaciones en punto flotante reducido, pero dispone de unidad de enteros de 8 bits (DP4A) aprovechable con formatos de cuantización concretos.

El repositorio incluye dos artefactos: el peso del modelo con la cabeza de draft MTP integrada (15,5 GB, formato IQ4_XS al 93 % de los pesos y Q8_0 para embeddings y proyecciones K/V) y un proyector multimodal `mmproj` de 0,5 GB que habilita la entrada de imágenes. Requiere obligatoriamente el fork `llama.cpp-pascal`, no siendo compatible ni estando probado con `llama.cpp` original.

Su relevancia actual es de nicho pero muy concreta: permite desplegar localmente un modelo de 27B con capacidades de visión y decodificación especulativa en estaciones con dos Quadro P5000 o P6000, donde las alternativas estándar en FP16 o incluso Q4/Q5 de otros repositorios simplemente no caben o funcionan con mucho menor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), con cabeza MTP (draft head) integrada |
| Parametros totales | 27.656.242.176 (27,66B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; el autor indica pruebas con contexto 8192 y el nombre del repo menciona "64k" |
| Tipos de cuantizacion | IQ4_XS (93 % de los pesos, incluida la cabeza de salida, cuantización GPTQ) + Q8_0 (embeddings de palabras y proyecciones de clave y valor); caché K/V en IQ4_NL en uso diario; proyector mmproj en Q8_0 |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3.8-27B, no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp-pascal) |

## Arquitectura y entrenamiento

Se trata de una cuantización sobre el modelo base Qwen3.8-27B, un transformer de 27,66B parámetros con arquitectura densa y pipeline `image-text-to-text`. Los pesos originales en BF16 fueron cuantizados por Alex-CT utilizando una matriz de importancia (imatrix) proporcionada por Unsloth. La cuantización combina IQ4_XS para el 93 % de los pesos (incluyendo la cabeza de salida, cuantizada con GPTQ) con Q8_0 en embeddings y proyecciones K/V, buscando minimizar la divergencia KL frente a BF16.

La innovación técnica clave es la orientación a la unidad DP4A de las GPUs Pascal, presente en las generaciones GTX 10xx, Quadro P-series y Tesla P-series. Además, el archivo GGUF integra la cabeza MTP (Multi-Token Prediction) de Qwen3.8, habilitando decodificación especulativa mediante `--spec-type draft-mtp` en el fork `llama.cpp-pascal`. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Comprensión de imágenes mediante el proyector externo `mmproj` (pipeline `image-text-to-text`).
- Decodificación especulativa nativa con la cabeza MTP integrada.
- Carga distribuida en tensor a través de dos GPUs con `-sm tensor`.
- Servidor compatible con la API de endpoints (`endpoints_compatible`), con `llama-server` como backend.
- Multiples slots de inferencia paralela mediante `-np 4`.
- Heredadas del modelo base (no declaradas explícitamente en la model card): razonamiento, generación de código y matemáticas.
- No se documenta soporte explícito de tool calling, agentes ni modos de razonamiento aditivos.

## Casos de uso

- Despliegue de un modelo 27B en estaciones de trabajo legacy con dos Quadro P5000 o P6000: el cuantizado IQ4_XS con Q8_0 selectivo está dimensionado para encajar en dos tarjetas de 16 GB, evitando adquisición de hardware moderno.
- Asistente multimodal local con entrada de imágenes: la combinación `-m` + `--mmproj` permite realizar consultas sobre diagramas, capturas o documentos escaneados sin salir de la máquina.
- Chat conversacional con contexto medio (8K según las pruebas del autor): útil para sesiones multi-turno en entornos con privacy estricta.
- Generación de código en producción con decodificación especulativa: `--spec-type draft-mtp` reduce la latencia de generación (47,5–64,2 tokens/s medidos) en un bucle de chat.
- Servidor multi-cliente interno con `-np 4`: permite atender hasta cuatro peticiones concurrentes en redes de oficina o laboratorio.
- Evaluación y experimentación con cuantizaciones IQ4_XS + Q8_0 selectivo sobre modelos Qwen3.8: útil para investigadores que estudian impacto de cuantización (tabla KL divergence comparando t56gu de diciembre con la revisión actual).
- Fine-tuning ligero downstream en entornos Pascal: el modelo puede servir de base para LoRA o distillation sobre hardware antiguo, dado que los pesos están en GGUF y la licencia Apache-2.0 facilita redistribución.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo BF16 original (divergencia KL, donde menor es mejor) y de velocidad con un chat de ~7.650 tokens de prompt, 400 tokens generados, mediana de tres primeras respuestas:

| Texto | Tokens | Old file, mean | This file, mean | Cambio | Median this file | Misma 1a opcion |
|---|---|---|---|---|---|---|
| Real chats | 20475 | 0.1107 | 0.0832 | -25 % | 0.0073 | 93.0 % |
| Código | 24570 | 0.0130 | 0.0124 | -5 % | 0.0005 | 97.1 % |
| Wikipedia | 8190 | 0.0149 | 0.0161 | +8 % | 0.0057 | 94.7 % |

| Configuracion | Lectura | Escritura |
|---|---|---|
| 2 x Quadro P6000 (24 GB, OC) | 641 tokens/s | 64.2 tokens/s |
| 2 x Quadro P5000 (16 GB, OC) | 521 tokens/s | 47.5 tokens/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el peso del modelo: ~15,5 GB (IQ4_XS) + ~0,5 GB (mmproj Q8_0) = ~16 GB; con caché K/V en IQ4_NL y contexto 8192 adicional, cabe en dos GPUs de 16 GB.
- Unidades de 24 GB: el modelo cabe holgadamente en una sola Quadro P6000 (24 GB), aunque el autor prueba en configuración dual con `-sm tensor`.
- GPUs recomendadas (target del autor): Quadro P5000/P6000, GTX 10-series y Tesla P-series.
- Cabe en consumer Pascal (GTX 1080 Ti 11 GB no cabe entero; sería necesaria descarga parcial a RAM); en RTX modernas también funcionaría siempre que se use el mismo fork y las instrucciones DP4A sean compatibles, aunque no es el hardware objetivo.
- Opciones de despliegue: `llama.cpp-pascal` (fork obligatorio con soporte DP4A y `draft-mtp`), a través de `llama-server` para exponer la API HTTP.
- Comandos de lanzamiento probados: `-ngl 99 -sm tensor --fit on -c 0 -np 4 --spec-type draft-mtp --port 8080`.
- Throughput medido: 641 tok/s de lectura y 64,2 tok/s de escritura en 2x P6000 con contexto ~7.650 tokens y 400 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF | 27,66B denso | Hasta 64K (según nombre), pruebas a 8K | Apache-2.0 | GGUF | Pascal (DP4A, fork llama.cpp-pascal) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,66B denso | No disponible en esta ficha | Apache-2.0 | Safetensors (BF16) | A100/H100 o GPUs con FP16/BF16 | Hugging Face |
| Otros GGUF Qwen3.8-27B (sin optimizar) | 27,66B | Variable | Apache-2.0 | GGUF | GPUs con tensor cores | Hugging Face |

No se dispone de comparativas contra alternativas concretas con cifras verificadas en la información disponible.

## Limitaciones y advertencias

- Requiere el fork `llama.cpp-pascal` de forma obligatoria; el autor declara que no está probado con el `llama.cpp` original.
- La cuantización IQ4_XS introduce pérdida respecto a BF16: KL de 0,0832 en chats reales, con un 93 % de coincidencia en la primera opción; no es adecuado para tareas sensibles a la precisión exacta de la distribución.
- La evaluación de velocidad se hizo con textos promocionados y sobreclocks; los números en hardware de serie pueden ser menores.
- Requiere GPU Pascal para aprovechar DP4A; en otras arquitecturas el rendimiento por token puede degradarse y no está documentado.
- Idiomas soportados no declarados en la model card; se asumen los del modelo base Qwen3.8-27B.
- No se documenta tool calling, capacidad de agentes ni modo de razonamiento explícito; quien necesite estas funciones debe verificar el modelo base.
- El proyector `mmproj` añade ~0,5 GB de VRAM y depende del pipeline `image-text-to-text`; sin él, solo hay inferencia de texto.
- Licencia Apache-2.0 permite uso comercial, pero hereda cualquier restricción del modelo base Qwen3.8-27B, no listada en detalle aquí.
- Riesgo estándar de alucinación de un LLM conversacional; no se aportan métricas específicas de fiabilidad factual.
- El tag `imatrix` indica uso de matriz de importancia de Unsloth; no se garantiza que nuevos cuantizados mantengan la misma fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alex-CT/Qwen3.8-27B-t56gu-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork `llama.cpp-pascal`: https://github.com/AlexSkellington/llama.cpp-pascal
- Matriz de importancia de Unsloth (mencionada por el autor, sin URL explícita en la model card): no disponible
