# karwin7664/Qwen4-35B-A3B-FITQ2-4.5bpw

## Resumen

Qwen4-35B-A3B-FITQ2-4.5bpw es una cuantización en formato FITQ 2.0 del modelo multimodal Qwen4-35B-A3B, publicado por el usuario karwin7664. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 35 000 millones de parámetros totales y 3 000 millones activos por token, orientado a tareas image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto.

El checkpoint se cuantiza a una tasa efectiva de 4,50 bpw mediante el cuantizador open source Morrowmake/fitq (v2.0.1, licencia Apache-2.0 para el código y CC BY 4.0 para la especificación del formato), con redondeo trellis de doble cara H_out. El objetivo es reducir el peso en GPU a unos 19,75 GiB totales (18,83 GiB de pesos de texto, 0,32 GiB de visión en fq6 y 0,61 GiB de MTP drafter en fq6) para modelos MoE de alta precisión que quepan en GPUs de 24 GB o más.

Es relevante porque permite ejecutar un modelo MoE multimodal de la familia Qwen4 con una pérdida de calidad medida muy baja respecto al BF16 original: 0,02294 de KL media, 95,45 % de acuerdo top-1 y 99,90 % top-5 sobre 94 347 tokens de evaluación held-out. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, base Qwen/Qwen4-35B-A3B); incluye módulo de visión y MTP drafter |
| Parametros totales | 26.754.813.320 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B por token (según nombre del modelo, A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (trellis, redondeo H_out de doble cara); tasa efectiva 4,50 bpw; visión y MTP en fq6 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada del modelo base, archivo LICENSE preservado) |
| Formato de pesos | safetensors (19 shards, FITQ 2.0 v2.0.1) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incluye un módulo de visión para entrada image-text-to-text y un MTP drafter (Multi-Token Prediction) para decodificación especulativa. La cuantización FITQ 2.0 opera con redondeo trellis de doble cara H_out y una tabla Engram de precisión completa que se mantiene en host (38,15 GiB en BF16, cargada con --table exact), de modo que el modelo combina pesos cuantizados en GPU con una memoria de contexto de modelo en RAM del sistema.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO u otros métodos de alineación, ya que la model card del checkpoint cuantizado no los detalla. La innovación técnica destacable de esta publicación es el formato FITQ 2.0 con verificación y evaluación directa contra el BF16 original mediante la herramienta fitq eval, así como el soporte nativo previsto en el ecosistema CUDAXceed (versión v1.1, aún no publicada).

## Capacidades

- Generación de texto con entrada multimodal image-text-to-text (visión + lenguaje).
- Razonamiento y generación de código, por su herencia de la familia Qwen4; no se detallan métricas concretas en la información disponible.
- Decodificación especulativa mediante MTP drafter incluido en el checkpoint (0,61 GiB en fq6).
- Soporte multilingüe: no disponible (los idiomas del modelo base no están declarados en la ficha).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: procesamiento de imágenes y texto, memoria Engram en host de precisión completa (38,15 GiB en BF16).

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, documentos escaneados o fotos de productos junto con texto de conversación, aprovechando la entrada image-text-to-text y la memoria Engram en host para mantener contexto extenso en GPU de 24 GB.
- Análisis de documentos con OCR implícito: extracción y resumen de información de imágenes de facturas, formularios o informes, combinando el módulo de visión en fq6 con el razonamiento del MoE.
- Generación de código asistida por capturas de interfaz: el modelo puede interpretar mockups o errores de pantalla y proponer código de corrección, integrándose en entornos de desarrollo con GPUs de 24 GB.
- Despliegue en estación de trabajo con RTX 4090 o RTX 6000 Ada: el peso total en GPU (19,75 GiB) cabe en 24 GB, y la tabla Engram en RAM (38,15 GiB) permite mantener precisión completa sin sacrificar calidad en entornos de investigación.
- Evaluación comparativa de cuantizaciones: al incluir el drafter MTP y métricas de KL frente a BF16 (0,02294 KL media), es útil como referencia para validar pipelines de cuantización FITQ 2.0 en nuevos modelos.
- Inferencia multilingüe y multimodal en producción interna: aunque no se declaran idiomas soportados, el modelo base Qwen4 suele cubrir varios idiomas; se recomienda validar el rendimiento por idioma antes de producción, dado que la ficha no ofrece garantías.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KL media (held-out) | 0,02294 | 94 347 tokens evaluados frente a BF16 |
| KL media macro por dominio | 0,02218 | Misma evaluación |
| Acuerdo top-1 | 95,45 % | Frente a BF16 |
| Acuerdo top-5 | 99,90 % | Frente a BF16 |
| Delta de perplejidad relativa | -0,003 % | 2,3911 -> 2,3910 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. Los únicos datos numéricos son las métricas de fidelidad de la cuantización frente al BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,75 GiB totales de pesos en GPU (18,83 GiB texto + 0,32 GiB visión + 0,61 GiB MTP), más memoria para activaciones y caché KV; se recomienda GPU de 24 GB o más.
- RAM del host: 48-64 GB recomendados; la tabla Engram en precisión completa BF16 ocupa 38,15 GiB y se carga en host con --table exact.
- GPU recomendadas: RTX 4090, RTX 6000 Ada, L40S, A100 40 GB, H100; el ecosistema CUDAXceed cubre sm_61 a sm_121a (Volta, Turing, Ampere, Ada, Blackwell).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos equivalentes con 24 GB o más, siempre que se disponga de 48-64 GB de RAM de sistema.
- Opciones de despliegue: inferencia nativa FITQ 2.0 prevista en CUDAXceed v1.1 y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed); verificación y herramientas de formato disponibles en Morrowmake/fitq v2.0.1. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 26.754.813.320 | No disponible | Referencia de calidad (KL 0 frente a sí mismo) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ2-4.5bpw (este) | 26.754.813.320 en origen, 4,50 bpw | No disponible | KL 0,02294; top-1 95,45 % | Apache-2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otras cuantizaciones del mismo modelo base (por ejemplo, variantes de 4 bits en otros formatos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización a 4,50 bpw: aunque la pérdida medida es baja (KL 0,02294), introduce degradación respecto al BF16 y no es apta si se requiere exactitud de peso completo.
- La tabla Engram se mantiene en precisión BF16 en RAM del sistema (38,15 GiB), lo que exige gran cantidad de memoria del host y puede afectar a la latencia en máquinas con poca RAM.
- El soporte nativo de FITQ 2.0 en CUDAXceed está previsto para v1.1 y no está disponible todavía; la inferencia en producción depende de herramientas experimentales (v2.0.1 de Morrowmake/fitq).
- Riesgo de alucinación no cuantificado: no hay benchmarks de tareas generativas (razonamiento, código, matemáticas) en la información disponible.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se conoce la ventana máxima, lo que impide planificar casos de uso con contextos extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y sin validación comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado para confirmar términos y restricciones adicionales del proveedor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ecosistema CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ 2.0: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
