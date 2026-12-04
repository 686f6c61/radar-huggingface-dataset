# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen

Al-Rasheed-AI es un modelo de lenguaje presentado por el desarrollador independiente alpha-coder-great bajo el identificador `alpha-coder-great/Al-Rasheed-Ai_4b_ai_model`. Segun la model card, se trata de un modelo afinado (fine-tuned) orientado a conocimiento islamico, con un system prompt que lo define como "The Islamic Companion" y que instruye al modelo a priorizar referencias coranicas, hadices autenticos y a no inventar citas religiosas. El repositorio contiene pesos en formato GGUF, concretamente una cuantizacion Q4_K_M, con un tamano de 2,7 GB, lo que sugiere un modelo de aproximadamente 4 mil millones de parametros (el identificador incluye "4b").

El autor declara que el modelo esta construido sobre la arquitectura Llama 3, aunque no se aportan detalles tecnicos verificables sobre el proceso de entrenamiento, el dataset utilizado ni los hiperparametros. La model card mezcla el system prompt de inferencia con la descripcion del proyecto, e incluye referencias a una version anterior llamada QuranGuide. La licencia no esta especificada en la informacion disponible, lo que constituye una limitacion relevante para uso comercial.

El modelo acumula 2395 descargas y 0 likes en el momento de la consulta, con fechas de creacion y actualizacion en noviembre y diciembre de 2026. Su relevancia radica en el nicho de aplicaciones islamicas offline para Android con conectividad limitada, aunque la ausencia de benchmarks, licencia y documentacion tecnica detallada limita seriamente su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (declarada como Llama 3 en la model card, no verificable) |
| Parametros totales | Aproximadamente 4 mil millones (inferido del identificador "4b"; no confirmado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (configurado en el system prompt como `num_ctx`) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | No disponible (la model card esta en ingles; se menciona audiencia global y pakistani) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card declara que el modelo esta construido sobre la arquitectura Llama 3, pero no se proporciona informacion sobre el numero exacto de capas, dimensiones de atencion, cabezas o vocabulario. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre el numero de tokens utilizados, la composicion del dataset, si hubo RLHF, DPO o ajuste supervisado, ni sobre la tecnica de fine-tuning empleada (LoRA, QLoRA, full fine-tuning, etc.).

La unica innovacion tecnica mencionada es el diseno del system prompt, que incluye reglas anti-alucinacion explicitas (no inventar versiculos, hadices, numeros de sura o grados de autenticidad) y una instruccion de identidad fija. El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, lo que indica que el autor ha priorizado el despliegue en dispositivos con recursos limitados (moviles Android) sobre la precision completa. No se documenta si existe una version en safetensors o en otros formatos.

## Capacidades

- Generacion de texto en ingles (idioma de la model card y del system prompt); no se confirma soporte multilingue.
- Asistencia en conocimiento islamico: referencias coranicas, hadices y explicaciones de practicas religiosas, con instrucciones explicitas de no fabricar citas.
- Respuesta a preguntas academicas, cientificas, matematicas y de programacion, segun el system prompt.
- Identidad fija: el modelo debe responder siempre como "Al-Rasheed-AI" y no como otros modelos.
- Reglas anti-alucinacion integradas en el prompt: reconocer incertidumbre y recomendar consultar a scholars cualificados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Aplicacion movil offline de consulta islamica: el modelo, al ser GGUF Q4_K_M de 2,7 GB, puede ejecutarse en un telefono Android de gama media-alta mediante llama.cpp u Ollama, ofreciendo respuestas sin conexion a internet en contextos de conectividad limitada.
- Asistencia educativa para estudiantes de madrasa: responde preguntas sobre el Coran y practicas islamicas con instrucciones de citar fuentes autenticas, sirviendo como material de apoyo (no sustitutivo) para el estudio.
- Chatbot de referencia en webs islamicas: integrado en un backend con llama.cpp server, puede gestionar consultas frecuentes sobre creencias y practicas, derivando las rulings complejas a scholars.
- Soporte a la comunidad en zonas con internet intermitente: al distribuirse como un unico archivo GGUF de 2,7 GB, se descarga una vez y funciona localmente, reduciendo la dependencia de la nube.
- Prototipado de asistentes con identidad fija: util para desarrolladores que necesiten un modelo pequeno con un system prompt persistente y reglas anti-alucinacion, como base para experimentar con prompts de dominio religioso.
- Generacion de contenido educativo islamico en ingles: redaccion de explicaciones basicas sobre el Coran y la Sunnah, con la advertencia de que el autor recomienda verificar toda respuesta antes de publicarla.
- Evaluacion de tecnicas de mitigacion de alucinaciones: el modelo incorpora reglas explicitas en el prompt, por lo que puede usarse como caso de estudio para medir la eficacia de instrucciones anti-fabricacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M (el archivo pesa 2,7 GB); con overhead de contexto de 8192 tokens, se recomienda reservar 3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter, A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. No se documenta soporte para vLLM o TGI, que requieren pesos en safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Al-Rasheed-AI (este modelo) | ~4B (inferido) | 8192 | No disponible | GGUF Q4_K_M | Fine-tune islamico, sin benchmarks |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | Safetensors, GGUF | Base declarada por el autor; benchmarks publicados por Meta |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | Safetensors, GGUF | Alternativa pequena con licencia permisiva y benchmarks publicados |
| Gemma 2 2B Instruct | 2B | 8K | Gemma Terms | Safetensors, GGUF | Modelo pequeno de Google con evaluacion publica |

La comparativa es limitada porque Al-Rasheed-AI no publica benchmarks ni licencia, mientras que las alternativas citadas cuentan con evaluaciones oficiales y licencias claras. Para un caso de uso islamico, ninguno de los modelos comparables esta especificamente afinado para ese dominio, pero ofrecen mayor transparencia tecnica.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de dominio islamico, por lo que el rendimiento real es desconocido.
- Licencia no especificada: no se puede determinar si el uso comercial esta permitido; esto es un bloqueo para produccion empresarial.
- Riesgo de alucinacion elevado: a pesar de las reglas anti-fabricacion en el prompt, un modelo de ~4B sin evaluacion publicada puede inventar versiculos, hadices o numeros de sura; el propio autor advierte que se debe verificar toda respuesta.
- Sesgos potenciales: el modelo esta afinado con una perspectiva islamica concreta y declara respetar las diferencias entre escuelas, pero no se documenta como se ha equilibrado el dataset ni que escuelas estan representadas.
- Limitacion de idioma: la model card y el system prompt estan en ingles; no se confirma soporte de arabe, urdu ni otros idiomas relevantes para la audiencia objetivo.
- Contexto limitado a 8192 tokens: suficiente para consultas puntuales, pero insuficiente para documentos largos o conversaciones multi-turno extensas.
- Documentacion tecnica deficiente: la model card mezcla el system prompt con la descripcion del proyecto, no detalla el dataset ni el proceso de entrenamiento, y el README aparece marcado como "down" en la propia card.
- Identidad forzada: el modelo esta instruido para no revelar que es otro modelo, lo que puede dificultar la trazabilidad y la depuracion en produccion.
- Recomendacion explicita del autor: consultar a scholars cualificados para rulings complejas; el modelo no debe usarse como autoridad religiosa.

## Enlaces

- Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Web del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
