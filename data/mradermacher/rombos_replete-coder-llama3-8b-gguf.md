# mradermacher/rombos_Replete-Coder-Llama3-8B-GGUF

## Resumen

rombos_Replete-Coder-Llama3-8B es un modelo de lenguaje de 8.030.261.248 parametros (~8B) desarrollado por rombodawg y derivado de la familia Llama 3 de Meta. Se trata de un ajuste fino orientado a codigo y conversacion, entrenado sobre una amalgama muy amplia de datasets publicos que combinan instrucciones de programacion, matematicas, function calling, datos de seguridad en codigo y conversaciones generales. El modelo base es `rombodawg/rombos_Replete-Coder-Llama3-8B`, y la ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por mradermacher el 7 de octubre de 2024.

La relevancia de esta publicacion es practica: mradermacher ofrece una bateria completa de cuantizaciones estaticas (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB) que permiten ejecutar un modelo de 8B en hardware de consumo, algo imposible con los pesos originales en precision completa. Al estar basado en Llama 3, hereda una ventana de contexto de 8192 tokens y el tokenizador de Meta, aunque la model card no documenta explicitamente estos parametros.

El modelo esta pensado para desarrolladores que quieren un asistente de codigo local, sin dependencia de API, con capacidad de function calling y conversacion multi-turno. Su licencia es la Llama 3 de Meta, lo que impone restricciones de uso comercial que conviene revisar antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3: 8192 tokens) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama-3 (Llama 3 Community License) |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3, con 8.030.261.248 parametros. Al derivar de Llama 3, emplea atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU, aunque la model card no detalla configuraciones especificas de capas, dimensiones ocultas ni cabezas de atencion. La publicacion de mradermacher es exclusivamente una conversion a GGUF del modelo base de rombodawg, sin entrenamiento adicional.

El ajuste fino del modelo base se realizo sobre una lista extensa de datasets, entre los que destacan `Replete-AI/code_bagel_hermes-2.5`, `Replete-AI/code_bagel`, `ise-uiuc/Magicoder-Evol-Instruct-110K`, `cognitivecomputations/dolphin-coder`, `nickrosh/Evol-Instruct-Code-80k-v1`, `glaiveai/glaive-function-calling-v2`, `CyberNative/Code_Vulnerability_Security_DPO`, `TIGER-Lab/MathInstruct`, `meta-math/MetaMathQA`, `WizardLM/WizardLM_evol_instruct_V2_196k`, `Open-Orca/SlimOrca`, `garage-bAInd/Open-Platypus` y `lmsys/lmsys-chat-1m`, entre otros. La composicion exacta, el numero de tokens de entrenamiento y si hubo RLHF o DPO no se documentan en la informacion disponible. La presencia de `Code_Vulnerability_Security_DPO` y `CodeUltraFeedback_binarized` sugiere cierto enfasis en seguridad de codigo y preferencias, pero no se aportan detalles metodologicos.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en asistencia tecnica.
- Generacion y explicacion de codigo en multiples lenguajes, gracias a la mezcla de datasets como Magicoder, dolphin-coder y Evol-Instruct-Code.
- Razonamiento matematico basico e intermedio, por la inclusion de MathInstruct y MetaMathQA.
- Soporte de function calling / tool calling, derivado del dataset `glaiveai/glaive-function-calling-v2`.
- Razonamiento multi-paso y chain-of-thought, por la presencia de `CoT-Alpaca-GPT4` y `WizardLM_evol_instruct_V2_196k`.
- Capacidad de generar codigo con atencion a vulnerabilidades, por el dataset `CyberNative/Code_Vulnerability_Security_DPO`.
- Conversacion multi-turno con contexto de hasta 8192 tokens (heredado de Llama 3, no confirmado en la model card).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de codigo local en el IDE: el modelo puede completar funciones, explicar fragmentos y proponer refactorizaciones en ingles, ejecutandose en una GPU de consumo con cuantizacion Q4_K_M (~5 GB). Es adecuado porque su entrenamiento esta centrado en instrucciones de programacion de Magicoder, dolphin-coder y Evol-Instruct-Code.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba y edge cases. La mezcla de datasets de codigo y matematicas favorece este tipo de tareas.
- Automatizacion de revision de codigo: integrado en un pipeline de CI/CD, puede generar comentarios sobre posibles vulnerabilidades, apoyandose en el dataset de seguridad `Code_Vulnerability_Security_DPO`.
- Prototipado de agentes con tool calling: el modelo soporta function calling, por lo que puede usarse como planificador en un agente que invoque APIs o herramientas externas, siempre que se validen las llamadas generadas.
- Chatbot tecnico de soporte: con 8192 tokens de contexto puede mantener conversaciones multi-turno sobre documentacion tecnica o errores de compilacion, aunque solo en ingles.
- Generacion de scripts y automatizacion DevOps: puede redactar scripts de shell, Python o YAML para tareas de despliegue, con la ventaja de ejecutarse en local sin enviar codigo propietario a servicios externos.
- Educacion y tutoria de programacion: el modelo puede explicar conceptos y resolver ejercicios paso a paso, apoyandose en los datasets de instrucciones y chain-of-thought.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,3 GB
  - IQ3_S: ~3,8 GB
  - Q4_K_M: ~5,0 GB
  - Q5_K_M: ~5,8 GB
  - Q6_K: ~6,7 GB
  - Q8_0: ~8,6 GB
  - f16: ~16,2 GB
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 (cualquier cuantizacion hasta Q8_0 cabe con holgura).
  - Profesional: A100, H100, L40S para despliegues con mayor concurrencia o precision f16.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q2_K a Q4_K_S; recomendable 8-12 GB para Q4_K_M o Q5_K_M con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (soporte GGUF limitado; para produccion conviene usar los pesos safetensors originales con vLLM o TGI), TGI con formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa para un 8B en Q4_K_M, se esperan decenas de tokens por segundo en GPUs consumer modernas, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rombos_Replete-Coder-Llama3-8B (esta ficha) | 8,03B | 8192 (heredado) | Llama 3 | GGUF, safetensors | Ajuste fino sobre Llama 3 con mezcla amplia de codigo, mate y function calling |
| Meta Llama 3 8B Instruct | 8,03B | 8192 | Llama 3 | safetensors, GGUF | Modelo oficial de Meta, mas estable y documentado, sin enfasis especifico en codigo |
| CodeLlama 7B Instruct | 6,74B | 16384 | Llama 2 | safetensors, GGUF | Especializado en codigo, contexto mayor, pero generacion mas antigua |
| Qwen2.5-Coder 7B Instruct | 7,62B | 32768 | Apache 2.0 | safetensors, GGUF | Licencia permisiva, contexto muy superior y benchmarks publicos de codigo |

La comparativa se ofrece a modo orientativo; no se dispone de resultados de benchmarks del modelo de esta ficha para confrontar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion en codigo: al ser un ajuste fino sobre una mezcla heterogenea de datasets, puede generar APIs, funciones o librerias inexistentes. Requiere validacion en produccion.
- La model card no documenta sesgos especificos, pero al entrenarse sobre datos web y conversaciones (lmsys-chat-1m, ShareGPT, OpenHermes) es probable que herede sesgos de esos corpus.
- Licencia Llama 3: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion, prohibiciones de uso concretas). Es necesario revisar el texto completo antes de desplegar en producto.
- El modelo es una cuantizacion estatica; las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la coherencia y la calidad del codigo generado. Para produccion se recomienda Q4_K_M o superior.
- No se documenta la longitud de contexto efectiva tras el ajuste fino; asumir 8192 tokens puede no ser seguro si el entrenamiento no preservo esa ventana.
- El repo GGUF ocupa 82,8 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.
- No hay garantias de soporte a largo plazo: el autor original y el cuantizador son individuos, no organizaciones con SLA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/rombos_Replete-Coder-Llama3-8B-GGUF
- Modelo base: https://huggingface.co/rombodawg/rombos_Replete-Coder-Llama3-8B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/rombos_Replete-Coder-Llama3-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#rombos_Replete-Coder-Llama3-8B-GGUF
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
