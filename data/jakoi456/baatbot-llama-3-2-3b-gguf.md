# Jakoi456/baatbot-llama-3.2-3b-gguf

## Resumen

baatbot-llama-3.2-3b-gguf es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario Jakoi456 en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la base de 3.212.749.888 parametros de Llama 3.2 3B y ha sido entrenado y convertido con la herramienta Unsloth, que acelera el proceso de fine-tuning y la exportacion a cuantizaciones GGUF.

El repositorio solo distribuye una unica cuantizacion, Q4_K_M, con un tamano total de aproximadamente 2,0 GB, lo que lo hace apto para equipos de consumo con poca VRAM. El autor no proporciona informacion sobre el dataset de entrenamiento, los objetivos del ajuste ni los idiomas soportados, por lo que se trata de un modelo de proposito conversacional cuyo comportamiento especifico no esta documentado.

La relevancia de esta ficha es limitada: se trata de una publicacion sin descargas ni interacciones, sin licencia declarada y sin benchmarks. Resulta util como ejemplo de pipeline Unsloth -> GGUF y como base para experimentar con Llama 3.2 3B cuantizado, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3.2 soporta 128K, no confirmado en este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors solo como referencia de parametros) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste fino se realizo con Unsloth, que aplica tecnicas de entrenamiento optimizado en memoria (kernel fusionado, sin necesidad de FlashAttention externo en muchos casos) y permite exportar directamente a GGUF. El autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no detalla el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Como innovacion tecnica destacable, la model card menciona que se ajusto el comportamiento del token BOS para compatibilidad con GGUF. No se documentan otras innovaciones como decodificacion especulativa o atencion lineal. El ajuste parece orientado a conversacion, segun el tag `conversational`, pero no hay mas informacion sobre el corpus utilizado.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 3B parametros.
- Generacion de codigo y matematicas a nivel basico, sin garantias de calidad.
- Soporte de tool calling / function calling: no confirmado en este ajuste; la base Llama 3.2 lo soporta, pero el fine-tuning puede haberlo alterado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la base Llama 3.2 cubre varios idiomas, pero no se confirma en este ajuste.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el autor menciona un comando para modelos multimodales, pero no indica que este modelo lo sea.

## Casos de uso

- Prototipado rapido de chatbots locales: al estar en GGUF Q4_K_M y ocupar unos 2 GB, se puede ejecutar con llama.cpp u Ollama en un portatil con 8 GB de RAM y probar flujos conversacionales sin infraestructura cloud.
- Asistente personal offline: el modelo cabe en una GPU de consumo (por ejemplo, RTX 3060 de 12 GB) y permite respuestas conversacionales sin conexion, util para entornos con requisitos de privacidad.
- Generacion de texto asistida en editores: integracion via API compatible con OpenAI (tag `endpoints_compatible`) para autocompletar parrafos o resumir notas breves.
- Educacion y experimentacion: sirve como base para comparar el efecto de distintos fine-tunings sobre Llama 3.2 3B, ya que el pipeline Unsloth esta documentado y es reproducible.
- Pruebas de integracion con Ollama: el repositorio incluye un Modelfile, lo que facilita desplegar el modelo con `ollama run` para validar pipelines de agentes sencillos.
- Evaluacion de cuantizacion: al ser un unico archivo Q4_K_M, es util para medir la perdida de calidad frente al modelo base en tareas de conversacion y generar datos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M (pesos ~2 GB mas cache KV y overhead de llama.cpp).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100 o H100; cualquier GPU con al menos 4 GB de VRAM libre puede ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (Modelfile incluido), y servidores compatibles con la API de OpenAI gracias al tag `endpoints_compatible`. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se recomiendan sin conversion.
- Latencia y throughput estimados: no disponibles; en una RTX 3060 se puede esperar decenas de tokens por segundo con Q4_K_M, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| baatbot-llama-3.2-3b-gguf | 3,2B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face |
| Llama 3.2 3B Instruct (Meta) | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Phi-3.5-mini Instruct | 3,8B | 128K | MIT | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para este ajuste. Frente a la base Llama 3.2 3B, este modelo anade un fine-tuning no documentado y una unica cuantizacion; frente a Qwen2.5 3B y Phi-3.5-mini, la diferencia principal es la licencia (no declarada aqui) y la ausencia de datos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar la base Llama 3.2, es probable que arrastre sesgos similares, pero no hay evaluacion.
- Riesgo de alucinacion: alto en un modelo de 3B parametros, especialmente en tareas de conocimiento factual y matematicas.
- Limitaciones de contexto o idioma: no se confirma la ventana de contexto efectiva tras el fine-tuning; los idiomas soportados no estan declarados.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, lo que impide asumir uso comercial sin consultar al autor o a la licencia de Llama 3.2.
- Caveats para produccion: sin benchmarks, sin dataset documentado y sin historial de descargas; no se recomienda su uso en produccion sin una evaluacion propia. La unica cuantizacion disponible (Q4_K_M) limita la precision si se necesita mayor calidad. El ajuste del token BOS puede afectar a la integracion con herramientas que no usen `--jinja`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakoi456/baatbot-llama-3.2-3b-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
