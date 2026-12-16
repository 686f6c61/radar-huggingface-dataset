# litert-community/Hy-MT3-1.8B

## Resumen
Hy-MT3-1.8B es un modelo de traduccion automatica de 1.800 millones de parametros desarrollado por Tencent, disenado para cubrir alrededor de 102 idiomas. La version analizada aqui es una conversion realizada por la comunidad `litert-community` para el runtime LiteRT-LM de Google, orientada a inferencia on-device en moviles, portatiles y equipos de sobremesa, con pesos cuantizados a int8 y un tamano de repositorio de 3,7 GB.

El modelo resuelve la necesidad de traduccion multilingue en el propio dispositivo sin depender de la nube, lo que resulta relevante para aplicaciones de privacidad, traduccion offline, interfaces de usuario en tiempo real y escenarios de conectividad limitada. Su licencia Apache 2.0 y su amplio soporte linguistico lo hacen interesante para integraciones comerciales en apps moviles y sistemas embebidos.

La ficha se centra en la distribucion LiteRT-LM, que ofrece dos variantes con contextos de 2.048 y 4.096 tokens y backends CPU y GPU verificados en Android, iOS, macOS y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion de Tencent; no se detalla en la informacion disponible) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens (variante `Hy-MT3-1.8B_int8.litertlm`); 2.048 tokens (variante `Hy-MT3-1.8B_int8_gpu_composite_v0200.litertlm`) |
| Tipos de cuantizacion | int8 (ambas variantes) |
| Idiomas soportados | 102 idiomas segun el editor del modelo base (incluye es, en, zh, fr, de, it, pt, ja, ko, ar, hi, ru, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), 1,83 GB por variante |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base `tencent/Hy-MT3-1.8B` (tipo de transformer, atencion, capas, dimensiones). Lo que si se especifica es que la distribucion de `litert-community` es una conversion cuantizada a int8 del modelo original para el runtime LiteRT-LM, con `base_model_relation: quantized`.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas mas alla del empaquetado para LiteRT-LM y la separacion en dos variantes optimizadas para distintos presupuestos de contexto y backends (CPU/GPU).

## Capacidades
- Traduccion automatica multilingue entre aproximadamente 102 idiomas (segun el recuento del editor del modelo base).
- Ejecucion on-device mediante LiteRT-LM en Android, iOS, macOS y Linux.
- Backend CPU y GPU disponibles en ambas variantes; la variante `gpu_composite` prioriza GPU por defecto.
- Contexto de 4.096 tokens (variante estandar) o 2.048 tokens (variante gpu_composite), contando prompt y traduccion conjuntamente.
- Sin soporte de vision ni audio (`vision: false`, `audio: false`).
- Sin modo de razonamiento (`thinking.declared: false`, `control: never`).
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso
- Traduccion offline en aplicaciones moviles: integrar el `.litertlm` en una app Android o iOS para traducir texto introducido por el usuario sin conexion, aprovechando la ejecucion en CPU o GPU del dispositivo y la licencia Apache 2.0.
- Traduccion de contenido en el navegador o en un lector de noticias: usar la variante de 4.096 tokens para traducir parrafos o articulos cortos completos en local, manteniendo la privacidad del texto del usuario.
- Subtitulado y transcripcion traducida en tiempo real: combinado con un motor de ASR local, el modelo puede traducir segmentos cortos (por debajo de 2.048 tokens) en la variante `gpu_composite`, que prioriza el backend GPU para reducir latencia.
- Traduccion de correos y mensajes en clientes de escritorio: en macOS o Linux, con LiteRT-LM, se puede traducir el cuerpo de un correo o una conversacion de chat antes de enviarla, sin enviar datos a servidores externos.
- Localizacion de interfaces y cadenas de aplicacion: traducir lotes de cadenas cortas (etiquetas, mensajes de error) en pipelines de compilacion o en herramientas de desarrollo, usando la variante de contexto largo para procesar varios segmentos por invocacion.
- Asistencia a viajeros y personal sanitario en zonas con conectividad limitada: desplegar el modelo en un portatil o movil para traduccion bidireccional puntual entre idiomas minoritarios incluidos en la lista (por ejemplo, sw, km, my, bo, ug), donde los servicios en la nube suelen tener peor cobertura.
- Traduccion de documentacion tecnica en entornos aislados: en un equipo Linux x86_64 con LiteRT-LM en CPU, traducir fragmentos de manuales o notas tecnicas sin salida a Internet, util en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones de ejecucion (no metricas de calidad de traduccion) en dispositivos concretos:

| Dispositivo | SO | Backend | Runtime | Variante | Fecha |
|---|---|---|---|---|---|
| Galaxy S26 (SM-S942Q, Snapdragon SM8850, Adreno) | Android | CPU y GPU | 0.20.0 | int8 y gpu_composite | 2026-11-30 / 2026-12-16 |
| Pixel 11 Pro (PowerVR) | Android | CPU y GPU | 0.20.0 | int8 y gpu_composite | 2026-11-30 / 2026-12-16 |
| iPhone 18 Pro | iOS 27.2 | GPU y CPU | 0.20.1 | int8 y gpu_composite | 2026-12-16 |
| Mac (arm64, macOS 27.0) | macOS | CPU y GPU | 0.20.0 | int8 y gpu_composite | 2026-11-30 / 2026-12-16 |
| Linux x86_64 (Intel Xeon Platinum 8488C) | Linux | CPU | 0.20.1 | int8 y gpu_composite | 2026-12-15 |

La model card indica que la variante `gpu_composite` fue mas rapida que la estandar en las GPU de los tres telefonos probados, pero no se aportan cifras de latencia ni throughput.

## Requisitos de hardware
- VRAM/RAM estimada: cada variante pesa 1,83 GB en disco (int8); se recomienda al menos 2-3 GB de memoria disponible para cargar el modelo y gestionar el contexto.
- GPU de movil verificadas: Adreno (Snapdragon SM8850 en Galaxy S26) y PowerVR (Pixel 11 Pro); tambien GPU de iPhone 18 Pro.
- GPU de escritorio: verificado en GPU de Mac arm64; no se especifican modelos de GPU discretas (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en dispositivos consumer: si, esta disenado explicitamente para moviles de gama alta y Mac arm64.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.20.0 y 0.20.1 verificadas). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato `.litertlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo compite en la categoria de traduccion on-device multilingue de ~1-2B parametros, donde alternativas habituales son modelos de traduccion de Meta (NLLB) o modelos multilingues pequenos, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato on-device |
|---|---|---|---|---|
| Hy-MT3-1.8B (LiteRT-LM) | 1,8B | 2.048 / 4.096 | Apache 2.0 | `.litertlm` int8 |
| Alternativas de traduccion ~1-2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No se documentan sesgos conocidos ni evaluaciones de calidad por idioma en la informacion disponible; el rendimiento puede variar notablemente entre los 102 idiomas declarados.
- Riesgo de alucinacion no cuantificado; en traduccion automatica conviene validar terminologia especializada y nombres propios.
- El contexto es limitado (2.048 o 4.096 tokens contando prompt y traduccion), lo que restringe documentos largos a traduccion por fragmentos.
- La variante `gpu_composite` reduce el contexto a 2.048 tokens; hay que elegir la variante segun la longitud del texto.
- Requiere LiteRT-LM 0.20.0 o superior; no es directamente usable en runtimes habituales como llama.cpp, vLLM u Ollama.
- Aunque la licencia es Apache 2.0, el modelo base es de Tencent y la conversion es de la comunidad; conviene revisar las condiciones del modelo original antes de uso comercial.
- No soporta vision, audio ni modo de razonamiento; no esta pensado para tareas generativas generales fuera de traduccion.

## Enlaces
- Hugging Face (distribucion LiteRT-LM): https://huggingface.co/litert-community/Hy-MT3-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
