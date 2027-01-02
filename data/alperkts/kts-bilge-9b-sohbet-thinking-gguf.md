# AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-Thinking-GGUF es la distribucion cuantizada en formato GGUF del modelo KTS-Bilge-9B-Reasoning (v3 Apex), un modelo de 9.031 millones de parametros derivado de BILGEM-AI/Bilge-9B-base por el autor de la comunidad AlperKTS. Esta orientado a generacion de texto conversacional con modo de razonamiento explicito (etiquetas think) y soporte de tool calling, con especial enfasis en turco e ingles. El problema que resuelve es ofrecer un modelo de razonamiento en turco ejecutable en hardware de consumo mediante llama.cpp, Ollama y LM Studio, con cuantizaciones generadas con una matriz de importancia (imatrix) calibrada especificamente sobre corpus turcos e ingleses.

El modelo parte de un contexto declarado de 40K tokens y se publica en varias cuantizaciones (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS), con tamanos de entre 4,66 GiB y 16,83 GiB, lo que permite desplegarlo desde tarjetas de 6-8 GB de VRAM hasta equipos con 20 GB o mas. Su relevancia actual radica en la combinacion de razonamiento encadenado, tool calling y calidad especifica en turco, un nicho con pocas alternativas abiertas de este tamano.

Es un modelo de la comunidad, no una publicacion oficial de TUBITAK/BILGEM, y se distribuye bajo la licencia bilge-community-1.0 con restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (datos concretos de capas y atencion: no disponibles) |
| Parametros totales | 9.031.693.312 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (40K) en el modelo base; ejemplos de despliegue con -c 8192 |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF); el modelo base dispone tambien de BF16, FP8, NVFP4 y MLX 8-bit/4-bit |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp b12977); tokenizer.ggml.pre = llama-bpe, general.sampling.penalty_repeat = 1.0 |

Tabla de ficheros GGUF publicados:

| Fichero | Tamano | VRAM recomendada | Rendimiento en RTX 3090 |
|---|---:|---|---|
| KTS-Bilge-9B-Reasoning-BF16.gguf | 16,83 GiB | 20 GB+ | Referencia BF16 |
| KTS-Bilge-9B-Reasoning-Q8_0.gguf | 8,94 GiB | 12 GB+ | 71,9 t/s sin pensar; 75,9 t/s con etiquetas think |
| KTS-Bilge-9B-Reasoning-Q6_K.gguf | 6,91 GiB | 10 GB+ | 96,3 t/s sin pensar (6,56 BPW) |
| KTS-Bilge-9B-Reasoning-Q5_K_M.gguf (recomendado) | 6,00 GiB | 8-12 GB | 98,5 t/s sin pensar (5,70 BPW) |
| KTS-Bilge-9B-Reasoning-Q4_K_M.gguf | 5,15 GiB | 8 GB | 124,8 t/s sin pensar; 116,8 t/s con etiquetas think (4,89 BPW) |
| KTS-Bilge-9B-Reasoning-IQ4_XS.gguf | 4,66 GiB | 6-8 GB | 138,5 t/s sin pensar; 124,3 t/s con etiquetas think (4,4229 BPW) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer de 9.031 millones de parametros derivado de BILGEM-AI/Bilge-9B-base y afinado posteriormente en la variante AlperKTS/KTS-Bilge-9B-Reasoning (v3 Apex). No se detallan en la informacion disponible el numero de capas, cabezas de atencion, tipo de atencion ni si se emplean tecnicas como atencion lineal o decodificacion especulativa. Tampoco se indica el volumen total de tokens de entrenamiento.

El ajuste se apoya en un conjunto amplio de datasets en turco e ingles orientados a instrucciones, razonamiento, matematicas, tool calling y ciberseguridad. Entre ellos figuran MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. La presencia de datasets con DPO, DAPO y RLVR sugiere etapas de preferencia y refuerzo, aunque la model card no describe el pipeline de entrenamiento paso a paso.

La innovacion mas destacable de esta publicacion es el proceso de cuantizacion: las matrices de importancia se generaron con un corpus especifico en turco e ingles (89 fragmentos, c=512, 210,9 KiB / 45.509 tokens, PPL=5,7826 +/- 0,09920) sobre llama.cpp b12977, cubriendo comprension lectora, matematicas, programacion, seguimiento de instrucciones y tool calling. Esto busca preservar la calidad morfologica del turco (sufijos y aglutinacion) en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Modo de razonamiento explicito mediante etiquetas think, activable o desactivable en tiempo de ejecucion (--reasoning on/off en llama-server).
- Razonamiento matematico, apoyado en datasets especificos como gsm8k_tr, DAPO-Math-14k-Turkish y turkish-mcq-rlvr.
- Tool calling / function calling, con datasets de entrenamiento dedicados en turco.
- Resolucion de cuestionarios de opcion multiple y tareas de razonamiento con verificacion (RLVR).
- Contenido tecnico y de ciberseguridad, segun los datasets Trendyol y Fenrir v2.1 incluidos en el ajuste.
- Capacidades multilingues limitadas a turco e ingles.
- No se declaran capacidades de vision, audio ni de agentes autonomas mas alla del soporte de tool calling.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con un contexto declarado de 40.960 tokens, suficiente para historiales largos de tickets y politicas de empresa, con calidad morfologica preservada por la imatrix en turco.
- Asistentes de codigo locales: con tool calling y ejecucion en llama.cpp/Ollama, pueden actuar como asistente en IDE o integrado en herramientas internas de desarrollo sin depender de la nube.
- Resolucion de problemas matematicos en entornos educativos: entrenado sobre gsm8k_tr y datasets de razonamiento matematico, es adecuado para tutoria paso a paso en turco, activando el modo de razonamiento.
- Automatizacion de soporte tecnico y evaluacion de amenazas: su ajuste sobre datasets de ciberseguridad (Trendyol, Fenrir v2.1) permite clasificar alertas, explicar conceptos de seguridad y asistir en triage basico.
- Procesamiento de cuestionarios y examenes tipo test: el entrenamiento con turkish-mcq-rlvr lo hace apto para responder y explicar preguntas de opcion multiple en turco.
- Despliegue en portatil o equipo sin GPU dedicada: las cuantizaciones IQ4_XS (4,66 GiB) y Q4_K_M (5,15 GiB) permiten inferencia local en CPU o GPU de gama media, útil para prototipos y privacidad de datos.
- Agentes locales con llamadas a APIs: el soporte de tool calling permite construir flujos que consulten APIs internas, bases de datos o servicios externos manteniendo los datos sensibles en local.

## Benchmarks y rendimiento

La model card indica que los resultados de benchmark se midieron sobre el modelo BF16 de origen (AlperKTS/KTS-Bilge-9B-Reasoning) con el protocolo ipekbayrak/bilge-benchmark-audit (lm-eval + vLLM) con el modo de razonamiento desactivado, pero los datos concretos de puntuaciones no aparecen en la informacion disponible. No se han publicado en la informacion disponible resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) para este modelo.

Lo unico cuantificado disponible son las cifras de throughput en RTX 3090 recogidas en la tabla de especificaciones (de 71,9 a 138,5 t/s segun cuantizacion y modo de razonamiento).

## Requisitos de hardware

- VRAM estimada segun la cuantizacion: IQ4_XS 6-8 GB; Q4_K_M 8 GB; Q5_K_M 8-12 GB; Q6_K 10 GB+; Q8_0 12 GB+; BF16 20 GB+.
- GPU recomendadas: el autor publica mediciones en RTX 3090; por tamano, encaja en RTX 4090, RTX 3090, A10/A100/H100 para las versiones altas y en GPU de 8-12 GB (RTX 4060 Ti 16 GB, RTX 3060 12 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M (8 GB) e IQ4_XS (6-8 GB) en tarjetas de gama media; Q5_K_M es la opcion recomendada para 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-server con --jinja, --reasoning-effort, --reasoning-format), Ollama (incluye Modelfile en el repo), LM Studio y compatibilidad con endpoints (endpoints_compatible).
- Latencia y throughput conocidos: hasta 138,5 t/s sin razonamiento con IQ4_XS y 124,8 t/s con Q4_K_M en RTX 3090; con razonamiento activo, 124,3 t/s y 116,8 t/s respectivamente.
- Ajustes de generacion recomendados: repeat_penalty=1,0 (valores superiores degradan el turco y los bloques de etiquetas think), presence_penalty=0,5 con razonamiento activo, temperature 0,6, top_p 0,95, top_k 20, min_p 0,05.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre modelos de tamano y dominio equivalentes.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet-Thinking-GGUF | 9,03B | 40.960 tokens | tr, en | bilge-community-1.0 | GGUF (Hugging Face) |
| Modelos comparables de 9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de la comunidad sobre BILGEM-AI/Bilge-9B-base y no una publicacion oficial de TUBITAK/BILGEM; la calidad no esta respaldada por el organismo.
- Licencia bilge-community-1.0 (enlazada en el repo): se deben revisar sus terminos, ya que las restricciones comerciales no estan descritas en la informacion disponible.
- Riesgo de alucinacion inherente a modelos generativos de 9B; no se reportan tasas de calibracion ni evaluaciones de factualidad.
- Cobertura de idiomas limitada a turco e ingles; no hay indicacion de soporte para espanol u otros idiomas.
- El ajuste tan especifico en turco, math, tool calling y ciberseguridad puede sesgar las respuestas hacia esos dominios y reducir generalidad.
- Sesgos demograficos y culturales no evaluados.
- El modo de razonamiento con penalizaciones de repeticion superiores a 1,0 deteriora el turco y los bloques de etiquetas think; en LM Studio es necesario cambiar el valor por defecto.
- La ventana maxima verificada en los ejemplos de despliegue es de 8192 tokens, frente a los 40.960 declarados; no hay pruebas de calidad en el rango completo.
- Los datos de benchmark son escasos y medidos sobre el BF16 de origen, no sobre las cuantizaciones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF
- Modelo base de razonamiento (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Cuantizaciones del modelo base (GGUF): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Variantes MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variantes MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Repositorio de auditoria de benchmarks: https://github.com/ipekbayrak/bilge-benchmark-audit
