# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por ggufvault. Se trata de un modelo de generacion de texto de la familia ZAYA 1.5 con arquitectura ZayaForCausalLM, aproximadamente 8.840 millones de parametros en pesos completos (el repo declara 9.51B en su ficha), y orientado a decodificacion especulativa mediante tecnicas de difusion.

El modelo base lo desarrolla Zyphra, mientras que esta variante i1-GGUF ha sido generada con llama.cpp aplicando cuantizacion ponderada por matriz de importancia (imatrix) con tensor-lock `sota_protect`. Su relevancia radica en que permite ejecutar un modelo de 8B con ventana de contexto de 131.072 tokens en hardware local, con soporte de tool calling, chat multi-turno y despliegue directo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El repositorio incluye calibracion y datos de imatrix, y la licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales. Los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; con decodificacion especulativa por difusion segun tags del repo) |
| Parametros totales | 8.840.069.624 (según metadatos del Hub); la ficha del repo declara 9.51B |
| Parametros activos | no disponible (los tags mencionan mixture-of-experts, sin datos de expertos ni parametros activos) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ2_M (imatrix); variantes K-Quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien soporta transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion se registra con la arquitectura `ZayaForCausalLM` y orientada a decodificacion especulativa y tecnicas de difusion segun las etiquetas del repositorio. El contexto maximo es de 131.072 tokens. La model card de esta variante no detalla la composicion exacta del dataset de preentrenamiento ni el numero de tokens utilizados.

Esta variante GGUF ha sido generada por ggufvault con llama.cpp usando cuantizacion ponderada por matriz de importancia (imatrix) y tensor-lock `sota_protect`. La calibracion usa el corpus `bartowski_v6`, una mezcla de chat multi-turno, tool/function calling, razonamiento matematico (gsm8k) y codigo (python_code_instructions_18k_alpaca), configurada con `--chunks 40 --chunk 512` (unos 20.480 tokens de calibracion). El archivo `imatrix.dat` se incluye en el repo. La plantilla de chat es ChatML (estilo Qwen, "thinking-ready") copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Tool calling / function calling mediante el formato `<tool_call>` de la plantilla ChatML.
- Compatibilidad con plantillas "thinking-ready" (etiquetas think gestionables con los parametros `enable_thinking` y `preserve_thinking`).
- Razonamiento matematico y generacion de codigo (usados en la calibracion con gsm8k y python_code_instructions).
- Decodificacion especulativa por difusion (segun tags y descripcion del modelo base).
- Capacidades multilingues limitadas al ingles (`en`).
- Integracion directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta chat multi-turno con contexto de 131.072 tokens, adecuado para gestionar conversaciones largas con historial extenso sin perder contexto.
- Agentes con tool calling: la plantilla ChatML incluye bloque `<tools>` y `<tool_call>`, lo que permite construir agentes que invocan APIs y funciones externas de forma estructurada.
- Asistentes de programacion local: entrenado/calibrado con codigo Python, puede integrarse en entornos de desarrollo para autocompletar, explicar y depurar codigo en local sin enviar datos a la nube.
- Generacion de codigo en pipelines de CI/CD: al soportar formato GGUF y tool calling, puede desplegarse como servicio en Ollama o llama.cpp dentro de un flujo de integracion.
- Analisis de documentos largos: la ventana de 128K tokens permite procesar documentos extensos (manuales, contratos, codigo de repositorios) en una sola pasada.
- Despliegue offline en portatiles y estaciones de trabajo: los formatos IQ4/IQ2 permiten ejecutar el modelo en GPUs de consumo o CPU, válido para entornos sin conexión.
- Razonamiento matematico asistido: la calibracion incluye gsm8k y pensamiento en cadena, útil para resolver problemas paso a paso en aplicaciones educativas o de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del tamaño y cuantización; el repo completo pesa 14.0 GB, con archivos IQ4_NL/IQ4_XS alrededor de 4-5 GB y IQ2_M alrededor de 2-3 GB (estimación orientativa, no confirmada en la ficha).
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo caben razonablemente en RTX 3090/4090 (24 GB) y GPUs de 16 GB con cuantizaciones IQ4.
- Compatibilidad con GPU de consumo: sí, en formatos IQ4/IQ2 con 8-16 GB de VRAM; no confirmado de forma explícita por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformadores (repositorio compatible con endpoints).
- Latencia y throughput: no disponibles.
- Tamaño del repo: 14.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-i1-GGUF (este) | ~8.8B (ficha 9.51B) | 131.072 | Apache 2.0 | GGUF, imatrix |
| Ggufvault ZAYA1.5-8B-Diffusion-GGUF (K-Quants) | ~8.8B | 131.072 | Apache 2.0 | GGUF estándar |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | ~8.8B | 131.072 | Apache 2.0 | Safetensors |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: únicamente inglés; no se garantiza rendimiento en castellano ni otros idiomas.
- Sesgos y alucinaciones: riesgo habitual en modelos de 8B; no hay evaluación específica publicada para el modelo base ni para esta cuantización.
- Diferencias de conteo de parámetros entre la ficha del repo (9.51B) y los metadatos del Hub (8.84B); conviene verificar antes de dimensionar el hardware.
- Las cuantizaciones IQ2_M pueden degradar la calidad respecto a IQ4 y K-Quants; la ficha no publica métricas de pérdida por cuantización.
- Aunque la licencia es Apache 2.0 (sin restricciones comerciales), el modelo base debe consultarse también para confirmar términos.
- El uso en producción con contextos extremadamente largos (128K) puede incrementar el consumo de memoria y latencia; conviene validar la calidad en ventanas largas.
- El soporte de tool calling depende de implementar correctamente la plantilla ChatML con bloque `<tools>`; no se garantiza en todos los runtimes GGUF.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante K-Quants: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Calibración imatrix: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
