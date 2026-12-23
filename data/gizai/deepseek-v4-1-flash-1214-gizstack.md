# gizai/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es un paquete de pesos cuantizados en formato Vok (anteriormente denominado GizStack) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `gizai` en Hugging Face. Se trata de una conversión de precisión mixta pensada para servir el modelo en una sola GPU con memoria de sistema de gran capacidad, manteniendo los 384 expertos enrutados por capa de la arquitectura MoE original. El paquete es solo de texto: el codificador de visión del modelo base se ha omitido.

La relevancia de esta ficha radica en que el formato de pesos no es estándar: no se puede cargar directamente con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`, sino únicamente con el runtime `vok` (versión mínima 0.4.6). El repositorio ocupa 356,9 GB e incluye dos ficheros safetensors principales (150,1 GB y 202,8 GB), 4,0 GB de pesos de borrador opcionales para decodificación especulativa, y los ficheros de tokenizador y configuración. La licencia de los pesos es MIT y el runtime es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 384 expertos enrutados por capa; backbone con tensores FP4 seleccionados |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (configuracion verificada en los benchmarks del autor) |
| Tipos de cuantizacion | Mixta: expertos enrutados en 2 bits, tensores seleccionados del backbone en FP4, cabeza de salida en FP8 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT (pesos); Apache-2.0 (runtime `vok` y `@vok/llm`) |
| Formato de pesos | Safetensors con layout Vok (`quant_method: vok` o `gizstack` en `config.json`) |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE con 384 expertos enrutados por capa. Esta conversión conserva todos los expertos enrutados y aplica una cuantización de precisión mixta: 2 bits para los expertos enrutados, FP4 para tensores seleccionados del backbone y FP8 para la cabeza de salida. El paquete incluye además 4,0 GB de pesos de borrador opcionales para decodificación especulativa, aunque el autor recomienda desactivarlos (`--drafts 0`) en modo de servicio por niveles, ya que activar hasta 4 tokens de borrador reduce la velocidad de decodificación de chat de 46,5 a 32,5 tok/s.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El paquete es solo de texto: el codificador de visión del modelo base ha sido omitido. El runtime `vok` soporta endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic nativo (`/v1/messages`), MCP (`/mcp`) y un endpoint local `/monitor`, además de liberación de VRAM mediante `POST /v1/sleep` y `/v1/wake`.

## Capacidades

- Generación de texto conversacional y de prosa en inglés, chino y multilingüe.
- Generación de código, con benchmarks propios que cubren cargas de trabajo de código y JSON.
- Razonamiento de múltiples pasos y modo de pensamiento (thinking), aunque los benchmarks del autor se ejecutaron con el thinking desactivado.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI y Anthropic.
- Soporte de agentes y protocolo MCP mediante el endpoint `/mcp`.
- Compatibilidad con Claude Code mediante `vok connect claude`.
- Servicio concurrente con hasta 32 slots simultáneos.
- Sin capacidades de visión (codificador omitido en este paquete).

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD y editores mediante la API compatible con Anthropic (`/v1/messages`) o OpenAI, con hasta 32 flujos de codificación concurrentes verificados a 84,0 tok/s agregados.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con una ventana de contexto de 16384 tokens y una latencia de primer token de 753 ms en carga de chat con 53 tokens de entrada.
- Generación estructurada de JSON: el benchmark de JSON alcanza 60,8 tok/s de decodificación con un TTFT de 948 ms, adecuado para pipelines que requieren salida estructurada.
- Agentes autónomos con MCP: el endpoint `/mcp` permite conectar el modelo a herramientas externas y orquestar flujos multi-paso.
- Servicio local en estación de trabajo: con una RTX 5090 de 32 GB y 249 GiB de RAM se puede servir el modelo en modo por niveles, útil para entornos de desarrollo sin acceso a la nube.
- Procesamiento por lotes de documentos largos: la ventana de 16384 tokens y el soporte multilingüe (en, zh) permiten tareas de resumen y extracción sobre documentos extensos.
- Integración con Claude Code: mediante `vok connect claude` el modelo puede actuar como backend local para flujos de programación asistida.

## Benchmarks y rendimiento

El autor publica resultados de VokBench en un servidor en caliente (sin contar el arranque, cero errores de petición), con `temperature=0`, thinking desactivado, `--context 16384 --kv 8 --no-vision --drafts 0`, sobre 1× RTX 5090 (32 GB, límite 400 W, PCIe 5.0 ×16), AMD Ryzen 9 9950X, 249 GiB de RAM, Ubuntu 22.04, Linux 6.8, driver NVIDIA 615.71.09.

### Petición única (`--slots 1 --rows 1024`)

| Carga | Tokens entrada | Tokens salida | TTFT | Decodificación (tok/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt nuevo de 2407 tokens (0 tokens en caché), el TTFT fue de 4,05 s (594 tok/s de entrada incluyendo overhead).

### Codificación concurrente (`--slots 32 --rows 2048`)

| Peticiones | Tokens salida | Tiempo total | TTFT mediana | tok/s agregados | tok/s medio por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2048 | 31,45 s | 1314 ms | 65,1 | 8,1 |
| 32 | 8064 | 96,00 s | 2146 ms | 84,0 | 2,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: verificado en 1× RTX 5090 de 32 GB, con 249 GiB de RAM de sistema en modo por niveles (GPU + RAM de host). El mínimo de RAM no está medido.
- Almacenamiento: se recomienda SSD NVMe rápido; el repositorio ocupa 356,9 GB (332,4 GiB).
- GPU recomendadas: RTX 5090 de 32 GB (configuración verificada). No hay datos de otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB, pero requiere RAM de sistema abundante (249 GiB en la configuración verificada).
- Opciones de despliegue: exclusivamente el runtime `vok` (versión mínima 0.4.6, compatible mínima 0.3.6). No es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: TTFT de 596 a 948 ms en petición única; decodificación de 46,5 a 60,8 tok/s; throughput agregado de hasta 84,0 tok/s con 32 peticiones concurrentes.
- Decodificación especulativa: los pesos de borrador de 4,0 GB están incluidos pero se recomienda desactivarlos (`--drafts 0`) en modo por niveles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` sería la referencia natural, pero no se han facilitado sus especificaciones ni resultados de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack | no disponible | 16384 | MIT | Safetensors Vok | `vok` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El formato de pesos Vok no es estándar y no se puede cargar con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; solo funciona con el runtime `vok` (mínimo 0.4.6).
- El paquete es solo de texto: el codificador de visión del modelo base se ha omitido, por lo que no hay capacidades multimodales.
- La cuantización mixta (expertos enrutados en 2 bits, backbone en FP4, cabeza en FP8) puede degradar la calidad frente al modelo base en tareas sensibles a la precisión numérica.
- El recuento de parámetros no está verificado y el tamaño de los pesos no permite inferir el número de parámetros.
- El mínimo de RAM de sistema no está medido; la configuración verificada requiere 249 GiB de RAM además de la GPU.
- La decodificación especulativa está desactivada por defecto en la configuración recomendada; activarla reduce el rendimiento en modo por niveles.
- Los benchmarks son autoinformados por el autor (VokBench) y no incluyen métricas estándar de calidad como MMLU o HumanEval.
- Riesgo de alucinación y sesgos: no hay información disponible sobre evaluación de sesgos o tasas de alucinación.
- La licencia MIT de los pesos permite uso comercial, pero el runtime `vok` está bajo Apache-2.0 y su disponibilidad debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama FP4: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/fp4
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de `vok`: https://vok.sh/install
- Releases de `vok`: https://github.com/vok-sh/vok/releases/latest
- Paquetes de `vok`: https://vok.sh/packages
- VokBench del modelo: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Run de chat: https://bench.vok.sh/runs/run-01a275195e36d61c80fd
- Run de prosa: https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Run de código: https://bench.vok.sh/runs/run-01a275195e39cc66738a
- Run de JSON: https://bench.vok.sh/runs/run-01a275195e3a4ffee220
- Run de prompt de 2407 tokens: https://bench.vok.sh/runs/run-01a275195e3be0e7758d
- Run de decodificación especulativa: https://bench.vok.sh/runs/run-01a275149e1faba9788d
- Run concurrente 2 peticiones: https://bench.vok.sh/runs/run-01a27526086f8489816d
- Run concurrente 4 peticiones: https://bench.vok.sh/runs/run-01a2752608700fa0459f
- Run concurrente 8 peticiones: https://bench.vok.sh/runs/run-01a275260872a0ca98d9
- Run concurrente 32 peticiones: https://bench.vok.sh/runs/run-01a2751f351339d91317
- GizAI (sitio del autor): https://www.giz.ai/ai-video-generator/
- GizAI (contacto): https://www.gizai.com/
