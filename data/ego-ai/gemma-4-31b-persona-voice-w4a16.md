# ego-ai/Gemma-4-31B-Persona-Voice-W4A16

## Resumen

Gemma-4-31B-Persona-Voice-W4A16 es una cuantizacion GPTQ de 4 bits (pesos W4, activaciones BF16) del modelo ego-ai/Gemma-4-31B-Persona-Voice, un derivado afinado de google/gemma-4-31B-it orientado a conversacion de voz y agentes telefonicos. Lo publica el usuario ego-ai y esta pensado para ejecutarse en tarjetas NVIDIA de 24 GB como la RTX 4090, la RTX 3090 o la A10, un objetivo que el modelo original en BF16 no alcanza. El repositorio ocupa 19,1 GB y los pesos cuantizados pesan 17,4 GiB.

El modelo conserva la arquitectura del Gemma 4 de 31B (transformer multimodal image-text-to-text) con 31.273.088.876 parametros totales, y anade un ajuste fino de "persona" para mantener un estilo conversacional estable en llamadas de voz. Se sirve con vLLM 0.31.0 y el formato compressed-tensors, lo que permite desplegarlo como backend de chat o como motor de dialogo dentro del proyecto open-cascade del mismo autor, combinado con STT y TTS alojados externamente.

Su relevancia practica es la huella de memoria: con kv-cache en fp8 y una unica secuencia, cabe en 22,9 GiB de VRAM con 12.966 tokens de contexto, manteniendo un 93,3% de coincidencia top-1 con el modelo BF16 en 32 prompts de llamada. La licencia Apache-2.0 facilita el uso comercial, aunque el ecosistema de voces por defecto de open-cascade tiene restricciones que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) Gemma 4, cuantizado GPTQ W4A16 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.966 tokens medidos en la configuracion de referencia (22,9 GiB); maximo nativo no disponible |
| Tipos de cuantizacion | GPTQ W4A16: pesos 4 bits, grupo de tamano 128, activaciones BF16; formato compressed-tensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors para vLLM); existe build GGUF Q4_K_M separado |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 de 31B con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto. Sobre esa base, ego-ai aplico un ajuste fino de persona orientado a conversacion de voz y llamadas telefonicas, del que no se detallan en la informacion disponible el volumen de datos, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifica la innovacion de atencion ni detalles del preentrenamiento original.

La cuantizacion se realizo con llm-compressor 0.14.0.1 en esquema GPTQ W4A16: pesos de 4 bits con grupo de 128 y activaciones en BF16, empaquetados en compressed-tensors para su carga directa en vLLM. El autor reporta una fidelidad del 93,3% en coincidencia top-1 del siguiente token frente al modelo BF16, medida sobre 32 prompts de llamada y 90 posiciones, lo que indica una degradacion acotada pero no despreciable respecto al original.

## Capacidades

- Generacion de texto conversacional con un estilo de persona estable, pensado para dialogos multi-turno.
- Entrada multimodal image-text-to-text heredada de Gemma 4 (procesamiento de imagenes junto a texto).
- Orientacion especifica a voz: el modelo actua como cerebro de dialogo en pipelines de agente telefonico, con STT y TTS externos.
- Modo de razonamiento controlable mediante el parametro de plantilla `enable_thinking`; la configuracion recomendada lo desactiva para llamadas.
- Servible como modelo de chat generico mediante vLLM con el nombre `call`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Agente telefonico de atencion al cliente: el modelo gestiona conversaciones de voz en tiempo real con una ventana de 12.966 tokens, suficiente para mantener contexto de la llamada y datos del cliente, con una sola secuencia simultanea por GPU de 24 GB.
- Recepcionista virtual para reservas o triaje: se combina con STT y TTS alojados y el modelo genera respuestas con persona consistente, lo que reduce la varianza de tono entre turnos.
- Demostraciones y prototipos de voz en local: con una RTX 4090 o 3090 se puede levantar el stack open-cascade completo sin depender de APIs de terceros, usando el script `up.sh` con `GPU_MEM=0.95`.
- Chat de texto con estilismo definido: al servirse como modelo `call` en vLLM, puede usarse como backend de un chatbot con personalidad concreta en aplicaciones de soporte o compania.
- Evaluacion de cuantizacion en produccion: sirve como referencia para medir la perdida de calidad de GPTQ W4A16 frente a BF16 (93,3% top-1) en cargas conversacionales reales.
- Despliegue en hardware de gama profesional: en A10 o L4 permite servir el modelo en entornos cloud de bajo coste con kv-cache fp8, manteniendo 66,3 tok/s de decodificacion en una RTX PRO 6000 como referencia de techo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia top-1 del siguiente token vs BF16 (32 prompts de llamada, 90 posiciones) | 93,3% |
| Decodificacion, una secuencia (RTX PRO 6000) | 66,3 tok/s |
| Memoria GPU contenida | 22,9 GiB (pesos 17,4 GiB, 12.966 tokens de contexto, una llamada simultanea) |
| Coincidencia top-1 del build GGUF Q4_K_M (referencia) | 98,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB en la configuracion de referencia (pesos 17,4 GiB mas kv-cache fp8 y contexto de 12.966 tokens).
- GPU recomendadas: RTX 4090, RTX 3090, A10 y L4 para el objetivo de 24 GB; RTX PRO 6000 como referencia de rendimiento (66,3 tok/s).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB; el kv-cache en fp8 requiere arquitectura Ada o superior (RTX 4090, L4, L40S) y debe omitirse en Ampere (3090, A10).
- Opciones de despliegue: vLLM 0.31.0 con compressed-tensors (recomendado); build GGUF Q4_K_M para llama.cpp en 24 GB; el stack open-cascade incluye `serve/vllm.sh` y `up.sh`.
- Parametros de servicio sugeridos: `--kv-cache-dtype fp8`, `--max-num-seqs 1`, `--max-num-batched-tokens 2048`, `--max-model-len -1`, `enable_thinking` desactivado, temperatura 0.9.
- Throughput: 66,3 tok/s en decodificacion de una sola secuencia en RTX PRO 6000; latencia por token no disponible para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice-W4A16 | 31,3B | 12.966 tokens medidos | GPTQ W4A16 | apache-2.0 | Objetivo 24 GB, 93,3% top-1 vs BF16 |
| Gemma-4-31B-Persona-Voice (BF16) | 31,3B | no disponible | BF16 | apache-2.0 | Referencia de calidad; no cabe en 24 GB |
| Gemma-4-31B-Persona-Voice-GGUF (Q4_K_M) | 31,3B | no disponible | GGUF Q4_K_M | apache-2.0 | Alternativa para llama.cpp, 98,9% top-1 |
| google/gemma-4-31B-it | 31B | no disponible | BF16 | Gemma license | Modelo base sin ajuste de persona |

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se debe asumir calidad en castellano.
- La cuantizacion introduce una perdida medible: un 6,7% de divergencia top-1 frente a BF16, que puede acumularse en conversaciones largas.
- El ajuste de persona puede incrementar la alucinacion en dominios factuales si se usa fuera de su proposito conversacional.
- La ventana de contexto practica depende de la VRAM: 12.966 tokens es el valor medido con 22,9 GiB, no necesariamente el maximo del modelo.
- El despliegue de referencia limita a una secuencia simultanea (`--max-num-seqs 1`), lo que restringe el throughput agregado en produccion.
- El kv-cache fp8 exige GPU Ada o superior; en Ampere hay que desactivarlo y el consumo de memoria cambia.
- La licencia Apache-2.0 cubre el modelo, pero la voz Breeze por defecto de open-cascade es de investigacion y no comercial; para uso comercial hay que seleccionar `TTS_VOICE=aiden` (Apache-2.0).
- Las llamadas realizadas en la pagina de prueba son grabadas y conservadas por Ego (audio, palabras y tiempos), lo que plantea implicaciones de privacidad.
- No hay datos publicados sobre sesgos, tool calling ni rendimiento en benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-W4A16
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Tarjeta principal y build GGUF: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Modelo original de Google: google/gemma-4-31B-it (referenciado en la model card)
