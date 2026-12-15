# faelfernandes/Qwen4-35B-A3B-NeonMetal-HINT4L

## Resumen

Qwen4-35B-A3B-NeonMetal-HINT4L es un checkpoint experimental del modelo Qwen4-35B-A3B en formato propietario RFRT v1, publicado por el usuario faelfernandes y empaquetado específicamente para el motor de inferencia NeonMetal (Zig + Metal 4) sobre Apple Silicon. El modelo base es un transformer híbrido MoE de 35B parámetros totales y 3B activos, con 40 capas (30 Gated DeltaNet y 10 de atención completa QSA), 256 expertos enrutados con top-8, torre de visión de 27 capas y un drafter especulativo DFlash-2 embebido.

La relevancia del checkpoint radica en su estrategia de cuantización híbrida: el tronco denso y las capas compartidas usan HINT8-PC (8 bits con transformada FWHT), mientras que los 256 expertos MoE usan HINT4L (NF4 a 4,125 bits por peso), lo que permite ejecutar el modelo completo en unos 12,59 GiB de VRAM activa dentro de un presupuesto de memoria unificada de 24 GiB en un Apple M5. Es un artefacto de nicho, en fase beta, orientado a despliegue local en macOS con Metal 4 y no compatible con GPUs convencionales ni con Apple Silicon anterior al M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas Gated DeltaNet + 10 capas QSA full attention), 40 capas, hidden_size 2048, vocab_size 248320 |
| Parametros totales | 35B (denominación del modelo base; no se detalla desglose exacto) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados, ff=512, shared=512) |
| Longitud de contexto | Hasta 1M posicional nativo; perfil objetivo de 256K (262.144 tokens) en M5 de 24 GB |
| Tipos de cuantizacion | HINT8-PC (int8 + FWHT) en tronco y capas compartidas; HINT4L (NF4_I8 B256, 4,125 bpw) en expertos MoE; KV cache INT8 con spill a SSD |
| Idiomas soportados | Inglés y multilingüe (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (formato propietario del motor NeonMetal); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal Gated DeltaNet (30 de 40) con capas de atención completa QSA (10 de 40), sobre un MoE de 256 expertos con enrutamiento top-8 y una dimensión de feed-forward de 512 por experto más 512 compartidos. Incluye además una torre de visión de 27 capas, tablas Engram de n-gramas y un drafter DFlash-2 de difusión por bloques para decodificación especulativa en cascada. El checkpoint pesa 43,0 GB en disco (40,07 GiB) y contiene 2.099 tensores empaquetados con flags que indican hint8_pc, ple, vision, dflash2 y pesos no atados.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF, DPO u otras etapas de alineamiento. El checkpoint es una conversión y reempaquetado de pesos de ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit y RadixArk/Qwen4-35B-A3B-Dflash2, no un entrenamiento nuevo. La innovación técnica destacable es la cuantización mixta por componente: HINT8-PC en el tronco para preservar fidelidad y HINT4L en los expertos MoE para reducir a la mitad su huella, junto con un pool KV LRU en memoria compartida con derrame a SSD (MFlash-Metal) que mantiene unos 390 MiB de KV caliente para 256K de contexto.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas cargada bajo demanda.
- Decodificación especulativa con DFlash-2 y SuffixDecoding en cascada para acelerar la generación.
- Contexto largo de hasta 256K tokens en el perfil verificado para M5 de 24 GB.
- Soporte multilingüe declarado, aunque solo el inglés está listado explícitamente.
- Tablas Engram de n-gramas en CPU vía mmap para memoria externa de patrones.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en MacBook Pro M5: el modelo cabe en 12,59 GiB de VRAM activa con 256K de contexto, lo que permite sesiones largas sin conexión a la nube y con persistencia de KV en SSD entre sesiones.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 256K y torre de visión permite procesar informes, capturas o PDFs renderizados en una sola pasada, cargando la visión solo cuando hay una petición con imagen.
- Prototipado de agentes con memoria de largo plazo: las tablas Engram en CPU (20,27 GiB vía mmap) y el KV persistente en disco permiten mantener estado entre interacciones sin consumir VRAM adicional.
- Investigación en cuantización híbrida: el checkpoint sirve como referencia reproducible para evaluar el impacto de HINT4L en expertos MoE frente a HINT8-PC en el tronco, con métricas de velocidad y VRAM publicadas.
- Generación de código asistida en local para desarrolladores con hardware Apple: la decodificación especulativa DFlash-2 ofrece 31-44 tok/s en M5, suficiente para autocompletado interactivo sin enviar código a servicios externos.
- Evaluación de motores de inferencia alternativos: útil para comparar NeonMetal frente a llama.cpp u oMLX en tareas de contexto largo, dado que el autor documenta cuellos de botella y mejoras concretas (reducción de VRAM de 20 GiB a 12,59 GiB, eliminación de swap).
- Despliegue experimental en estaciones Mac Studio M5 Ultra: con 64-512 GB de memoria unificada y ~1,2 TB/s de ancho de banda, el modelo puede residir al 100% en RAM con 256 slots de expertos y alcanzar 180-280+ tok/s estimados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de rendimiento del motor en Apple M5 de 24 GB:

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificación | 31-44 tok/s | HINT8-PC tronco + HINT4L MoE + DFlash-2 K=3 |
| VRAM activa | 12,59 GiB | Con --expert-slots 152 |
| Perfil de contexto | 256K (262.144 tokens) | MFlash-Metal LRU hot-block pool |
| KV cache en VRAM | ~390 MiB | Pool caliente + spill a SSD |
| Arranque en frío | 2,3-4,3 s | Sin swap |
| Huella de visión | 0 B en reposo | Carga bajo demanda |
| M5 Pro / M5 Max (estimado) | ~70-140 tok/s | 100% residente en RAM |
| M5 Ultra (estimado) | ~180-280+ tok/s | 100% residente en RAM |

## Requisitos de hardware

- VRAM activa medida: 12,59 GiB en Apple M5 de 24 GB con --expert-slots 152; el resto de pesos (Engram, 20,27 GiB) reside en CPU vía mmap.
- Requisito de plataforma: Apple M5 o superior con Metal 4 NAX y macOS 26+. Los chips M1, M2, M3 y M4 (Metal 3) no están soportados en la ruta Metal 4 NAX.
- Alternativa en M1-M4: usar llama.cpp u oMLX, aunque el formato RFRT v1 no es directamente compatible con esos motores.
- Configuraciones estimadas: M5 16 GB viable bajando --expert-slots a 64-80 (~12-22 tok/s); M5 Pro/Max con 32-128 GB y 300-600 GB/s (~70-140 tok/s); M5 Ultra con 64-512 GB y ~1,2 TB/s (~180-280+ tok/s).
- Despliegue: exclusivamente mediante el motor NeonMetal (repositorio faelsete/neonmetal). No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp con este checkpoint.
- Latencia: arranque en frío de 2,3-4,3 s en M5 24 GB; throughput de 31-44 tok/s en decodificación con DFlash-2 K=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NeonMetal-HINT4L | 35B totales / 3B activos | 256K perfil (1M nativo) | Apache 2.0 | RFRT v1 / NeonMetal (Apple M5+) | HF, 0 descargas, experimental |
| ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit | 35B / 3B activos | No disponible | No disponible | MLX 8-bit / MLX | HF (modelo base del checkpoint) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B activos | No disponible | No disponible | Safetensors / varios | HF (modelo base del checkpoint) |
| Qwen4-35B-A3B estándar | 35B / 3B activos | 1M nativo | Apache 2.0 (según repo) | Safetensors / GGUF | HF (referencia upstream) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento beta/experimental bajo pruebas activas: el autor advierte de posibles errores y de que el formato RFRT v1 y las flags de CLI pueden cambiar sin garantía de compatibilidad hacia atrás antes de la versión 1.0.
- Dependencia total del motor NeonMetal y de Apple M5 o superior: no es ejecutable en GPUs NVIDIA/AMD ni en Apple Silicon M1-M4 por la ruta Metal 4 NAX.
- La cuantización HINT4L en expertos MoE (4,125 bpw) puede degradar la calidad respecto al modelo en 8 bits o en precisión completa; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni informes independientes de calidad.
- Riesgo de alucinación no evaluado: no hay datos de benchmarks de razonamiento, matemáticas o código.
- Idiomas: solo inglés listado explícitamente; el soporte multilingüe está declarado pero sin cobertura detallada.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia de un motor en desarrollo limitan su viabilidad en producción.
- El modelo base y los checkpoints de los que deriva no documentan en esta ficha sus propios términos ni datasets, por lo que conviene verificar las licencias y condiciones de los repositorios upstream antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/faelfernandes/Qwen4-35B-A3B-NeonMetal-HINT4L
- Motor NeonMetal: https://github.com/faelsete/neonmetal
- Modelo base 1: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Modelo base 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- llama.cpp (alternativa en M1-M4): https://github.com/ggml-org/llama.cpp
