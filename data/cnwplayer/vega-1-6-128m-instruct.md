# CNWPlayer/Vega-1.6-128M-Instruct

## Resumen

Vega-1.6-128M-Instruct es un modelo de lenguaje de pequeno tamano (SLM) de 128,4 millones de parametros desarrollado por CNWPlayer. Se trata de la version afinada para instrucciones del modelo base Vega-1.6-128M-Base, entrenada especificamente sobre el dataset smol-smoltalk (327.800.271 tokens) para mejorar la capacidad de seguir instrucciones. Es un modelo experimental, de tipo transformer decoder-only con arquitectura Llama, disenado para tareas de generacion de texto en ingles.

El modelo emplea una arquitectura compacta con 16 capas, tamano oculto de 768, 12 cabezas de atencion (6 cabezas KV, lo que indica GQA) y una ventana de contexto de 2.048 tokens. Con solo 128 millones de parametros, esta pensado para entornos con recursos muy limitados, prototipado rapido y experimentacion con tecnicas de entrenamiento de SLMs.

Su relevancia radica en ser un ejemplo de modelo ultraligero con licencia MIT, lo que permite uso comercial sin restricciones. No obstante, al tratarse de un modelo experimental de muy pequeno tamano, sus capacidades son limitadas y su calidad dista de la de modelos de mayor escala. Las descargas (30) y likes (0) indican una adopcion muy baja en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), con GQA (12 cabezas de atencion, 6 KV heads) |
| Parametros totales | 128.410.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16 en el ejemplo de uso) |

## Arquitectura y entrenamiento

Vega-1.6-128M-Instruct es un transformer decoder-only con arquitectura tipo Llama. Cuenta con 16 capas, tamano oculto de 768, tamano intermedio de 2.048, 12 cabezas de atencion y 6 cabezas KV (lo que implica agrupacion de consultas, GQA, para reducir el coste de la cache KV). El vocabulario es de 32.000 tokens y la longitud de contexto maxima es de 2.048 tokens.

El modelo base se entreno sobre una mezcla de datasets que incluye FineWeb, FineWeb-Edu, Cosmopedia, NPset-2-Python-Edu, OpenWebMath y smol-smoltalk. La version Instruct se afino sobre 327.800.271 tokens de smol-smoltalk, un dataset de dialogo e instrucciones. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF o DPO, ni el numero total de tokens de preentrenamiento del modelo base. El autor indica que se uso IA en la creacion del proyecto. No se documentan innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles: respuestas conversacionales y descriptivas.
- Seguimiento de instrucciones basicas (mejor que su modelo hermano Vega-1.6-128M-Chat, segun el autor).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user/assistant.
- Razonamiento elemental y respuesta a preguntas factuales simples (capitales, definiciones).
- Generacion de texto con control de temperatura y penalizacion de repeticion.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo thinking.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: por su tamano (0,3 GB en el repo) se puede cargar y ejecutar en cualquier GPU consumer o incluso en CPU, lo que permite validar flujos de inferencia antes de escalar a modelos mayores.
- Experimentacion academica con SLMs: util como baseline ligero para estudiar tecnicas de afinado (SFT) y comparar el efecto de distintos datasets de instrucciones sobre un modelo de 128M de parametros.
- Generacion de respuestas conversacionales simples en entornos con recursos minimos: chatbots de demostracion o juguetes donde el coste computacional es la restriccion principal.
- Clasificacion y etiquetado de texto ligero: tareas de extraccion o reformulacion de texto corto donde no se requiere alta precision.
- Educacion y divulgacion: ejemplo didactico de como funciona un transformer decoder-only y de como se aplica una plantilla de chat, dado su reducido tamano y licencia permisiva.
- Pruebas de integracion con Hugging Face Transformers: validacion de codigo de carga, tokenizacion y generacion en entornos de CI con presupuesto de GPU muy limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Benchmarks: None yet".

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,26 GB solo para pesos (128,4M x 2 bytes); con cache KV y overhead, menos de 1 GB. En cuantizacion de 8 bits, ~0,13 GB; en 4 bits, ~0,07 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en dispositivos de borde.
- Opciones de despliegue: Hugging Face Transformers (ejemplo oficial con `AutoModelForCausalLM` y `apply_chat_template`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI; al ser un modelo Llama-compatible, es probable que pueda convertirse a GGUF, pero no esta documentado.
- Latencia y throughput: no disponibles. Por el tamano, se espera latencia muy baja en GPU y moderada en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Vega-1.6-128M-Instruct | 128,4M | 2.048 | MIT | en | Hugging Face |
| SmolLM-135M-Instruct (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | en (multilingue parcial) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | multilingue | Hugging Face |

No se dispone de datos de benchmarks para Vega-1.6-128M-Instruct que permitan una comparacion cuantitativa con estas alternativas. SmolLM-135M-Instruct es el comparable mas directo por tamano y por compartir el dataset smol-smoltalk; Qwen2.5-0.5B-Instruct es una alternativa de mayor tamano y contexto mucho mayor. La ventaja principal de Vega es su licencia MIT, mas permisiva que Apache 2.0 en algunos contextos corporativos.

## Limitaciones y advertencias

- Modelo experimental de muy pequeno tamano: la calidad de las respuestas es limitada y los ejemplos de la model card muestran respuestas repetitivas, incoherentes y con errores factuales (por ejemplo, define Google como plataforma de SEO y creacion de contenido).
- Riesgo elevado de alucinacion: al ser un modelo de 128M de parametros, la fidelidad factual es baja.
- Contexto muy limitado (2.048 tokens): no apto para documentos largos ni conversaciones multi-turno extensas.
- Solo ingles: no hay soporte declarado de otros idiomas, incluido el castellano.
- Sesgos: no documentados por el autor; al entrenarse sobre FineWeb y Cosmopedia, puede heredar sesgos de esos corpus web.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se documentan benchmarks, evaluaciones de seguridad ni pruebas de robustez.
- Adopcion muy baja (30 descargas, 0 likes): escasa validacion por parte de la comunidad.
- El autor advierte que se uso IA en la creacion del proyecto, lo que anade incertidumbre sobre el proceso de curacion de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CNWPlayer/Vega-1.6-128M-Instruct
- Modelo base: https://huggingface.co/CNWPlayer/Vega-1.6-128M-Base
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset NPset-2-Python-Edu: https://huggingface.co/datasets/AxiomicLabs/NPset-2-Python-Edu
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
