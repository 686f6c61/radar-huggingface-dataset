# MusicForge/MusicBrewer

## Resumen

MusicBrewer es un repositorio espejo publicado por la organizacion MusicForge que agrupa los ficheros de modelo empleados por sus aplicaciones moviles de generacion musical (Android e iOS). No se trata de un modelo unico entrenado por el autor, sino de un paquete de artefactos heterogeneos: modelos de difusion para texto a audio (ACE-Step 1.5 en formato GGUF), modelos de lenguaje para letras (Qwen3.5-4B y Gemma 4 E2B en formato Geode), un modelo de generacion musical YuE2 empaquetado para NPU de movil y para MLX en iOS, un modelo de Stable Diffusion 1.5 precompilado para la NPU Snapdragon y el runtime nativo correspondiente.

El repositorio tiene 53,7 GB y 662.884.352 parametros totales segun los metadatos del Hub, aunque esa cifra no representa un unico modelo sino la agregacion de pesos del conjunto. Su relevancia practica esta en que documenta como se distribuyen y verifican (mediante `SHA256SUMS` con 48 entradas) los pesos que la app descarga en tiempo de ejecucion, con rutas de respaldo hacia repositorios upstream cuando la descarga falla.

La licencia no esta declarada en el Hub y el propio README indica que cada peso conserva la licencia y terminos de su repositorio de origen, por lo que el uso comercial debe evaluarse fichero a fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: DiT (ACE-Step 1.5), LM transformer (Qwen3.5-4B, Gemma 4 E2B, ACE-Step 5Hz LM), VAE de audio, U-Net (SD 1.5) |
| Parametros totales | 662.884.352 (metadatos del Hub; agregado del conjunto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q8_K_P, Q4I (Geode), int4-mixed-head, int4-head, qint8-all-head, FP16/BF16, w8a16 (QNN) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (cada peso conserva la de su repositorio de origen) |
| Formato de pesos | GGUF, safetensors, ONNX (QNN), binarios propios Geode (`ar_q8.bin`, `nar_f16.bin`, `embed.bin`, `vae.bin`) y MLX |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma unificada, sino una coleccion de artefactos de inferencia. Para Android, el paquete ACE-Step 1.5 incluye dos variantes del DiT (diffusion transformer) cuantizadas a Q8_0, una turbo de 8 pasos (2.549.528.000 bytes) y una SFT de 50 pasos (2.549.527.936 bytes), junto con dos modelos de lenguaje de 5 Hz (1,7B y 0,6B, ambos Q8_0), un codificador de texto Qwen3-Embedding-0.6B en Q8_0 y un VAE de audio en BF16. El paquete YuE2 para NPU de telefono se compone de siete ficheros binarios, con variantes autorregresivas (`ar_q8.bin`, `ar_f16.bin`) y no autorregresivas (`nar_f16.bin`), mas embeddings y VAE.

Para letras se distribuyen dos packs Geode: Qwen3.5-4B (cinco ficheros base, 3.123.705.923 bytes) y Gemma 4 E2B (cinco ficheros base, 2.663.807.027 bytes) repackado desde un GGUF Q8_K_P de la comunidad al layout Geode Q4I. Ambos incluyen un complemento opcional de "Fewer refusals" (`refusal.gguf`, `refusal.json`, 121.338 bytes). En iOS se usan tres cuantizaciones MLX de YuE2 (`int4-mixed-head`, `int4-head`, `qint8-all-head`), el VAE y SheetSage2 en MLX FP16. El modelo de portada es Stable Diffusion 1.5 precompilado para QNN ONNX en w8a16 para Snapdragon 8 Elite Gen 5.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible. Tampoco se describe ninguna innovacion de decodificacion especulativa ni atencion lineal propia.

## Capacidades

- Generacion de audio musical a partir de texto mediante ACE-Step 1.5, con modo turbo de 8 pasos y modo SFT de 50 pasos.
- Generacion de letras y texto asociado mediante los modelos de lenguaje Qwen3.5-4B y Gemma 4 E2B empaquetados en Geode.
- Generacion musical en dispositivo mediante YuE2, con ejecucion en NPU Hexagon en Android y en MLX en iOS.
- Generacion de imagenes de portada mediante Stable Diffusion 1.5 precompilado para QNN.
- Extraccion de caracteristicas de texto con Qwen3-Embedding-0.6B.
- Analisis musical auxiliar con SheetSage2 en iOS.
- Ejecucion local en movil con runtime nativo (`libgeode_npu.so`, skeletons Hexagon v79 y v81 mediante FastRPC/CDSP).
- Descarga con rutas de respaldo hacia repositorios upstream y verificacion de integridad mediante `SHA256SUMS`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de canciones en aplicaciones moviles: la app Android descarga los GGUF de ACE-Step 1.5 al directorio raiz del repositorio y ejecuta el DiT turbo de 8 pasos para producir audio en el dispositivo, con el LM de 5 Hz encargado de la planificacion de la estructura.
- Generacion musical acelerada por NPU en Android: el pack `android/geode-yue2/` se descarga mediante `Yue2Pack.kt` y se ejecuta sobre la NPU Hexagon usando `libgeode_npu.so` y los skeletons v79/v81, reduciendo el consumo energetico frente a inferencia en CPU.
- Generacion musical en iOS: los assets MLX de YuE2 (`int4-mixed-head`, `int4-head`, `qint8-all-head`) permiten ejecutar el modelo en el framework MLX de Apple con distintas relaciones de compresion y calidad.
- Creacion de letras asistida: los packs Geode de Qwen3.5-4B y Gemma 4 E2B se cargan desde `files/lyrics-models/<key>/` para generar o completar letras de canciones dentro de la app.
- Generacion de portadas: el zip precompilado de Stable Diffusion 1.5 para QNN se ejecuta en la NPU Snapdragon 8 Elite Gen 5 para crear imagenes de portada a partir de un prompt.
- Distribucion y verificacion de artefactos: el fichero `SHA256SUMS` con 48 entradas permite a los clientes validar la integridad de cada peso descargado antes de cargarlo en memoria.
- Replicacion de un entorno de inferencia movil: los ficheros de runtime NPU y los packs permiten reconstruir el pipeline completo de la app (descarga, verificacion, carga y ejecucion) en un dispositivo Android compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada. Por componente, ACE-Step 1.5 turbo Q8_0 ocupa unos 2,55 GB de pesos, el LM de 1,7B Q8_0 unos 1,98 GB, el LM de 0,6B Q8_0 unos 0,71 GB, el codificador Qwen3-Embedding-0.6B unos 0,78 GB y el VAE BF16 unos 0,34 GB.
- El pack YuE2 para Android suma aproximadamente 8,66 GB de ficheros, con `ar_f16.bin` (2,82 GB) y `nar_f16.bin` (2,93 GB) como mayores consumidores.
- Los packs de letras Geode ocupan unos 3,12 GB (Qwen3.5-4B) y 2,66 GB (Gemma 4 E2B).
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en NPU Hexagon (Snapdragon 8 Elite Gen 5 para el modelo QNN de SD 1.5) y en Apple Silicon mediante MLX, no a GPU de servidor.
- Cabe en GPU consumer: no disponible como dato explicito; por tamano de pesos, los componentes individuales de ACE-Step 1.5 en Q8_0 caben en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp/GGUF para los ficheros del directorio raiz, runtime Geode para los packs Android, MLX para iOS, QNN/ONNX Runtime para el modelo de portada y el runtime FastRPC/CDSP para la NPU Hexagon.
- Latencia y throughput estimados: no disponible. El README indica que el DiT turbo de ACE-Step 1.5 usa 8 pasos por defecto frente a 50 pasos en la variante SFT, lo que reduce el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MusicBrewer (este repo) | 662.884.352 (agregado) | no disponible | GGUF, safetensors, ONNX, Geode, MLX | no disponible | Hugging Face, 1854 descargas |
| Serveurperso/ACE-Step-1.5-GGUF | no disponible | no disponible | GGUF | no disponible | Upstream citado como respaldo |
| Maximilian228/Geode-YuE2 | no disponible | no disponible | binarios Geode | no disponible | Upstream citado como respaldo |
| Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder | no disponible | no disponible | Geode Q4 | no disponible | Upstream citado como respaldo |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es un espejo de distribucion, no un modelo entrenado: no debe evaluarse como una unica arquitectura ni citarse como tal.
- La licencia no esta declarada en el Hub; cada peso mantiene la licencia de su repositorio de origen, por lo que el uso comercial requiere revisar fichero a fichero (ACE-Step, YuE2, Qwen3.5, Gemma 4, Stable Diffusion 1.5 y Qualcomm AI Hub).
- El README senala que el pack de letras Gemma 4 E2B se sirve unicamente desde este espejo, lo que implica una dependencia de disponibilidad de un unico punto.
- Los ficheros opcionales `ar_q4.bin`, `geode.ar_q4.json`, `nar_q8.bin` y `geode.nar_q8.json` no estan espejados y la app no los referencia; no deben asumirse disponibles.
- Los dos ficheros de "Fewer refusals" de Gemma 4 E2B no son cargados por la aplicacion segun el README.
- El modelo de portada SD 1.5 esta precompilado para Snapdragon 8 Elite Gen 5 en w8a16; no es portable a otras NPU sin recompilacion.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limites de contexto.
- El repositorio ocupa 53,7 GB; la descarga completa en movil requiere gestion de almacenamiento y verificacion de checksums.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MusicForge/MusicBrewer
- Upstream ACE-Step 1.5 GGUF: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Respaldo ACE-Step 1.5 GGUF: https://huggingface.co/IVAdev/ace-step-1.5-gguf
- Upstream Geode YuE2: https://huggingface.co/Maximilian228/Geode-YuE2
- Respaldo Geode Qwen3.5-4B: https://huggingface.co/Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder
- Qualcomm AI Hub (origen del modelo SD 1.5 QNN, version v0.69.0): no disponible como URL en la informacion proporcionada
