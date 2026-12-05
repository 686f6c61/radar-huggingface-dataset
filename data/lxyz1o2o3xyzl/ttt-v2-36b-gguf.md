# LXYZ1o2o3XYZL/TTT-v2-36b.gguf

## Resumen

TTT-37M es un modelo de lenguaje de 36,84 millones de parametros entrenado integramente desde cero en PyTorch por el usuario LXYZ1o2o3XYZL sobre una unica GPU de portatil (RTX 3050 Ti, 4 GB de VRAM). El repositorio publicado bajo el identificador `TTT-v2-36b.gguf` contiene los pesos en formato GGUF, lo que lo hace directamente ejecutable en entornos de inferencia locales ligeros como llama.cpp, LM Studio, PocketPal o Enclave en iOS. Pese al sufijo "36b" del nombre del repositorio, el modelo tiene 36,84 millones de parametros, no 36 mil millones: se trata de un modelo de escala "tiny".

El modelo sigue una arquitectura tipo Llama (transformer decoder-only) con 12 capas, dimension oculta de 512, atencion con 8 cabezas de consulta y 2 de clave/valor (GQA), RMSNorm, RoPE, SwiGLU y FlashAttention. Su ventana de contexto es de solo 512 tokens y emplea un vocabulario propio de 8.192 tokens Byte-Level BPE. El entrenamiento combina pretraining sobre FineWeb-Edu y TinyStories seguido de una etapa de SFT conversacional.

Su relevancia es fundamentalmente didactica y de experimentacion: demuestra que es posible entrenar un modelo funcional desde cero en hardware de consumo muy limitado y desplegarlo en dispositivos moviles. No esta pensado para cargas de produccion ni para tareas que requieran conocimiento amplio, razonamiento complejo o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (RMSNorm, RoPE, SwiGLU, GQA, FlashAttention) |
| Parametros totales | 36,84 M (41.038.336 segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16) |
| Capas / dimension oculta | 12 capas / 512 |
| Cabezas de atencion | 8 Q / 2 KV (GQA) |
| Vocabulario | 8.192 tokens (Byte-Level BPE propio) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimension oculta 512, que incorpora los componentes habituales de la familia Llama: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y atencion con query grouping (8 cabezas de consulta y 2 de clave/valor). Usa FlashAttention y un tokenizador Byte-Level BPE propio de 8.192 entradas, entrenado especificamente para este modelo.

El entrenamiento se realizo en dos etapas. La primera consistio en un pretraining sobre 160.000 documentos de FineWeb-Edu y 250.000 documentos de TinyStories, un corpus orientado a texto sencillo y narrativo. La segunda etapa fue un ajuste supervisado (SFT) para formato conversacional. No se menciona en la informacion disponible el uso de RLHF, DPO, el numero total de tokens procesados ni detalles sobre mezcla o ponderacion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, tras la etapa de SFT.
- Generacion de texto narrativo sencillo, favorecida por el entrenamiento con TinyStories.
- Respuesta a instrucciones basicas en formato de chat.
- Capacidad limitada de comprension de texto educativo por el uso de FineWeb-Edu en el pretraining.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Experimentacion educativa: sirve para estudiar de principio a fin el ciclo de vida de un LLM (tokenizacion, pretraining, SFT y conversion a GGUF) en hardware de consumo, ya que el autor documenta el entrenamiento completo en una RTX 3050 Ti.
- Inferencia en dispositivos moviles: al pesar unos 0,1 GB en F16, puede ejecutarse en iOS (Enclave) o Android mediante llama.cpp o PocketPal para demos offline de generacion de texto.
- Generacion de micro-relatos y texto creativo corto: el entrenamiento con TinyStories lo hace adecuado para producir frases y parrafos narrativos simples dentro de su ventana de 512 tokens.
- Prototipado de pipelines de inferencia: util para validar integraciones con llama.cpp, LM Studio o servidores compatibles con la API de endpoints antes de migrar a modelos mayores.
- Pruebas de cuantizacion y benchmarking de runtime: su tamano minimo permite medir latencia y throughput de distintas configuraciones de llama.cpp sin coste de GPU.
- Base para fine-tuning academico: al estar bajo licencia MIT y ser un modelo desde cero, es un punto de partida barato para experimentos de SFT o LoRA en cursos y trabajos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en F16 (36,84 M de parametros, aproximadamente 74 MB de pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM; el autor lo entreno en una RTX 3050 Ti de 4 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada o integrada moderna; tambien en CPU.
- Despliegue: llama.cpp, LM Studio, PocketPal, Enclave (iOS) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, se espera generacion en tiempo real incluso en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TTT-37M | 36,84 M | 512 | MIT | GGUF en Hugging Face |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Multiples formatos |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Multiples formatos |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Multiples formatos |

La comparativa es orientativa por categoria de tamano: TTT-37M es entre 4 y 30 veces menor que las alternativas citadas y su contexto es mucho mas corto. No se dispone de datos de rendimiento comparables para TTT-37M.

## Limitaciones y advertencias

- Capacidad muy limitada: con 36,84 M de parametros y un vocabulario de 8.192 tokens, el conocimiento factual y el razonamiento son minimos; es probable que falle en tareas que requieran hechos, matematicas o codigo.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no soporta castellano ni otros idiomas de forma fiable.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera de los dominios vistos en el entrenamiento (narrativa simple y texto educativo).
- El nombre del repositorio ("36b") puede inducir a confusion sobre el tamano real del modelo.
- Sin datos publicados sobre sesgos, evaluaciones de seguridad ni alineacion mas alla del SFT.
- Licencia MIT: permite uso comercial, pero no hay garantias de calidad ni soporte; conviene evaluar el modelo antes de integrarlo en cualquier producto.
- No se documentan resultados de benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LXYZ1o2o3XYZL/TTT-v2-36b.gguf
- FineWeb-Edu (dataset de pretraining): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- TinyStories (dataset de pretraining): https://huggingface.co/datasets/roneneldan/TinyStories
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
