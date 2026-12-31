# ebfio/Hy4-NVFP4-FLARE

## Resumen

Hy4-NVFP4-FLARE es un paquete de despliegue preparado por el usuario ebfio que adapta el modelo multimodal Hy4 de Tencent (familia Hunyuan) a un núcleo de ejecución propio denominado Flare, orientado específicamente a la arquitectura SM103 de NVIDIA y a la DGX Station GB300. El modelo base es un transformer disperso (MoE) de 78 capas —1 capa densa y 77 capas MoE con 256 expertos enrutados, top-8, más un experto compartido— acompañado de un codificador visual de 40 capas (`hy_v4_vl`) y un borrador de decodificación especulativa DFly2 de 5 capas.

La relevancia principal reside en que no es un modelo entrenado desde cero, sino una distribución de pesos cuantizados en NVFP4 junto con kernels CUDA compilados para SM103 y grafos de ejecución capturados. Añade capacidades multimodales completas (texto, imagen y vídeo H.264 mediante NVDEC por hardware), decodificación especulativa con `k = 6` y un pool de KV de 1.048.576 tokens repartidos entre memoria HBM3e y la memoria Grace del sistema.

Conviene señalar desde el principio que estos ficheros **no son cargables** por Transformers, vLLM, SGLang ni llama.cpp: requieren el binario `flare` compilado para aarch64 y un parche específico sobre el repositorio de inferencia de NVIDIA. Para pesos NVFP4 estándar debe utilizarse la réplica original `RedHatAI/Hy4-NVFP4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder; backbone de 78 capas (1 densa + 77 MoE), enrutado top-8 sobre 256 expertos + 1 experto compartido; vision encoder `hy_v4_vl` de 40 capas; borrador especulativo DFly2 de 5 capas |
| Parametros totales | no disponible (el repositorio ocupa 434,8 GB en disco, incluye pesos, kernels y grafos) |
| Parametros activos | no disponible |
| Longitud de contexto | Pool KV de 1.048.576 tokens (549.824 en VRAM HBM3e + 498.752 en RAM Grace); ventana de caracteristicas de imagen de 8.192 tokens |
| Tipos de cuantizacion | NVFP4 (formato NVFP4 4-over-6 dinamico, descrito como 100 % sin perdidas), con compresion 4 bits `csf_tma_v2` |
| Idiomas soportados | en, zh |
| Licencia | `tencent-hy-license-v1.0` |
| Formato de pesos | Formato propietario del runtime Flare (pesos preparados + kernels CUDA SM103 + grafos capturados); no safetensors, no GGUF |

## Arquitectura y entrenamiento

El backbone sigue un diseño MoE de tipo `512×16_2×1` con multicast de 2 CTAs: 78 capas donde la primera es densa y las 77 restantes son MoE con 256 expertos enrutados (top-8) y un experto compartido adicional, lo que reduce el número de parámetros activos por token frente al total. La cuantización NVFP4 se aplica de forma dinámica con una ratio 4-over-6 declarada sin pérdidas, junto a un clamp SwiGLU de ±10,0 y compresión inline de 4 bits. Las búsquedas de atención se abordan con un esquema `mrope` 3D con dimensiones `[12, 10, 10]`, pensado para la codificación posicional multimodal.

El codificador visual `hy_v4_vl` tiene 40 capas y captura seis grafos CUDA `VISION` con capacidades de 64, 256, 1.024, 4.096, 8.192 y 16.384 parches, cuatro ranuras concurrentes de características y un tamaño de característica de parche de 768. Para vídeo se emplea un decodificador H.264 MP4 por hardware NVDEC (2 fps, entre 2 y 1.024 fotogramas, resolución entre 4K y 4,19M píxeles), inicializado antes del movilizador de 8 SM para evitar interbloqueos del driver `libnvcuvid`. El paquete incluye además un borrador DFly2 de 5 capas con atención privada y decodificación especulativa con `k = 6`, con verificación empaquetada y activación adaptativa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF, DPO o ajuste por refuerzo del modelo base. La credencial de referencia más precisa es que los pesos derivan de `tencent/Hy4` a través de la revisión `88e74418d42f061b06c2b99e23e5a0a8df9c1fa3` de `RedHatAI/Hy4-NVFP4`.

## Capacidades

- Generación de texto y razonamiento multimodal (`image-text-to-text`): texto puro, imágenes y vídeo como entrada.
- Reconocimiento de texto en imagen (OCR) y descripción de formas geométricas en una imagen individual.
- Comparación y recuento sobre múltiples imágenes (la prueba documentada distingue etiquetas `ALPHA`/`OMEGA`).
- Comprensión de vídeo H.264 MP4 mediante decodificación NVDEC por hardware, con reconocimiento cronológico de escenas y OCR sobre fotogramas.
- Razonamiento matemático, con un modo de pensamiento que emplea etiquetas think con el sufijo `:opensource`.
- Llamadas a herramientas (`HY_ARGUMENT_TAGS`) con salida en JSON y SSE, y soporte de gramática estricta en la decodificación.
- Log-probabilidades de prompt por `teacher forcing` mediante grafos `SCORED_PREFILL`.
- Decodificación especulativa integrada (DFly2, `k = 6`) con aceptación documentada del 76,22 % en profundidad 1 para concurrencia 1 y 2, y 79,01 % en concurrencia 4.
- Idiomas: inglés y chino; no hay evidencia de soporte para castellano.

## Casos de uso

- Procesamiento de documentos escaneados: el codificador visual de 40 capas con seis grafos `VISION` hasta 16.384 parches permite extraer texto y estructura de páginas individuales o de lotes de hasta cuatro imágenes concurrentes (`--image-concurrency 4`).
- Análisis de vídeo industrial o de vigilancia: la decodificación NVDEC por hardware con 2 fps y hasta 1.024 fotogramas permite resumir cronológicamente una secuencia y reconocer rótulos sin cargar la decodificación en CPU; en la prueba documentada el reconocimiento de tres escenas se resolvió en 3,16 s.
- Asistentes con herramientas en producción: el soporte de `HY_ARGUMENT_TAGS` en JSON y SSE, junto con gramática estricta, encaja en agentes que deben emitir llamadas a funciones de forma parseable sin postprocesado heurístico.
- Evaluación de largo contexto: un pool KV de 1.048.576 tokens, repartido entre HBM3e y RAM Grace sobre NVLink-C2C, permite casos de resumen o consulta sobre corpus extensos que no cabrían en una configuración estándar de GPU única.
- Servicio de alto rendimiento en GB300: los datos del autor reportan 75,98 tok/s de mediana en decodificación con concurrencia 1 (cuatro dominios), 95,56 tok/s con concurrencia 4 y picos de 114,48 tok/s en código, lo que lo hace adecuado para cargas interactivas con SLA exigente.
- Prefill masivo de prompts: el movilizador selectivo de 8 SM con TMA sobre memoria Grace sostiene entre 7.524 tok/s (8K) y 6.655 tok/s (128K), útil en pipelines de clasificación o extracción por lotes con prompts largos.
- Calculo de log-probabilidades para evaluación y reward modeling: los grafos `SCORED_PREFILL` permiten puntuar respuestas forzadas con el modelo fuera de bucle generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente documenta métricas de rendimiento de inferencia propias:

| Metrica | Valor |
|---|---|
| Decodificacion C = 1 (mediana en 4 dominios) | 75,98 tok/s (+19,1 % frente a `v4`) |
| Decodificacion C = 2 | 84,03 tok/s (pico 114,48 tok/s en codigo) |
| Decodificacion C = 4 | 95,56 tok/s (pico 109,72 tok/s en herramientas) |
| Prefill 8K / 16K / 32K / 64K | 7.524 / 7.420 / 7.309 / 7.107 tok/s |
| Aceptacion DFly2 (profundidad 1, C = 1 y 2) | 76,22 % (64,47 % global) |
| Tiempo de reconocimiento de video demostrativo | 3,16 s (H.264 MP4, tres escenas) |

## Requisitos de hardware

- Hardware objetivo declarado: una única NVIDIA DGX Station GB300 (`SM103`), con 250,7 GiB de HBM3e y 496 GiB de LPDDR5X Grace unidas por NVLink-C2C; el autor indica explícitamente que no requiere GPU RTX acompañante.
- Huella del núcleo de ejecución: 404,84 GiB repartidos en el sistema (`gb300-tp1-202612290656`).
- VRAM: 549.824 tokens de KV pool residen en HBM3e y 498.752 en la memoria anfitriona Grace.
- No cabe en GPUs de consumo (RTX 4090 y similares): el tamaño del repositorio (434,8 GB) y los kernels SM103 impiden su carga en arquitecturas consumer.
- Opciones de despliegue: solo el binario `flare` compilado para `aarch64` (sha256 `c326ed97e4b9758fcffc18c12efe22effa12d95ab71d90da7b1db50a8f698a9b`), construido desde `NVIDIA/hyperflare-inference@ec667095` con el parche `recipe/hy4-inference-v5.patch`. vLLM, SGLang, llama.cpp, TGI y Ollama no pueden cargar estos ficheros.
- Latencia y throughput: ver la tabla de benchmarks; el prefill de un prompt de 8K tarda 1,09 s y uno de 64K, 9,22 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | disponibilidad |
|---|---|---|---|---|---|
| Hy4-NVFP4-FLARE (este) | no disponible (backbone 78 capas, 256 expertos top-8) | 1.048.576 tokens de KV pool | Runtime Flare propietario | `tencent-hy-license-v1.0` | Solo GB300 / SM103 con binario `flare` |
| RedHatAI/Hy4-NVFP4 | no disponible | no disponible | Compressed-tensors NVFP4 | No disponible | Pesos estándar, cargables en frameworks habituales |
| tencent/Hy4 | no disponible | no disponible | Pesos originales | `tencent-hy-license-v1.0` | Checkpoint base de Tencent |

Los dos modelos comparables provienen del mismo linaje (Hy4 de Tencent), por lo que la diferencia real es la optimización de ejecución y el confinamiento al hardware SM103. No se dispone de resultados de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- Portabilidad nula: los pesos van atados a kernels SM103 y grafos CUDA capturados; no hay ruta de ejecución en transformadores estándar ni en GPU de otras generaciones.
- Licencia `tencent-hy-license-v1.0`: es una licencia propia, no una licencia abierta homologada; conviene revisar el texto completo antes de cualquier uso comercial.
- Solo inglés y chino documentados; no hay evidencia de calidad en castellano.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones estándar (MMLU, HumanEval, GSM8K ni equivalentes) ni métricas de fidelidad multimodal.
- El rendimiento reportado (75,98 a 102,28 tok/s) procede de pruebas del propio autor con el runtime optimizado; no es directamente trasladable a otras configuraciones.
- El texto de la model card incluye etiquetas think con el sufijo `:opensource`; esto implica que el modelo puede emitir razonamiento interno que debe filtrarse antes de exponer la respuesta al usuario final.
- El tamaño del repositorio (434,8 GB) y la dependencia de NVDEC (`libnvcuvid`) añaden requisitos de almacenamiento y de drivers específicos de NVIDIA.
- El proyecto lleva pocos días publicado (creado el 28 de diciembre de 2026) y cuenta con 1 me gusta y 0 descargas: no existen validaciones independientes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE
- Revisión de producción `gb300`: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/tree/gb300
- Binario `flare` aarch64: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/tree/main/bin/linux-aarch64
- Parche de inferencia v5: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/blob/main/recipe/hy4-inference-v5.patch
- Runtime HyperFlare de NVIDIA (citado en la model card): https://github.com/NVIDIA/hyperflare-inference
- Modelo base Tencent Hy4: https://huggingface.co/tencent/Hy4
- Pesos NVFP4 estándar de Red Hat AI: https://huggingface.co/RedHatAI/Hy4-NVFP4
