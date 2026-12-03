# AEUPH/jinxai-tensorforge-wan21-surgical-v1

## Resumen

JINXAI TensorForge Surgical Diffusion Pack v1 es un paquete de artefactos de compresion y cirugia de pesos publicado por el usuario AEUPH bajo el paraguas del proyecto JINXAI TensorForge. No es un modelo generativo completo, sino una coleccion de bloques de referencia y pesos transformados derivados de dos modelos de difusion: Wan-AI/Wan2.1-T2V-1.3B (texto a video) y Tongyi-MAI/Z-Image-Turbo (texto a imagen). El paquete aplica tecnicas de cuantizacion y poda sobre subconjuntos concretos de pesos (bloques FFN y MLP) para demostrar la viabilidad de pipelines de compresion sobre arquitecturas DiT/MMDiT.

El repositorio incluye un bloque FFN real de Wan2.1-T2V-1.3B transformado con QuaRot, poda alineada a 128 y SVDQuant, ademas de dos bloques de referencia de dimensiones exactas (uno de Z-Image-Turbo MMDiT y otro de un prototipo de inyeccion de conceptos denominado Null-Space Vault). Segun la propia model card, solo el primer artefacto parte de pesos BF16 reales; los otros dos son bloques calibrados de referencia, no transformaciones completas del modelo original.

La relevancia del paquete es metodologica: documenta metricas de calidad (SQNR en dB, error de invarianza QuaRot, reduccion de FLOPs tras poda) y proporciona un worker de despliegue para Runpod que permitiria ejecutar el pipeline de compresion sobre los 30 bloques del modelo completo en GPU en la nube. El peso total del repositorio es de 0,2 GB y el recuento de parametros safetensors es de 1.574.912, muy inferior al del modelo base, lo que confirma que se trata de un subconjunto de bloques y no del checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT/MMDiT) sobre Wan2.1-T2V-1.3B y Z-Image-Turbo |
| Parametros totales | 1.574.912 (recuento safetensors del repo, subconjunto de bloques) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Q4 con QuaRot, SVDQuant r=32, poda Wanda alineada a 128; exportacion GGUF v3 y safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelos base | Wan-AI/Wan2.1-T2V-1.3B, Tongyi-MAI/Z-Image-Turbo |
| Tamano del repositorio | 0,2 GB |
| Tecnicas aplicadas | QuaRot, Hadamard, SmoothQuant, SVDQuant, Wanda pruning, TaylorSeer, AlphaEdit |

## Arquitectura y entrenamiento

El paquete opera sobre dos familias de modelos de difusion con arquitectura transformer: Wan2.1-T2V-1.3B, un modelo texto a video con bloques FFN de forma [8960, 1536], y Z-Image-Turbo, un MMDiT con bloques de forma [6144, 2560]. Sobre estos bloques se aplican transformaciones de rotacion ortogonal (QuaRot con matrices Hadamard), cuantizacion de activaciones y pesos (SmoothQuant, SVDQuant con rango 32) y poda estructurada Wanda alineada a 128 columnas, que reduce la dimension de salida en un 14,29 % en Wan2.1 y un 16,67 % en Z-Image-Turbo. Adicionalmente se integra TaylorSeer para bypass de pasos de denoising (aceleracion de 1,86x en 8 pasos) y AlphaEdit para inyeccion de conceptos en el espacio nulo de los pesos.

No se documenta entrenamiento desde cero ni fine-tuning con RLHF/DPO: el trabajo es exclusivamente de post-procesado y compresion de pesos preentrenados. La model card declara explicitamente que solo el artefacto de Wan2.1 parte de pesos BF16 reales leidos de disco; los bloques de Z-Image-Turbo y del Null-Space Vault son referencias calibradas de dimensiones exactas exportadas con los mismos esquemas GGUF v3 y safetensors. El pipeline completo sobre los 30 bloques del modelo requiere ejecutar el handler incluido en `runpod_deploy/` con la accion `autonomous_full_model_forge` en GPU en la nube.

## Capacidades

- Transformacion y compresion de pesos de modelos de difusion (DiT y MMDiT) con QuaRot, SmoothQuant, SVDQuant y poda Wanda.
- Reduccion de FLOPs verificada: 14,29 % en el bloque FFN de Wan2.1 y 16,67 % en el bloque MMDiT de Z-Image-Turbo.
- Exportacion a GGUF v3 y safetensors con verificacion binaria de cabecera (0 errores, 0 avisos).
- Aceleracion de inferencia mediante TaylorSeer con bypass de pasos de denoising.
- Inyeccion de conceptos ortogonales en el espacio nulo (AlphaEdit) con deriva medida sobre prompts base inferior al 0,01 %.
- Despliegue serverless en Runpod con workersMin=0 y facturacion por uso.
- Forja autonoma en GPU: descarga de checkpoints Apache 2.0, aplicacion del pipeline completo y subida a Hugging Face Hub.
- No es un modelo de generacion de texto, razonamiento, codigo ni vision por si mismo; no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Compresion de modelos texto a video para produccion: aplicar el pipeline QuaRot + poda + SVDQuant sobre los 30 bloques de Wan2.1-T2V-1.3B para reducir FLOPs y huella de memoria antes de desplegar en servidores de inferencia con GPUs limitadas.
- Optimizacion de modelos texto a imagen: usar las transformaciones verificadas sobre Z-Image-Turbo para disminuir el coste de denoising manteniendo la retencion limpia declarada del 99,83 %.
- Despliegue serverless con coste cero en reposo: el worker de Runpod con workersMin=0 permite exponer una API de generacion por uso sin coste fijo de GPU.
- Investigacion en cuantizacion de DiT: los bloques de referencia con telemetria JSON permiten reproducir y comparar metricas de SQNR (de 18,87 a 20,54 dB en Wan2.1) sin disponer del checkpoint completo.
- Inyeccion de identidad de marca en modelos generativos: el Null-Space Vault permite anadir conceptos ortogonales de producto con deriva minima sobre prompts base, util para estudios de personalizacion controlada.
- Auditoria de pipelines de compresion: la verificacion binaria GGUF v3 y las metricas de invarianza QuaRot (error maximo 2,03e-6 en Wan2.1) sirven como referencia para validar herramientas propias de cuantizacion.
- Automatizacion de forja en la nube: el agente `autonomous_full_model_forge` permite lanzar procesos de compresion sobre checkpoints Apache 2.0 en instancias A40, L40S o A100 SXM con coste por hora conocido.

## Benchmarks y rendimiento

| Artefacto | SQNR Q4 inicial (dB) | SQNR tras QuaRot (dB) | SQNR tras poda (dB) | SQNR tras SVDQuant r=32 (dB) | Metrica adicional |
|---|---|---|---|---|---|
| wan21_13b_ffn0_quarot_prune_svdquant | 18,87 | 19,38 | 19,16 | 20,54 | Error maximo QuaRot 2,03e-6; TaylorSeer 8 pasos 1,86x |
| jinxai_b2b_nullspace_vault_v1 | 12,51 | 20,45 (+7,94 dB) | no disponible | 28,03 | Deriva limpia 0,00003 %; recall top-1 100,0 % |
| z_image_turbo_mmdit_6144x2560_surgical | 14,55 | 20,10 (+5,55 dB) | no disponible | 22,22 | Error maximo QuaRot 2,19e-5; retencion limpia 99,83 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del paquete: inferior a 1 GB para los bloques safetensors incluidos (repo de 0,2 GB); no aplica inferencia generativa completa con estos artefactos.
- VRAM para forja del modelo completo Wan2.1-T2V-1.3B: no disponible de forma explicita; la model card cita A40, L40S y A100 SXM como GPUs soportadas por el worker.
- GPUs recomendadas para el pipeline completo: Runpod A40 (0,59 USD/hora Secure), L40S (1,09 USD/hora), A100 SXM (2,19 USD/hora).
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs consumer; el flujo de forja esta disenado para GPUs de datacenter.
- Opciones de despliegue: Runpod Serverless y Runpod Hub mediante el directorio `runpod_deploy/`; exportacion GGUF v3 para uso con runtimes compatibles.
- Latencia y throughput: no disponibles; solo se documenta la aceleracion relativa de TaylorSeer (1,86x en 8 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jinxai-tensorforge-wan21-surgical-v1 | 1.574.912 (subconjunto) | no aplica | Paquete de compresion DiT/MMDiT | Apache 2.0 | Hugging Face, 96 descargas |
| Wan-AI/Wan2.1-T2V-1.3B | 1,3B | no aplica | Texto a video | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Tongyi-MAI/Z-Image-Turbo | no disponible | no aplica | Texto a imagen (MMDiT) | Apache 2.0 | Hugging Face, ecosistema Comfy-Org y unsloth |
| Repositorios QuaRot/SVDQuant sobre estos modelos base | no disponible | no aplica | Cuantizacion | no disponible | Ninguno identificado en la auditoria del autor (0 repos) |

## Limitaciones y advertencias

- El paquete no es un modelo generativo funcional por si mismo: contiene bloques transformados y referencias calibradas, no el checkpoint completo de Wan2.1 ni de Z-Image-Turbo.
- Solo el artefacto de Wan2.1 parte de pesos BF16 reales; los bloques de Z-Image-Turbo y del Null-Space Vault son referencias de dimensiones exactas, segun reconoce la propia model card.
- Las metricas de calidad (SQNR, retencion limpia, deriva) corresponden a bloques aislados y no garantizan el comportamiento del modelo completo tras aplicar el pipeline a los 30 bloques.
- La model card incluye referencias a un servidor local (`http://127.0.0.1:8791/`) y a herramientas propietarias (`js-gguf-hypertheory-gate`) cuya reproducibilidad externa no esta verificada.
- No se documentan sesgos, idiomas soportados ni evaluaciones cualitativas de las imagenes o videos generados.
- El pipeline de forja depende de servicios de pago en Runpod; los costes por hora citados pueden variar.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero el uso comercial de los modelos base subyacentes queda sujeto a sus propias condiciones.
- No hay evidencia de validacion por terceros ni de resultados de benchmarks estandar; tratar las cifras como telemetria autodeclarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEUPH/jinxai-tensorforge-wan21-surgical-v1
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runpod: https://www.runpod.io/
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este paquete.
