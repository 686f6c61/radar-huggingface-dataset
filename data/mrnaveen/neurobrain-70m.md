# MrNaveen/NeuroBrain-70M

## Resumen

NeuroBrain-70M es un modelo de lenguaje causal de 74,41 millones de parametros desarrollado por MrNaveen, entrenado y empaquetado desde cero en PyTorch con una arquitectura hibrida propia denominada HybridBrain-V2. Su rasgo diferencial es que sustituye la atencion cuadratica clasica por una combinacion de atencion local de ventana deslizante de 128 tokens con RoPE y una memoria asociativa de pesos rapidos hebbianos de bajo rango por chunks, lo que le permite mantener un escalado computacional O(N) y una cache KV de tamano constante O(1).

El modelo se distribuye en dos variantes (Base e Instruct) bajo licencia Apache-2.0, con un vocabulario de 16.384 tokens BPE via SentencePiece y una ventana de contexto de 1.024 tokens en preentrenamiento y 512 en SFT. El entrenamiento se realizo en tres fases: 1.000 millones de tokens de preentrenamiento fundacional, 300 millones de tokens de cooldown gramatical y 67.631 pares de instrucciones en ingles para el ajuste supervisado.

Es relevante ahora porque propone una alternativa experimental a la atencion cuadratica en un tamano pequeno y desplegable en hardware muy modesto (el repo ocupa 0,3 GB en safetensors bfloat16), aunque con un alcance de idioma limitado al ingles y un rendimiento en tareas de razonamiento propio de un modelo de 70 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2 (hibrida O(N)): atencion local de ventana deslizante + memoria hebbiana de pesos rapidos |
| Parametros totales | 74,41 M (74.849.420 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (preentrenamiento) / 512 tokens (SFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, ~149 MB) |

Datos adicionales de arquitectura: `embed_dim=640`, 12 capas hibridas con `res_scale = 1/sqrt(2*num_layers)`, atencion con 10 cabezas y `head_dim=64`, ventana deslizante de 128 tokens, memoria hebbiana con `rank=192`, `decay=0.98`, `alpha=0.1`, `chunk_size=128` y gating sigmoide aprendido, FFN SwiGLU con `mlp_ratio=2.8` (`hidden_dim=1792`) y RMSNorm. Vocabulario de 16.384 tokens con tokenizador SentencePiece BPE propio y embeddings de entrada/salida atados.

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido que separa el modelado de sintaxis local del recuerdo asociativo de largo alcance. Cada bloque combina una mezcla de sintaxis local basada en atencion causal de ventana deslizante de 128 tokens con RoPE (10 cabezas, dimension de cabeza 64) y una memoria asociativa hebbiana de pesos rapidos por chunks, de rango bajo (rank=192), con decaimiento 0,98, tasa alfa 0,1, tamano de chunk 128 y compuerta sigmoide aprendida. El bloque se completa con una FFN SwiGLU (`mlp_ratio=2.8`, `hidden_dim=1792`) y normalizacion RMSNorm. Esta combinacion es la que da lugar al escalado O(N) en computo y a la cache KV constante, segun declara el autor.

El entrenamiento parte de inicializacion aleatoria (perdida de entropia cruzada inicial de aproximadamente 9,86) y se desarrolla en tres etapas. La etapa 1 (preentrenamiento fundacional) usa 1.000 millones de tokens de un corpus mixto educativo y narrativo (FineWeb-Edu, SimpleStories, Wikipedia y PG-19), reduciendo la perdida de validacion de 9,86 a 3,0167 (perdida de test 3,0966). La etapa 2 (cooldown de gramatica y coherencia) emplea 300 millones de tokens con 50 % Cosmopedia-v2, 30 % FineWeb-Edu y 20 % SimpleStories, bajando la perdida de validacion a 2,6479 (test 2,6284, perplejidad 13,85). La etapa 3 es un ajuste supervisado sobre 67.631 pares libres de `<unk>` en ingles (alpaca-cleaned, databricks-dolly-15k, no_robots y queensland-ai-meetup-sft-v2) con enmascaramiento de tokens de prompt, alcanzando una perdida de validacion SFT de 2,2643 (perplejidad 9,62). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles, con variante Base para completado libre y variante Instruct para chat.
- Ajuste supervisado para seguir instrucciones y mantener conversaciones de un turno con mensaje de sistema, temperatura, top-k, top-p y penalizacion de repeticion configurables en la API `generate_reply`.
- Razonamiento de sentido comun fisico basico en evaluacion zero-shot (63,5 % en PIQA) y conocimientos escolares de ciencia en ARC-Easy (39,5 % zero-shot).
- Memoria asociativa de largo alcance mediante pesos rapidos hebbianos, pensada para recall dentro de la ventana de contexto.
- Tokenizador propio SentencePiece BPE de 16.384 tokens, con API especifica `NeuroBrainTokenizer`.
- Paquete PyPI `neurobrain-llm` para carga e inferencia en PyTorch.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado de investigacion en arquitecturas lineales: el modelo sirve como banco de pruebas reproducible para comparar atencion de ventana deslizante con memoria hebbiana frente a transformers cuadraticos en tareas de lenguaje a escala de 70 millones de parametros.
- Generacion de texto creativo breve en ingles: la variante Base puede completar prompts narrativos (cuentos, descripciones) con la API `generate_text`, adecuada para demos y experimentos de escritura asistida de baja latencia.
- Asistente conversacional ligero en ingles: la variante Instruct gestiona respuestas concisas a preguntas generales mediante `generate_reply`, con temperatura y top-p ajustables, apropiada para entornos sin GPU dedicada.
- Educacion y explicaciones sencillas: el entrenamiento sobre FineWeb-Edu y Cosmopedia-v2 lo orienta a contenido educativo; puede usarse para generar explicaciones introductorias o resumenes de conceptos basicos en ingles.
- Despliegue en dispositivos de borde o CPU: con 74,41 millones de parametros y pesos bfloat16 de ~149 MB, cabe en memoria de un portatil o un contenedor pequeno, lo que permite inferencia local sin infraestructura cloud.
- Base para ajuste fino especifico de dominio: al estar empaquetado desde cero en PyTorch con codigo abierto (Apache-2.0) y una pipeline SFT documentada, puede servir como punto de partida para fine-tuning en tareas concretas en ingles con presupuesto de computo reducido.
- Evaluacion de eficiencia de cache KV: util para medir el ahorro de memoria de una cache constante O(1) frente a una cache KV creciente en escenarios de secuencias de hasta 1.024 tokens.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero):

| Tarea / Evaluacion | Dataset | Metrica | Valor |
|---|---|---|---|
| Modelado de lenguaje causal (etapa 2 base) | Split de test educativo e historias (16K BPE) | Perdida de entropia cruzada | 2,6284 |
| Modelado de lenguaje causal (etapa 2 base) | Split de test educativo e historias (16K BPE) | Perplejidad | 13,85 |
| Razonamiento fisico zero-shot | PIQA (validacion) | Precision | 63,5 |
| Ciencia escolar zero-shot | ARC-Easy (test) | Precision | 39,5 |
| Seguimiento de instrucciones y chat (SFT) | Split de validacion SFT multiorigen en ingles | Perdida | 2,2643 |
| Seguimiento de instrucciones y chat (SFT) | Split de validacion SFT multiorigen en ingles | Perplejidad | 9,62 |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB y los pesos en bfloat16 pesan aproximadamente 149 MB; la inferencia completa cabe holgadamente en menos de 1 GB de memoria, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: cualquier GPU con soporte bfloat16 o fp16 es suficiente; no se requiere A100 ni H100, y el modelo esta pensado para hardware modesto.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas, dado el tamano de los pesos.
- Opciones de despliegue: la ruta oficial es PyTorch mediante el paquete `pip install neurobrain-llm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de una arquitectura personalizada con libreria propia (`neurobrain-llm`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroBrain-70M | 74,41 M | 1.024 (preentrenamiento) / 512 (SFT) | Hibrida O(N): ventana deslizante + memoria hebbiana | Apache-2.0 | Hugging Face y PyPI (`neurobrain-llm`) |
| GPT-2 (small) | 124 M | 1.024 | Transformer causal clasico | MIT | Hugging Face, transformers |
| SmolLM-135M | 135 M | 2.048 | Transformer causal clasico | Apache-2.0 | Hugging Face, transformers, llama.cpp |
| Pythia-70M | 70 M | 2.048 | Transformer causal clasico | Apache-2.0 | Hugging Face, transformers |

No se dispone de datos de benchmarks comparativos directos entre NeuroBrain-70M y estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto, arquitectura, licencia y disponibilidad. La principal diferencia de NeuroBrain-70M es su arquitectura hibrida O(N) con cache KV constante, frente a la atencion cuadratica clasica de los modelos de referencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Ventana de contexto reducida: 1.024 tokens en preentrenamiento y 512 en SFT, muy por debajo de modelos contemporaneos de tamano similar.
- Riesgo de alucinacion elevado por su escala de 74,41 millones de parametros y por un corpus de entrenamiento limitado (1.300 millones de tokens totales en preentrenamiento).
- Rendimiento en razonamiento limitado: 39,5 % en ARC-Easy zero-shot indica conocimiento cientifico escolar debil; PIQA con 63,5 % esta por debajo de modelos mayores.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse con cautela.
- La arquitectura es personalizada y requiere la libreria `neurobrain-llm`; no es compatible directamente con ecosistemas estandar como transformers, vLLM o llama.cpp, lo que limita su integracion en produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero no se documentan terminos adicionales ni datos de procedencia de los datasets mas alla de los identificadores publicados.
- No se documenta soporte de tool calling, agentes, vision ni modo thinking, por lo que no es adecuado para pipelines agenticos.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub, con solo 38 descargas y 0 likes en el momento de la consulta, lo que refleja una adopcion muy baja y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-70M
- Modelo Instruct: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo Base: https://huggingface.co/MrNaveen/NeuroBrain-Base-70M
- Dataset de evaluacion: https://huggingface.co/datasets/MrNaveen/HybridBrain
- Paquete PyPI: `pip install neurobrain-llm` (no se proporciona URL directa en la informacion disponible)
- Datasets de entrenamiento citados: HuggingFaceFW/fineweb-edu, SimpleStories/SimpleStories, HuggingFaceTB/cosmopedia-v2, yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots, mrdbourke/queensland-ai-meetup-sft-v2
- Benchmarks de referencia citados: baber/piqa, allenai/ai2_arc (ARC-Easy)
