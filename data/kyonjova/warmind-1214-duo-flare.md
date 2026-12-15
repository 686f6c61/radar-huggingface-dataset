# kyonjova/WARMIND-1214-DUO-FLARE

## Resumen

WARMIND-1214-DUO-FLARE es un runtime de inferencia empaquetado para Flare, un motor nativo en Rust que ejecuta kernels CUDA precompilados y grafos de ejecución capturados directamente sobre GPU. Lo publica el usuario `kyonjova` y se construye sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (sin modificar) más un sidecar de steering de 668,1 KiB procedente de `jcartu/WARMIND-1214-Steering-Sidecar`.

Su rasgo diferencial es el conmutador DUO por petición HTTP: mediante el parámetro `core_parameters.steering_scale` (float en `[0.0, 1.0]`, por defecto `0.0`), el mismo núcleo TP4 residente sirve tanto el comportamiento stock de DeepSeek-V4.1-Flash-1214 como el subspacio de steering completo de WARMIND-1214, con aislamiento de caché KV por prefijo salado por parámetro para evitar contaminación cruzada entre peticiones concurrentes.

La revisión publicada (`gb10`) está orientada a 4× NVIDIA DGX Spark (SM121 / GB10), con tensor-parallel 4, capacidades de texto y visión, contexto máximo de 1.048.576 tokens, decodificación especulativa MTP adaptativa con `D=7`, escalas CSF por experto, packed prefill y steering DUO fusionado en Triton. El repositorio ocupa 518,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base DeepSeek-V4.1-Flash-1214) con runtime Flare en Rust y kernels CUDA precompilados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (revisión `gb10`) |
| Tipos de cuantizacion | MXFP4 (tag `mxfp4`), escalas CSF por experto (`csf-expert-scales`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario de Flare (no compatible con Transformers, vLLM, SGLang ni llama.cpp); incluye `publisher.json` con firma Ed25519 |

## Arquitectura y entrenamiento

El modelo no introduce pesos base nuevos: reutiliza `deepseek-ai/DeepSeek-V4.1-Flash-1214` en su revisión `1589ebaad349c28fa53ee02584ff0b48c1728522` y añade un sidecar de steering de 668,1 KiB (`warmind-1214-steering.safetensors`, SHA-256 `eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f`). El steering se aplica como modulación de subespacio en tiempo de inferencia, con escala controlable por petición entre 0,0 (comportamiento stock) y 1,0 (WARMIND-1214 completo).

La ejecución corre sobre Flare, un runtime nativo en Rust que compila y captura grafos CUDA. La revisión `gb10` emplea colectivos compatibles con malla para que el mismo núcleo firmado funcione tanto en clústeres conmutados RoCEv2 a 200 Gb/s como en anillos sin conmutador de 4 Sparks (`--roce-ring --roce-proxy`). Incluye decodificación especulativa MTP adaptativa con `D=7`, packed prefill y steering DUO fusionado en kernels Triton. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): entrada multimodal con salida textual.
- Contexto largo de hasta 1.048.576 tokens en la revisión `gb10`.
- Conmutación por petición entre comportamiento stock (`steering_scale = 0.0`) y WARMIND-1214 (`steering_scale = 1.0`) vía `core_parameters`.
- Aislamiento de caché KV por prefijo salado por parámetro, que permite mezclar peticiones con y sin steering en el mismo batch.
- Endpoints compatibles con API de chat y completado: `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Decodificación especulativa MTP adaptativa para reducir latencia.
- Soporte de tensor-parallel 4 sobre 4× DGX Spark.
- Verificación Ed25519 de firma del publicador al descargar y cargar.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Despliegue de un único núcleo de inferencia que sirve simultáneamente el modelo stock y la variante con steering, evitando duplicar la huella de memoria en un clúster de 4× DGX Spark.
- Experimentación A/B controlada de comportamiento: enviar la misma consulta con `steering_scale = 0.0` y `1.0` y comparar respuestas sin recargar pesos, útil para evaluar el efecto del subespacio WARMIND.
- Procesamiento de documentos extensos con contexto de hasta 1.048.576 tokens, como análisis de contratos, informes técnicos o bases de código completas, aprovechando el packed prefill y la caché KV por prefijo.
- Atención multimodal sobre pares imagen-texto, como clasificación o descripción de capturas en pipelines internos, gracias al pipeline `image-text-to-text`.
- Servicio de chat y completado compatible con clientes OpenAI (`/v1/chat/completions`, `/v1/responses`) para integrar en aplicaciones existentes sin reescribir el cliente.
- Inferencia en clústeres conmutados RoCEv2 a 200 Gb/s o en anillos sin conmutador de 4 Sparks, usando el mismo núcleo firmado y cambiando solo los flags de colectivos.
- Evaluación de seguridad y control de comportamiento mediante el parámetro de steering, ajustando la intensidad entre 0,0 y 1,0 según el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la revisión `gb10` para benchmarks medidos en 4× DGX Spark, pero los números concretos no aparecen en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo declarado: 4× NVIDIA DGX Spark con GPU GB10 (SM121), en configuración tensor-parallel 4.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 518,4 GB, lo que da una referencia del orden de magnitud del almacenamiento de pesos.
- No cabe en GPU de consumo convencional: el formato Flare requiere kernels CUDA precompilados para SM121 y no se carga en Transformers, vLLM, SGLang ni llama.cpp.
- Opciones de despliegue: runtime Flare (Rust) con colectivos RoCEv2 (`--roce-chain`) o anillo sin conmutador (`--roce-ring --roce-proxy`).
- Interconexión: RoCEv2 conmutado a 200 Gb/s o anillo directo de 4 Sparks.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| WARMIND-1214-DUO-FLARE (`gb10`) | no disponible | 1.048.576 | MIT | Flare (Rust, SM121) | Conmutación DUO por petición, sidecar de steering de 668,1 KiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Transformers, vLLM, SGLang, llama.cpp | Modelo base stock sin steering |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 | no disponible | no disponible | no disponible | Flare | Variante DUO para GB202 citada como crédito |
| jcartu/WARMIND-1214-Steering-Sidecar | no disponible | no disponible | no disponible | Sidecar independiente | Solo contiene el sidecar de steering (668,1 KiB) |

## Limitaciones y advertencias

- El formato de pesos es propietario de Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad.
- Requiere hardware específico (4× DGX Spark con GB10 / SM121) y kernels CUDA precompilados; no es desplegable en GPUs de consumo.
- El modelo no ha sido entrenado desde cero: hereda los sesgos, riesgos de alucinación y limitaciones del base DeepSeek-V4.1-Flash-1214, que no se detallan en la información disponible.
- El efecto del steering WARMIND-1214 no está cuantificado con benchmarks públicos en los datos proporcionados; conviene evaluarlo antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La licencia MIT se aplica al paquete, pero el uso comercial del modelo base debe verificarse contra los términos de DeepSeek-V4.1-Flash-1214.
- El repositorio solicita aceptar el espacio de nombres `kyonjova` y la licencia MIT en el primer uso mediante verificación Ed25519; ignorar esa verificación compromete la integridad del núcleo.
- No se documentan idiomas soportados ni capacidades de tool calling o modo thinking.

## Enlaces

- Repositorio principal: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE
- Revisión `gb10`: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE/tree/gb10
- README de `gb10`: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE/blob/gb10/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Variante DUO gb202: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Runtime y recetas: https://github.com/NVIDIA/hyperflare-inference
- Recetas de inferencia local: https://github.com/local-inference-lab/hyperflare-recipes
