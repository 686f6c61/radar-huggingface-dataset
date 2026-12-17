# mradermacher/ThoxQwen3-0.6B-GGUF

## Resumen

ThoxQwen3-0.6B-GGUF es la version cuantizada en formato GGUF del modelo ThoxQwen3-0.6B, desarrollado por Thox-ai y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 596 millones de parametros (~0,6B) afinado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5, orientado a despliegue en dispositivo (on-device), entornos edge y uso local-first. El modelo base pertenece a la familia Qwen3, lo que le aporta una arquitectura transformer moderna y soporte nativo para conversacion.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas listas para usar en llama.cpp, Ollama y otros runtimes compatibles con GGUF, con tamanos que van desde 0,4 GB (Q2_K) hasta 1,3 GB (f16). Esto permite ejecutar el modelo en hardware muy modesto, incluyendo portatiles sin GPU dedicada, Raspberry Pi o moviles, manteniendo un perfil de licencia permisivo (Apache 2.0).

El modelo esta especializado en ingles (unico idioma declarado en la model card) y se presenta como un fine-tune conversacional con etiquetas orientadas a ecosistemas propietarios de Thox (thoxos, meshstack, thoxclip), lo que sugiere un enfoque hacia agentes locales y flujos de trabajo en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo es un transformer de ~0,6B de parametros derivado de la familia Qwen3, afinado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales; estos datos figuran como no disponibles.

Las etiquetas del repositorio indican un enfoque hacia despliegue local-first y on-device, con menciones a componentes propietarios del ecosistema Thox (thoxos, meshstack, thoxclip). No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion disponible. La cuantizacion la realiza mradermacher con su pipeline estandar (quantize_version 2), generando cuantizaciones estaticas K-quants e IQ-quants; existe tambien una variante con imatrix en mradermacher/ThoxQwen3-0.6B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Fine-tune especifico mediante SFT, orientado a tareas de asistente local.
- Compatible con endpoints y runtimes GGUF (llama.cpp, Ollama, etc.).
- Capacidades de razonamiento, codigo o matematicas: no documentadas de forma especifica en la informacion disponible; hereda las del modelo base Qwen3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o vision: no disponible.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio: con cuantizaciones Q4_K_M (~0,5 GB) el modelo puede integrarse en apps locales tipo Electron o Tauri para ofrecer un chat sin conexion, con consumo de RAM minimo.
- Chatbot on-device para dispositivos edge: su tamano permite ejecutarlo en Raspberry Pi 4/5, moviles Android via llama.cpp o mini-PCs, gestionando conversaciones en ingles sin depender de la nube.
- Prototipado rapido de pipelines conversacionales: al cargar en segundos y ocupar poca memoria, es util para iterar sobre prompts y evaluar flujos antes de escalar a modelos mayores.
- Filtrado y clasificacion de texto en local: puede usarse como clasificador de intenciones o categorizador de mensajes en aplicaciones con requisitos de privacidad, donde enviar datos a la nube no es viable.
- Generacion de respuestas en asistentes de soporte de bajo coste: para consultas simples en ingles, un modelo de 0,6B reduce costes de inferencia frente a alternativas de mayor tamano.
- Educacion y experimentacion con LLMs: ideal para aprender a desplegar modelos GGUF con Ollama o llama.cpp en equipos sin GPU, dado su reducido tamano y licencia permisiva.
- Componente de sistemas multi-agente locales: las etiquetas (thoxos, meshstack) sugieren su uso como nodo ligero dentro de arquitecturas de agentes distribuidos en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun cuantizacion): ~0,4 GB para Q2_K y Q3_K_S; ~0,5 GB para Q4_K_M e IQ4_XS; ~0,6 GB para Q6_K; ~0,7 GB para Q8_0; ~1,3 GB para f16. A esto hay que sumar el overhead del contexto KV cache, tipicamente unos cientos de MB adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6GB, RTX 3060, RTX 4090) puede ejecutarlo con holgura; tambien funciona en CPU pura con buen throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=2 GB de VRAM; incluso en iGPU y CPUs modernas.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama presente), servidores compatibles con GGUF; el modelo base en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~0,6B), en CPU moderna se esperan decenas de tokens por segundo, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxQwen3-0.6B-GGUF | ~0,6B | no disponible | Apache 2.0 | GGUF | Fine-tune SFT de Qwen3, solo ingles, orientado a edge |
| Qwen3-0.6B | ~0,6B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors/GGUF | Modelo base original; multilingue |
| Llama 3.2 1B | ~1,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | GGUF/safetensors | Mayor tamano, multilingue, licencia con restricciones |
| Gemma 3 1B | ~1B | no disponible en esta ficha | Gemma Terms of Use | GGUF/safetensors | Alternativa de Google para edge, con terminos propietarios |

La comparativa se basa en datos publicos de cada familia; los detalles de contexto y rendimiento de los modelos alternativos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3 y entrenarse solo en ingles, puede heredar sesgos del modelo base y del dataset SFT.
- Riesgo de alucinacion: elevado por su tamano reducido (0,6B); no es adecuado para tareas que exijan alta precision factual sin verificacion.
- Limitaciones de contexto o idioma: solo soporta ingles segun la model card; la longitud de contexto no esta documentada, por lo que debe validarse empiricamente antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base Qwen3 y del dataset SFT.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad (la propia model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para uso real. No hay benchmarks publicados que respalden el rendimiento, y el modelo no declara soporte de tool calling ni agentes, por lo que no debe asumirse sin pruebas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/ThoxQwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/ThoxQwen3-0.6B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#ThoxQwen3-0.6B-GGUF
- Dataset SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
