# Bree777/Qwen3.5-4B-ARA-heresy-v2-Q4_K_M-GGUF

## Resumen

Bree777/Qwen3.5-4B-ARA-heresy-v2-Q4_K_M-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo MuXodious/Qwen3.5-4B-ARA-heresy-v2, a su vez derivado de la familia Qwen3.5-4B de Alibaba. El modelo base ha sido modificado mediante tecnicas de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para producir una variante sin censura, etiquetada como "heretic", "uncensored" y "decensored". La cuantizacion ha sido generada con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidad de procesamiento de imagenes ademas de texto, aunque la informacion disponible no detalla la arquitectura exacta ni el componente visual. Con 4.205.751.296 parametros totales y un tamano de repositorio de 2,7 GB en Q4_K_M, esta pensado para inferencia local en hardware de consumo mediante llama.cpp.

Su relevancia actual reside en la demanda de modelos pequenos, cuantizados y sin filtros de contenido para despliegue en local, fine-tuning y experimentacion con alineacion alternativa. La licencia Apache 2.0 facilita el uso comercial, si bien las modificaciones de abliteration introducen riesgos de calidad y seguridad que deben evaluarse antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, transformer presumiblemente; no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo deriva de MuXodious/Qwen3.5-4B-ARA-heresy-v2, que a su vez parte de Qwen3.5-4B; la model card del repositorio cuantizado remite a la model card original para detalles adicionales.

La innovacion tecnica destacable es el proceso de "abliteration" aplicado al modelo base, que modifica los pesos para suprimir comportamientos de rechazo, junto con la cuantizacion Q4_K_M realizada con llama.cpp mediante el espacio GGUF-my-repo de ggml.ai. El pipeline declarado image-text-to-text sugiere que el modelo base incorpora un modulo de vision, aunque no se especifican detalles del codificador visual ni de los datos multimodales empleados.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque no se detalla el alcance de la capacidad visual.
- Comportamiento sin censura o "decensored" derivado de la abliteration, orientado a respuestas sin filtros de rechazo.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, modo razonamiento ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Inferencia local en equipos de consumo: el archivo GGUF Q4_K_M de 2,7 GB puede ejecutarse con llama.cpp en portatiles y sobremesas con GPU de gama media, permitiendo experimentacion sin conexion.
- Prototipado de asistentes conversacionales sin restricciones: util para investigacion sobre alineacion, jailbreaks y comportamiento de modelos abliterated en entornos controlados.
- Evaluacion de cuantizacion: sirve como referencia para medir la degradacion de calidad entre el modelo base en safetensors y su version Q4_K_M.
- Despliegue en servidor ligero: mediante `llama-server` con contexto configurable (el ejemplo de la model card usa `-c 2048`), adecuado para demos internas y pruebas de integracion.
- Analisis multimodal exploratorio: al declarar pipeline image-text-to-text, puede emplearse para probar tareas basicas de descripcion de imagenes, siempre que la cuantizacion conserve el componente visual (no confirmado).
- Investigacion sobre seguridad y sesgos: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas en comparacion con Qwen3.5-4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7-3,5 GB para el archivo Q4_K_M, mas overhead de contexto KV; con contexto de 2048 tokens el consumo total suele situarse en torno a 3,5-4,5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070); en gama profesional, A100 o H100 funcionan pero son sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: si, en RTX 3060 6 GB o superiores; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (CLI y servidor, segun la model card), Ollama (compatible con GGUF), y potencialmente otros runners GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bree777/Qwen3.5-4B-ARA-heresy-v2-Q4_K_M-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF Q4_K_M | Variante abliterated cuantizada |
| MuXodious/Qwen3.5-4B-ARA-heresy-v2 | no disponible | no disponible | no disponible | safetensors | Modelo base sin cuantizar del que deriva |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Apache 2.0 (segun license_link) | safetensors | Modelo original de Alibaba, con alineacion estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas incoherentes o inapropiadas.
- Riesgo elevado de alucinacion y de contenido no filtrado; no es adecuado para aplicaciones orientadas a usuarios finales sin moderacion adicional.
- No se documentan idiomas soportados ni longitud de contexto; el ejemplo de la model card usa 2048 tokens, lo que sugiere un contexto modesto en la practica.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en safetensors.
- Aunque la licencia es Apache 2.0, el modelo base original y sus derivados pueden tener condiciones adicionales; conviene revisar la licencia de Qwen3.5-4B enlazada en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.
- No se confirma que la capacidad de vision del pipeline image-text-to-text se conserve tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bree777/Qwen3.5-4B-ARA-heresy-v2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-ARA-heresy-v2
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
