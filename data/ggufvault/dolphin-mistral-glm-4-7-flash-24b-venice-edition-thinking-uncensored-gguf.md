# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF es una cuantizacion en formato GGUF (Q6_K) del modelo DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored, publicada por el repositorio ggufvault el 22 de diciembre de 2026. El modelo subyacente parte de Dolphin-Mistral-24B-Venice-Edition y ha sido destilado sobre datos de GLM 4.7 Flash (dataset TeichAI/glm-4.7-2000x), incorporando modo de razonamiento ("thinking") y un ajuste "uncensored" orientado a escritura creativa y ficcion.

La arquitectura es MistralForCausalLM con 23.572.403.200 parametros (23,57B) y una ventana de contexto de 32.768 tokens. La cuantizacion Q6_K reduce el peso a aproximadamente 19,67 GB, pensada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que ofrece un modelo de 24B con decodificacion "thinking" y sin restricciones de contenido, disponible para despliegue en hardware de consumo de gama alta.

La licencia declarada es apache-2.0, aunque se recomienda revisar las condiciones heredadas del modelo base y del dataset de destilacion antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer, tipo Mistral) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K en este repo; IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF del mismo autor; el modelo base soporta Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Mistral (MistralForCausalLM) con 23,57B de parametros y ventana de contexto de 32K tokens. Sobre Dolphin-Mistral-24B-Venice-Edition se aplico un ajuste fino con datos de destilacion de GLM 4.7 Flash procedentes del dataset TeichAI/glm-4.7-2000x, lo que anade modo de razonamiento y comportamiento "thinking" (etiquetas think). No se dispone de detalles sobre volumen total de tokens de entrenamiento, composicion exacta del dataset previo ni uso de RLHF/DPO en la informacion proporcionada.

La cuantizacion Q6_K se genero con llama.cpp siguiendo una calibracion GGUFVault v6 Hybrid (chat + tool + code + CoT) a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El chat template es de tipo Mistral, embebido en el tokenizer del GGUF y compatible con `--jinja`; los tokens de parada/EOS son `[/INST]` y `</s>`. Los defaults de muestreo del modelo base indican temperature 0.15.

## Capacidades

- Generacion de texto conversacional multilingue (ingles y chino) con formato de chat Mistral.
- Razonamiento extendido en modo "thinking" (etiquetas think) para tareas de deep reasoning y cadenas de pensamiento.
- Escritura creativa y ficcion sin filtros de contenido (comportamiento "uncensored").
- Ajuste fino con datos mixtos que incluyen codigo y matematicas (GSM8K), por lo que maneja problemas aritmeticos basicos y fragmentos de codigo.
- Compatible con tool calling basico segun la calibracion usada (function/tool calling), aunque la model card no detalla soporte formal de agentes.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades de vision, audio y agentes multi-paso: no disponibles o no documentadas.

## Casos de uso

- Escritura creativa y ficcion: el ajuste "uncensored" y el modo "thinking" permiten generar narrativa larga sin filtros, manteniendo coherencia en sesiones de hasta 32K tokens de contexto.
- Asistente conversacional local: la ventana de 32K tokens y el chat template Mistral facilitan conversaciones multi-turno en Ollama o LM Studio sin depender de la nube.
- Generacion de codigo asistida: el modelo se calibro con datos de codigo (python_code_instructions_18k_alpaca), de modo que puede autocompletar y explicar snippets integrado en editores via llama.cpp.
- Razonamiento matematico supervisado: la inclusion de GSM8K en la calibracion y el modo think lo hacen util para resolver problemas aritmeticos paso a paso en entornos docentes.
- Aplicaciones en chino: al ser multilingue (en/zh) puede usarse como chatbot o generador de contenido para mercados sinohablantes, algo raro en modelos Dolphin/Mistral.
- Investigacion de seguridad y alineacion: su caracter "uncensored" lo convierte en una muestra practica para estudiar comportamiento de modelos sin RLHF restrictivo, siempre con las advertencias eticas oportunas.
- Prototipado de chatbots de soporte sin restricciones editoriales: util cuando se necesita un modelo que no rechace solicitudes de redaccion tecnica o legal sensible en un entorno de pruebas aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minimos para Q6_K: aproximadamente 19,67 GB de peso mas overhead de contexto; en la model card se indica un minimo de RAM/VRAM en torno a ese tamano.
- GPU recomendadas: A100 40/80GB, H100 80GB, o dos RTX 4090 (24GB cada una) en configuracion paralela para mantener Q6_K completo en memoria.
- GPU de consumo: cabe en una sola RTX 4090 24GB con Q4_K_M del modelo base (no incluido en este repo); Q6_K requiere mas de 20GB, por lo que exige una RTX 5090 o reparto parcial CPU/GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Tambien compatible con el runtime transformers via endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B (este GGUF) | 23,57B | 32.768 | apache-2.0 | GGUF Q6_K | Distilacion GLM 4.7 Flash, thinking, uncensored |
| dphn/Dolphin-Mistral-24B-Venice-Edition | ~24B | no disponible en la info | no disponible | safetensors | Modelo base upstream; sin destilacion GLM ni thinking |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored | 23,57B | 32.768 | apache-2.0 | safetensors | Modelo base sin cuantizar de este GGUF |

No se dispone de datos de benchmark comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina explicitamente las salvaguardas de contenido: puede generar material ilegal, danino o inapropiado. No debe exponerse sin filtros adicionales a usuarios finales.
- Tonly registro de benchmarks: no se han publicado resultados que valides la calidad frente al modelo base u otros 24B, por lo que el rendimiento real esta sin verificar.
- Sesgos y alucinaciones: al derivar de Mistral y Dolphin, hereda sesgos conocidos de esos entrenamientos; el destilado con CoT puede inducir cadenas de razonamiento plausibles pero incorrectas.
- Idiomas: solo ingles y chino estan declarados; no se garantiza soporte de castellano u otros idiomas, con riesgo de salida mixta o incorrecta.
- Contexto: 32K tokens es modesto frente a modelos actuales de 128K+, y las cuantizaciones Q6_K pueden degradar el seguimiento de tareas largas respecto a FP16.
- Licencia: apache-2.0 a nivel de repo, pero el dataset de destilacion (TeichAI/glm-4.7-2000x) y el modelo base pueden tener condiciones adicionales no recogidas; conviene verificar antes de uso comercial.
- Modelo comunitario de un autor externo a un laboratorio: no hay garantias de soporte, actualizaciones ni auditoria de seguridad.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Linea upstream Dolphin Venice: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Repositorio de cuantizaciones iQuant del mismo autor: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
