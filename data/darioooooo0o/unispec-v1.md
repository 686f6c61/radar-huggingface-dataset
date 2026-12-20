# darioooooo0o/unispec-v1

## Resumen

UniSpec v1 es un modelo drafter universal para decodificacion especulativa desarrollado por el usuario darioooooo0o, disenado para acelerar la inferencia de modelos de lenguaje grandes sin necesitar acceso a los pesos del modelo objetivo. A diferencia de los drafters tradicionales (EAGLE, MTP nativo), UniSpec no lee `embed_tokens`, `lm_head` ni las capas internas del modelo objetivo, lo que lo hace agnostico tanto al modelo como al motor de inferencia.

La version v1.1 incorpora un prior CPC entrenado sobre 60.000 millones de tokens unicos con lookahead t+2..t+4, lo que segun el autor produce una mejora de +0,23 a +0,74 en el factor de aceptacion tau en arranque en frio respecto a v1.0. Con 51,4 millones de parametros totales y apenas 48 MB de pesos en runtime (W8A16), el modelo ocupa aproximadamente 530 MB de VRAM incluyendo buffers CUDA y adaptadores online, frente a los ~2,2 GB de un MTP nativo.

Es relevante porque permite aplicar decodificacion especulativa a cualquier modelo servido en vLLM, SGLang, llama.cpp o HuggingFace sin modificar el modelo objetivo ni conocer su arquitectura interna, incluyendo modelos Dense, MoE, SSM, VLM y cuantizaciones BF16, FP8, AWQ, NVFP4 o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo universal (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 51.419.010 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 en runtime; el modelo objetivo puede estar en BF16, FP8, AWQ, NVFP4 o GGUF |
| Idiomas soportados | No disponible |
| Licencia | UniSpec Community & Enterprise Weights License v1.0 (licencia "other") |
| Formato de pesos | safetensors |
| Tamano del repo | 0,4 GB |
| Tamano de pesos en runtime | 48 MB (W8A16) |
| VRAM en runtime | ~530 MB (incluyendo buffers CUDA y adaptadores online) |
| Entrenamiento | 60B tokens unicos (v1.1), con lookahead CPC t+2..t+4 |

## Arquitectura y entrenamiento

UniSpec es un modelo drafter para decodificacion especulativa que funciona en modo "zero target weights": no accede a los embeddings, a la cabeza de lenguaje ni a las capas internas del modelo objetivo. Esto lo diferencia de propuestas como EAGLE o los cabezales MTP nativos, que requieren integracion dentro del modelo o acceso a su representacion oculta. El drafter opera de forma ciega sobre la secuencia de tokens, lo que le permite trabajar con modelos Dense, MoE, GDN, VLM, SSM/Liquid y adaptadores LoRA indistintamente.

La version v1.1 se entrena sobre 60.000 millones de tokens unicos e incorpora un prior CPC (prediccion condicional) con lookahead t+2..t+4. El modelo incluye un mecanismo de autoaprendizaje (self-learning) con adaptadores online que se actualizan durante la inferencia para mejorar el factor de aceptacion tau a lo largo de la sesion. Los pesos se distribuyen en safetensors con cuantizacion W8A16 para runtime, y el paquete incluye kernels CUDA nativos precompilados para arquitecturas sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 (CUDA 12/13, Python 3.11+).

## Capacidades

- Decodificacion especulativa universal: acelera la generacion de cualquier modelo objetivo sin leer sus pesos.
- Funciona con modelos Dense, MoE, GDN, VLM, SSM/Liquid y adaptadores LoRA.
- Compatible con cuantizaciones BF16, FP8, AWQ, NVFP4 y GGUF del modelo objetivo.
- Autoaprendizaje online: adaptadores que se ajustan durante la sesion para mejorar la tasa de aceptacion.
- Integracion con multiples motores: vLLM V1 (0.36+), SGLang, HuggingFace, llama.cpp (CUDA, Vulkan 1.1, Metal con 64 slots nativos en GPU) y Strata.
- Soporte de tensor parallelism TP = 2..8.
- Herramientas de diagnostico: HUD con grafica en vivo de tau y tok/s, y comando `unispec bench` con barrido de concurrencia.
- No realiza generacion de texto, razonamiento, codigo ni vision por si mismo: es exclusivamente un drafter auxiliar.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: se configura mediante `--speculative-config '{"method": "unispec", "num_speculative_tokens": 5}'` y reduce la latencia de decodificacion de cualquier modelo servido sin tocar sus pesos ni su arquitectura.
- Servido de modelos cuantizados en FP8 o NVFP4: al ser agnostico a la cuantizacion, permite aplicar decodificacion especulativa a modelos que normalmente no admiten drafters acoplados, como Qwen4-35B-A3B-NVFP4.
- Despliegue en llama.cpp con backend CUDA, Vulkan o Metal: el drafter funciona en GPUs consumer y en Apple Silicon mediante el backend Metal con 64 slots nativos, habilitando aceleracion especulativa fuera de entornos de datacenter.
- Modelos MoE y SSM: al no depender de capas internas, es aplicable a arquitecturas hibridas y MoE donde los drafters tradicionales basados en estados ocultos no encajan.
- Servicio multi-tenant con tensor parallelism: soporta TP = 2..8, lo que permite usarlo en despliegues distribuidos de modelos grandes con vLLM o SGLang.
- Evaluacion y benchmarking de motores de inferencia: el comando `unispec bench` con barrido de concurrencia y las metricas tau permiten medir el impacto real de la decodificacion especulativa en un despliegue concreto antes de adoptarlo.
- Arranque en frio en cargas JSON estructuradas: segun el autor, en la primera peticion sobre Qwen4-35B con salida JSON alcanza tau de 3,17 frente a 3,05 de un MTP nativo de 2,6 GB, sin necesidad de fase de calentamiento.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los proporcionados por el autor en la model card:

| Metrica | UniSpec v1.1 | UniSpec v1.0 | MTP nativo (2,6 GB) |
|---|---|---|---|
| Mejora de tau en arranque en frio | +0,23 a +0,74 tau sobre v1.0 | Referencia | No disponible |
| tau en JSON sobre Qwen4-35B (peticion 0) | 3,17 | No disponible | 3,05 |
| Tokens de entrenamiento | 60B unicos | 25B | No disponible |
| VRAM en runtime | ~530 MB | No disponible | ~2,2 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que UniSpec no es un modelo generativo sino un drafter auxiliar.

## Requisitos de hardware

- VRAM estimada: ~530 MB en runtime para el drafter (48 MB de pesos W8A16 mas buffers CUDA y adaptadores online), adicionales a la VRAM del modelo objetivo.
- Comparacion de memoria: ~530 MB frente a ~2,2 GB de un MTP nativo, aproximadamente 4 veces menos.
- GPUs soportadas por los kernels precompilados: arquitecturas sm_80 (A100), sm_86 (RTX 3090/A10), sm_89 (RTX 4090/L40S), sm_90 (H100), sm_100 y sm_120, con CUDA 12/13.
- GPU consumer: cabe sin problema en cualquier GPU consumer moderna; el requisito real de VRAM lo marca el modelo objetivo.
- Backends alternativos: llama.cpp con CUDA, Vulkan 1.1 y Metal (Apple Silicon), lo que permite su uso en equipos sin GPU NVIDIA.
- Opciones de despliegue: vLLM V1 (0.36+), SGLang, HuggingFace, llama.cpp, Strata y Docker, con soporte de TP = 2..8.
- Instalacion: wheel abi3 precompilada para Python 3.11+ en Linux x86_64, sin necesidad de compilador.
- Latencia y throughput: no se publican cifras absolutas de tok/s; el autor recomienda medir con `unispec bench` en el despliegue concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | VRAM runtime | Acceso a pesos del objetivo | Licencia |
|---|---|---|---|---|---|
| UniSpec v1.1 | Drafter universal | 51,4 M | ~530 MB | No | UniSpec Community & Enterprise v1.0 |
| MTP nativo (mencionado en la model card) | Drafter acoplado | No disponible | ~2,2 GB | Si (integrado en el modelo) | Depende del modelo objetivo |
| EAGLE / EAGLE-2 | Drafter acoplado | No disponible en la informacion | No disponible | Si (estados ocultos) | No disponible |
| Lookahead decoding (metodo sin drafter) | Tecnica de decodificacion | N/A | N/A | No | N/A |

La ventaja diferencial de UniSpec frente a drafters acoplados como MTP o EAGLE es que no requiere acceso a los pesos ni a la arquitectura interna del modelo objetivo, lo que permite aplicarlo a modelos cerrados o cuantizados y a arquitecturas no estandar (MoE, SSM, VLM). La contrapartida es que, al operar "a ciegas", su tasa de aceptacion depende del autoaprendizaje online y del prior entrenado, y no de la representacion real del modelo objetivo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo; solo propone tokens candidatos para el modelo objetivo.
- La tasa de aceptacion tau depende del dominio y del modelo objetivo; los datos publicados por el autor se limitan a Qwen4-35B en salida JSON y no cubren otros dominios.
- La licencia no permite uso comercial en produccion para organizaciones con ingresos o financiacion iguales o superiores a 1 millon de dolares, ni para APIs de inferencia alojadas o servicios multi-tenant comerciales, sin licencia enterprise.
- El uso gratuito se limita a proyectos personales, academicos, open source y equipos pequenos (menos de 1 millon de dolares de ingresos y financiacion, no alojado).
- Se permite una evaluacion enterprise no productiva de 30 dias sin licencia comercial.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominios estructurados como JSON.
- El modelo tiene muy poca traccion en el Hub (79 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no existe validacion independiente de las cifras declaradas.
- Las cifras de mejora (+0,23 a +0,74 tau) y de comparacion con MTP nativo provienen unicamente del autor y no han sido replicadas externamente.
- El requisito de Python 3.11+ y Linux x86_64 para la wheel precompilada limita su uso directo en otros entornos, aunque existen integraciones alternativas via llama.cpp y SGLang.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/unispec-v1
- Repositorio GitHub: https://github.com/riceharvest/unispec
- Pagina del proyecto: https://riceharvest.github.io/unispec/
- Documentacion de serving: https://github.com/riceharvest/unispec/blob/main/docs/SERVING.md
- Guia AGENTS.md: https://github.com/riceharvest/unispec/blob/main/AGENTS.md
- Wheel v1.0.0: https://github.com/riceharvest/unispec/releases/download/v1.0.0/unispec-1.0.0-cp311-abi3-manylinux_2_34_x86_64.whl
- CloudRift (compute y benchmarking): https://www.cloudrift.ai/
- Contacto del autor en X: https://x.com/imdariotoo
