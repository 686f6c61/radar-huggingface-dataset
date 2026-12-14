# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje de tipo decoder-only desarrollado por el autor independiente Hoedhud dentro de la familia GajahMada Neural Network Model (GNNM). Se presenta como un transformer "from scratch" orientado al ecosistema de IA soberana indonesia, con soporte declarado para indonesio, ingles, malayo, javanes y sundanés. Con 303,35 millones de parametros entrenables y una ventana de contexto de 2.048 tokens, se posiciona como un modelo ligero para generacion de texto en entornos con recursos limitados.

El modelo emplea una implementacion nativa propia (libreria `gajahmada-gnnm`) que no es compatible con el formato estandar `AutoModel` de Hugging Face `transformers`, lo que condiciona su despliegue a la infraestructura del ecosistema GajahMada. Su relevancia actual reside en la propuesta de un stack completo de IA soberana (enrutado, RAG, memoria persistente, comunicacion entre nodos) del que el modelo es solo una pieza, aunque su estado es explicitamente experimental.

La ficha se basa unicamente en la model card publicada y en los metadatos del Hub; no se han publicado resultados de benchmarks ni detalles completos del proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo (GNNM), no compatible con `transformers` AutoModel |
| Parametros totales | 303.350.784 (303,35 M); metadatos del Hub: 336.118.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Capas | 24 |
| Dimension oculta | 1.024 |
| Atencion | Grouped-Query Attention (16 cabezas Q / 4 cabezas KV) |
| Dimension feed-forward | 2.816 |
| Normalizacion | Pre-Norm RMSNorm |
| Codificacion posicional | RoPE |
| MLP | SwiGLU |
| Vocabulario | 32.000 (tokenizer `gnnm-bpe-v1`, BPE byte-level sin perdida) |
| Tamano del repositorio | 850,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 bloques con atencion de consultas agrupadas (16 cabezas de consulta y 4 de clave-valor), normalizacion RMSNorm en pre-norm, codificacion posicional rotatoria (RoPE) y capas feed-forward SwiGLU con dimension 2.816. El vocabulario de 32.000 tokens usa un tokenizer BPE byte-level propio (`gnnm-bpe-v1`). La implementacion es nativa del ecosistema GajahMada y no sigue la interfaz estandar de Hugging Face `transformers`, por lo que requiere su runtime de inferencia especifico y el tokenizer y la configuracion correspondientes.

Los datasets declarados en la model card incluyen corpus generales y multilingues (FineWeb-2, C4, FineWeb-Edu, FineMath, id_newspapers_2018), datos de razonamiento matematico (GSM8K), control de calidad (TyDiQA), y una coleccion notable de conjuntos especializados: explicaciones de pentesting, criptografia post-cuantica y computacion cuantica, OSINT, controles de ciberseguridad, turismo indonesio y BIPs de Bitcoin. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que las metricas de checkpoint se sincronizan desde un `artifact_manifest.json` de procedencia, pero no se incluyen valores en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sundanés.
- Razonamiento basico y resolucion de problemas matematicos, con GSM8K entre los datasets de entrenamiento declarados.
- Conocimiento especializado en dominios concretos: ciberseguridad y pentesting, criptografia post-cuantica, computacion cuantica, OSINT y BIPs de Bitcoin.
- Comprension lectora y respuesta a preguntas, con TyDiQA entre las fuentes declaradas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa del modelo; el ecosistema GajahMada lo aporta a nivel de plataforma (enrutado, RAG, memoria).
- Capacidades multilingues limitadas a los cinco idiomas declarados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en indonesio y lenguas regionales: el modelo puede redactar contenido en javanes y sundanés, idiomas con escasa cobertura en modelos abiertos, para medios locales o administraciones regionales.
- Asistente de atencion al cliente en indonesio: con 2.048 tokens de contexto puede gestionar conversaciones de varios turnos en un despliegue ligero, aunque el contexto es limitado para historiales largos.
- Explicacion de conceptos de ciberseguridad: dado su entrenamiento declarado en pentesting y controles de seguridad, puede generar material formativo introductorio sobre estos temas, siempre con revision humana.
- Divulgacion de criptografia post-cuantica y computacion cuantica: los datasets especializados permiten generar resumenes y explicaciones divulgativas de estos dominios para un publico tecnico.
- Analisis OSINT asistido: puede ayudar a estructurar y resumir informacion de fuentes abiertas en flujos donde el ecosistema GajahMada aporte recuperacion y validacion de fuentes (AWI, RAG).
- Educacion y consultas sobre Bitcoin: los BIPs incluidos en el entrenamiento permiten responder preguntas sobre propuestas de mejora del protocolo Bitcoin en un contexto de documentacion tecnica.
- Prototipado de IA soberana: util como modelo de referencia para equipos que quieran experimentar con el stack GajahMada (enrutado, memoria, nodos distribuidos) sin depender de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 303,35 M de parametros, en FP16 serian aproximadamente 0,6 GB de pesos; en FP32, unos 1,2 GB. La VRAM total depende del runtime y de la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) deberia alojar los pesos con holgura; tambien es viable en CPU para inferencia de baja concurrencia.
- Cabe en GPU consumer: si, por el tamano del modelo; la limitacion practica es la disponibilidad del runtime nativo GajahMada, no la VRAM.
- Opciones de despliegue: el modelo requiere la implementacion nativa GajahMada (`gajahmada-gnnm`) y su servidor de inferencia BumbleCore; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un `AutoModel` estandar de `transformers`, estas herramientas no son aplicables sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad de despliegue | Notas |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303,35 M | 2.048 | Apache-2.0 | Runtime nativo GajahMada | Experimental; benchmarks no publicados |
| SmolLM2-360M | 362 M | 8.192 (segun version) | Apache-2.0 | `transformers`, llama.cpp, ONNX | Ecosistema estandar, benchmarks publicos |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | `transformers`, vLLM, llama.cpp | Multilingue amplio, benchmarks publicos |
| Gemma 2 2B | 2.600 M | 8.192 | Gemma license | `transformers`, vLLM | Mayor capacidad, licencia con restricciones de uso |

La comparativa se limita a parametros, contexto y licencia; no se dispone de datos de rendimiento del modelo GNNM para contrastar calidad. La principal diferencia practica es la incompatibilidad con el ecosistema estandar de inferencia.

## Limitaciones y advertencias

- Estado experimental declarado por el propio autor; no hay benchmarks ni evaluaciones independientes publicadas.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos, historiales extensos o tareas de RAG con muchos fragmentos.
- Incompatibilidad con `transformers` AutoModel: obliga a usar el runtime nativo GajahMada, lo que limita la portabilidad y las herramientas de despliegue habituales.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la ausencia de datos sobre RLHF o alineamiento.
- Cobertura idiomatica limitada a cinco idiomas; el rendimiento fuera de ellos no esta documentado.
- Sesgos potenciales derivados de los datasets (C4, FineWeb-2) y de los corpus especializados, sin documentacion de mitigacion.
- El repositorio ocupa 850,1 GB, desproporcionado para un modelo de 303 M de parametros; conviene verificar que artefactos se descargan antes de clonar.
- La model card menciona servicios de plataforma (API alojada, promocion gratuita hasta enero de 2027) que no forman parte de los pesos y cuyas condiciones pueden cambiar.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime nativo y el estado experimental desaconsejan produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
