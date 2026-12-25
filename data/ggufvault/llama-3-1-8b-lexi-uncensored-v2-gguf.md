# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es la distribucion cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste conversacional sin censura (uncensored) de Llama 3.1 8B Instruct. El repositorio lo mantiene ggufvault, un publicador especializado en conversiones GGUF de modelos populares, y esta pensado para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo conserva la arquitectura original de Llama 3.1 8B (LlamaForCausalLM, 8.030.261.312 parametros) y su ventana de contexto de 131.072 tokens. ggufvault ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido multi-dominio que combina chat multi-turno, tool calling, razonamiento matematico y codigo. El resultado son ficheros listos para desplegar en hardware de consumo sin necesidad de GPU de datacenter.

Su relevancia actual reside en que permite ejecutar un modelo de 8B con contexto de 128K en una sola GPU de consumo o incluso en CPU, manteniendo el comportamiento "uncensored" del ajuste original, lo que lo hace atractivo para proyectos de generacion de texto sin filtros de seguridad restrictivos, prototipado local y experimentacion con agentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | no disponible (heredados de Llama 3.1 8B: principalmente ingles y multilingue limitado) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1, con 8.030.261.312 parametros y atencion causal estandar con RoPE y GQA. ggufvault no modifica la arquitectura: aplica conversion a GGUF y cuantizacion estatica K-Quants mediante llama.cpp. El chat template Llama 3 se copia integramente del modelo Orenguteng (4.613 caracteres, compatible con `--jinja`), incluyendo soporte de tool calling en formato JSON y el bloque de entorno ipython.

La calibracion se realizo con el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid" (chat + tool + codigo + CoT), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion. El modelo base Orenguteng es un ajuste uncensored de Llama 3.1 8B Instruct; no se documenta en la informacion disponible el detalle de los datos de ajuste ni el uso de RLHF o DPO en esa fase.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas heredados de Llama 3.1.
- Razonamiento y matematicas basicas (el modelo base reporta resultados en GSM8K-derived MATH y BBH, aunque con puntuaciones bajas).
- Generacion de codigo, particularmente Python, reforzada en parte por el corpus de calibracion.
- Soporte de tool calling y function calling con formato JSON documentado en el chat template (entorno ipython, formato `{"name": ..., "parameters": ...}`).
- Capacidad de agentes multi-paso mediante el formato de mensajes Llama 3 y los tokens especiales `<|eom_id|>` para invocaciones de herramientas.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones extensas.
- Filtros de seguridad reducidos o eliminados respecto al Instruct homonimo (comportamiento uncensored), permitiendo contenido que otros modelos rechazan.

## Casos de uso

- Prototipado local en estaciones de trabajo con GPU de consumo: el modelo Q4_K_M cabe en tarjetas de 6-8 GB de VRAM y corre en Ollama o LM Studio con un `Modelfile`, lo que facilita ciclos rapidos de iteracion sin costes de API.
- Generacion de ficcion creativa sin restricciones de contenido: para autores que necesitan narrativa cruda, dialogos explicitos o temas sensibles, el ajuste uncensored evita rechazos y preambulos de seguridad.
- Asistentes tecnicos autoalojados en entornos con requisitos de privacidad: mediante llama.cpp server o Open WebUI, el modelo procesa prompts y documentos sin salir de la infraestructura del usuario.
- Documentos largos y resumenes: con 131.072 tokens de contexto, se pueden cargar articulos, contratos o libros completos y pedir extraccion estructurada o Q&A sobre ellos.
- Pipelines de generacion de codigo Python: aprovechando el calibrado con instrucciones de codigo, se puede usar en tareas de autocompletado, refactorizacion y explicacion de snippets con cuantizacion Q5_K_M o Q6_K para preservar calidad.
- Experimentos de interpretabilidad y red-teaming: investigadores que estudian comportamiento sin censura, alineacion y sesgos encuentran en este modelo una base reproducible para comparar con Llama 3.1 Instruct.
- Generacion de datos sinteticos para ajuste fino: el modelo puede producir pares instruccion-respuesta variados, incluyendo dominios que otros modelos rechazan, para construir datasets de entrenamiento.

## Benchmarks y rendimiento

Los unicos benchmarks publicados corresponden al modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, copiados en la model card de la cuantizacion:

| Benchmark | Puntuacion |
|---|---|
| IFEval (0-shot, strict accuracy) | 77,92 |
| BBH (3-shot, normalized accuracy) | 29,69 |
| MATH Level 5 (4-shot, exact match) | 16,92 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 7,77 |
| MMLU-PRO (5-shot, accuracy) | 30,90 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible. Las puntuaciones de BBH, MATH Lvl 5, GPQA, MuSR y MMLU-PRO son notablemente bajas en comparacion con Llama 3.1 8B Instruct estandar, lo que sugiere que el ajuste uncensored degrada significativamente las capacidades de razonamiento y conocimiento academico.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 aproximadamente 8,5 GB; Q6_K alrededor de 6,6 GB; Q5_K_M alrededor de 5,7 GB; Q4_K_M alrededor de 4,9 GB. A esto se suma KV cache que crece con el contexto: 128K tokens en un modelo 8B con GQA requiere entre 8 y 16 GB adicionales segun la cuantizacion del KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para explotar los 128K de contexto completos; RTX 4090 (24 GB) permite contextos de 32K-64K con Q8_0; RTX 4080/4070 (12-16 GB) manejan Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6-8 GB para contextos cortos (2K-4K); en 12 GB y superiores se puede ampliar el contexto.
- Opciones de despliegue: llama.cpp (binario `llama-cli`, `llama-server`), Ollama (importando el GGUF con Modelfile), LM Studio, Jan, Open WebUI y Text Generation WebUI (oobabooga). Tambien es posible usar llama-cpp-python o llama-cpp-2 (Rust).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En GPU de consumo los modelos 8B Q4_K_M suelen alcanzar decenas de tokens por segundo, pero no se documentan cifras concretas para este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03 B | 131.072 | llama3.1 | GGUF, 1.667 descargas | Cuantizado, uncensored, IFEval 77,92 |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 131.072 | llama3.1 | safetensors y GGUF de terceros | Version oficial con alineacion de seguridad; no uncensored |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03 B | 131.072 | llama3.1 | safetensors (modelo base) | Mismo comportamiento, sin cuantizar; requiere VRAM completa en BF16 (~16 GB) |
| Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (ggufvault) | 8,03 B | 131.072 | llama3.1 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion iMatrix para contextos mas agresivos de memoria |

No se dispone de comparativas con modelos de la misma categoria uncensored (por ejemplo, Dolphin o WizardLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un ajuste uncensored, el modelo puede generar contenido ofensivo, violento, sexual o ilegal segun la jurisdiccion; no es adecuado para productos orientados al consumidor sin moderacion adicional.
- Rendimiento en razonamiento bajo y alucinacion alta: los benchmarks del modelo base muestran puntuaciones muy inferiores a Llama 3.1 8B Instruct en GPQA (4,36), MuSR (7,77) y MMLU-PRO (30,90), lo que aumenta el riesgo de respuestas incorrectas en tareas factuales.
- Contexto: aunque la ventana es de 131.072 tokens, la calidad decae significativamente por encima de decenas de miles de tokens, especialmente con cuantizaciones agresivas (Q4_K_M).
- Idiomas: los datos de idiomas no estan disponibles en la metadata del Hub; el modelo base esta optimizado principalmente para ingles. El uso prolongado en castellano puede presentar deriva idiomatica.
- Licencia llama3.1: uso comercial permitido bajo la Llama 3.1 Community License, pero existen restricciones (por ejemplo, para empresas con mas de 700 millones de usuarios mensuales, notificacion de uso y atribucion en marcas derivadas). Es necesario revisar la licencia completa antes de produccion.
- Cuantizacion reduce calidad: los benchmarks mostrados son del modelo base BF16, no de los ficheros GGUF; Q4_K_M y Q5_K_M introducen degradacion adicional medible en tareas sensibles.
- Compatibilidad: el chat template requiere LLM con soporte `--jinja` en llama.cpp para ejecutar correctamente el tool calling; un parser antiguo puede romper el formato.
- El repositorio esta orientado a text-generation; no se documentan capacidades multimodales (vision, audio) ni thinking mode explicito.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repo iQuants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp (proyecto de cuantizacion): https://github.com/ggml-org/llama.cpp
