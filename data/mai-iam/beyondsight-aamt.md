# Mai-iaM/BeyondSight-aamt

## Resumen

BeyondSight es una familia de veinte modelos empaquetados en el formato propietario `.aamt`, distribuida por Mai-iaM (AsAManThinks Research) y ejecutable localmente mediante el runtime `@asamanthinks/aamt` sobre WebGPU. El paquete incluye catorce modelos de lenguaje y razonamiento (desde 0,6B hasta 125B parámetros, con cuantizaciones ternarias, 1-bit e int4) y seis modelos de difusión visual (Glimpse/Glimmer DiT, Vista DiT, Alta DiT, Encoder 4B, Alta Encoder 8B y VAE Flux2). La propuesta central es el despliegue on-device de modelos de gran tamaño mediante pesos de muy baja precisión: un MoE de 125B ocupa 52,34 GB y un denso de 27B en ternario cabe en 10,50 GB.

La familia deriva de varios modelos base: Qwen3-8B y Qwen3-1.7B para los modelos GaIaN e InnerSight, Ternary Bonsai 2 de Prism ML (4B y 27B, reempaquetados sin pérdida desde sus GGUF) para InnerSight 2 4B y Flow 3, Qwen4-35B-A3B para Flow 4 e Ideogram 4.6 dev para Alta DiT. Los modelos de 27B y superiores emplean atención híbrida (gated DeltaNet más atención completa) y los MoE incorporan un sidecar MTP (multi-token prediction) para decodificación especulativa.

La relevancia actual reside en la combinación de cuantización extrema (1-bit y ternaria) con un runtime WebGPU que evita dependencias de CUDA, y en un modelo de licencia con puerta de acceso: uso personal y académico gratuito, evaluación comercial limitada a 60 días y licencia comercial de pago. El repositorio ocupa 148,9 GB y no registra descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (gated DeltaNet + atención completa) en los modelos de 27B; MoE en Flow 4 y OverFlow; DiT para difusión visual |
| Parámetros totales | 0,6B a 125B según el modelo del paquete |
| Parámetros activos | 3B en Flow 4 (35B totales); no disponible para OverFlow |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 1-bit, ternaria, int4, f32 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | beyondsight-model-license-1.0 (acceso con puerta; uso comercial previa licencia) |
| Formato de pesos | `.aamt` (runtime propietario `@asamanthinks/aamt`); los modelos base de origen están en GGUF y safetensors |

## Arquitectura y entrenamiento

Los modelos de lenguaje de la familia se apoyan en Qwen3 (8B y 1.7B) como base para GaIaN, NightOwl e InnerSight, y en Ternary Bonsai 2 de Prism ML para InnerSight 2 4B y Flow 3, reempaquetados sin pérdida desde sus GGUF originales con un grupo de escala más fino. Los modelos de 27B (Nomad, Ezmarelda, Flow 2 y Flow 3) usan atención híbrida que combina gated DeltaNet con atención completa, lo que reduce el coste de atención en contextos largos. Flow 4 es un MoE de 35B con 3B activos derivado de Qwen4-35B-A3B, y OverFlow es un MoE de 125B con paginación desde SSD.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Los MoE Flow 4 y OverFlow incluyen un sidecar MTP de 0,50 GB y 0,74 GB respectivamente, que habilita decodificación especulativa multi-token. El stack visual emplea arquitecturas DiT (Glimpse/Glimmer, Vista y Alta) con un VAE Flux2 en f32 y codificadores de texto int4 derivados de Qwen3-VL-8B en el caso de Alta Encoder.

## Capacidades

- Generación de texto y razonamiento general con GaIaN (8B ternario) e InnerSight 2 4B.
- Especialización por experto: GaIaN CodeExpert para código, MathExpert para matemáticas y UnityCSharpExpert para C# y Unity.
- Modelos de gran escala on-device: Nomad y Ezmarelda (27B, 1-bit), Flow 2/3 (27B ternario) y OverFlow (125B MoE paginado).
- Decodificación especulativa mediante sidecar MTP en Flow 4 y OverFlow.
- Generación de imágenes con Glimpse/Glimmer DiT, Vista DiT y Alta DiT (basado en Ideogram 4.6 dev).
- Codificación de texto e imagen con Encoder 4B y Alta Encoder 8B (Qwen3-VL-8B).
- Borrador rápido de 0,6B en int4 (GaIaN Draft, 470 MB) para acelerar generación.
- Ejecución local sobre WebGPU sin CUDA.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: GaIaN CodeExpert (8B ternario, 3,07 GB) permite autocompletado y revisión en el portátil del desarrollador sin enviar código a servicios externos, con un coste de VRAM compatible con GPUs de consumo.
- Tutoría de matemáticas y verificación de ejercicios: GaIaN MathExpert está ajustado específicamente para razonamiento numérico y puede desplegarse en entornos educativos con hardware modesto gracias a sus 3,07 GB.
- Desarrollo de videojuegos en Unity: GaIaN UnityCSharpExpert cubre generación de scripts C#, patrones de Unity y depuración, integrándose en el flujo de trabajo del estudio sin dependencia de la nube.
- Generación de imágenes en dispositivo: Alta DiT (9,3B int4, 5,83 GB) y Vista DiT permiten crear ilustraciones y assets visuales localmente, útil en flujos creativos con requisitos de privacidad.
- Prototipado de agentes con modelos grandes en una sola máquina: Flow 4 (35B con 3B activos, 23,02 GB) ofrece capacidad de razonamiento de un MoE grande con un coste de cómputo por token bajo, adecuado para pipelines de agentes multi-paso.
- Procesamiento de documentos con contexto extenso: OverFlow (125B MoE, 52,34 GB) paginado desde SSD permite ejecutar un modelo de gran escala en estaciones de trabajo con VRAM limitada, aunque con latencia mayor por la paginación.
- Aceleración de inferencia interactiva: GaIaN Draft (0,6B int4, 470 MB) actúa como modelo borrador para decodificación especulativa junto a los modelos GaIaN de 8B, reduciendo la latencia percibida en chat.
- Evaluación comparativa de cuantizaciones: el comando `aamt bench` genera tarjetas de rendimiento por máquina, útil para equipos que comparan 1-bit, ternario e int4 en su propio hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según el tamaño del archivo `.aamt`: InnerSight 1.7B ternario 0,74 GB; GaIaN 8B ternario 3,23 GB; NightOwl 8B 1-bit 2,28 GB; InnerSight 2 4B ternario 1,78 GB; Nomad y Ezmarelda 27B 1-bit 7,21 GB; Flow 2/3 27B ternario 10,50 GB; Flow 4 35B MoE 23,02 GB más 0,50 GB de MTP; OverFlow 125B MoE 52,34 GB más 0,74 GB de MTP.
- Modelos visuales: Glimpse DiT 1,70 GB; Vista DiT 2,16 GB; Encoder 4B 1,95 GB; VAE Flux2 0,34 GB; Alta DiT 5,83 GB; Alta Encoder 8B 4,73 GB.
- GPU recomendadas: no disponible de forma explícita; el runtime se basa en WebGPU, por lo que requiere una GPU con soporte WebGPU (navegadores modernos o entornos compatibles). Para OverFlow se necesita además espacio en SSD para la paginación.
- Cabe en GPU de consumo: los modelos de hasta 10,50 GB (GaiaN, InnerSight 2, Nomad, Ezmarelda, Flow 2/3) son viables en GPUs con 12-16 GB de VRAM; Flow 4 requiere alrededor de 24 GB; OverFlow excede la VRAM de consumo y depende de paginación desde SSD.
- Opciones de despliegue: runtime propietario `@asamanthinks/aamt` (npm), con TUI interactiva de cuatro paneles y CLI. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el comando `aamt bench` permite medirlos en el hardware del usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| BeyondSight GaIaN | 8B | no disponible | ternaria | BeyondSight Model License 1.0 (comercial de pago) | `.aamt` |
| Qwen3-8B (base) | 8B | no disponible | bf16, GGUF | Apache 2.0 | safetensors, GGUF |
| Ternary Bonsai 2 4B (Prism ML) | 4B | no disponible | ternaria | no disponible | GGUF |
| BeyondSight OverFlow | 125B MoE | no disponible | ternaria | BeyondSight Model License 1.0 | `.aamt` |

La ventaja diferencial frente a los modelos base es el tamaño en disco y VRAM (3,23 GB frente a los aproximadamente 16 GB de Qwen3-8B en bf16), a costa de un formato propietario y una licencia restrictiva para producción comercial.

## Limitaciones y advertencias

- La licencia BeyondSight Model License 1.0 exige solicitud de acceso y limita el uso comercial a una evaluación de 60 días; la producción comercial requiere licencia de pago de AsAManThinks Research.
- Los modelos incorporan una marca de agua que el usuario se compromete a no eliminar.
- La cuantización 1-bit y ternaria degrada la calidad respecto a los pesos originales en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El formato `.aamt` es propietario y solo se ejecuta con el runtime `@asamanthinks/aamt`; no hay soporte declarado para vLLM, llama.cpp u otros motores estándar.
- OverFlow depende de paginación desde SSD, lo que implica latencia elevada y degradación si el almacenamiento es lento.
- No se dispone de información sobre sesgos, tasas de alucinación, cobertura idiomática ni longitud de contexto, lo que dificulta evaluar su idoneidad en producción.
- El repositorio no registra descargas y la documentación pública es escasa; la validación independiente del rendimiento es limitada.
- El modelo base Qwen4-35B-A3B referenciado no corresponde a ningún lanzamiento público conocido de Qwen, lo que conviene verificar antes de adoptar Flow 4.

## Enlaces

- Hugging Face: https://huggingface.co/Mai-iaM/BeyondSight-aamt
- DOI de la model card: https://doi.org/10.57967/hf/11290
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Ternary Bonsai 2 4B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo base Ternary Bonsai 2 27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo base Ideogram 4.6 dev: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-fp8
- Runtime npm: https://www.npmjs.com/package/@asamanthinks/aamt
