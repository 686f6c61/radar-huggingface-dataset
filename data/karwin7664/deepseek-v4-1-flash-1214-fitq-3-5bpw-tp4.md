# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4 es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664 el 16 de diciembre de 2026. Se trata de una conversión de cuantización a 3,5 bits por peso (bpw) diseñada para ejecutarse en un presupuesto de 4 GPU de 64 GiB (256 GiB en total), lo que reduce de forma sustancial la huella de memoria del modelo original manteniendo una ventana de contexto de 128k.

El modelo resuelve el problema de desplegar un modelo de gran tamaño con procesamiento imagen-texto en hardware multigpu de gama alta pero accesible (A100 64 GB, H100, RTX 6000 Ada o similares), mediante una cuantización basada en retículas en formato `.fitq` con verificación de integridad SHA-256. Su relevancia actual radica en la combinación de cuantización portátil entre arquitecturas CUDA (sm_70 a sm_121a) y Metal, con licencia MIT heredada del modelo base.

El repositorio ocupa 305,45 GB en disco y no incluye las tablas Enram del modelo original (unos 203 GB), que deben obtenerse por separado del repositorio upstream. No se dispone de datos de benchmarks ni de parámetros del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; cuantización trellis FITQ 1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (configuración objetivo de la cuantización) |
| Tipos de cuantizacion | FITQ 1.0 (`.fitq`), 3,5 bpw (efectivo), KV en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); cuantizado en `fp8` según etiquetas del repositorio |

## Arquitectura y entrenamiento

Se trata de un checkpoint derivado por cuantización, no de un modelo entrenado desde cero: la arquitectura subyacente corresponde a deepseek-ai/DeepSeek-V4.1-Flash-1214, con pipeline `image-text-to-text` (multimodal imagen y texto). El método de cuantización es FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantización en retícula (trellis) que produce un formato hardware-portable ejecutable en GPUs CUDA desde `sm_70` (Volta) hasta `sm_121a` (Blackwell) y en Metal.

La conversión se realizó en "EPYC2 FITQ Model Factory" con verificador `fitq verify PASS` y un resumen SHA-256 documentado en `SHA256SUMS.txt`. El objetivo declarado es 3,50 bpw con KV en bf16, contexto objetivo de 128k y perfil `--quality fast`. El modelo requiere las tablas Engram del modelo base (unos 203 GB) que no se distribuyen en este repositorio para evitar duplicación. No se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO.

Técnicamente, la innovación destacable es la portabilidad del formato FITQ entre generaciones de GPUs NVIDIA y Apple Metal, junto al ecosistema de motores de inferencia CUDAXceed (con forks por arquitectura: AmpereXceed, VoltaXceed, HopperXceed, AdaXceed, BlackwellXceed, TuringXceed) y las herramientas `fitq-Volta` y `fitq-engram-assembler`.

## Capacidades

- Generación de texto conversacional multimodal (imagen y texto como entrada, según `pipeline_tag: image-text-to-text`).
- Procesamiento de imagen y texto combinados (image-text-to-text), incluyendo preguntas visuales y descripción de imágenes.
- Conversación multi-turno (etiqueta `conversational`).
- Contexto amplio de 128k tokens, adecuado para documentos extensos.
- Ejecución en múltiples arquitecturas GPU CUDA (Volta, Turing, Ampere, Ada, Hopper, Blackwell) y Metal.
- Soporte de cuantización trellis de bajo bitrate (3,5 bpw) con KV en bf16.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repositorio).

## Casos de uso

- Inferencia multimodal de imágenes a texto a escala en clústeres de 4 GPU de 64 GiB: el modelo cabe en el presupuesto declarado de 256 GiB con KV bf16, lo que permite servir cargas visuales sin recurrir a GPU de 80 GB.
- Documentación técnica con contexto largo: la ventana de 128k permite pasar manuales extensos o informes junto con capturas de pantalla y solicitar resúmenes o extracción de datos.
- Atención al cliente con soporte visual: el modelo gestiona conversaciones multi-turno en las que el usuario adjunta tickets, facturas o capturas de pantalla.
- Investigación en cuantización de modelo grande: el checkpoint sirve como caso de estudio de FITQ 1.0 a 3,5 bpw sobre un modelo multimodal de gran escala, con verificación de integridad documentada.
- Despliegue en hardware heterogéneo: la portabilidad CUDA `sm_70`–`sm_121a` y Metal permite correr el mismo checkpoint en flotas mixtas (V100, A100, H100, RTX 40/50, Apple Silicon) con los motores CUDAXceed correspondientes.
- Integración en entornos de inferencia autoalojados: el formato `.fitq` se consume desde el hub CUDAXceed y sus forks por arquitectura, pensado para equipos que evitan dependencias de motores comerciales.
- Evaluación de despliegues en la nube (Vast.ai, RunPod): la model card incluye plantillas de despliegue en clúster de GPU en la nube, útil para pruebas de rendimiento o prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 305,45 GB de pesos en disco a 3,5 bpw; presupuesto objetivo declarado de 4 GPU × 64 GiB (256 GiB total) con KV en bf16. Las tablas Enram del modelo base (unos 203 GB adicionales) deben contabilizarse aparte.
- GPU recomendadas: 4× A100 64 GB, H100 SXM5/PCIe/NVL, H200, GH200, RTX 6000 Ada o configuraciones equivalentes de 4×64 GB. También compatible con Volta (V100), Turing (T4, Quadro RTX), Ada (L40S, RTX 40) y Blackwell (B200, B300, RTX 50, DGX Spark) mediante los forks de CUDAXceed.
- ¿Cabe en consumer GPU? No de forma individual: el tamaño de pesos y las tablas Enram exceden la VRAM de una GPU de consumo; solo planteable en configuraciones multigpu.
- Opciones de despliegue: motores CUDAXceed (hub principal y forks AmpereXceed, VoltaXceed, HopperXceed, AdaXceed, BlackwellXceed, TuringXceed) y CUDAXceed Cloud (plantillas de 1 clic en Vast.ai y RunPod). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles (la model card solo especifica `--quality fast` y `4x64gb` como perfil de ejecución).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (FITQ 3,5 bpw, tp4) | Cuantizado trellis de DeepSeek-V4.1-Flash-1214 | 128k | MIT | HF, ecosistema CUDAXceed | 305 GB en disco, requiere tablas Enram aparte (203 GB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base completo | no disponible | MIT (según este derivado) | Hugging Face upstream | Pesos sin cuantizar; tamaño y specs no disponibles aquí |
| Otros modelos del mismo tamaño o multimodalidad | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser derivado del modelo base hereda sus sesgos, que no se documentan aquí.
- Riesgo de alucinación: no documentado; el perfil `--quality fast` y la cuantización a 3,5 bpw pueden degradar calidad respecto al modelo original, pero no hay mediciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: contexto de 128k y conjuntos de idiomas no declarados; la model card no detalla cobertura multilingüe.
- Restricción importante de dependencias: el repositorio contiene solo los pesos cuantizados (`model.fitq`); las tablas Enram (unos 203 GB) deben obtenerse del modelo base, sin las cuales el modelo no es ejecutable.
- Licencia MIT heredada del modelo base: uso comercial permitido, pero conviene verificar los términos del modelo upstream.
- Motores compatibles limitados: no se menciona soporte en motores estándar (vLLM, llama.cpp, Ollama, TGI), solo en CUDAXceed y sus forks.
- La model card incluye enlaces de afiliación y patrocinio (Vast.ai, RunPod, GitHub Sponsors) que conviene tener presentes al evaluar la independencia de la documentación.
- No hay benchmarks publicados que permitan validar el impacto de la cuantización en tareas concretas.
- Repositorio con baja tracción: 73 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Cloud 1-Click (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FDeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4
- RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed
- Fork Ada: https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Ensamblador de tablas Enram: https://github.com/wjsghk7664/fitq-engram-assembler
