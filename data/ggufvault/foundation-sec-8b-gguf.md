# ggufvault/Foundation-Sec-8B-GGUF

## Resumen

Foundation-Sec-8B-GGUF es la redistribución en formato GGUF del modelo Foundation-Sec-8B, un modelo de lenguaje de 8.031.309.888 parámetros (8,03 B) especializado en ciberseguridad y desarrollado por fdtn-ai, sobre la base de Llama 3.1 8B de Meta. La conversión a GGUF la realiza ggufvault mediante `llama.cpp` con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar capacidades de analista de seguridad (clasificación de inteligencia de amenazas, razonamiento sobre informes CTI) en hardware de consumo, sin depender de APIs propietarias. La relevancia actual radica en que combina una ventana de contexto de 131.072 tokens con pesos bajo licencia Apache 2.0 y formatos cuantizados de 5,36 GB a 8,54 GB.

El repositorio tiene 1.804 descargas y 0 likes en el momento de la consulta, con un tamaño total de 26,9 GB y fecha de actualización del 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, linaje Llama 3.1 8B) |
| Parametros totales | 8.031.309.888 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio base en safetensors, no incluido aqui) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo `LlamaForCausalLM` con 8,03 B de parametros densos y ventana maxima de 131.072 tokens, heredera de la arquitectura Llama 3.1 8B. No se dispone de informacion detallada en la documentacion proporcionada sobre el proceso de entrenamiento del modelo base fdtn-ai/Foundation-Sec-8B (numero de tokens, composicion del dataset, uso de RLHF o DPO).

Para la generacion de los archivos GGUF se empleo una conversion estática K-Quant con `llama.cpp` y un corpus de calibracion denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio de chat multiturno, function calling, razonamiento matematico encadenado y fragmentos de codigo. Ademas, ggufvault ofrece aparte cuantizaciones con iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en el repositorio `ggufvault/Foundation-Sec-8B-i1-GGUF`.

## Capacidades

- Generacion de texto y razonamiento sobre contenido de ciberseguridad (inteligencia de amenazas, analisis de incidentes).
- Razonamiento matematico encadenado (el corpus de calibracion incluye GSM8K).
- Generacion de codigo y snippets de programacion Python (`python_code_instructions_18k_alpaca`).
- Soporte de tool calling / function calling inferido del corpus de calibracion, que incluye datos de herramientas; no se documenta en la model card la existencia de una plantilla de chat o esquema de herramientas especifico.
- Uso via servidor compatible con la API de OpenAI (`llama-server --port 8080`).
- Despliegue en interfaces de chat como Open WebUI, LM Studio, Jan y KoboldCpp.
- Multilingue: limitado al ingles segun los metadatos (`language: en`).
- Modo "thinking": no disponible en la documentacion proporcionada.

## Casos de uso

- Clasificacion de inteligencia de amenazas en local: el modelo obtiene 67,39 en CTI-MCQA y 75,26 en CTI-RCM, metricas de comprension de informes CTI; puede integrarse en un pipeline que ingiera boletines de seguridad y los etiquete sin enviar datos a la nube.
- Análisis de incidentes con contexto extenso: la ventana de 131.072 tokens permite cargar logs de eventos o informes forenses completos y solicitar resúmenes o extracciones de indicadores de compromiso.
- Asistente de seguridad dentro de Open WebUI / LM Studio: con Q4_K_M (5,36 GB) se ejecuta en un portatil con GPU de 8 GB y permite consultas interactivas sobre configuraciones o procedimientos de seguridad.
- Revision y generacion de scripts con `llama-cli`: la conversion conserva capacidades de codigo gracias a la calibracion con instrucciones Python; util para automatizar tareas de parseo de logs o generacion de comandos.
- Servidor OpenAI-compatible en red interna: `llama-server -hf ggufvault/Foundation-Sec-8B-GGUF:Q4_K_M -ngl 99 -fa auto -c 32768` expone un endpoint que se puede conectar a herramientas internas sin salida a internet.
- Fine-tuning o destilacion sobre dominio propio: al estar bajo Apache 2.0 y con pesos GGUF, aunque el repo base en safetensors sigue siendo `fdtn-ai/Foundation-Sec-8B`, se puede partir de la version BF16 para adaptaciones específicas.
- Evaluacion comparativa de cuantizaciones: disponibilidad de Q8_0, Q6_K, Q5_K_M y Q4_K_M permite medir el impacto de la cuantizacion sobre tareas de seguridad específicas antes de elegir una en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor del modelo base (cifras pre-cuantizacion, copiadas de fdtn-ai/Foundation-Sec-8B):

| Benchmark | Foundation-sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---:|---:|---:|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado resultados especificos de las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion segun la model card: Q4_K_M 6,6 GB, Q5_K_M 7,4 GB, Q6_K 8,4 GB, Q8_0 10,4 GB.
- Tamano de fichero: Q4_K_M 5,36 GB, Q5_K_M 6,10 GB, Q6_K 6,88 GB, Q8_0 8,54 GB.
- Cabe en GPU de consumo: Q4_K_M en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070), Q5_K_M y Q6_K en 8-10 GB, Q8_0 en 12 GB o mas (RTX 4070, RTX 3060 12 GB).
- Recomendado para servidores: A100, H100 o GPUs profesionales en caso de servir peticiones concurrentes con contexto de 32 K o superior.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Foundation-Sec-8B-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI y KoboldCpp.
- Con `-ngl 99 -fa auto` (descarga completa a GPU y Flash Attention automatico) se obtiene la maxima velocidad; la model card no publica valores de latencia ni tokens/s.
- Para contextos largos (hasta 131.072 tokens) la memoria KV escala con el contexto; en GPU de 8 GB conviene limitar `-c` a 8 K-16 K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ggufvault/Foundation-Sec-8B-GGUF | 8,03 B | 131.072 | CTI-MCQA 67,39; CTI-RCM 75,26 (BF16 equivalente) | Apache 2.0 | GGUF en HF |
| fdtn-ai/Foundation-Sec-8B | 8,03 B | 131.072 | CTI-MCQA 67,39; CTI-RCM 75,26 | Apache 2.0 | Safetensors en HF |
| meta-llama/Llama-3.1-8B | 8,03 B | 131.072 | CTI-MCQA 64,14; CTI-RCM 66,43 | Llama 3.1 Community License | Safetensors y GGUF comunitarios |
| meta-llama/Llama-3.1-70B | 70 B | 131.072 | CTI-MCQA 68,23; CTI-RCM 72,66 | Llama 3.1 Community License | Safetensors y GGUF comunitarios |

Comparado con Llama 3.1 8B, Foundation-Sec-8B mejora claramente en ambas metricas de ciberseguridad (+3,25 en CTI-MCQA y +8,83 en CTI-RCM) y alcanza o supera al modelo de 70 B en CTI-RCM con un octavo de los parametros.

## Limitaciones y advertencias

- Modelo solo en ingles; el resto de idiomas no estan documentados.
- Es un modelo de 8 B: en tareas abiertas de proposito general puede rendir por debajo de modelos mayores; su ventaja es especifica de dominio (CTI).
- No se han publicado evaluaciones de las versiones cuantizadas; Q4_K_M puede degradar tareas sensibles a precision.
- Riesgo de alucinacion, especialmente en CVE, direcciones IP, hashes y detalles tecnicos de seguridad: verificar cualquier dato operativo generado.
- La licencia del GGUF es Apache 2.0, pero el modelo base original trae linaje Llama 3.1; conviene revisar las condiciones heredadas de Meta antes de distribuir derivados.
- La model card no documenta una plantilla de chat ni esquema de tool calling; su uso en modo conversacional o con herramientas puede requerir configuracion adicional.
- El repositorio base en safetensors (`fdtn-ai/Foundation-Sec-8B`) es el que declara la licencia sobre los pesos originales; la cuantizacion no anula sesgos presentes en el modelo base.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Linaje Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M directo: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF/resolve/main/Foundation-Sec-8B-Q4_K_M.gguf
- Dataset de calibracion (OpenHermes-2.5): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (GSM8K): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (instrucciones de codigo Python): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
