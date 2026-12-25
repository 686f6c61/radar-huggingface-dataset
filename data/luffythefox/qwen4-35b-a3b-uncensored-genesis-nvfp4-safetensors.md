# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Safetensors

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Safetensors es una cuantizacion en NVFP4, empaquetada en formato safetensors, de un fine-tuning sin censura del modelo Qwen4-35B-A3B. La publica el usuario LuffyTheFox y deriva directamente de HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16. El modelo es multimodal (pipeline image-text-to-text) y emplea una arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del identificador.

La relevancia de esta variante concreta reside en el algoritmo "Genesis", que el autor describe como una reconstruccion numerica de los pesos por estadistica matematica: restaura bloques corruptos, ajusta escalas y estabiliza el espectro de los tensores, con un presupuesto declarado de perturbacion inferior al 1 % de la norma de Frobenius. El objetivo declarado es mejorar el seguimiento de instrucciones del system prompt y la coherencia de las operaciones matriciales durante la inferencia, sin reentrenar.

El repo se publico el 25 de diciembre de 2026, tiene 0 descargas y 0 likes, y su tamano declarado es de 0,0 GB, por lo que no constan pesos verificables en el momento de redactar esta ficha. La licencia es "other", denominada apache-2.0-with-hauhaucs-attribution.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con atencion lineal e hyper-connections, segun los nombres de tensores del repair log |
| Parametros totales | 35B (segun el identificador; no detallado en la model card) |
| Parametros activos | 3B (segun el identificador; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de los pesos de este repo); el modelo base es BF16 |
| Idiomas soportados | en, zh, multilingue (segun metadatos) |
| Licencia | other (apache-2.0-with-hauhaucs-attribution) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos y el log de reparacion indican una arquitectura MoE (tag `qwen4_moe`) con dos tipos de atencion: capas de atencion estandar y capas de atencion lineal, identificadas en el log como `linear_attn.conv1`. Tambien aparecen tensores `attn_hyper_connect` y `mlp_hyper_connect` asociados a hyper-connections entre capas. El pipeline declarado es `image-text-to-text`, lo que confirma soporte multimodal con vision. Los tags incluyen `mtp`, lo que sugiere soporte de multi-token prediction.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo base es un fine-tuning sin censura de HauhauCS, descrito como "aggressive". Sobre este, LuffyTheFox aplica el algoritmo Genesis: una intervencion numerica sobre los bytes de los pesos que aplica factores de escala (`α`, con valores documentados entre 0,51680 y 1,29335 en los tensores listados) y busca reducir la saturacion sigmoidea (`S_b→S_a`) y la deriva de la CDF de Wasserstein (`W1_b→W1_a`) respecto a sus tensores pares. El autor cita el paper arxiv:2605.29843 como base parcial del metodo y afirma trabajar en una base tensorial "normalized-sylvester-walsh-hadamard". El log completo es accesible en el repo hermano BF16.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y asistencia general.
- Razonamiento con modo thinking controlable: el modelo base Qwen4 soporta `reasoning_effort` en niveles `xhigh`, `high` (por defecto), `low` y `off`, mas `preserve_thinking` y el interruptor `enable_thinking`.
- Generacion de codigo y tareas agenticas, segun los tags `coding` y `agentic` (no se detalla soporte explicito de tool calling).
- Capacidades multimodales de vision: entrada de imagen y texto (pipeline `image-text-to-text`).
- Multilingue, con enfasis en ingles y chino y cobertura multilingue generica.
- Modelo sin censura: la model card lo etiqueta como `uncensored` y el autor lo promociona por su adherencia al system prompt.
- Prediccion multi-token (MTP) segun el tag correspondiente.

## Casos de uso

- Roleplay y narrativa generativa: el ajuste sin censura y la orientacion conversacional permiten mantener personajes y tramas en conversaciones largas, con un system prompt que define el personaje.
- Atencion al cliente con respuestas controladas: la mejora declarada en el seguimiento de instrucciones del system prompt permite fijar politicas de tono y formato sin reentrenar.
- Asistentes de codigo integrados en IDE: el tag `coding` y el modo thinking con `reasoning_effort` ajustable permiten elegir calidad frente a latencia segun la tarea.
- Flujos agenticos multi-paso: el tag `agentic` y la ventana de contexto (no documentada) serian adecuados para descomponer tareas, aunque no consta confirmacion de tool calling.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite describir figuras, capturas de pantalla o diagramas junto con texto.
- Despliegue con vLLM: el repo esta etiquetado para vLLM y en NVFP4, formato que puede aprovechar aceleracion de cuantizacion en hardware compatible.
- Ajuste de politicas de seguridad por organizacion: al ser un modelo sin censura, resulta util para entornos internos que necesitan aplicar sus propios filtros en lugar de los del proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia del propio formato, un modelo de 35B en NVFP4 (aproximadamente 4 bits por peso) precisa del orden de 18-22 GB solo para pesos, sin contar overhead de runtime y cache KV; el modelo base BF16 exigiria aproximadamente 70 GB.
- GPU recomendadas: no consta lista de GPUs soportadas. NVFP4 requiere soporte nativo de cuantizacion de 4 bits en bloques, disponible en generaciones recientes de NVIDIA (por ejemplo, la serie Blackwell); no se confirma compatibilidad con Ampere o Ada.
- Encaje en GPU de consumo: no confirmado; un modelo MoE de 35B totales con 3B activos es candidato razonable para GPU de consumo de 24 GB en cuantizaciones de 4 bits, pero este repo concreto en NVFP4 puede no ser compatible con RTX 4090.
- Opciones de despliegue: vLLM (tag explicito) y transformers (libreria declarada). El autor referencia tambien un repo hermano en GGUF, pero este repo no incluye GGUF.
- Latencia y throughput: no disponibles. El autor recomienda parametros de muestreo de Unsloth: modo thinking con `temperature=1.0, top_p=0.95, top_k=20`; modo no thinking con `temperature=0.7, top_p=0.80, top_k=20, presence_penalty=1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis-NVFP4 (este) | 35B totales / 3B activos | no disponible | NVFP4 | other (apache-2.0-with-hauhaucs-attribution) | repo safetensors, 0 descargas |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | no disponible | BF16 | no disponible | repo base en BF16 |
| Qwen4-35B-A3B-Genesis-BF16-GGUF (LuffyTheFox) | 35B totales / 3B activos | no disponible | GGUF (varias) | no disponible | repo hermano en GGUF |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 y otras | no disponible | no citado en la informacion |

La comparativa se limita a los repos enlazados en la model card; no hay datos de rendimiento para comparar y los contextos no estan documentados.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se aportan evaluaciones, por lo que no hay datos que lo cuantifiquen.
- Sesgos: no documentados; el ajuste "uncensored" elimina filtros del modelo base, lo que incrementa el riesgo de contenido inapropiado o dañino en produccion.
- Idiomas: los metadatos solo garantizan en y zh; el rendimiento en castellano no esta validado.
- Contexto: la longitud de contexto no esta documentada, lo que impide dimensionar memoria KV y casos de uso de documentos largos.
- Licencia: la licencia es "other" con nombre personalizado y requiere atribucion a HauhauCS; no es una licencia estandar verificable por herramientas, por lo que conviene revision legal antes de uso comercial.
- Repo vacio: el tamano declarado es 0,0 GB y el conteo de descargas y likes es 0, lo que sugiere que los pesos no estan subidos o se acaban de publicar; no verificar el repo antes de planificar su uso.
- Metodo Genesis: el ajuste numerico sobre pesos sin reentrenar no tiene evaluaciones publicas independientes; el presupuesto declarado de 1 % de norma de Frobenius no garantiza ausencia de degradacion en tareas concretas.
- Formatos: NVFP4 no es portable a GPUs sin soporte nativo de esa cuantizacion; para ello, usar el repo GGUF o BF16 del mismo autor.
- El aviso de la model card incluye enlaces externos (Discord, Telegram, correo) y system prompts en repos hermanos; no hay garantia de estabilidad de esos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Safetensors
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Repo hermano BF16: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Log de reparacion Genesis: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors/raw/main/Qwen4-35B-A3B_Uncensored_Genesis_safetensors.log
- Repo GGUF hermano: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt extendido: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Paper citado: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
