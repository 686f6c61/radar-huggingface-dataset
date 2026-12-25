# ggufvault/Mistral-7B-v0.1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas (K-Quants) del modelo base Mistral-7B-v0.1, publicado por el usuario ggufvault. Mistral-7B-v0.1 es un modelo de lenguaje de tipo transformer decoder-only con 7.241.732.096 parámetros, desarrollado originalmente por Mistral AI, y este repositorio ofrece versiones comprimidas listas para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura MistralForCausalLM con una ventana de contexto de 32.768 tokens, y esta edición proporciona cuatro niveles de cuantización: Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite desplegarlo en GPUs de consumo con requisitos de VRAM que van desde aproximadamente 5,5 GB hasta 9,4 GB. La licencia Apache 2.0 del modelo original se mantiene.

Estas cuantizaciones resultan relevantes porque reducen el peso en disco de unos 14 GB en precisión completa a 4,47 GB (Q4_K_M), manteniendo una calidad de inferencia muy cercana al modelo original y facilitando su uso en entornos sin acceso a GPUs de datacenter. El repositorio se actualizó por última vez el 24 de diciembre de 2026 y acumula 929 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants solo en repositorio separado |
| Idiomas soportados | Ingles (segun metadatos; el modelo base de Mistral tiene capacidad multilingue no verificada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors/pytorch mediante llama.cpp) |

## Arquitectura y entrenamiento

Mistral-7B-v0.1 es un transformer decoder-only denso de 7,24 B de parámetros, correspondiente a la arquitectura MistralForCausalLM implementada en la librería transformers. Soporta hasta 32.768 tokens de contexto. Esta edición no entrena el modelo: realiza una conversión de K-Quants estática con llama.cpp a partir de los pesos publicados por Mistral AI en la versión base.

La calibración para las cuantizaciones emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El proceso usa `--chunks 40` y `--chunk 512`, lo que supone aproximadamente 20.480 tokens de calibración. Se busca cubrir con esta mezcla chat multi-turno, tool calling, razonamiento matemático y código. El prompt recomendado tiene el formato de Mistral con los tokens de parada `[/INST]` y `</s>`. No se documenta en la información disponible si el modelo base empleó RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en inglés como idioma principal declarado.
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre python_code_instructions_18k_alpaca.
- Conversaciones multi-turno y soporte de tool calling en fase de calibración, aunque el modelo base v0.1 no está ajustado para chat.
- Capacidad de seguir instrucciones mediante prompts con formato `[SYSTEM_PROMPT]` y `[INST]`.
- No se declaran capacidades de visión, audio, ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales en inglés: el modelo admite hasta 32.768 tokens de contexto, lo que permite mantener historiales largos sin truncar con demasiada frecuencia, y el formato Q4_K_M reduce el requisito de memoria a unos 5,5 GB.
- Generación de código en herramientas de escritorio: integración en plugins de editores o asistentes locales a través de la CUDA/CPU offload de llama.cpp y la API OpenAI de `llama-server`, con cuantización Q6_K o Q8_0 para mayor fidelidad.
- Análisis de documentos técnicos extensos en inglés: el contexto de 32K permite resumir informes, artículos o fragmentos de código de forma local sin enviar datos a la nube.
- Educación y experimentación con cuantización GGUF: el repositorio incluye cuatro niveles de compresión y la receta de calibración completa, lo que lo hace adecuado para estudiar el impacto de Q4_K_M frente a Q8_0 en tareas de código y matemáticas.
- Razonamiento matemático asistido sobre conjuntos de problemas tipo GSM8K en entornos con presupuesto reducido de GPU.
- Base para fine-tuning posterior en el ecosistema local: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajustes paramétricos o LoRA antes de re-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag `eval-results` aparece en los metadatos del repositorio, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada según cuantización y memoria mínima indicada por el autor:
  - Q8_0 (7,70 GB en disco): ~9,4 GB de RAM/VRAM.
  - Q6_K (6,01 GB): ~7,3 GB.
  - Q5_K_M (5,21 GB): ~6,3 GB.
  - Q4_K_M (4,47 GB): ~5,5 GB.
- GPU recomendadas: A100 o H100 para despliegues de producción con alto throughput; RTX 4090, RTX 3090 y GPUs con 8-12 GB o más para uso individual. Para 32K de contexto completo se recomienda añadir margen de VRAM para la caché KV.
- Caben en GPU de consumo: RTX 3060/3070/4060 con 8-12 GB para Q4_K_M y Q5_K_M; RTX 4090 o RTX 3090 para Q6_K y Q8_0 con contexto extendido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama serve`, `llama-server` con servidor compatible con OpenAI), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- El autor sugiere `-ngl 99 -fa auto` para descarga completa en GPU y Flash Attention. No se proporcionan cifras medidas de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la información proporcionada. Como referencia estructural, la edición iQuant del mismo autor (`ggufvault/Mistral-7B-v0.1-i1-GGUF`) ofrece formatos IQ4_NL, IQ4_XS, IQ3_M y similares, orientados a menor tamaño con cuantización ponderada; las K-Quants de este repositorio priorizan compatibilidad amplia con llama.cpp y Ollama.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa de rendimiento |
|---|---|---|---|---|---|
| Mistral-7B-v0.1-GGUF (este repositorio) | 7,24 B | 32.768 | Apache 2.0 | GGUF (K-Quants) | No disponible |
| ggufvault/Mistral-7B-v0.1-i1-GGUF | 7,24 B | 32.768 | Apache 2.0 | GGUF (IQ) | No disponible |
| mistralai/Mistral-7B-v0.1 | 7,24 B | 32.768 | Apache 2.0 | safetensors/PyTorch | No disponible |

## Limitaciones y advertencias

- Es un modelo base pretrained (v0.1), no ajustado para chat ni alineado con RLHF; puede requerir ingeniería de prompts cuidadosa para seguir instrucciones de forma consistente.
- Los metadatos declaran únicamente inglés como idioma; el rendimiento en castellano u otros idiomas no está verificado y puede degradarse.
- Riesgo de alucinación inherente a todo modelo de 7 B sin ajuste posterior; conviene validar las salidas en aplicaciones sensibles.
- Sesgos de género, raza y otros estereotipos posibles al tratarse de un modelo pretrained entrenado sobre datos web; la información disponible no documenta evaluación de sesgos.
- La ventana de contexto de 32K es nominal; la calidad de recuperación en posiciones lejanas no se documenta en la información proporcionada.
- Licencia Apache 2.0 del modelo base: permite uso comercial, pero el repositorio de cuantización no detalla términos adicionales propios.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de calidad frente a BF16, aunque el autor las describe como recomendadas; no hay mediciones numéricas de degradación publicadas.
- El prompt recomendado usa etiquetas `[SYSTEM_PROMPT]` y `[INST]`; debe respetarse el formato para evitar generaciones incoherentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio iQuants del autor: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
