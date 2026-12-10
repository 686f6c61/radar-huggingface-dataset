# Dmjdxb/energyir-mtw-local-models

## Resumen

EnergyIR MTW Local Models es un repositorio de modelos cuantizados orientado al despliegue local del cliente EnergyIR MTW + EnergyIR IJ, publicado por el usuario Dmjdxb bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos derivados de modelos existentes de la familia Qwen: el tier "Pro" parte de Qwen3.6-35B-A3B (arquitectura MoE) y el tier "Lite" parte de Qwen3-8B. El repositorio ofrece variantes en formato MLX (para Apple Silicon) y GGUF (para Windows y Linux).

La propuesta del autor es distribuir modelos "worker" opcionales que el cliente de escritorio EnergyIR MTW puede descargar y ejecutar en local, con la alternativa de seguir usando un modo en la nube o BYOK. La variante principal, `pro-mlx`, ocupa 14,04 GB y aplica una cuantizacion mixta de 3 bits en las capas SwiGLU y 2 bits en `down_proj`, manteniendo los 256 expertos del MoE y una cabeza MTP nativa de 4 bits. La variante `pro-gguf` ocupa 14,07 GB.

El interes del repositorio es practico mas que de investigacion: demuestra un patron de empaquetado de modelos MoE cuantizados de forma agresiva para caber en estaciones de trabajo con memoria unificada de Apple Silicon, junto con un tier ligero de 8B para portatiles con 8-16 GB de RAM. La informacion publica es muy escasa: cero descargas, cero likes, sin pipeline declarado y sin idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.6-35B-A3B en tier Pro; Qwen3-8B en tier Lite) |
| Parametros totales | 35B en tier Pro (A3B); 8B en tier Lite |
| Parametros activos | ~3B en tier Pro (segun nomenclatura A3B); no aplica en tier Lite |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pro MLX: mixta 3 bits (SwiGLU) / 2 bits (`down_proj`) con cabeza MTP a 4 bits; Pro GGUF: cuantizacion GGUF (nivel no especificado); Lite: 4 bits (MLX) y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX y GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye pesos derivados de Qwen3.6-35B-A3B (Apache 2.0) y Qwen3-8B. La arquitectura del tier Pro es un transformer con mezcla de expertos (MoE) de 256 expertos y aproximadamente 35B parametros totales con unos 3B activos por token, segun la nomenclatura "A3B". La innovacion declarada por el autor esta en la cuantizacion: un esquema mixto que asigna 3 bits a las proyecciones SwiGLU y 2 bits a `down_proj`, conservando los 256 expertos y una cabeza de prediccion multi-token (MTP) nativa en 4 bits.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO) propios, ya que el autor no entrena. Tampoco se especifican detalles sobre la calibracion de la cuantizacion, el impacto medido en perplejidad ni la metodologia de conversion a MLX. El tier Lite emplea cuantizaciones estandar de la comunidad (`mlx-community/Qwen3-8B-4bit` y `Qwen/Qwen3-8B-Q4_K_M.gguf`).

## Capacidades

- Generacion de texto y razonamiento heredados de la familia Qwen3 (tier Pro y Lite).
- Soporte de mezcla de expertos con 256 expertos en el tier Pro, con enrutamiento por token.
- Decodificacion multi-token (MTP) en la variante `pro-mlx`, que puede acelerar la generacion especulativa.
- Ejecucion local en Apple Silicon mediante MLX y en Windows/Linux mediante GGUF.
- Integracion con el cliente EnergyIR MTW mediante el comando `energyir-mtw model download --tier auto --configure`.
- Modo de reversión a nube o BYOK con `energyir-mtw model disable`.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Tool calling, agentes y vision: no disponibles en la informacion publicada.

## Casos de uso

- Despliegue de asistente local en estacion de trabajo Apple Silicon: la variante `pro-mlx` (14,04 GB) permite ejecutar un MoE de 35B con 3B activos en equipos con memoria unificada suficiente, sin depender de la nube.
- Procesamiento por lotes en Windows o Linux: la variante `pro-gguf` (14,07 GB) se puede cargar en runners compatibles con GGUF para tareas de generacion y clasificacion offline.
- Portatiles con 8-16 GB de RAM: el tier Lite (4,6-5,0 GB) ofrece un modelo de 8B cuantizado a 4 bits para asistentes personales y edicion de texto en local.
- Entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en flujos donde no se permite enviar contenido a APIs externas.
- Pruebas de integracion del cliente EnergyIR MTW: el comando de descarga por tier permite validar el pipeline de modelos worker en CI o en maquetas de desarrollo.
- Evaluacion de cuantizacion agresiva en MoE: investigadores pueden comparar el esquema mixto 3/2 bits del tier Pro frente a cuantizaciones estandar para medir degradacion.
- Fallback offline: si el modo nube o BYOK falla, `energyir-mtw model disable` revierte a un modo sin modelo local, y la descarga por tier permite restaurar el worker cuando se recupere la conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: `pro-mlx` 14,04 GB y `pro-gguf` 14,07 GB en disco; el tier Lite ocupa 4,6-5,0 GB.
- Apple Silicon: `pro-mlx` esta pensado para memoria unificada; se requiere un equipo con al menos ~16 GB de memoria unificada para cargar 14 GB de pesos con margen para el contexto.
- Windows/Linux: `pro-gguf` requiere una GPU con VRAM suficiente o CPU con RAM equivalente; no se especifica el backend recomendado.
- GPU consumer: el tier Lite (8B a 4 bits) cabe en GPUs consumer de 8 GB o mas; el tier Pro de 14 GB no cabe en GPUs de 8-12 GB y requiere 16 GB o mas de VRAM o memoria unificada.
- Opciones de despliegue: MLX (Apple Silicon) y llama.cpp u otro runtime GGUF compatible; no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EnergyIR MTW Pro (este repo) | 35B MoE, ~3B activos | no disponible | Apache 2.0 | MLX, GGUF | Cuantizacion mixta 3/2 bits, 256 expertos, MTP 4 bits |
| Qwen3.6-35B-A3B (base) | 35B MoE, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original del que deriva el tier Pro |
| Qwen3-8B (base del tier Lite) | 8B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo denso original del tier Lite |
| mlx-community/Qwen3-8B-4bit | 8B | no disponible | Apache 2.0 | MLX | Cuantizacion 4 bits estandar usada en el tier Lite |

## Limitaciones y advertencias

- El repositorio no aporta model card tecnica detallada: no hay datos de contexto, idiomas, calibracion de cuantizacion ni evaluaciones de calidad.
- La cuantizacion mixta a 2 bits en `down_proj` puede degradar de forma notable la calidad frente al modelo base; no se publica ninguna medicion de perplejidad o benchmarks.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- El nombre del repositorio y las etiquetas (`energyir`, `qwen3.6`) sugieren un empaquetado para un cliente concreto; no se garantiza compatibilidad con otros runtimes.
- La licencia Apache 2.0 se hereda de los modelos base, pero conviene verificar las condiciones de Qwen3.6-35B-A3B y Qwen3-8B antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados por el autor; se heredan los del modelo base, sin informacion adicional.
- El tier Pro de 14 GB no cabe en GPUs consumer de gama media; el despliegue esta limitado a Apple Silicon con memoria unificada suficiente o a equipos con 16 GB o mas de VRAM.
- No hay informacion sobre tool calling, agentes, vision ni modo thinking; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dmjdxb/energyir-mtw-local-models
- Modelo base del tier Pro: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF del tier Pro: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Modelo base del tier Lite (MLX): https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Modelo base del tier Lite (GGUF): https://huggingface.co/Qwen/Qwen3-8B-Q4_K_M.gguf
