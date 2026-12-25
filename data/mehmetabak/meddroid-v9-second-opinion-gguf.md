# mehmetabak/meddroid-v9-second-opinion-gguf

## Resumen

meddroid-v9-second-opinion-gguf es una cuantizacion GGUF en formato Q4_K_M de MedDroid-v9, un ajuste fino de google/medgemma-4b-it (familia MedGemma de Google, 4B parametros) orientado a razonamiento clinico y "segundas opiniones" medicas. Lo publica el usuario mehmetabak en Hugging Face como derivado del modelo de CryptoGod97/meddroid-v9, desarrollado para el hackathon MedDroid-v9.

El modelo conserva unicamente las capas de lenguaje de MedGemma-4B-it (el tower de vision queda congelado) y se ha exportado a GGUF Q4_K_M para inferencia offline en hardware modesto. El repositorio ocupa 2,5 GB y los metadatos del Hub indican 3.880.263.168 parametros en los pesos completos.

Su relevancia radica en que permite ejecutar un modelo medico de ~4B en local con llama.cpp u Ollama, algo util para prototipos de soporte a la decision clinica. No obstante, esta explicitamente marcado como herramienta de apoyo para clinicos cualificados: no es un dispositivo medico ni emite diagnosticos, la licencia es restrictiva (HAI-DEF de Google mas condiciones propias de MedDroid) y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de MedGemma-4B-it, solo capas de lenguaje; tower de vision congelado) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | other / health-ai-developer-foundations (terminos HAI-DEF de Google + condiciones de MedDroid; uso comercial con permiso) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un derivado de MedGemma-4B-it, la variante de 4B parametros de la familia MedGemma de Google, construida sobre una arquitectura transformer decoder-only. Segun la model card, el ajuste fino de MedDroid-v9 se aplico solo sobre las capas de lenguaje, manteniendo congelado el tower de vision del modelo original. La exportacion a GGUF Q4_K_M reduce el peso a 2,5 GB en el repositorio, lo que facilita su ejecucion offline.

El entrenamiento de MedDroid-v9 utilizo unicamente el split de entrenamiento de MedCaseReasoning (Zou Lab / Stanford, licencia MIT); segun el autor, no se emplearon val.parquet ni test.parquet. No se detallan en la informacion disponible el numero de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. La model card tampoco describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles orientada a razonamiento clinico y segundas opiniones medicas.
- Razonamiento sobre casos clinicos derivado del entrenamiento con MedCaseReasoning.
- Formato conversacional (etiqueta conversational en el Hub y endpoints_compatible).
- Capacidad multimodal: no disponible en esta exportacion, ya que el tower de vision del modelo base queda congelado y la cuantizacion es solo de texto.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Apoyo a la decision clinica para profesionales: un medico puede plantear un caso en ingles al modelo local para obtener una segunda opinion estructurada sobre el razonamiento diferencial, con la advertencia de que no sustituye el juicio clinico.
- Formacion medica y simulacion de casos: el modelo sirve para generar discusiones razonadas sobre casos de MedCaseReasoning en entornos docentes, ejecutandose offline en un portatil con GPU de consumo.
- Prototipos de investigacion en razonamiento medico: permite experimentar con modelos de ~4B cuantizados sin depender de APIs externas, util en entornos con restricciones de privacidad de datos.
- Evaluacion de pipelines GGUF: como ejemplo de exportacion Q4_K_M de un modelo medico, se puede usar para medir latencia y calidad en llama.cpp u Ollama antes de escalar a variantes mayores.
- Sistemas de triaje documental en ingles: el modelo puede resumir y estructurar notas clinicas en texto, siempre con revision humana obligatoria.
- Benchmarking de cuantizacion: comparar la calidad de Q4_K_M frente a los pesos originales de MedGemma-4B-it en tareas de razonamiento clinico para medir la perdida por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion Q4_K_M (tamano del repo: 2,5 GB), mas overhead de contexto.
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en modelos como RTX 3050 8GB, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-second-opinion-gguf | 3,88B | no disponible | HAI-DEF + condiciones MedDroid | GGUF en Hugging Face |
| google/medgemma-4b-it | ~4B | no disponible | HAI-DEF | Hugging Face |
| CryptoGod97/meddroid-v9 | ~4B | no disponible | no disponible | Hugging Face (pesos base) |
| MedGemma-27B-text | ~27B | no disponible | HAI-DEF | Hugging Face |

La comparativa se limita a derivados de la misma familia MedGemma; no se dispone de datos de rendimiento para comparar benchmarks.

## Limitaciones y advertencias

- No es un dispositivo medico ni emite diagnosticos: la model card lo restringe a apoyo a la decision de clinicos cualificados.
- Riesgo de alucinacion en contenido clinico: cualquier salida debe verificarse por un profesional.
- Solo ingles: no soporta castellano ni otros idiomas.
- Licencia restrictiva: los terminos HAI-DEF de Google aplican a todos los derivados de MedGemma; las adiciones de MedDroid-v9 son libres solo para investigacion y uso no comercial, y el uso comercial requiere permiso de MedDroid (support@medicalandroid.com).
- Vision no operativa: el tower de vision esta congelado y la exportacion GGUF es solo de texto.
- Cuantizacion Q4_K_M: puede degradar la precision en tareas de razonamiento frente a los pesos originales.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni resultados publicados.
- Longitud de contexto y rendimiento no documentados: no se puede planificar produccion sin medirlos.

## Enlaces

- Hugging Face: https://huggingface.co/mehmetabak/meddroid-v9-second-opinion-gguf
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Hackathon MedDroid-v9: https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Modelo base (MedDroid-v9): https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base original (MedGemma-4B-it): https://huggingface.co/google/medgemma-4b-it
