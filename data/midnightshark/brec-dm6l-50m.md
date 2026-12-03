# Midnightshark/BReC-DM6L-50M

## Resumen

BReC-DM6L-50M es un modelo de lenguaje de 50 millones de parámetros desarrollado por Midnightshark (repositorio GitHub Mid-NIGHTSHARK/BReC-DM6L) que implementa una arquitectura híbrida denominada Byte-Recurrent Dual-Memory Hybrid. Combina atención por ventana deslizante (SWA-128) con RoPE, atención global sin codificación posicional (Global-NoPE) con sumideros de atención aprendibles, y una capa de Gated DeltaNet como preludio asociativo. El modelo opera sobre bytes con una cabeza de caracteres composicional (CharHead-16k) y un vocabulario MorphChar-16384 de 16.384 entradas.

El modelo se entrenó en un único paso sobre 1.500 MB (aproximadamente 0,51 mil millones de tokens) con una ventana de contexto estricta de 2 KB, todo ello en un único Apple Mac Studio M4 Max. A pesar de ese contexto de entrenamiento tan reducido, el autor reporta extrapolación a 16K bytes (8 veces la ventana de entrenamiento) con una puntuación de 0,4597 en el benchmark Code 16K. Esta capacidad de extrapolación y su reducida caché KV (2.233 KB en FP16 a 8 KB, 6,47 veces menor que un transformer denso de 18M de parámetros) son los aspectos técnicamente más relevantes del modelo.

La relevancia actual del modelo reside en su enfoque de eficiencia extrema: demuestra que arquitecturas híbridas con memoria dual y atención compartida pueden mantener capacidades de razonamiento algorítmico (99,0% en tareas de razonamiento sin solapamiento de hash de entrenamiento) con un coste computacional y de memoria muy reducido. Está pensado como banco de pruebas de arquitecturas, no como modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: SWA-128 RoPE + Global-NoPE con attention sinks + Gated DeltaNet + CharHead-16k |
| Parámetros totales | 50.281.313 (inferencia: 50.019.169; el resto es una cabeza MTP auxiliar solo de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento: <= 2 KB; extrapolación evaluada hasta 16 KB |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor reporta decodificación compilada en BF16) |
| Idiomas soportados | No disponible (modelo a nivel de byte, sin lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); tokenizer.json (formato Tokenizers) |

## Arquitectura y entrenamiento

La arquitectura DM6L consta de 6 capas organizadas en cuatro bloques funcionales. La capa 0 (local_0) combina una convolución causal depthwise Canon-k4, atención por ventana deslizante SWA-128 con RoPE y una FFN con activación ReLU², actuando como fuente de residuo V0. Le sigue un preludio asociativo (FG2-GDN+) implementado como Gated DeltaNet desacoplado de 8 cabezas con dimensión de cabeza 32. La capa 1 (local_1) aplica SWA-128 con mezcla de residuo V0. Las capas 2 y 3 (global_0 y global_1) implementan atención Global-NoPE con KV compartida, sumideros de atención aprendibles y escalado logarítmico SSMax (alpha * log(n)), manteniendo un único par KV global compartido entre las 6 capas. Las capas 4 y 5 (local_2 y local_3) refinan con SWA-128 y mezcla de residuo V0.

La cabeza de salida es composicional (CharHead-16k): un vocabulario MorphChar-16384 atómico a nivel de dígito más un residuo a nivel de byte controlado por una compuerta acotada char_alpha = 2 * sigmoid(char_alpha_logit) en el rango (0, 2.0). El entrenamiento se realizó en un único paso sobre 1.500 MB (aproximadamente 0,51 mil millones de tokens) con contexto estrictamente <= 2 KB en un Apple Mac Studio M4 Max. No se documenta en la información disponible el uso de RLHF, DPO ni la composición detallada del dataset. La innovación técnica principal es la combinación de memoria dual (asociativa vía DeltaNet y global vía atención compartida) con atención global sin posición y escalado logarítmico, que permite la extrapolación de contexto más allá de la ventana de entrenamiento.

## Capacidades

- Generación de texto a nivel de byte con tokenización composicional MorphChar-16384.
- Razonamiento algorítmico verificado: 99,0% (198/200) en tareas sin solapamiento de hash de entrenamiento, con multi_digit_add 100%, var_trace 100% y mod_chain 97%.
- Extrapolación de contexto: evaluado hasta 16 KB (8 veces la ventana de entrenamiento de 2 KB).
- Procesamiento de código: puntuaciones reportadas en Code 2K, 4K, 8K y 16K.
- Capacidad de modelado de lenguaje general medida en WikiText-103 (BPB 1,4668).
- Razonamiento de sentido común y conocimiento básico evaluado en suites zero-shot (SciQ, ARC-Easy, WinoGrande, HellaSwag, LAMBADA, PIQA).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo a nivel de byte sin idiomas declarados).
- Capacidades especiales: modo thinking, visión o audio no disponibles.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para estudiar la interacción entre atención por ventana deslizante, atención global compartida y Gated DeltaNet en un presupuesto de 50M de parámetros, con código PyTorch autocontenido en el repositorio.
- Validación de extrapolación de contexto: útil para experimentos que comparan el rendimiento en 2K, 4K, 8K y 16K bytes con una ventana de entrenamiento de 2 KB, gracias a las métricas Code 2K/4K/8K/16K publicadas.
- Evaluación de eficiencia de caché KV: su caché de 2.233 KB en FP16 a 8 KB permite estudiar estrategias de compresión de memoria en entornos con recursos limitados frente a un transformer denso de control.
- Razonamiento algorítmico de juguete: tareas de suma multi-dígito, trazado de variables y cadenas modulares con alta fiabilidad reportada, útil para probar pipelines de verificación simbólica.
- Despliegue en hardware de consumo y Apple Silicon: con 50M de parámetros y 0,2 GB de repositorio, cabe en cualquier GPU consumer y en un Mac, lo que facilita prototipado local sin infraestructura dedicada.
- Educación y demostraciones: el notebook de Colab interactivo y el checkpoint Instruct permiten mostrar el funcionamiento de una arquitectura híbrida byte-recurrente en cursos o talleres.
- Experimentos de tokenización byte-level: el vocabulario MorphChar-16384 con residuo de byte permite investigar tokenizadores composicionales en lugar de BPE convencional.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Code 2K Full | 0,6147 |
| Code 4K | 0,5187 |
| Code 8K | 0,4825 |
| Code 16K (8x) | 0,4597 |
| Edu 2K Full | 1,1801 |
| Razonamiento algorítmico zero-leak (0/200 solapamiento) | 99,0% (198/200) |
| multi_digit_add | 100,0% |
| var_trace | 100,0% |
| mod_chain | 97,0% |
| WikiText-103 BPB (test completo) | 1,4668 |
| SciQ (1k completo) | 71,1% |
| ARC-Easy (2.376 completo) | 38,4% |
| WinoGrande (1.267 completo) | 49,5% |
| HellaSwag-1k | 31,2% (34,3% normalizado por byte) |
| LAMBADA-1k | 12,2% |
| PIQA-1k | 56,5% |
| Caché KV FP16 a 8 KB | 2.233 KB (6,47x menor que control denso 1:1 de 18M) |
| Throughput decodificación BF16 compilado 8K en M4 Max | 833 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en FP16 para los 50M de parámetros; el repositorio ocupa 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta entrenamiento y decodificación en Apple Mac Studio M4 Max (Apple Silicon).
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante el script brec_dm6l_torch.py incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 833 tok/s en decodificación BF16 compilada a 8K de contexto en M4 Max, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BReC-DM6L-50M | 50M | Entrenamiento <= 2 KB; extrapolación a 16 KB | Apache 2.0 | Hugging Face + GitHub | Arquitectura híbrida byte-recurrente; benchmarks propios |
| Transformer denso de control (18M, citado por el autor) | 18M | No disponible | No disponible | No disponible | Usado como referencia de caché KV; 6,47x mayor caché a 8 KB |
| Alternativas de 50M de parámetros | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de comparativas con modelos de la misma categoría en la información proporcionada; el único control de referencia es el transformer denso de 18M citado por el autor para la métrica de caché KV.

## Limitaciones y advertencias

- Ventana de entrenamiento muy reducida (<= 2 KB): el rendimiento en contextos largos depende de extrapolación y degrada progresivamente (Code 2K 0,6147 frente a Code 16K 0,4597).
- Rendimiento general bajo en suites zero-shot: LAMBADA-1k 12,2%, HellaSwag-1k 31,2%, ARC-Easy 38,4%, WinoGrande 49,5%; no es adecuado como modelo de propósito general.
- Entrenado sobre solo ~0,51 mil millones de tokens: alta probabilidad de alucinación y conocimiento factual muy limitado.
- Idiomas soportados no declarados; al operar a nivel de byte no hay garantía de calidad multilingüe.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción; se recomienda tratarlo como artefacto de investigación.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento extendido.
- Dependencia de un script PyTorch específico (brec_dm6l_torch.py) para la carga; no hay integración con frameworks de serving estándar.
- El checkpoint Instruct es un artefacto separado; el modelo base no está alineado para instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-50M
- Checkpoint Instruct: https://huggingface.co/Midnightshark/BReC-DM6L-50M-Instruct
- Repositorio GitHub: https://github.com/Mid-NIGHTSHARK/BReC-DM6L
- Demo interactiva (Google Colab): https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_50M_Demo.ipynb
