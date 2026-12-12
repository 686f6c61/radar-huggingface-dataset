# johnlockejrr/Swift-Qwen4-35B-A3B-ht4-HGN

## Resumen

Swift-Qwen4-35B-A3B-ht4-HGN es un checkpoint cuantizado a 4 bits del modelo Swift-Qwen4-35B-A3B, un ajuste fino orientado a la eficiencia de razonamiento sobre Qwen/Qwen4-35B-A3B. El modelo base es una arquitectura de mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token, desarrollada por Qwen. UkisAI produce el ajuste fino Swift, que reduce significativamente los tokens de razonamiento empleados sin perder calidad en tareas de codigo, matematicas e instrucciones.

Este repositorio concreto, publicado por johnlockejrr, contiene los pesos en el formato propietario HT4/`pk16` del motor de inferencia halogen, disenado especificamente para hardware AMD Strix Halo (gfx1151). Incluye ademas una tabla de busqueda n-gram, una cabeza de borrador entrenada para decodificacion especulativa y la torre de vision opcional. Es relevante porque demuestra un flujo de despliegue local de un modelo MoE de gran contexto en hardware de consumo AMD, aunque con la restriccion importante de que los pesos no son compatibles con Transformers, vLLM ni llama.cpp.

El checkpoint pesa 18,4 GB y esta pensado para ejecutarse con halogen 0.22.4 o superior sobre GPUs integradas Strix Halo, con un contexto configurable de hasta 262.144 tokens y un pool de KV de aproximadamente 25 GiB en la configuracion por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3 mil millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion del servidor) |
| Tipos de cuantizacion | HT4 / `pk16` (4 bits por peso, trellis-coded, codebook id 3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos, segun la nomenclatura A3B. El ajuste fino Swift de UkisAI se entreno combinando destilacion on-policy contextual con ahorro de entropia adaptativo y destilacion desacoplada por modulos de MoE y atencion. El resultado declarado es una reduccion del 54,2% en la mediana de tokens de razonamiento (48,2% en la media) en Terminal-Bench 2.1, manteniendo o mejorando el rendimiento en codigo, matematicas, seguimiento de instrucciones y tareas agenticas.

La conversion a HT4 la realiza la herramienta `bf16-to-hgn` sobre CUDA, aplicando la politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El checkpoint almacena el tronco y los expertos enrutados como pesos codificados en trellis a 4 bits. Se anade una tabla de busqueda n-gram que el modelo lee en la capa 1 (20,5 GB en disco, nunca residente en memoria), una cabeza de borrador v2 para decodificacion especulativa y una torre de vision opcional. La decodificacion especulativa propone tokens mediante la cabeza borrador y el modelo principal los verifica.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort="xhigh"` es el recomendado por el autor).
- Razonamiento eficiente en tokens: reduce sustancialmente el numero de tokens de pensamiento respecto al modelo base.
- Codigo: mejoras declaradas de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 frente al base.
- Matematicas: +1,3 pp en AIME 2026 frente al base.
- Tareas agenticas y de terminal: +7,0 pp en Terminal-Bench 2.1.
- Soporte de vision mediante la torre de vision opcional (imagenes desde halogen 0.22.2).
- Decodificacion especulativa mediante cabeza borrador entrenada (halogen 0.22.4 o superior).
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento agentico en terminal: el modelo esta optimizado para tareas de Terminal-Bench, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores con menos tokens de pensamiento, reduciendo coste y latencia.
- Generacion de codigo en local: con mejoras declaradas en LiveCodeBench, puede integrarse en entornos de desarrollo sobre una maquina Strix Halo para autocompletado, refactorizacion y generacion de pruebas sin depender de la nube.
- Analisis de imagenes con contexto largo: la torre de vision opcional permite procesar capturas, diagramas o documentos escaneados junto con prompts extensos gracias a la ventana de hasta 262.144 tokens.
- Asistente de investigacion con documentos largos: el contexto amplio y la tabla n-gram permiten mantener conversaciones multi-turno sobre corpus extensos en una sola sesion.
- Automatizacion de tareas de matematicas y analisis cuantitativo: el ajuste fino mejora AIME 2026, lo que lo hace util para resolucion de problemas paso a paso en entornos educativos o de analisis.
- Despliegue local en hardware AMD de consumo: al estar empaquetado para halogen en Strix Halo, permite ejecutar un MoE de 35B en una GPU integrada sin GPUs dedicadas de datacenter.
- Prototipado de agentes con razonamiento eficiente: la reduccion de tokens de pensamiento abarata las cadenas de razonamiento multi-paso en produccion.

## Benchmarks y rendimiento

Los datos disponibles son mejoras relativas frente al modelo base reportadas por el autor del ajuste fino, no valores absolutos:

| Benchmark | Mejora frente al base | Notas |
|---|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp | 54,2% menos tokens de pensamiento (mediana), 48,2% menos (media) |
| LiveCodeBench | +7,1 pp | no disponible detalle |
| AIME 2026 | +1,3 pp | no disponible detalle |
| DeepSWE v1.1 | +1,2 pp | no disponible detalle |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GiB de pesos fijados en memoria con la configuracion por defecto (4 slots, contexto de 262.144 tokens), mas unos 25 GiB reservados para el pool de KV y memoria de trabajo.
- Almacenamiento: 18,4 GB para el checkpoint, hasta 20,5 GB de cache de fichero para la tabla n-gram, 510 MB para la cabeza borrador y 893 MB para la torre de vision.
- GPU recomendadas: AMD Strix Halo (gfx1151) con drivers ROCm configurados. No se declara compatibilidad con GPUs NVIDIA ni con otras arquitecturas.
- GPU de consumo: el modelo esta disenado para GPUs integradas Strix Halo, no para GPUs dedicadas convencionales.
- Opciones de despliegue: exclusivamente el servidor halogen (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.22.4` o superior) mediante podman o docker con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con vLLM, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-ht4-HGN (este) | 35B totales / 3B activos | 262.144 tokens | Apache 2.0 | `.hgn` (halogen) | Solo Strix Halo |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Requiere hardware mayor |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Sin ajuste de eficiencia |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | no disponible | no disponible | `.hgn` (halogen) | Version stock sin ajuste Swift |

## Limitaciones y advertencias

- Los pesos en formato `.hgn` no cargan en Transformers, vLLM ni llama.cpp; el modelo queda atado al motor halogen y al hardware Strix Halo.
- Requiere halogen 0.22.4 o superior para la cabeza borrador v2 y 0.22.2 o superior para vision.
- El contexto de 262.144 tokens exige reservar unos 25 GiB para el pool de KV, lo que limita el despliegue a maquinas con memoria unificada suficiente.
- La tabla n-gram ocupa hasta 20,5 GB de cache de fichero adicional, lo que puede afectar al rendimiento si el almacenamiento es lento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, el formato propietario y la dependencia de halogen condicionan la portabilidad y el uso comercial en infraestructuras no AMD.
- El modelo tiene cero descargas y cero likes en el momento de la ficha; se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Swift-Qwen4-35B-A3B-ht4-HGN
- Modelo base ajustado (BF16): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version GGUF del ajuste: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint HT4 stock de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Repositorio del motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
