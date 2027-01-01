# ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-i1-GGUF

## Resumen

Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-i1-GGUF es un paquete de cuantizaciones GGUF del modelo multimodal de 9,19 B de parámetros publicado por huihui-ai, a su vez derivado de empero-ai/Qwythos-9B-Claude-Mythos-5-1M. El modelo base es un ajuste completo (SFT) de Qwen3.5-9B orientado a razonamiento, uso de herramientas y comprensión de imágenes, con una ventana de contexto declarada de hasta 1 millón de tokens. Esta variante "abliterated" elimina (o reduce) los mecanismos de rechazo heredados del ajuste de seguridad original.

La contribución concreta de este repositorio, publicado por ggufvault el 1 de enero de 2027, es la generación de cuantizaciones IQ4_NL e IQ4_XS de 4 bits con imatrix (calibración ponderada por importancia) junto con el proyector multimodal `mmproj`, pensadas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El objetivo es permitir inferencia local multimodal en GPU de consumo con una huella de pesos de entorno a 5-6 GB.

Es relevante ahora porque combina tres cosas poco frecuentes en un modelo de ~9 B: contexto muy largo, visión y tool calling con un formato chat ChatML compatible con plantillas Jinja. La ausencia de descargas y "likes" en el momento de la consulta indica que es un artefacto recién publicado y sin validación comunitaria extensa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + visión) |
| Parámetros totales | 9.197.093.888 (~9,19 B; la model card declara 9,65 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1 M de tokens (según nombre del modelo y etiqueta `1M-context`) |
| Tipos de cuantización | IQ4_NL, IQ4_XS (GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio hermano |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`) + `mmproj` para visión; librería declarada `transformers` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration`, es decir, un transformer decoder-only de la familia Qwen 3.5 con cabecera multimodal para entrada de imagen (pipeline `image-text-to-text`). Se entrenó mediante ajuste completo supervisado (SFT / full-fine-tune) a partir de Qwen3.5-9B, según las etiquetas del repositorio. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset de SFT, ni si hubo etapas de RLHF, DPO o RLVR.

La particularidad de la variante "abliterated" es una modificación de los pesos para suprimir los vectores de dirección asociados a los rechazos ("uncensored"), técnica habitual en el ecosistema huihui-ai. Por su parte, la cuantización i1-GGUF aplica una matriz de importancia (imatrix) calibrada con un corpus híbrido de chat, uso de herramientas, código y cadena de pensamiento: `bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat es ChatML estilo Qwen (compatible con etiquetas think) y el repo incrusta la plantilla Jinja en `tokenizer.chat_template` (7.756 caracteres), lista para `--jinja`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo "thinking" mediante etiquetas think en la plantilla ChatML.
- Comprensión de imagen en modo image-text-to-text mediante el proyector `mmproj`.
- Soporte de function calling y tool use con bloques `<tool_call>` en JSON; la model card documenta ejemplos correctos con herramientas `python_executor` y `web_search`.
- Capacidades matemáticas: el modelo base sube gsm8k de 0,670 a 0,860 en `exact_match` flexible.
- Contexto declarado de hasta 1 M de tokens, apto para documentos largos y conversaciones multi-turno extensas.
- Multilingüe limitado: únicamente inglés declarado.
- Versión "uncensored/abliterated": menor probabilidad de rechazos ante peticiones sensibles.
- Uso de herramientas con integración de resultados y citación de fuentes en las pruebas de la model card (CVE, modo hashcat, términos bioquímicos).

## Casos de uso

- **Atención al cliente automatizada**: convivencia de contexto largo (hasta 1 M de tokens según el modelo) con formato chat multi-turno, útil para historiales extensos de incidencias y base de conocimiento inyectada en el prompt.
- **Extracción de información de documentos escaneados**: el proyector `mmproj` permite introducir imágenes junto al texto y obtener estructuras JSON mediante tool calling, por ejemplo facturas o formularios.
- **Automatización de tareas de seguridad defensiva**: la model card muestra respuestas correctas a consultas tipo "modo de hashcat para Kerberos TGS-REP" o "CVE de PrintNightmare" mediante búsqueda web; útil en asistentes de SOC que consultan bases de datos.
- **Asistentes de código en local**: entorno de cuantización de 4 bits (~5-6 GB) permite usar el modelo en portátiles con GPU de 8-12 GB para autocompletado, generación de scripts y uso de `python_executor` como herramienta.
- **Generación de contenido sin filtros restrictivos**: útil en investigación lingüística, redacción creativa y evaluación de guardarraíles, siempre que se asuma la ausencia de mecanismos de rechazo.
- **Pipelines de agentes con razonamiento multi-paso**: la plantilla ChatML con etiquetas think y tool calling permite construir bucles ReAct con citación de fuentes mediante `web_search`.
- **Análisis de imágenes médicas o científicas en entorno confidencial**: despliegue on-premise con llama.cpp evita enviar datos a servicios externos, relevante en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card reproduce las métricas del modelo base pre-cuantización (empero-ai/Qwythos-9B-Claude-Mythos-5-1M) frente a Qwen3.5-9B original. No se han publicado benchmarks de las cuantizaciones i1-GGUF en la información disponible.

| Tarea | Métrica | Base Qwen3.5-9B | Qwythos-9B | Δ |
|---|---|---:|---:|---:|
| gsm8k | exact_match (flexible) | 0,670 | 0,860 | +0,190 |
| gsm8k | exact_match (strict) | 0,510 | 0,810 | +0,300 |
| mmlu | acc | 0,232 | 0,575 | +0,343 |
| arc_challenge | acc | 0,470 | 0,490 | +0,020 |
| arc_challenge | acc_norm | 0,400 | 0,410 | +0,010 |
| gpqa_diamond (CoT, 0-shot) | exact_match (flexible) | 0,630 | 0,580 | −0,050 |

## Requisitos de hardware

- **VRAM estimada**: en IQ4_NL/IQ4_XS los pesos rondan los 5-6 GB (repo total 12,6 GB con múltiples ficheros); sumar ~1-2 GB para KV cache y mmproj en contextos medios. En contextos próximos a 1 M de tokens, la KV cache puede superar decenas de GB salvo que se use atención con cache comprimida o cuantizada.
- **GPU recomendadas**: A100/H100 sobran para este tamaño; también RTX 4090, L40S o RTX A6000 para contextos largos con la cuantización 4 bits.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) con contexto moderado y en tarjetas de 8-12 GB (RTX 4060 Ti 16 GB, RTX 3070 8 GB con contexto corto o cuantizaciones más agresivas).
- **Despliegue**: llama.cpp (nativo), Ollama (importando el GGUF y el `mmproj`), LM Studio, Jan y Open WebUI. Compatible con `--jinja` para la plantilla incrustada.
- **Latencia y throughput**: no disponible en la información proporcionada. Como referencia de la familia (no medida en este repo), un 9 B en IQ4 sobre RTX 4090 suele quedar por encima de 40-60 tok/s, aunque no se ha verificado en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| Huihui-Qwythos-9B-1M-abliterated (i1-GGUF) | ~9,2 B | hasta 1 M declarado | sí (mmproj) | Apache 2.0 | GGUF |
| Qwen3.5-9B base | ~9 B | no disponible | no disponible | Apache 2.0 (herencia) | safetensors / GGUF |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9 B | 1 M declarado | no disponible (hereda multimodal de Qwen3.5) | Apache 2.0 | safetensors |
| Versión estática K-quants (ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-GGUF) | ~9,2 B | hasta 1 M | sí (mmproj) | Apache 2.0 | GGUF Q4_K_M / Q5_K_M / Q6_K / Q8_0 |

No se dispone de benchmarks comparativos directos entre la cuantización i1-GGUF y otros modelos de la misma categoría dentro de la información disponible.

## Limitaciones y advertencias

- **Idioma**: solo inglés declarado; rendimiento en castellano no verificado y potencialmente degradado.
- **Sesgos**: la variante "abliterated" reduce rechazos, lo que puede favorecer la generación de contenido polarizante o de afirmaciones dañinas; requiere moderación externa en producción.
- **Alucinación**: las métricas de MMLU (0,575) y gsm8k (0,86) indican una fiabilidad moderada; en tareas de conocimiento abierto y en gpqa_diamond el modelo empata o empeora ligeramente respecto al base (−0,05), por lo que no debe usarse como fuente autoritativa sin verificación.
- **Contexto declarado de 1 M**: no se ha verificado experimentalmente en la cuantización; la ventana efectiva puede ser inferior y la calidad a larga distancia desconocida.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar la procedencia del ajuste (empero-ai no declara detalle del dataset de SFT) y las implicaciones de la modificación abliterated.
- **Cuantización de 4 bits**: introduce degradación frente a pesos originales, especialmente en tareas de razonamiento estricto; si la aplicación lo exige, usar Q6_K o Q8_0 (disponibles en el repositorio hermano).
- **Artefacto recién publicado**: 0 descargas y 0 "likes" en el momento de la consulta; sin validación comunitaria ni reproducibilidad independiente.
- **Modelo multimodal**: requiere gestionar el `mmproj` por separado; un mal uso puede provocar errores de inferencia en llama.cpp.

## Enlaces

- Repositorio GGUF i1 (este): https://huggingface.co/ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-i1-GGUF
- Repositorio K-quants estáticos: https://huggingface.co/ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-GGUF
- Modelo base en huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated
- Lineage upstream (empero-ai): https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Cuenta de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
