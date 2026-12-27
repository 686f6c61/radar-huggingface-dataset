# HuggingfaceHT/meddroid-v9-anti-anchor

## Resumen
MedDroid-v9 Anti-Anchor es una variante afinada mediante LoRA de rango 32 sobre MedGemma 4B instruction-tuned (familia MedDroid-v9), desarrollada por el usuario HuggingfaceHT y distribuita como un unico fichero GGUF con cuantizacion Q4_K_M. Su proposito declarado es servir como soporte offline de segunda opinion para casos diagnosticos complejos en el contexto del hackathon Kaggle MedDroid-v9, ejecutandose con llama.cpp.

El modelo no es un dispositivo medico validado ni sustituye la atencion profesional: la model card lo restringe explicitamente a uso por clinicos cualificados con revision humana. Su relevancia reciente radica en que se ha optimizado la validez de formato JSON mediante una mezcla de datos anti-anclaje, pasando de 3/20 a 20/20 respuestas JSON validas respecto a la referencia publicada, aunque la precision diagnostica top-1 se mantiene en 8/20.

No se dispone de informacion sobre arquitectura interna, numero exacto de parametros del fichero cuantizado ni idiomas soportados mas alla de lo indicado por el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de MedGemma 4B instruction-tuned) |
| Parametros totales | No disponible (base de 4B segun el nombre del modelo upstream) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | other (sujeta a terminos de MedGemma/Health AI Developer Foundations y licencias upstream) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion disponible indica que se parte de MedGemma 4B instruction-tuned, integrado en la familia MedDroid-v9, y se aplica un ajuste fino parametro-eficiente con LoRA de rango 32. La mezcla de datos empleada se describe como "anti-anchoring", orientada a reducir el anclaje en hipotesis iniciales y mejorar la validez de esquema en las respuestas.

Tras el afinado, el modelo se convierte a un GGUF Q4_K_M reproducible en llama.cpp. La model card menciona que se emplearon datos publicos y contribuciones del hackathon, sin etiquetas ocultas ni respuestas diagnosticas humanas en el test. No se detallan numero de tokens, composicion del dataset ni fases de RLHF/DPO adicionales.

## Capacidades
- Generacion de texto conversacional orientada a casos clinicos y diagnostico diferencial como apoyo a decision.
- Generacion de salida estructurada en JSON conforme al esquema del harness MedDroid-v9 (20/20 validas en la evaluacion abierta reportada).
- Razonamiento diagnostico top-1 y top-3 (8/20 y 9/20 respectivamente en los 20 casos abiertos).
- Ejecucion offline con llama.cpp sobre CPU o GPU.
- No se reportan capacidades documentadas de tool calling, agentes, vision ni modo "thinking".
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Segunda opinion clinica offline: el modelo puede ejecutarse en equipos sin conexion con llama.cpp para ofrecer hipotesis diagnosticas iniciales sobre casos complejos, siempre con revision humana y sin uso autonomo.
- Generacion de hipotesis diferenciales en sesiones de formacion: investigadores y estudiantes pueden usar el modelo para obtener un borrador razonado de diagnosticos candidatos que luego contrastan con literatura y guias clinicas.
- Pruebas de reproducibilidad del hackathon: el fichero GGUF incluye un sha256 explicito que permite verificar que se esta ejecutando exactamente el artefacto reportado en la evaluacion.
- Integracion en pipelines JSON: al producir salidas validas contra esquema en 20/20 casos, encaja en scripts que consumen respuestas estructuradas en lugar de texto libre.
- Comparacion de estrategias anti-anclaje: util como baseline para evaluar si la mezcla anti-anchoring mejora la diversidad de hipotesis frente al modelo de referencia.
- Prototipos de investigacion sobre cuantizacion: el fichero Q4_K_M permite estudiar el impacto de la cuantizacion en la validez de formato y en la precision top-1/top-3 respecto al modelo de precision mayor.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del harness oficial con los ajustes de generacion del hackathon sobre 20 casos abiertos:

| Candidato | JSON/esquema validos | Top-1 | Top-3 |
|---|---:|---:|---:|
| Referencia publicada MedDroid-v9 | 3/20 | 8/20 | 10/20 |
| Este fichero r32 Q4_K_M | 20/20 | 8/20 | 9/20 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- Se desconoce el numero exacto de parametros del fichero cuantizado; el tamano del repositorio es 5,0 GB, lo que orienta sobre el espacio en disco necesario para el GGUF Q4_K_M.
- No se han publicado requisitos de VRAM en la informacion disponible. Como referencia general para modelos del orden de los 4B en Q4_K_M, suelen ser del orden de 3 a 5 GB, pero no esta confirmado en esta ficha.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo (serie RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: llama.cpp (soporte declarado mediante el tag llama.cpp y la etiqueta endpoints_compatible). No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar con precision con modelos equivalentes publicados. Se puede contrastar unicamente con la referencia MedDroid-v9 publicada:

| Criterio | MedDroid-v9 referencia | MedDroid-v9 Anti-Anchor (r32 Q4_K_M) |
|---|---|---|
| Validez JSON | 3/20 | 20/20 |
| Top-1 | 8/20 | 8/20 |
| Top-3 | 10/20 | 9/20 |
| Formato | No disponible | GGUF Q4_K_M |
| Licencia | No disponible | other (sujeta a MedGemma/HADF) |

Otras alternativas de tamano comparable (por ejemplo, variantes cuantizadas de MedGemma 4B) no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias
- Uso restringido: soporte a decision clinica por profesionales; no es dispositivo medico validado ni sustituye atencion profesional.
- Prohibido su uso para diagnostico autonomo, triaje de emergencias o uso directo por pacientes.
- Riesgo de alucinacion, omision de posibilidades diagnosticas y recomendaciones inseguras; la model card advierte explicitamente de no desplegarlo clinicamente.
- Top-1 de 8/20 en los casos abiertos: la precision diagnostica no supera a la referencia; la mejora se concentra en la validez de formato.
- Licencia "other" sujeta a los terminos de MedGemma/Health AI Developer Foundations y a las licencias de los datasets y modelos upstream; no redistribuir sin cumplir esas condiciones.
- No se documentan idiomas soportados ni adecuacion para castellano.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento fuera del esquema MedDroid-v9.
- El fichero debe verificarse contra el sha256 publicado antes de usarse en evaluaciones o comparativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HuggingfaceHT/meddroid-v9-anti-anchor
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it
- Repositorio de llama.cpp (motor de ejecucion): https://github.com/ggerganov/llama.cpp
- Hackathon MedDroid-v9 en Kaggle (referencia): no disponible en la informacion proporcionada.
