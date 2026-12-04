# CanadaApollo6/Ornith-1.5-122B-M3TiS-v2

## Resumen

Ornith-1.5-122B-M3TiS-v2 es un paquete de pesos cuantizados del modelo Ornith-1.5-122B, un transformer de mezcla de expertos (MoE) multimodal desarrollado originalmente por ornith-ai. Este repositorio, publicado por CanadaApollo6, no contiene el modelo completo en precisión nativa, sino una distribuciÃ³n optimizada para el motor de inferencia M3TiS que combina un pack de expertos enrutados a 3 bits (formato EXL3) con shards densos en safetensors que retienen atenciÃ³n, expertos compartidos, router, embeddings, cabeza de salida y pesos de visiÃ³n.

El objetivo del bundle es hacer viable la ejecuciÃ³n de un modelo de gran tamaÃ±o nominal (122B) en una Ãºnica GPU de consumo, en concreto una NVIDIA RTX 3090 con 24 GiB de VRAM, apoyÃ¡ndose en una cachÃ© de expertos en RAM del sistema. El modelo base enruta cada token a ocho de los 256 expertos presentes en cada una de sus 48 capas, lo que reduce el cÃ³mputo activo por token frente a un modelo denso equivalente.

Es relevante ahora porque demuestra una vÃa prÃ¡ctica de despliegue local de MoE multimodales mediante cuantizaciÃ³n mixta (expertos enrutados a 3 bits, tronco a 6 bits) y motores especializados con carga dinÃ¡mica de expertos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se publicÃ³ el 4 de diciembre de 2026.

## Especificaciones tÃ©cnicas

| ParÃ¡metro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo qwen3_5_moe), 48 capas, 256 expertos por capa con 8 expertos activos por token |
| ParÃ¡metros totales | 3.420.833.008 segÃºn safetensors del repo; el nombre comercial indica 122B (no disponible el desglose exacto del checkpoint original) |
| ParÃ¡metros activos | no disponible (8 de 256 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizaciÃ³n | Expertos enrutados a 3 bits (EXL3, pack uniforme), tronco a 6 bits, escalas FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (checkpoint Ornith y cuantizaciÃ³n); pesos base Qwen bajo Apache 2.0 |
| Formato de pesos | safetensors (2 shards) + pack de expertos `experts.m3tis` (formato M3TISPK1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 48 capas y 256 expertos por capa, activando 8 expertos por token. Incluye router, expertos compartidos y una red de atenciÃ³n convencional, ademÃ¡s de un codificador de visiÃ³n para entrada image-text-to-text. Este bundle concreto omite la red MTP (multi-token prediction) del modelo original y conserva el marcador de codebook en los shards.

No se dispone de informaciÃ³n sobre el nÃºmero de tokens de entrenamiento, la composiciÃ³n del dataset ni si se aplicaron fases de RLHF o DPO. El proceso de cuantizaciÃ³n sÃ es conocido: davetha aplicÃ³ cuantizaciÃ³n EXL3 a 3 bits sobre los expertos enrutados y 6 bits sobre el tronco, mientras que Mia-AiLab aportÃ³ los tensores de cabeza y visiÃ³n. El motor M3TiS lee los trellises enrutados del pack y sus escalas FP16 de los shards densos, lo que permite mantener los expertos fuera de VRAM y cargarlos bajo demanda.

## Capacidades

- GeneraciÃ³n de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador de visiÃ³n incluido en los shards.
- Razonamiento y respuesta a instrucciones heredados del checkpoint Ornith-1.5-122B.
- Capacidades multilingÃ¼es: no disponibles en la informaciÃ³n proporcionada.
- Soporte de tool calling y agentes: no disponible en la informaciÃ³n proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informaciÃ³n proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una Ãºnica RTX 3090: el bundle estÃ¡ dimensionado para 24 GiB de VRAM con cachÃ© de expertos en 30 GiB de RAM del sistema, lo que permite experimentar con un modelo de gran escala sin infraestructura de centro de datos.
- Prototipado de asistentes visuales: al aceptar entrada image-text-to-text, sirve para construir demos de descripciÃ³n de imÃ¡genes, extracciÃ³n de informaciÃ³n de capturas o anÃ¡lisis de documentos escaneados en local.
- EvaluaciÃ³n de tÃ©cnicas de cuantizaciÃ³n: Ãºtil para investigadores que quieran medir la pÃ©rdida de calidad de un MoE a 3 bits en expertos frente al checkpoint original, usando el servidor local del motor metis.
- Chat conversacional autoalojado: el servidor en `http://127.0.0.1:8080` y la interfaz Pi permiten montar un asistente conversacional sin dependencia de APIs externas, con los datos permaneciendo en la mÃ¡quina.
- InvestigaciÃ³n sobre enrutamiento de expertos: al exponer router y expertos compartidos en safetensors separados del pack, facilita el anÃ¡lisis de patrones de activaciÃ³n de expertos por token.
- Banco de pruebas para decodificaciÃ³n especulativa: el catÃ¡logo M3TiS empareja este modelo con el drafter incoai/Ornith-1.5-122B-DFlash2, lo que permite evaluar aceleraciÃ³n por especulaciÃ³n en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaciÃ³n disponible.

## Requisitos de hardware

- VRAM: 24 GiB (NVIDIA RTX 3090), segÃºn la referencia del autor.
- RAM del sistema: 64 GiB en la estaciÃ³n de referencia, con hasta 30 GiB reservados para la cachÃ© de expertos, mÃ¡s memoria adicional para el loader y el sistema operativo.
- Almacenamiento: 47 GiB en NVMe para el bundle, mÃ¡s espacio para drafter, adaptadores y cachÃ©s locales.
- GPU recomendadas: RTX 3090 como mÃnimo documentado; no se indica compatibilidad con otras GPU.
- Sistema operativo: Linux.
- Despliegue: motor M3TiS mediante los comandos `metis pull` y `metis run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | ParÃ¡metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-122B-M3TiS-v2 | 122B nominales (3.420.833.008 segÃºn safetensors del repo) | no disponible | MIT / Apache 2.0 en pesos Qwen | Hugging Face, 0 descargas |
| ornith-ai/Ornith-1.5-122B (base) | 122B | no disponible | MIT | Hugging Face |
| davetha/Ornith-1.5-122B-EXL3-3bpw-mixed | 122B cuantizado a 3 bits | no disponible | MIT | Hugging Face |
| Mia-AiLab/Ornith-1.5-122B-EXL3-EAQv1-4-bpw | 122B cuantizado a 4 bits | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparaciÃ³n cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El repositorio no incluye la red MTP del modelo original, por lo que ciertas capacidades de decodificaciÃ³n especulativa nativa pueden no estar disponibles.
- La cuantizaciÃ³n agresiva (3 bits en expertos, 6 bits en tronco) puede degradar la calidad respecto al checkpoint en precisiÃ³n nativa; no se han publicado evaluaciones que lo cuantifiquen.
- El despliegue depende de un motor especÃfico (M3TiS) y de Linux con RTX 3090; no hay soporte documentado para otros backends.
- La cachÃ© de expertos en RAM implica latencia adicional por transferencia PCIe y requiere 64 GiB de memoria del sistema en la configuraciÃ³n de referencia.
- No hay informaciÃ³n sobre sesgos, tasas de alucinaciÃ³n, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en producciÃ³n.
- Licencia MIT para el checkpoint y la cuantizaciÃ³n, pero los pesos base Qwen arrastran la licencia Apache 2.0; conviene revisar ambas antes de un uso comercial.
- El repositorio presenta 0 descargas y 0 likes, sin seÃ±ales de validaciÃ³n por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CanadaApollo6/Ornith-1.5-122B-M3TiS-v2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Checkpoint EXL3: https://huggingface.co/davetha/Ornith-1.5-122B-EXL3-3bpw-mixed
- Checkpoint donante: https://huggingface.co/Mia-AiLab/Ornith-1.5-122B-EXL3-EAQv1-4-bpw
- Drafter asociado: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
