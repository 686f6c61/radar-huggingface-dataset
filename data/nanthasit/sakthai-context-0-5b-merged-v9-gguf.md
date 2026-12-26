# Nanthasit/sakthai-context-0.5b-merged-v9-GGUF

## Resumen
SakThai Context 0.5B merged v9 (GGUF) es la distribucion en formato GGUF del modelo Nanthasit/sakthai-context-0.5b-merged-v9, un modelo de 0,5 mil millones de parametros orientado a tool calling y function calling. Lo desarrolla Nanthasit (proyecto "House of Sak") y se construye fusionando un adaptador QLoRA de la serie v9 sobre Qwen2.5-0.5B-Instruct, usando el dataset Nanthasit/sakthai-cycle-suite-v1.

Su relevancia radica en la combinacion de tamano minimo y orientacion a agentes: incluye soporte de tool calling y function calling en un modelo que cabe en CPU y dispositivos de borde (edge). Esta variante GGUF anade cuantizaciones Q4_K_M y Q8_0 listas para llama.cpp y Ollama, lo que facilita desplegar agentes ligeros sin GPU. La longitud de contexto recomendada por los ejemplos de uso es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de Qwen2.5-0.5B-Instruct (no disponible detalle adicional en la informacion proporcionada) |
| Parametros totales | 0,5B (0,5 mil millones; cifra del identificador del modelo, recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de llama.cpp y llama-cpp-python) |
| Tipos de cuantizacion | Q4_K_M (0,40 GB) y Q8_0 (0,53 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos completos safetensors, tokenizer y evaluacion se alojan en el repositorio principal) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct. Sobre ella se entreno un adaptador QLoRA (`Nanthasit/sakthai-context-0.5b-tools-sft-v9`) y posteriormente se fusiono con el modelo base para producir `sakthai-context-0.5b-merged-v9`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset `sakthai-cycle-suite-v1` ni si hubo refinamiento con RLHF o DPO.

Esta distribucion GGUF no anade entrenamiento adicional: es una re-cuantizacion del checkpoint fusionado para ejecucion con llama.cpp y Ollama. El detalle completo de entrenamiento y evaluacion se remite a la model card del repositorio principal.

## Capacidades
- Generacion de texto conversacional en ingles.
- Tool calling y function calling, segun las etiquetas de la model card.
- Orientacion a agentes y razonamiento multi-paso (etiqueta "agent").
- Ejecucion en CPU y dispositivos de borde gracias a las cuantizaciones ligeras.
- Integracion con llama.cpp (llama serve / llama-server) y Ollama.
- Consumo desde Python via llama-cpp-python con API de chat.
- Soporte de `--jinja` en llama-server para plantillas de chat.
- Vision, audio y capacidades matematicas avanzadas: no disponible en la informacion proporcionada.

## Casos de uso
- Agentes ligeros en dispositivos de borde: el modelo ocupa apenas 0,40 GB en Q4_K_M, por lo que puede ejecutarse en Raspberry Pi, portatiles sin GPU o contenedores pequenos para automatizar tareas con tool calling.
- Asistentes de automatizacion homelab: integrado via Ollama, puede interpretar peticiones del usuario y llamar a funciones locales (control de servicios, consultas a APIs internas) con 4096 tokens de contexto.
- Enrutamiento de llamadas a funciones en pipelines: un modelo de 0,5B puede actuar como clasificador previo que decide que herramienta invocar antes de delegar en un modelo mayor, reduciendo coste y latencia.
- Prototipado rapido de agentes: los ejemplos oficiales de llama-cpp-python permiten validar flujos de tool calling en minutos sin infraestructura GPU.
- Educacion y demostraciones de function calling: el modelo cabe en portatiles modestos, lo que lo hace util para talleres y pruebas reproducibles de agentes.
- Servicios de texto en CPU para entornos sin GPU: llama-server con `-c 4096` permite montar un endpoint compatible con la API de chat para aplicaciones ligeras de generacion de texto en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del repositorio principal para datos de evaluacion.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,4 GB para Q4_K_M y 0,53 GB para Q8_0 (tamano de los ficheros), mas la memoria correspondiente al contexto de 4096 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un modelo de 0,5B, cualquier GPU con unos pocos GB de memoria libre es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer por el tamano de las cuantizaciones.
- Opciones de despliegue: llama.cpp (llama serve / llama-server), Ollama (`hf.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF:Q4_K_M` o `:Q8_0`), llama-cpp-python; vLLM y TGI no aparecen en la informacion disponible para esta variante GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SakThai Context 0.5B merged v9 GGUF | 0,5B | 4096 (ejemplos de uso) | Apache 2.0 | GGUF | Tool calling, ejecucion en CPU/edge |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | no disponible en la informacion proporcionada | Apache 2.0 | safetensors/GGUF (no disponible aqui) | Base sin fine-tuning especifico de tool calling |
| Otras alternativas de 0,5B con function calling | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 0,5B; el autor no publica tasas de alucinacion ni evaluaciones.
- Idioma: solo ingles (en); no hay soporte declarado de castellano ni de otros idiomas.
- Contexto limitado: los ejemplos usan 4096 tokens; el maximo nativo del modelo no esta documentado en la informacion disponible.
- Licencia: Apache 2.0, la misma que el modelo base Qwen2.5; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Repositorio recien creado (0 descargas, 0 likes en la informacion proporcionada): no hay evidencia de uso en produccion.
- El recuento de parametros del identificador no ha sido verificado; no se deben inferir tamano de pesos ni VRAM a partir de el mas alla de los tamanos de fichero indicados.
- Es una variante de cuantizacion: para pesos completos, tokenizer y evaluacion hay que acudir al repositorio principal.

## Enlaces
- Hugging Face (esta variante GGUF): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF
- Repositorio principal: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Modelo SFT previo a la fusion: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Dataset: Nanthasit/sakthai-cycle-suite-v1 (referenciado en la model card; sin URL explicita en la informacion proporcionada)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF/resolve/main/sakthai-0.5b-v9-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9-GGUF/resolve/main/sakthai-0.5b-v9-Q8_0.gguf
