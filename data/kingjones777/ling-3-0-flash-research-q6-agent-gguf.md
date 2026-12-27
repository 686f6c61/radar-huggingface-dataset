# kingjones777/Ling-3.0-flash-Research-Q6-AGENT-GGUF

## Resumen

Ling-3.0-flash-Research-Q6-AGENT-GGUF es una cuantización de precisión mixta (6 y 8 bits, 7,38 bits por peso de media) del checkpoint `inclusionAI/Ling-3.0-flash`, publicada por el usuario `kingjones777`. Se distribuye en formato GGUF con tipos de tensor propietarios ROCmFPX (6,5 y 8,25 bits por peso) más routers y capas recurrentes en FP32, y ocupa 117,6 GB en disco. No es un modelo distinto: comparte pesos, alineamiento y comportamiento con el checkpoint original; la etiqueta "Research" se refiere únicamente a la receta de cuantización.

El modelo base emplea la arquitectura `bailingmoe3` (MoE con mezcla de expertos y una cabeza MTP de predicción multi-token, `nextn_predict_layers = 1` en el bloque 42), con 43 bloques, 938 tensores y una longitud de contexto declarada de 262.144 tokens. El repo del Hub reporta 127.486.405.600 parámetros en los metadatos de pesos completos.

Su relevancia es acotada pero específica: sirve como referencia de fidelidad máxima ("techo") dentro de la familia de cuantizaciones del autor, pensada para medir cuánta calidad pierden las variantes de 4 y 6 bits en tareas de tool calling y salida estructurada. Requiere una compilación de llama.cpp con soporte ROCmFPX, por lo que no carga en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE con cabeza MTP), 43 bloques, 938 tensores |
| Parametros totales | 127.486.405.600 (metadatos del Hub; no se desglosa el reparto entre expertos y capas densas) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Precisión mixta: ROCmFPX 8 bits (8,25 bpw) para expertos, cabeza draft, atención, cabeza de salida, embedding de entrada, expertos compartidos y capas feed-forward; ROCmFPX 6 bits (6,5 bpw) para expertos, atención, capas recurrentes y expertos compartidos; FP32 para routers, capas recurrentes y cabeza draft. Media: 7,38 bpw. Ftype 114 `Q6_0_ROCMFPX_AGENT` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tipos de tensor ROCmFPX: 102 y 103; tensores F32) |

## Arquitectura y entrenamiento

La arquitectura es `bailingmoe3`, una mezcla de expertos con 43 bloques y una cabeza de predicción multi-token (`nextn_predict_layers = 1`, situada en `blk.42`), lo que habilita decodificación especulativa nativa. El histograma de tipos de tensor del archivo es F32 × 390, tipo 102 × 338 y tipo 103 × 210. Las cabezas críticas (`output.weight` y `token_embd.weight`) se almacenan explícitamente como `Q8_0_ROCMFPX` (tensor type 103, 8 bits), lo que el autor denomina enrutado AGENT: mantener a mayor precisión las salidas de atención y la cabeza de salida, los tensores que más afectan al tool calling y a la salida estructurada. Los routers, que seleccionan expertos, se conservan en FP32 para evitar degradación en el direccionamiento.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO). Lo que sí se detalla es el proceso de cuantización: parte del checkpoint `inclusionAI/Ling-3.0-flash` en la revisión `42766a814ab117e75e2e61465d5e131b72d931a3`, convertido a un GGUF BF16 de 255.091.083.232 bytes (938 tensores), y se cuantiza con `llama-quantize` sobre una compilación con soporte ROCmFPX usando el ftype `Q6_0_ROCMFPX_AGENT` y 16 hilos. El dry-run estimó 112.153,77 MiB frente a los 117.608.292.512 bytes finales, con una desviación de +6,238 MiB. El autor descartó aplicar `--output-tensor-type q6_K` porque habría rebajado la cabeza de 8 a 6 bits respecto a su valor nativo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y salida estructurada orientados a agentes: el enrutado AGENT preserva a 8 bits las salidas de atención y la cabeza de salida.
- Tool calling y function calling, por el mayor cuidado de precisión en los tensores de atención de salida.
- Decodificación especulativa mediante la cabeza MTP integrada.
- Ventana de contexto de 262.144 tokens útil para conversaciones multi-turno y documentos extensos.
- Capacidades multilingües y de visión/audio: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (similares a las etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Referencia de fidelidad en estudios de cuantización: el autor lo usa para medir si una variante de 4 bits ha perdido calidad real, comparando directamente las salidas de una y otra en las mismas tareas antes de elegir el build de servicio.
- Tool calling de alta precisión en local: con 117 GB cabe en estaciones de 128 GB (Strix Halo) y ofrece cabezas de 8 bits para minimizar errores en llamadas a herramientas y JSON estructurado.
- Agentes de múltiples pasos con contexto largo: los 262.144 tokens permiten mantener historial de herramientas, documentos y trazas de ejecución sin truncado.
- Evaluación de prompts y regresiones de formato: al estar controlada la precisión de los tensores críticos, resulta adecuado para validar plantillas de salida estructurada antes de pasarlas a un build más ligero.
- Investigación sobre arquitecturas MoE con MTP: la cabeza `nextn_predict_layers` permite medir tasas de aceptación y aceleración de decodificación especulativa sobre hardware ROCm.
- Análisis comparativo de tipos de tensor ROCmFPX frente a GGUF estándar: útil para equipos que quieran cuantificar el impacto real de tipos de 6 y 8 bits sobre un mismo checkpoint.
- Generación de documentación técnica con referencias largas: contexto de 262 K más el alineamiento original del checkpoint para tareas de redacción extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos medidos son de throughput en el hardware del autor (gfx1151, Strix Halo):

| Metric | Este build (research 114) | Serving 106 STRIX_LEAN | Research 106 |
|---|---|---|---|
| Bytes en disco | 117.608.292.512 | 68.136.565.408 | 68.020.249.248 |
| `output.weight` | Q8_0_ROCMFPX (8 bits) | Q6_K | Q4_0_ROCMFP4_FAST (4 bits) |
| Decode | 25,8 t/s | 30,7 t/s | 32,0 t/s |
| Prompt | 78,7 t/s | no disponible | no disponible |

El coste frente al build de servicio es de 73 GB adicionales y 4,9 t/s menos en decode.

## Requisitos de hardware

- VRAM/espacio estimado: 117.608.292.512 bytes (unos 112 GB lógicos; 117,6 GB en repositorio) para cargar el archivo completo.
- En equipos de 128 GB (Strix Halo, gfx1151) el margen es ajustado; conviene comprobar el headroom antes de descargarlo.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en A100 de 40 GB; solo es viable en configuraciones de 80 GB por GPU con tensor parallelism o en sistemas unificados APU de 128 GB.
- Inferencia compatible únicamente con compilaciones de llama.cpp con soporte ROCmFPX: no carga en llama.cpp mainline, Ollama ni LM Studio.
- vLLM, TGI y otros servidores estándar no están soportados, dado que los tipos de tensor ROCmFPX no existen en el kernel upstream.
- Throughput medido en Strix Halo: 25,8 t/s en decode y 78,7 t/s en prompt.

## Comparativa con modelos similares

| Build | Bytes | Cabeza de salida | Decode medido | Uso recomendado por el autor |
|---|---|---|---|---|
| Servicio 106 STRIX_LEAN | 68,1 GB | Q6_K | 30,7 t/s | Por defecto, para servir |
| Research 106 | 68,0 GB | Q4_0_ROCMFP4_FAST (4 bits) | 32,0 t/s | Medir el coste de una cabeza sin protección |
| Research 114 (esta ficha) | 117,6 GB | Q8_0_ROCMFPX (8 bits) | 25,8 t/s | Techo de fidelidad y referencia de comparación |

Los tres comparten el mismo checkpoint base `inclusionAI/Ling-3.0-flash` y la misma licencia MIT; solo difieren en la receta de cuantización. No hay datos comparativos con modelos de fuera de esta familia.

## Limitaciones y advertencias

- No es un modelo sin censura ni abatido: conserva el alineamiento del checkpoint original `inclusionAI/Ling-3.0-flash`.
- "Research" hace referencia a la receta de cuantización, no a un modelo distinto.
- Requiere una compilación de llama.cpp con ROCmFPX (tipos 102 y 103); el binario estándar fallará al cargarlo.
- No confundir el tensor type 103 (`Q8_0_ROCMFPX`, 8 bits) con el ftype 103 (`FAST`, 4 bits): el número coincide, concepto distinto.
- Los metadatos de parámetros del Hub (127.486.405.600) y el tamaño del repo (117,6 GB) no coinciden con un modelo en BF16, lo que puede confundir la lectura inicial de specs.
- El consumo de 117 GB deja poco margen incluso en equipos de 128 GB y podría obligar a descargar otros modelos o vaciar caché.
- Penalización de rendimiento de 4,9 t/s frente al build de servicio, sin mejora medible documentada salvo en escenarios sensibles al formato.
- Los riesgos generales del modelo base (alucinaciones, sesgos) no están evaluados en la información disponible.
- La licencia es MIT según el Hub, pero los términos de uso del checkpoint base `inclusionAI/Ling-3.0-flash` no se detallan y conviene verificarlos antes de uso comercial en producción.
- El idioma de entrenamiento y cobertura lingüística no están documentados; no hay garantía sobre calidad multilingüe.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-Q6-AGENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Build de servicio recomendado por el autor: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
