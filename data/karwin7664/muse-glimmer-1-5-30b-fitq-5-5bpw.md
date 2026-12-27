# karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-5.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664 en Hugging Face. El modelo base es un modelo de lenguaje y visión de 30.000 millones de parámetros orientado a tareas image-text-to-text y conversacionales, según los metadatos del repositorio.

La relevancia de esta versión cuantizada radica en su objetivo de despliegue en hardware asequible: el autor declara un presupuesto de 24 GiB de VRAM y un contexto de 32k tokens con KV cache en q8, tomando como referencia una NVIDIA GeForce RTX 3090 (sm_86). El formato FITQ 1.0 se presenta como un formato neutral respecto al hardware, reutilizable en runtimes CUDA (sm_70 a sm_121a) y Apple Metal sin reconversión específica por arquitectura.

El checkpoint utiliza un tamaño efectivo de 5,50 bits por peso (bpw) y un tamaño de 21,95 GB. Se distribuye bajo licencia Apache 2.0, heredada del modelo base, e incluye verificación de integridad mediante SHA-256. El repositorio cuenta con 134 descargas y 0 likes a fecha de 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada en la información disponible) |
| Parametros totales | 30B según el modelo base; los metadatos del Hub indican 2.772.159.744 parámetros en los pesos del repo (dato inconsistente con el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.000 tokens (objetivo declarado para esta conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 5,50 bpw; KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (.fitq), librería `fitq` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la model card de este checkpoint cuantizado no detalla si se trata de un transformer denso, un modelo mixto de expertos (MoE) o una arquitectura híbrida. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada corresponde al proceso de cuantización: FITQ 1.0 (Fewest-Instruction Trellis Quantization), descrito como una cuantización en trellis que produce checkpoints deterministas y neutrales respecto al hardware. La conversión se realizó en la infraestructura denominada EPYC2 FITQ Model Factory (3× Tesla V100 sm_70) y se verificó con `fitq verify PASS`, con hash SHA-256 publicado en `SHA256SUMS.txt`. El archivo resultante puede ejecutarse en runtimes CUDA desde sm_70 hasta sm_121a (Volta, Turing, Ampere, Ada, Hopper y Blackwell) y en Apple Metal, sin reconversión por arquitectura.

## Capacidades

- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales de imagen y texto.
- Generación de texto conversacional, según el tag `conversational` del repositorio.
- Ejecución en GPU de gama consumer con 24 GiB de VRAM (referencia RTX 3090) gracias a la cuantización a 5,50 bpw.
- Compatibilidad con los motores de inferencia del ecosistema Xceed (CUDAXceed y forks por arquitectura: AmpereXceed, AdaXceed, BlackwellXceed, VoltaXceed, TuringXceed).
- Contexto de 32k tokens declarado en esta conversión.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Análisis de documentos con imágenes en entornos con GPU de 24 GB: el checkpoint permite ejecutar un modelo multimodal de 30B en una RTX 3090 con KV cache en q8, adecuado para extraer información de capturas, facturas o informes escaneados sin infraestructura de datacenter.
- Asistentes conversacionales con contexto largo: la ventana de 32k tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos junto a imágenes en una única pasada.
- Prototipado de aplicaciones visuales (VQA, descripción de imágenes): el pipeline image-text-to-text permite construir demos locales de preguntas y respuestas sobre imágenes sin depender de APIs en la nube.
- Despliegue en estaciones de trabajo con una única GPU: la portabilidad del formato (.fitq neutral respecto al hardware) permite usar el mismo archivo en GPUs Volta, Turing, Ampere, Ada, Hopper o Blackwell, simplificando la gestión de artefactos en flotas heterogéneas.
- Investigación reproducible: al ser una conversión determinista con hash SHA-256 publicado, sirve como artefacto verificable para experimentación con cuantización en trellis a 5,50 bpw y comparación de calidad frente al modelo base.
- Integración en pipelines locales con los motores Xceed: el repositorio indica compatibilidad nativa con CUDAXceed y sus forks por arquitectura, lo que facilita desplegar el modelo junto a los scripts de inferencia del propio ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB (objetivo declarado por el autor: 24 GiB VRAM, KV cache q8, contexto 32k, modelo de 21,95 GB en disco).
- GPU de referencia: NVIDIA GeForce RTX 3090 24GB (sm_86).
- GPUs soportadas por el formato FITQ 1.0: CUDA sm_70 (V100, Titan V), sm_75 (Turing: T4, 2080 Ti), sm_80/86 (Ampere: A100, RTX 30), sm_89 (Ada: RTX 40, L40S), sm_90 (Hopper: H100), sm_100/sm_120/sm_121a (Blackwell: RTX 50, RTX PRO 6000, DGX Spark) y Apple Metal.
- Cabe en GPU consumer: sí, en GPUs con 24 GiB o más (RTX 3090, RTX 4090, RTX 5090), siempre que se respete el presupuesto de VRAM declarado.
- Opciones de despliegue: motores del ecosistema CUDAXceed y sus forks (AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense, TuringXceed-Dense, VoltaXceed-Dense, entre otros), que el repositorio indica como runtimes compatibles. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-5.5bpw (este) | 30B (según modelo base) | 32k | FITQ 1.0, 5,50 bpw, 21,95 GB | Apache 2.0 | Hugging Face, 134 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face (referenciado como base) |

No se dispone de información sobre otros modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- La información sobre el modelo base es muy limitada: no se detallan arquitectura interna, datos de entrenamiento, idiomas ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- Los metadatos del Hub indican 2.772.159.744 parámetros en los pesos del repositorio, cifra que no concilia con los 30B del nombre del modelo; conviene verificarlo antes de planificar despliegues.
- El formato FITQ es propietario de un ecosistema concreto (librería `fitq`, motores Xceed); no se documenta compatibilidad con herramientas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad del software aunque el formato se describa como neutral respecto al hardware.
- El presupuesto de 24 GiB de VRAM con contexto 32k y KV en q8 es un objetivo declarado por el autor; no se publican mediciones de consumo real ni de latencia.
- No se especifican idiomas soportados, por lo que no puede garantizarse un rendimiento correcto en castellano.
- Riesgo de alucinación, sesgos y restricciones adicionales del modelo base: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero cualquier condición adicional del modelo base debe consultarse en el repositorio original.
- El repositorio tiene una adopción muy baja (134 descargas, 0 likes) y el autor es un particular, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio CUDAXceed (hub de motores de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor del ecosistema Xceed: https://github.com/sponsors/wjsghk7664
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Forks de referencia: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
