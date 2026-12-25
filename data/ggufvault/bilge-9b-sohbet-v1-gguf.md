# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen
Bilge-9B-Sohbet-v1-GGUF es la version cuantizada en formato GGUF del modelo de chat conversacional Bilge-9B-Sohbet-v1, desarrollado originalmente por samet1192 sobre el modelo base BILGEM-AI/Bilge-9B-base y empaquetado para inferencia local por ggufvault. Se trata de un modelo de 9.031.693.312 parametros (~9,03B) con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 40.960 tokens, ajustado mediante SFT para conversacion en turco.

El modelo resuelve la necesidad de tener un asistente conversacional en turco desplegable en local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin depender de APIs en la nube. Su relevancia actual radica en que combina un tamano manejable para GPU de consumo con un contexto amplio (40K) y cuantizaciones K-Quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que permiten ejecutarlo desde portatiles con grafica dedicada hasta servidores.

La ficha describe el modelo cuantizado y, cuando la informacion del upstream esta disponible en la model card, tambien las caracteristicas heredadas del modelo base. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en BF16 en el repo del modelo base) |
| Plantilla de chat | ChatML (copiada de samet1192/Bilge-9B-Sohbet-v1) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | K-Quant estatica via llama.cpp con corpus de calibracion GGUFVault v6 Hybrid (bartowski_v6) |
| Defaults de muestreo | temperature=0.6, top_p=0.9, top_k=40, repetition_penalty=1.0 |
| Tamanos de archivo | Q8_0 9,60 GB; Q6_K 7,70 GB; Q5_K_M 6,81 GB; Q4_K_M 5,97 GB |
| Tamanos del repo | 30,1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3ForCausalLM, es decir, un transformer decoder-only con atencion causal estandar, tal como indica la etiqueta de arquitectura de la model card. El modelo base BILGEM-AI/Bilge-9B-base fue adaptado al dominio conversacional en turco mediante ajuste supervisado (SFT) en samet1192/Bilge-9B-Sohbet-v1, utilizando los datasets serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF realizada por ggufvault emplea K-Quant estatica de llama.cpp con un corpus de calibracion estratificado denominado bartowski_v6 (GGUFVault v6 Hybrid), que mezcla chat multi-turno, function/tool calling, cadena de pensamiento matematica y codigo. La composicion de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamt arun/python_code_instructions_18k_alpaca, con parametros `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). No se ha documentado ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multi-turno en turco con ventana de 40.960 tokens.
- Soporte de function calling / tool calling mediante la plantilla ChatML con bloque `<tools>` y respuesta `<tool_call>`.
- Capacidad de agentes y razonamiento multi-paso segun la estructura de plantilla de tools disponible.
- Capacidad multilingue limitada: la model card solo declara turco (tr) como idioma soportado.
- Capacidades de cadena de pensamiento (CoT) sugeridas por la calibracion que incluye openai/gsm8k, aunque no hay confirmacion explicita en la model card.
- Integracion directa con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para inferencia en servidores gestionados.

## Casos de uso
- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar hilos multi-turno con hasta 40.960 tokens de contexto, suficiente para mantener el historial de una conversacion extensa y, ademas, soportar function calling para consultar sistemas internos.
- Chatbot desplegado en local para entornos con requisitos de privacidad: la cuantizacion Q4_K_M (5,97 GB) permite ejecutar el modelo en una estacion de trabajo ofimatica con GPU de consumo de 8 GB, sin enviar datos a ningun proveedor.
- Integracion en Open WebUI o LM Studio como backend de chat personal en turco: la plantilla ChatML embebida en el GGUF permite cargar el modelo directamente con `--jinja` y obtener respuestas con los defaults de muestreo recomendados.
- Automatizacion de flujos con tool calling en procesos internos: el formato de tool calling con bloques `<tools>` y `<tool_call>` permite conectar el modelo a APIs de ERPs o CRMs para extraer y estructurar informacion.
- Prototipado de agentes con razonamiento multi-paso: el modelo puede encadenar llamadas a herramientas y summarizar resultados intermedios dentro del contexto de 40K, util para tareas de soporte tecnico o triaje.
- Generacion de respuestas FAQ y base de conocimiento en turco: el ajuste SFT sobre datasets conversacionales turcos y la calibracion que incluye codigo y matematicas permiten respuestas coherentes en dominios mixtos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM minima segun cuantizacion: Q8_0 ~11,7 GB; Q6_K ~9,4 GB; Q5_K_M ~8,3 GB; Q4_K_M ~7,3 GB (los valores minimos publicados en la model card incluyen overhead de inferencia y contexto).
- GPU recomendadas: A100, H100 o L40S para despliegues en servidor con multiples usuarios concurrentes y contexto largo; RTX 4090 (24 GB) permite Q8_0 con contexto extendido; RTX 4070 / RTX 4060 Ti (12-16 GB) permiten Q5_K_M o Q6_K; RTX 3060 (12 GB) o RTX 4060 (8 GB) permiten Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M (5,97 GB) y en tarjetas de 12 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (con `llama-server --jinja`), Ollama, LM Studio, Jan, Open WebUI. La model card confirma compatibilidad con llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cuantizacion Q4_K_M se presenta como la opcion mas rapida y equilibrada (~4,85 bpw), pero no se aportan cifras medidas de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF (este) | 9,03B | 40.960 | Turco | apache-2.0 | GGUF en HF, apto para llama.cpp/Ollama/LM Studio |
| samet1192/Bilge-9B-Sohbet-v1 (upstream) | 9,03B | 40.960 | Turco | apache-2.0 | Safetensors BF16 en HF, base del GGUF |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | Turco | no disponible | Modelo base pre-SFT, referencia de linaje |
| Modelos Qwen3 equivalentes en 9B | ~9B (segun familia Qwen3) | no disponible en la informacion | Multilingue | no disponible en la informacion | Disponibles en HF, referencia arquitectonica |

No se han publicado benchmarks que permitan comparar rendimiento numerico entre estas alternativas.

## Limitaciones y advertencias
- El modelo esta ajustado unicamente para turco (tr); el rendimiento en castellano, ingles u otros idiomas no esta documentado y previsiblemente sera inferior.
- No hay datos publicados de evaluacion (benchmarks, tasas de alucinacion, evaluaciones de sesgo); cualquier afirmacion sobre calidad debe validarse localmente.
- La model card no detalla el dataset exacto de SFT ni si se aplicaron filtros de contenido; existe riesgo de sesgos heredados de los datasets turcos de chat.
- El riesgo de alucinacion en tareas factuales no ha sido cuantificado; en aplicaciones de atencion al cliente o tool calling se recomienda implementar validaciones de salida y fuentes de verdad externas.
- La cuantizacion introduce degradacion frente a BF16; la model card recomienda Q6_K o superior para razonamiento y codigo, y Q4_K_M como compromiso velocidad-calidad.
- La licencia apache-2.0 del GGUF cubre la redistribucion del modelo cuantizado, pero debe verificarse que el modelo base BILGEM-AI/Bilge-9B-base y el ajuste SFT de samet1192 no impongan restricciones adicionales (no disponibles en la informacion).
- La longitud de contexto de 40.960 tokens es la maxima declarada, pero no hay verificacion publicada de rendimiento efectivo en contextos muy largos ni de degradacion por posicion.
- El modelo no dispone de documentacion sobre seguridad, filtros de contenido o politicas de uso; en produccion se recomienda anadir capas de moderacion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base SFT: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Modelo base pre-SFT: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF/resolve/main/Bilge-9B-Sohbet-v1-Q8_0.gguf
- Motor de cuantizacion: https://github.com/ggml-org/llama.cpp
- Dataset de SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset de SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
