# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian es una cuantización GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (sin alineamiento de seguridad), publicada por el usuario aidevgen. Parte del release de terceros `Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF` (cuantización IQ3_XXS) y recuantiza in situ los tensores densos (siempre leídos) mediante `llama-quantize --allow-requantize`, con el objetivo de preservar las 52 ediciones de "abliteration" aplicadas a proyecciones densas y de expertos enrutados entre las capas 8 y 33.

El modelo está pensado para inferencia local en CPU con el motor aidevgen (fork de llama.cpp), que añade decodificación especulativa con una cabeza drafter MTP (`mtphead-Qwen4-35B-A3B-Q4_K.gguf`) y un perfil de decodificación `--dld-profile exact`. Es relevante porque ofrece una alternativa sin filtros de seguridad para casos donde se requiere salida sin alineamiento, con un consumo de RAM inferior al del finalista estándar del mismo autor (Mango), y porque documenta de forma explícita el problema técnico de recuantizar modelos abliterated sin perder las ediciones.

La información disponible no incluye detalles sobre el entrenamiento original de Qwen4-35B-A3B, la longitud de contexto nativa del modelo base ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas DeltaNet (SSM) y atención; el nombre del modelo indica 35B totales y A3B activos, no verificado en la información disponible |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible en la información del modelo; los scripts de ejemplo usan `-c 8192` |
| Tipos de cuantizacion | GGUF; el archivo base es IQ3_XXS y los tensores densos se recuantizan con `llama-quantize --allow-requantize`; la cabeza drafter se publica en Q4_K |
| Idiomas soportados | Inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (repo de 29,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos. Según la model card, la edición de "abliteration" del release upstream modifica 78 tensores en las capas 8 a 33: 6 proyecciones de salida de atención, 20 proyecciones de salida DeltaNet (`ssm_out`), 26 proyecciones down de expertos compartidos y 26 proyecciones down de expertos enrutados. La decisión de diseño clave de Durian es recuantizar los tensores densos del propio archivo abliterated en lugar de tomarlos del modelo estándar, ya que esto último descartaría 52 de esas ediciones.

El despliegue recomendado usa decodificación especulativa con una cabeza MTP (multi-token prediction) publicada aparte (`mtphead-Qwen4-35B-A3B-Q4_K.gguf`, 1,58 GB), que según el autor aporta un +9,4 % de velocidad de decodificación sin cambiar la salida final. Los scripts de ejemplo activan un conjunto de variables de entorno específicas del motor aidevgen (`AIDEV_RANGEKERN`, `AIDEV_FUSED_GDN`, `AIDEV_SPEC_GATE`, entre otras) orientadas a optimizar la inferencia en CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Salida sin alineamiento de seguridad (variante abliterated/uncensored), orientada a casos donde se requiere texto no modificado.
- Inferencia en CPU mediante llama.cpp, ik_llama.cpp y el motor aidevgen.
- Decodificación especulativa con cabeza MTP para acelerar la generación.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente al alineado, comparando respuestas en el mismo prompt y cuantización.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción o guiones donde los filtros de seguridad del modelo base interfieren con el flujo creativo.
- Evaluación de técnicas de cuantización: el repo documenta explícitamente el efecto de recuantizar tensores densos en un modelo editado, por lo que sirve como caso de estudio reproducible con `llama-quantize --allow-requantize`.
- Inferencia local en CPU sin GPU: los scripts de ejemplo usan `-dev none -ngl 0`, de modo que el modelo puede ejecutarse en equipos sin acelerador gráfico, con el motor aidevgen y la cabeza drafter MTP.
- Benchmarking de motores de inferencia: permite comparar el rendimiento de llama.cpp, ik_llama.cpp y aidevgen con el mismo GGUF y la misma cabeza especulativa.
- Servidor HTTP local para integración en herramientas propias: el ejemplo arranca `llama-server` en `127.0.0.1:8080` con CORS restringido a localhost, apto para prototipos y aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento documentado es el +9,4 % de velocidad de decodificación atribuido a la cabeza drafter MTP actualizada, medido por el autor en el motor aidevgen, sin cifras absolutas de tokens por segundo.

## Requisitos de hardware

- Repo de 29,0 GB; el tamaño exacto de cada archivo GGUF no está detallado en la información disponible.
- La cabeza drafter MTP ocupa 1,58 GB adicionales.
- Inferencia en CPU documentada: los scripts de ejemplo usan `-dev none -ngl 0` con 8 hilos (`-t 8`) y 12 hilos de batch (`-tb 12`), es decir, no requieren GPU.
- El autor indica que el modelo consume "notablemente menos RAM" que el finalista estándar (Mango) del mismo autor, sin cifras concretas.
- Opciones de despliegue: motor aidevgen v1.2.1 o superior (recomendado, necesario para `--dld-profile` y `--mtp-override`), llama.cpp o ik_llama.cpp (el GGUF es estándar, pero las variables `AIDEV_*` y los dos flags citados son exclusivos del motor aidevgen).
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (según nombre, sin verificar) | No disponible (ejemplos con 8192) | aidevgen-community-license-1.0 | Variante abliterated, optimizada para CPU |
| aidevgen/Mango-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Finalista estándar del mismo autor, con alineamiento de seguridad; más consumo de RAM según la card |
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Modelo base de Durian, cuantización IQ3_XXS |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: no aplica filtros de seguridad, por lo que puede generar contenido dañino o inapropiado; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Soporte exclusivo de inglés según la metadata.
- La licencia aidevgen-community-license-1.0 es una licencia propia del autor; las condiciones para uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repo.
- Los scripts y flags de ejemplo (`--dld-profile`, `--mtp-override`, variables `AIDEV_*`) requieren el motor aidevgen v1.2.1 o superior; otros motores los ignorarán o fallarán.
- Problema conocido corregido el 2026-12-21: el archivo drafter se publicaba como `mtp-Qwen4-35B-A3B-Q4_K.gguf`, nombre que colisionaba con el descubrimiento automático de llama.cpp y podía provocar un cierre inesperado de `llama-server`; ahora se publica como `mtphead-Qwen4-35B-A3B-Q4_K.gguf`. Con la versión v1.2.1 puede ser necesario borrar el archivo antiguo de la caché de Hugging Face o actualizar a v1.2.2.
- El recuento de parámetros (35B/3B) no está verificado y procede únicamente del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Hermano alineado: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
