# AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro

## Resumen

JINXAI NC5-UE-Pro es una build cuantizada del modelo de generacion de video Wan2.2-TI2V-5B de Wan-AI, publicada por el usuario AEUPH. Se trata de un fine-tune del modelo base orientado a text-to-video e image-to-video (TI2V), con un esquema de compresion propietario denominado NC5-UE-Pro que combina capas lineales del bloque DiT (Diffusion Transformer) en FP16 "super-edges" sin recortar con un bulk empaquetado en 4 bits sin outliers.

La relevancia principal es la reduccion de tamano: el autor reporta una compresion de 18,63 GB a 3,0 GB (factor 6,22x) sobre 300 capas Linear del DiT, con una similitud coseno media de 0,995526 y una retencion de super-pesos atipicos del 0,99999. El repositorio ocupa 3,2 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de la licencia del modelo base.

El modelo esta pensado para despliegue en entornos con VRAM limitada, con un canal remoto prioritario via MCP y un espacio de estudio en Hugging Face Spaces. No hay informacion publicada sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) sobre Wan2.2-TI2V-5B, con cuantizacion NC5-UE-Pro (FP16 super-edges sin recortar + bulk empaquetado en 4 bits) |
| Parametros totales | 5B (segun el nombre del modelo base Wan2.2-TI2V-5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NC5-UE-Pro (2% FP16 super-edges sin recortar + 4-bit bulk sin outliers); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo ocupa 3,2 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Wan2.2-TI2V-5B, un modelo de generacion de video con arquitectura Diffusion Transformer (DiT) capaz de text-to-video e image-to-video. Sobre ese base, AEUPH aplica un esquema de compresion propio llamado NC5-UE-Pro: mantiene un 2% de capas lineales en FP16 como "super-edges" sin recortar (unclamped), preservando los pesos atipicos que mas afectan a la calidad, y empaqueta el resto del bulk en 4 bits sin outliers. La transformacion se aplica a 300 capas Linear del DiT.

El autor reporta metricas de fidelidad de la cuantizacion: similitud coseno media de 0,995526 y retencion de super-pesos atipicos de 0,99999 (100% sin recortar). No se detallan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el modelo es un fine-tune del base y no se especifica el proceso de ajuste.

## Capacidades

- Generacion de video a partir de texto (text-to-video) e imagen (image-to-video), heredadas de Wan2.2-TI2V-5B.
- Compresion de pesos con retencion casi total de los pesos atipicos (0,99999), orientada a mantener calidad tras cuantizar.
- Despliegue con offload de usuario y prioridad de canal remoto (User-Offload / Edge-Remote Priority).
- Integracion con MCP mediante un canal remoto prioritario.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues especificas.
- No se documentan modos especiales como thinking mode, vision o audio mas alla de la generacion de video del modelo base.

## Casos de uso

- Generacion de video en entornos con VRAM limitada: la compresion a 3,0 GB permite ejecutar un modelo de video de 5B en GPUs consumer donde el base de 18,63 GB no cabria, manteniendo una similitud coseno de 0,995526 respecto al original.
- Prototipado de pipelines text-to-video: util para iterar rapidamente sobre prompts y configuraciones antes de pasar a produccion con el modelo sin cuantizar.
- Image-to-video para animacion de assets: a partir de una imagen fija se pueden generar clips animados, aprovechando la capacidad TI2V del base Wan2.2.
- Despliegue en edge o entornos remotos: el esquema User-Offload / Edge-Remote Priority y el canal MCP permiten descargar parte del computo a un nodo remoto cuando el hardware local es insuficiente.
- Integracion en agentes via MCP: el modelo expone un canal MCP prioritario, lo que facilita conectarlo a flujos de agentes que orquestan generacion de video bajo demanda.
- Experimentacion con tecnicas de cuantizacion: el modelo sirve como referencia reproducible para evaluar el impacto de NC5-UE-Pro frente a otras cuantizaciones (4-bit, 8-bit) sobre un DiT de 5B.
- Uso en Spaces de demostracion: el autor publica un Space (jinxai-nc5-ue-pro-agent-studio) que permite probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Reduccion de tamano (300 capas DiT) | 18,63 GB -> 3,0 GB (6,22x) |
| Similitud coseno media | 0,995526 |
| Retencion de super-pesos atipicos | 0,99999 (100% sin recortar) |

No hay datos de MMLU, HumanEval, GSM8K ni metricas de calidad de video (FVD, CLIP score, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3,2 GB, por lo que el peso en memoria es sensiblemente menor que el base de 18,63 GB.
- GPU recomendadas: no disponible; por el tamano comprimido (3,0 GB en 300 capas DiT) es plausible su ejecucion en GPUs consumer, pero no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado explicitamente; el esquema User-Offload sugiere que puede requerir apoyo remoto en configuraciones limitadas.
- Opciones de despliegue: no se detallan frameworks (vLLM, llama.cpp, Ollama, TGI); se menciona un canal MCP remoto (https://mcp.dubwarz.live/MCP) y un Space de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro | 5B (DiT) | no disponible | Apache 2.0 | Build cuantizada NC5-UE-Pro, 3,0 GB, similitud coseno 0,995526 |
| Wan-AI/Wan2.2-TI2V-5B | 5B (DiT) | no disponible | no disponible en esta ficha | Modelo base sin cuantizar, 18,63 GB |
| Otras builds 4-bit de Wan2.2-TI2V-5B | 5B (DiT) | no disponible | depende del autor | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la build.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de generacion de video, el riesgo se traslada a artefactos visuales y contenido no fiel al prompt.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Wan-AI/Wan2.2-TI2V-5B, cuya licencia no se detalla en esta ficha.
- Caveats para produccion: la cuantizacion NC5-UE-Pro es un esquema propietario del autor; la similitud coseno de 0,995526 es una metrica de pesos, no de calidad de video generado, por lo que no garantiza paridad perceptual con el modelo base. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. No se especifica el formato de pesos ni el pipeline, lo que complica la integracion automatica.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Canal MCP prioritario: https://mcp.dubwarz.live/MCP
- Universal AI Studio: https://dubwarz.live/ai/
- Space de demostracion: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
