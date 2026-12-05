# N14QM/Inkling-2-Mini-3D-Coder-gguf

## Resumen

Inkling-2-Mini-3D-Coder-gguf es una coleccion de cuantizaciones GGUF del modelo base ccore/Inkling-2-Mini-3D-Coder, un modelo especializado en programacion de graficos 3D interactivos (Three.js, WebGL, shaders GLSL y Python de Blender). La publica el usuario N14QM bajo licencia Apache 2.0, manteniendo la licencia del modelo original. El modelo base lo desarrolla el equipo ccore.

El interes de esta publicacion es practico: ofrece 25 variantes de cuantizacion (desde IQ2_XXS hasta Q8_0) calibradas con imatrix especificamente para codigo 3D, de modo que se preserva la precision en coordenadas espaciales y la calidad del codigo generado en hardware de consumo. El modelo cuenta con 26.070.385.152 parametros totales segun los safetensors del modelo base, lo que lo situa en la franja de 26B.

La relevancia actual radica en que permite ejecutar localmente, via llama.cpp u Ollama, un modelo de generacion de codigo grafico de gran tamano sin depender de APIs en la nube, con control explicito del esfuerzo de razonamiento (reasoning_effort) y una ventana de contexto operativa de 16.384 tokens segun los ejemplos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en los ejemplos de la model card; maximo nativo no disponible) |
| Tipos de cuantizacion | IQ2_XXS, Q2_K, IQ3_XXS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, Q4_0, Q4_1, Q5_0, Q5_1 (25 variantes en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, uso de MoE, atencion lineal u otras innovaciones). El unico dato estructural confirmado es el numero de parametros totales, 26.070.385.152, extraido de los safetensors del modelo base. Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La aportacion tecnica documentada corresponde a esta publicacion GGUF: las cuantizaciones se han calibrado con imatrix optimizada para codigo 3D, con el objetivo declarado de conservar la precision de las coordenadas espaciales y la calidad del codigo generado. El modelo admite un parametro de esfuerzo de razonamiento con cuatro niveles (low, medium, high, max), lo que sugiere un modo de razonamiento configurable, aunque no se detalla su implementacion.

## Capacidades

- Generacion de codigo especializado en graficos 3D interactivos: Three.js, WebGL y shaders GLSL.
- Generacion de scripts Python para Blender.
- Razonamiento configurable mediante reasoning_effort con niveles low, medium, high y max.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Prototipado de escenas Three.js: el modelo genera codigo de escena completo (geometrias, materiales, luces, camara) que el desarrollador puede pegar directamente en un proyecto web, gracias a su entrenamiento especifico en este framework.
- Desarrollo de shaders GLSL: permite iterar sobre efectos visuales (iluminacion, postproceso, materiales personalizados) generando y corrigiendo codigo de shader con contexto de 16.384 tokens para mantener coherente el estado del pipeline.
- Automatizacion de Blender: generacion de scripts Python para modelado procedural, animacion o renderizado por lotes, ejecutables desde la consola de Blender.
- Educacion en graficos 3D: un entorno local con llama.cpp u Ollama permite a estudiantes experimentar con generacion de codigo WebGL sin coste de API ni envio de datos a terceros.
- Integracion en editores y asistentes de codigo: al ser GGUF compatible con llama.cpp, puede conectarse a LM Studio, Jan u Open WebUI como backend local para autocompletado y explicacion de codigo 3D.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las variantes IQ3/IQ4 caben en GPUs de consumo de 12 a 16 GB, lo que permite usar el modelo en equipos de desarrollo individuales.
- Generacion de demos interactivas: creacion de pequenas aplicaciones WebGL de demostracion para validar conceptos antes de invertir en desarrollo manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor:
  - IQ2_XXS / Q2_K: 8-12 GB.
  - IQ3_XXS / IQ3_M: 12-16 GB.
  - IQ4_XS: 16 GB (RTX 4060 Ti, RTX 4080).
  - Q4_K_M: 16-24 GB (opcion recomendada por el autor).
  - Q5_K_M / Q6_K: 24 GB (RTX 3090, RTX 4090).
  - Q8_0: 32 GB o mas de VRAM, o Mac con 36 GB o mas de RAM unificada.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4080, RTX 3090, RTX 4090; Apple Silicon con memoria unificada suficiente para Q8_0.
- Cabe en GPU de consumo: si, desde 8 GB en las variantes mas agresivas y con comodidad a partir de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (mediante Modelfile), LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (especializacion en codigo 3D) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento fuera del dominio de codigo 3D.
- Riesgo de alucinacion en APIs de Three.js, WebGL o Blender: al no haber benchmarks publicados, la correccion del codigo generado debe validarse siempre en ejecucion.
- El contexto documentado es de 16.384 tokens en los ejemplos; no se confirma cual es el maximo nativo del modelo base.
- Idiomas soportados no documentados; la model card esta redactada en vietnamita y no aclara el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial y redistribucion, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base; conviene revisar la model card original de ccore/Inkling-2-Mini-3D-Coder.
- Las cuantizaciones de 2 y 3 bits pueden degradar la precision de coordenadas espaciales y la coherencia del codigo; el propio autor recomienda Q4_K_M como equilibrio.
- El repositorio tiene 374,4 GB y cero descargas en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se han publicado benchmarks que respalden las afirmaciones de calidad del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/N14QM/Inkling-2-Mini-3D-Coder-gguf
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
