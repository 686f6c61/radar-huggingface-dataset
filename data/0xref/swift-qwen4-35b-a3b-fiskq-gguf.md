# 0xref/Swift-Qwen4-35B-A3B-FiskQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-FiskQ-GGUF es una cuantización GGUF de tipo stock generada por 0xref a partir del modelo base `ukisai/Swift-Qwen4-35B-A3B`, un modelo MoE (mixture of experts) de la familia Qwen4 con 35.037.607.040 parámetros totales y etiqueta de pipeline `image-text-to-text`. Distribuye el archivo principal `Swift-Qwen4-35B-A3B-IQ4_XS.gguf` (18,80 GB) y un proyector de visión BF16 sin pérdidas (`mmproj-Swift-Qwen4-35B-A3B-BF16.gguf`, 0,90 GB), pensados para ejecutarse con `llama.cpp`.

Su relevancia práctica radica en que comprime un modelo de 35B en un archivo de 18,80 GB que cabe en tarjetas consumer de 24 GB VRAM (RTX 3090, 4090, 5090) y en Macs de 32 GB, con una calidad declarada casi sin pérdidas: KL medio de 0,04196 en seis dominios y un 93,0 % de Top-1. Se complementa con un GGUF de n-gramas BF16 (`Swift-Qwen4-35B-A3B-ngram-BF16.gguf`) que se carga mediante la opción `--ple` de builds recientes de `llama.cpp`.

La cuantización se ha construido con la herramienta abierta FiskQ, generando GGUF estándar sin forks personalizados de `llama.cpp`. No se dispone de información sobre el modelo base original en términos de arquitectura interna, datos de entrenamiento o benchmarks de capacidades, más allá de los metadatos y la model card de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 (`qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (A3B sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | IQ4_XS (GGUF); proyector de visión BF16; n-gramas BF16 para `--ple` |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`), proyector `mmproj` BF16 |

## Arquitectura y entrenamiento

El modelo base es `ukisai/Swift-Qwen4-35B-A3B`, de arquitectura MoE de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales. No se han proporcionado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF, DPO u otros ajustes. Los tags de la ficha indican capacidades de razonamiento (`reasoning`, `efficient-thinking`), lo que sugiere que el modelo puede emitir cadenas de razonamiento; la model card no documenta etiquetas think ni su formato exacto.

Esta publicación es exclusivamente una cuantización: 0xref aplica el método FiskQ para generar un GGUF stock de tipo IQ4_XS. Se declara una calidad casi sin pérdidas medida con KL de salida frente al modelo en precisión completa: KL medio de 0,04196 en seis dominios (FineWeb 0,05078, WT2 OOD 0,08032, Math 0,02875, Code 0,02693, Chat 0,03232 y LongCtx 0,03263), con un 93,0 % de Top-1 global. El proyector de visión se distribuye en BF16 sin cuantizar. No se detalla si la cuantización emplea calibración estricta o un esquema particular de FiskQ.

## Capacidades

- Generación de texto conversacional, con pipeline declarado `image-text-to-text`.
- Entrada de imágenes mediante el proyector de visión `mmproj-Swift-Qwen4-35B-A3B-BF16.gguf` (activado con `--mmproj`).
- Razonamiento explícito según los tags `reasoning` y `efficient-thinking`; el formato de las cadenas de pensamiento no está documentado.
- Soporte de conversación multi-turno con plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`) y despliegue mediante `llama-server`.
- Capacidad MoE: solo se activa una fracción de los expertos por token (parámetros activos no confirmados).
- Soporte multilingüe: no disponible.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en GPU consumer: el archivo IQ4_XS de 18,80 GB cabe en una RTX 4090, 3090 o 5090 de 24 GB, permitiendo servir el modelo con `llama-server -ngl 99 -fa on -c 32768` en una única tarjeta.
- Despliegue en equipos Apple Silicon: con 18,80 GB de pesos, encaja en Macs de 32 GB de memoria unificada para uso interactivo o servidor personal.
- Análisis de imágenes en local: añadiendo el `mmproj` BF16 (0,90 GB) se habilita la entrada de imagen para tareas de descripción, OCR o preguntas sobre documentos visuales sin depender de APIs externas.
- Asistente conversacional de contexto largo: el ejemplo de la model card configura 32.768 tokens de contexto, adecuado para resúmenes de documentos extensos o conversaciones multi-turno prolongadas siempre que la VRAM lo permita.
- Evaluación comparativa de cuantizaciones: la model card publica métricas KL por dominio (`kl_summary.json`), útil para investigadores que quieran reproducir o comparar el impacto de IQ4_XS frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines de razonamiento: los tags `reasoning` y `efficient-thinking` apuntan a escenarios de resolución de problemas paso a paso, aunque el formato de salida del razonamiento debe validarse empíricamente.
- Prototipado de aplicaciones MoE: al ser un MoE con ~35B totales comprimido a 18,80 GB, sirve para experimentar con arquitecturas MoE en hardware modesto antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización frente al modelo base:

| Dominio | KL↓ | Top-1 |
|---|---:|---:|
| FineWeb | 0,05078 | 91,56 % |
| WT2 OOD | 0,08032 | 87,83 % |
| Math | 0,02875 | 93,40 % |
| Code | 0,02693 | 96,18 % |
| Chat | 0,03232 | 95,18 % |
| LongCtx | 0,03263 | 93,54 % |
| Media 6 dominios | 0,04196 | 93,0 % |

## Requisitos de hardware

- VRAM estimada: ~18,80 GB para los pesos IQ4_XS; ~0,90 GB adicionales si se activa el proyector de visión BF16; hay que sumar el espacio de caché KV para el contexto elegido (el ejemplo usa 32.768 tokens).
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (24 GB) según la propia model card; también Macs de 32 GB de memoria unificada.
- Compatibilidad consumer: sí, cabe en GPU de 24 GB con margen limitado; no cabe en GPU de 12 o 16 GB salvo con contextos muy reducidos o descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`, `llama-cpp-python`). La model card no menciona vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con Ollama y otros runners basados en `llama.cpp` no verificados aquí.
- Opciones de ejecución destacadas: `-ngl 99` (offload completo a GPU), `-fa on` (flash attention), `-c 32768` (contexto), `--jinja` (plantilla de chat), `--ple` con `Swift-Qwen4-35B-A3B-ngram-BF16.gguf` y `--mmproj` para visión.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FiskQ-GGUF (IQ4_XS) | 35,04B totales (MoE) | no disponible (ejemplo a 32.768) | GGUF + mmproj BF16 | apache-2.0 | 18,80 GB; KL medio 0,04196 |
| Swift-Qwen4-35B-A3B (base, ukisai) | 35,04B totales (MoE) | no disponible | no disponible (pesos originales) | no disponible | Referencia de precisión completa |
| Otras cuantizaciones GGUF del mismo base | 35,04B totales (MoE) | no disponible | GGUF | apache-2.0 | No disponibles en la información proporcionada |

No se dispone de modelos alternativos de la misma categoría documentados en la información proporcionada; la comparación se limita al modelo base y a la propia cuantización.

## Limitaciones y advertencias

- No hay datos sobre sesgos del modelo base ni sobre evaluación de seguridad o toxicidad.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- El soporte de idiomas no está declarado; no se puede asumir calidad en castellano ni en otros idiomas sin evaluación propia.
- La cuantización IQ4_XS introduce pérdida frente al modelo base (KL medio 0,04196, 93,0 % Top-1); en tareas sensibles a precisión puede degradar más que en los dominios medidos.
- Requiere builds recientes de `llama.cpp` para las opciones `--ple` y `--jinja`; versiones antiguas pueden fallar al cargar el GGUF de n-gramas.
- El proyector de visión es opcional y se distingue de los pesos del modelo; sin `--mmproj` no hay capacidad de imagen.
- No se documenta soporte de tool calling ni de agentes; no conviene asumirlo en producción.
- Licencia apache-2.0 declarada en la cuantización; el licenciamiento del modelo base `ukisai/Swift-Qwen4-35B-A3B` no se detalla en la información proporcionada y conviene verificarlo antes de uso comercial.
- El contexto máximo real del modelo base no está confirmado; 32.768 tokens es solo el valor usado en el ejemplo de la model card.
- El archivo de 18,80 GB deja un margen reducido en GPU de 24 GB una vez añadida la caché KV y el proyector de visión.

## Enlaces

- Hugging Face: https://huggingface.co/0xref/Swift-Qwen4-35B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- FiskQ (herramienta de cuantización): https://github.com/daboisadasd/fiskq
- Referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Archivo de métricas KL: `kl_summary.json` en el repositorio del modelo
