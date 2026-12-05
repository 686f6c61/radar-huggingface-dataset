# foxAIengineer/Qwen3.8-Flash-Next-125b-colibri-i4-gs64

## Resumen

Qwen3.8-Flash-Next-125b-colibri-i4-gs64 es una conversión del modelo Qwen/Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token) al runtime Colibri, publicada por el usuario foxAIengineer. La conversión cuantiza los expertos enrutados de las 48 capas de texto a int4 con tamaño de grupo 64, mientras que el resto de pesos (capas densas, torre de visión y cabeza MTP) se mantienen en el snapshot original en BF16 y FP8 (E4M3). El objetivo es hacer viable la inferencia de un MoE de gran tamaño en hardware de consumo mediante una caché de expertos en RAM y lectura desde disco.

El modelo base emplea una arquitectura híbrida: Gated DeltaNet combinada con Qwen Sparse Attention (QSA) en una de cada cuatro capas (12 en total), mezcla de expertos, flujos residuales con compuerta, cabeza MTP y torre de visión. El contexto nativo es de 262.144 tokens. La relevancia de esta ficha radica en que demuestra un patrón de despliegue poco habitual: cuantización selectiva de expertos y gestión de caché por capas para reducir los requisitos de VRAM.

El repositorio ocupa unos 254 GB y el autor lo marca explícitamente como "smoke-tested only": el modelo carga y responde en conversaciones cortas, pero no se ha comparado la calidad con el modelo fuente ni se ha ejecutado ningún benchmark. Los pesos int4 viven en la carpeta `experts-int4g64/`, fuera de los archivos safetensors, por lo que la librería de Hugging Face solo lista tensores BF16, F8_E4M3 e I64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet + Qwen Sparse Attention (QSA), flujos residuales con compuerta, cabeza MTP y torre de visión |
| Parametros totales | 179.999.981.459 (según safetensors); 125B anunciados en la model card |
| Parametros activos | 6B por token (el modelo fuente suma además 51B de n-gram embedding y una cabeza MTP de 4B) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | Expertos enrutados en int4 con grupo 64; capas densas, torre de visión y cabeza MTP en BF16 y FP8 (E4M3) |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE del repo y licencia del modelo fuente) |
| Formato de pesos | safetensors (131 shards) + carpeta `experts-int4g64/` con expertos int4 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 48 capas que alterna Gated DeltaNet con capas de Qwen Sparse Attention: una capa QSA cada cuatro, 12 en total. Incorpora mezcla de expertos, flujos residuales con compuerta, una cabeza MTP (multi-token prediction) y una torre de visión, lo que explica el pipeline `image-text-to-text`. Los nombres de tensor usan el prefijo `model.language_model` (por ejemplo `model.language_model.layers.{i}.linear_attn.in_proj_qkv` y `model.language_model.layers.{i}.self_attn.indexer.index_qk_proj`); la cabeza MTP está bajo `mtp.*` y la torre de visión bajo `model.visual.*`.

Esta conversión no aporta información sobre el entrenamiento del modelo fuente: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica del repositorio es la cuantización selectiva: solo los expertos enrutados se reducen a int4 (2,64 MiB por experto frente a 4,69 MiB del original en FP8), mientras el resto se preserva. Colibri usa la cabeza MTP para decodificación especulativa y mantiene una caché de expertos en RAM por capa, con lectura desde disco de los expertos no cacheados.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo fuente.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión incluida.
- Decodificación especulativa mediante la cabeza MTP, gestionada por el runtime Colibri.
- Conversaciones con contexto largo: el modelo declara 262.144 tokens nativos, aunque el autor solo ha probado contextos de hasta 20k tokens.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1` mediante `python coli web`.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de gran tamaño en estaciones de trabajo con mucha RAM: con `--cap 512` la caché de expertos completa necesita unos 63 GiB (2,64 MiB x 512 x 48), de modo que un equipo con 64 GB de RAM puede servir el modelo sin GPU de datacenter.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar técnicas de aceleración de inferencia dentro del runtime Colibri, comparando latencia con y sin especulación.
- Prototipado de asistentes multimodales: la torre de visión y el pipeline image-text-to-text permiten construir demos de descripción de imágenes y conversación sobre capturas o documentos escaneados.
- Investigación sobre cuantización de MoE: la separación entre expertos int4 y pesos densos en BF16/FP8 sirve para estudiar el impacto de la cuantización selectiva en calidad y uso de memoria.
- Servicio de chat con contexto medio en hardware de consumo: con `--ctx 20000` y `--cap` ajustado a la RAM disponible, se puede levantar una API compatible con OpenAI para pruebas de integración de aplicaciones.
- Evaluación de runtimes alternativos: útil para comparar Colibri con vLLM o llama.cpp en términos de gestión de expertos, uso de RAM y comportamiento del KV cache en GPU de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ha medido perplejidad, calidad frente al modelo fuente ni tokens por segundo.

Datos operativos reportados en el equipo de prueba (portátil Windows, Intel i9, 64 GB de RAM, NVIDIA RTX 5060 Laptop de 8 GB VRAM, build release de Colibri con Vulkan):

| Metrica | Valor |
|---|---|
| RSS tras la carga | ~11,8 GB |
| Expertos en caché con `--cap 512` y 49 GB de RAM libres | 369 expertos por capa |
| Prompt de 3,7k tokens con `--ctx 60000` en 8 GB VRAM | 775 s (lectura fila a fila del KV cache) |
| Throughput (tokens/s) | no disponible |

## Requisitos de hardware

- VRAM: no se especifica un mínimo; en la prueba se usó una RTX 5060 Laptop con 8 GB. Con `--ctx` alto el KV cache se reparte entre GPU y RAM.
- RAM: determinante. La caché completa de expertos a 512 por capa requiere ~63 GiB; con menos RAM hay que bajar `--cap` y los expertos restantes se leen de disco, con la consiguiente penalización de latencia. En la prueba, con 49 GB libres, se cachearon 369 expertos por capa.
- Almacenamiento: ~254 GB para el repositorio completo (131 shards más la carpeta de expertos int4).
- GPU recomendadas: no disponibles más allá de la RTX 5060 Laptop empleada; el autor no ha probado otro hardware.
- ¿Cabe en GPU de consumo? Los pesos no caben en VRAM de consumo; el diseño se apoya en caché de expertos en RAM y lectura desde disco, con la GPU gestionando el KV cache y el cómputo.
- Opciones de despliegue: runtime Colibri (`python coli web --model <ruta> --cap <n> --ctx <n>`), con backend Vulkan en la prueba. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no medidos de extremo a extremo. El único dato es el prompt de 3,7k tokens procesado en 775 s con `--ctx 60000` en 8 GB VRAM; el autor señala que `COLI_VK_KV_DEVICE_ROWS=20000` restauró el procesamiento por bloques multi-fila, pero no midió el tiempo resultante.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento del modelo fuente Qwen/Qwen3.8-Flash-Next ni de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-125b-colibri-i4-gs64 | 125B (6B activos) | 262.144 | other | safetensors + expertos int4 |
| Qwen/Qwen3.8-Flash-Next (fuente) | 125B (6B activos) | 262.144 | no disponible | no disponible |

## Limitaciones y advertencias

- Estado "smoke-tested only": no hay comparación de calidad con el modelo fuente, ni perplejidad, ni benchmarks, ni tokens por segundo publicados.
- Contextos reales por encima de 20k tokens sin probar; con `--ctx 60000` en 8 GB VRAM el rendimiento se degrada gravemente (775 s para un prompt de 3,7k tokens) salvo que se ajuste `COLI_VK_KV_DEVICE_ROWS`.
- Solo se ha validado en una máquina concreta (portátil Windows, i9, 64 GB de RAM, RTX 5060 Laptop); otros hardware y backends están sin verificar.
- La licencia es "other": hay que revisar el archivo LICENSE del repositorio y la licencia del modelo fuente antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al tratarse de un modelo generativo sin evaluación publicada.
- Dependencia estricta del runtime Colibri y del layout de directorios: `experts-int4g64/` debe permanecer junto a los shards; los formatos GGUF o los motores convencionales no pueden consumir esta conversión tal cual.
- El tamaño de 254 GB y la necesidad de caché en RAM limitan el despliegue a equipos con almacenamiento y memoria abundantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foxAIengineer/Qwen3.8-Flash-Next-125b-colibri-i4-gs64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Colibri: https://github.com/JustVugg/colibri
- Documentación de entorno de Colibri (`ENVIRONMENT.md`): https://github.com/JustVugg/colibri/blob/main/ENVIRONMENT.md (ruta inferida a partir de la referencia de la model card; no verificada)
