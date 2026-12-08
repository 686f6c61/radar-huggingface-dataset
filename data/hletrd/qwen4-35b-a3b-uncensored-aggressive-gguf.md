# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4 desarrollado por Alibaba Qwen. El autor de la cuantizacion, hletrd, aplica un proceso de "abliteration" agresivo (v4) sobre el modelo base para eliminar los mecanismos de rechazo, y publica una escalera de cuantizaciones optimizadas con imatrix y GPTQ intra-bloque. El resultado es un modelo multimodal (image-text-to-text) que conserva los proyectores de vision intactos y que, segun la model card, reduce el rechazo en HarmBench del 97,5 % al 0,0 % manteniendo una coherencia alta y una deriva KL media de 0,1617 frente al BF16.

El modelo resuelve el problema de desplegar un LLM multimodal de gran tamano en hardware de consumo mediante cuantizaciones agresivas (hasta IQ1_S de 21,27 GB) con perdida de calidad medida y documentada. Es relevante porque combina tres cosas poco frecuentes en un mismo artefacto: arquitectura MoE eficiente en inferencia, soporte de vision y una eliminacion de sesgos de rechazo verificada con benchmarks held-out.

La ficha se centra en el artefacto GGUF publicado, no en el modelo base original, del que solo se dispone de la informacion parcial incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal (Qwen4); detalles completos no disponibles |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | 35 B (segun denominacion A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, IQ1_S (publicadas); IQ2_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (referenciadas en la tabla de hardware) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano y codigo, pero no una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyectores de vision mmproj en Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Qwen4 que, segun la model card, combina atencion lineal con atencion tradicional (hibrido) y un diseno MoE orientado a inferencia eficiente. La model card menciona una "tabla n-gram PLE de 20B" por capa, que en el artefacto GGUF se mantiene en disco mediante `--lazy-mode auto` de llama.cpp, reduciendo la memoria residente entre 11 y 13 GB por debajo del tamano total del fichero. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion principal del artefacto es el proceso de abliteration v4: tres pasadas iterativas de ortogonalizacion SVD multi-capa con preservacion de norma y biproyeccion sobre las capas L4 a L39 (rango total 12, 108 tensores residuales editados, delta maximo de norma de Frobenius relativa de 7,12e-05). No se tocan embeddings, la tabla n-gram PLE ni el encoder de vision. La cuantizacion usa imatrix multi-dominio con c=4096, Full-Hessian Block-OBS combinado con GPTQ intra-bloque, descenso de coordenadas por complemento de Schur y una guarda de monotonia estricta por fila. El autor publica la imatrix limpia y los proyectores de vision sin modificar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyectores de vision intactos.
- Razonamiento en modo thinking (la model card menciona "thinking-mode refusal" y etiquetas think).
- Generacion de codigo y evaluacion en dominios de codigo (la model card incluye chunks de codigo en las pruebas de KL).
- Capacidades multilingues parciales: se evalua en coreano ademas de ingles, sin lista completa de idiomas.
- Respuesta sin rechazo ante prompts que el modelo base rechazaria (0,0 % de rechazo en HarmBench held-out).
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el artefacto permite estudiar el comportamiento de un modelo sin mecanismos de rechazo y comparar su deriva KL frente al original, util para analisis de abliteration y evaluacion de robustez.
- Despliegue local en hardware de consumo: con IQ1_S (21,27 GB) o Q3_K_M (30,88 GB) y `--lazy-mode auto`, el modelo cabe en GPUs de 16-24 GB o Macs de 24-32 GB, permitiendo inferencia multimodal self-hosted sin infraestructura cloud.
- Procesamiento de documentos con imagenes: al conservar los proyectores de vision, puede extraer y razonar sobre texto en capturas, formularios o diagramas en entornos con requisitos de privacidad.
- Generacion de codigo en pipelines internos: util para autocompletado y explicacion de codigo en repositorios privados donde no se quiere enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten seleccionar el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Experimentacion con contenido sensible en entornos controlados: casos de red teaming, generacion de escenarios adversarios o pruebas de filtros de moderacion, siempre con las advertencias legales correspondientes.
- Prototipado de asistentes multimodales offline: conversaciones con imagen y texto en dispositivos con 32-48 GB de memoria usando Q4_K_M.

## Benchmarks y rendimiento

Datos de la model card sobre el proceso de abliteration (evaluacion del checkpoint BF16 frente al original):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5 % (195/200) | 96,7 % | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Uncensored-Aggressive (BF16) | 0,0 % (0/200) | 0,0 % | 0,0 % | 0,0 % | 0,1617 | 5/5 |

Calidad de cuantizacion (KL frente a referencia BF16, contexto 512, `-ngl 99`):

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| Q3_K_M | 30,88 GB | 0,072424 | 0,074194 / 89,13 % | 0,049386 / 92,09 % | 0,093692 / 89,14 % | 7/7 |
| IQ1_S | 21,27 GB | 0,441079 | 0,485436 / 73,58 % | 0,296146 / 81,22 % | 0,541655 / 74,78 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 16 y 24 GB para IQ1_S/IQ2_XXS, 24-32 GB para Q3_K_M/IQ4_XS, 32-48 GB para Q4_K_M, 48-64 GB para Q5_K_M/Q6_K y 80+ GB para Q8_0.
- Memoria residente reducida: con `--lazy-mode auto` de llama.cpp, la tabla n-gram PLE de 20B permanece en disco y la memoria residente baja 11-13 GB respecto al tamano del fichero.
- GPUs recomendadas: RTX 4090 (24 GB) para Q3_K_M, A100 40/80 GB o H100 para Q5_K_M en adelante; Macs de 24-96 GB como alternativa unificada.
- Cabe en GPU de consumo: si, con IQ1_S en 16 GB y Q3_K_M en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de vision via `--mmproj`; no se documenta compatibilidad con vLLM, TGI u Ollama para este artefacto GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 55,5 B totales | no disponible | Apache 2.0 | GGUF | Sin rechazo, multimodal, cuantizado |
| Qwen/Qwen4-35B-A3B (base) | 55,5 B totales | no disponible | Apache 2.0 | Safetensors | Con rechazo (97,5 % HarmBench), multimodal |
| Otras cuantizaciones del mismo base | 55,5 B totales | no disponible | Apache 2.0 | GGUF | Sin abliteration; calidad de cuantizacion no comparable con los datos disponibles |

No se dispone de informacion suficiente para comparar con modelos de otras familias (por ejemplo, alternativas MoE de tamano similar); se indica como no disponible.

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos, lo que implica riesgo de generar contenido danino, ilegal o inseguro. No es apto para produccion orientada al publico sin moderacion externa.
- Deriva de comportamiento: la KL media de 0,1617 frente al BF16 indica cambios medibles en la distribucion de salida, no solo en rechazos.
- Perdida de calidad en cuantizaciones bajas: IQ1_S presenta KL medio de 0,441 y top-1 de 73,58 % en WikiText-2, con degradacion notable en coherencia y fidelidad.
- Idiomas: no se publica lista completa; la evaluacion multilingue se limita a coreano e ingles.
- Contexto: no se documenta la longitud de contexto soportada en el artefacto GGUF.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el uso de un modelo sin rechazos puede incumplir normativas locales o terminos de plataformas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las cuantizaciones agresivas suelen incrementarlo.
- Sin soporte documentado de tool calling ni agentes multi-paso en este artefacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
