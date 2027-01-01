# AnosVoldigoad1/Gemma-4-E4B-Basalt-NVFP4-INT8

## Resumen

Gemma-4-E4B-Basalt-NVFP4-INT8 es un paquete de cuantizaciones del modelo multimodal google/gemma-4-E4B-it, publicado por AnosVoldigoad1 y curado por P.AI Studio para su uso en PAI LLM Hub y en el motor de inferencia PAI-Basalt. El modelo base es un modelo any-to-any (texto, vision, audio y video) de la familia Gemma 4, con variante E4B (denominacion de tamano eficiente de la serie) y version instruct (it).

El repositorio no contiene pesos en formato convencional (GGUF o safetensors completos), sino artefactos propietarios del motor Basalt: packs NVFP4 en dos variantes (Compact de 6,18 GB y Standard de 11,29 GB) y pesos INT8-ConvRot en safetensors de 12,05 GB. Se ofrece tanto la build oficial como una build "Heretic" sin censura. Todos los formatos estan optimizados para GPUs NVIDIA Blackwell de arquitectura sm_120 (RTX 5050 a 5090), con perfiles de memoria que permiten ejecutar el modelo en GPUs de 8 GB de VRAM.

Su relevancia reside en que demuestra una via de despliegue local de un modelo multimodal bajo el formato NVFP4 nativo de Blackwell, con soporte de audio, vision, video, PLE y MTP, y con licencia Apache 2.0. El tamano total del repositorio es de 59,0 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento reciente (creado el 31 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; el repositorio solo detalla el formato de cuantizacion NVFP4 / INT8-ConvRot) |
| Parametros totales | no disponible (la denominacion E4B indica variante eficiente de 4B, pero no se publica el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (Compact y Standard), INT8-ConvRot |
| Idiomas soportados | en, fa, ar, zh, de, fr, es, ja, ko, ru, tr y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt) para NVFP4; safetensors para INT8-ConvRot |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. Lo que si se documenta es que el modelo base es google/gemma-4-E4B-it, un modelo multimodal de pipeline any-to-any con soporte de vision, audio y video, y que la cuantizacion NVFP4 trabaja en precision FP4 nativa sobre la arquitectura sm_120 de NVIDIA Blackwell, mientras que las tablas auxiliares (PLE, audio y vision) pueden mantenerse en BF16 sin cuantizar en la variante Standard.

La innovacion tecnica del paquete es doble. Por un lado, el formato NVFP4 Compact reduce el pack a 6,18 GB manteniendo audio, vision, video, PLE y MTP, lo que permite ejecutarlo en GPUs Blackwell de 8 GB. Por otro lado, el formato INT8-ConvRot aplica una rotacion de pesos antes de cuantizar a INT8, tecnica habitual para preservar la precision en modelos transformer. El repositorio incluye ademas una build "Heretic", derivada de Gemma-4-E4B-it-heretic, que elimina las restricciones de contenido del modelo oficial. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto multimodal any-to-any: entrada y salida de texto, con soporte de vision, audio y video.
- Soporte de thinking mode a traves de MTP (multi-token prediction) y PLE (parameter-light embeddings), segun la ficha del repositorio.
- Capacidades multilingues en 11 idiomas explicitos (ingles, persa, arabe, chino, aleman, frances, espanol, japones, coreano, ruso, turco) mas multilingue generico.
- Vision: procesamiento de imagenes con modo dinamico configurable (`--vision dynamic` en el servidor Basalt).
- Audio y video: incluidas en el pack Compact y Standard.
- Servidor local compatible con las APIs de OpenAI y Anthropic mediante `basalt.exe serve`.
- Build alternativa sin censura (Heretic) para casos donde se necesita evitar rechazos por politica de contenido.
- Tool calling y function calling: no disponible (no se documenta en la ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).

## Casos de uso

- Despliegue local en portatiles y equipos de escritorio con RTX 5050, 5060 o 5070: el pack Compact de 6,18 GB cabe en 8 GB de VRAM y permite ejecutar el modelo multimodal completo (texto, vision, audio, video) con un servidor compatible con OpenAI y Anthropic.
- Prototipado de asistentes multimodales en un entorno aislado: la build ofrece API local con `basalt.exe serve`, lo que facilita conectar una interfaz tipo chat a un endpoint compatible con OpenAI sin depender de servicios en la nube.
- Procesamiento de documentos con imagenes en un flujo offline: la capacidad de vision unida a la ventana any-to-any permite extraer informacion de capturas, escaneos o fotografias dentro de un pipeline local.
- Evaluacion de cuantizacion NVFP4 frente a BF16/INT8: los tres formatos (Compact, Standard e INT8-ConvRot) coexisten en el mismo repo, lo que permite medir la perdida de calidad introducida por cada nivel de cuantizacion.
- Investigacion sobre modelos sin censura: la build Heretic, derivada de Gemma-4-E4B-it-heretic, permite estudiar el comportamiento de modelos con mitigaciones de seguridad reducidas en tareas de analisis de robustez o estudios de alineacion.
- Analisis de audio y video en local: el pack NVFP4 mantiene las tablas de audio y vision, de modo que el modelo puede procesar entradas audiovisuales sin reconvertir a formatos externos.
- Integracion en un hub de modelos gestionado: el repositorio esta pensado para PAI LLM Hub y el motor PAI-Basalt, de forma que un equipo puede distribuir el pack desde un hub interno y lanzar el servidor con un comando.
- Experimentos academicos con modelos multilingues: el soporte de 11 idiomas explicitos permite evaluar capacidades multilingues en un entorno controlado y sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 8 GB para el pack NVFP4 Compact (6,18 GB de pesos mas margen de memoria y contexto). La ficha menciona "automatic 8 GB VRAM memory-margin profiles" en PAI-Basalt v0.12.0+.
- VRAM recomendada: 12 a 32 GB para el pack NVFP4 Standard (11,29 GB) y para INT8-ConvRot (12,05 GB).
- GPUs compatibles: NVIDIA Blackwell sm_120, es decir, RTX 5050, 5060 y 5070 (portatil y escritorio) en la variante Compact; 16 GB o mas para Standard segun la propia ficha. Para tarjetas A100 o H100 no se documenta compatibilidad: el motor oficial es PAI-Basalt para Windows x64 y sm_120.
- Compatibilidad con consumer GPU: si, RTX 50 series con 8 GB o mas; no se documenta soporte para RTX 30 o 40 series.
- Opciones de despliegue: PAI-Basalt v0.12.0+ (Windows x64, sm_120), que expone un servidor local compatible con OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Basalt-NVFP4-INT8 | Basalt NVFP4 / INT8-ConvRot | 6,18 a 12,05 GB por variante | Si (texto, vision, audio, video) | Apache 2.0 | Hugging Face (repo propio) |
| google/gemma-4-E4B-it (base) | Pesos originales del autor | no disponible | Si | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-it-heretic | no disponible | no disponible | no disponible | no disponible | Referenciado en la ficha |
| PAI-Basalt (motor) | Binario (Windows x64) | no aplica | Soporte de Gemma-4, Qwen3.5 | MIT | GitHub P-AI-Studio |

No se dispone de comparativa numerica con otros modelos de tamano y tarea comparables; no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor propietario de terceros: los archivos `.basalt` requieren PAI-Basalt v0.12.0+ para Windows x64 y arquitectura sm_120. La libreria stock `jesdga95/basalt` no habilita todas las anchuras de capa ni funcionalidades del modelo, segun la propia ficha.
- Sin soporte documentado para vLLM, llama.cpp, Ollama, TGI ni otras pilas estandar, lo que limita la portabilidad.
- Compatibilidad restringida a GPUs NVIDIA Blackwell sm_120; no se documenta funcionamiento en A100, H100, RTX 30 ni RTX 40.
- La build Heretic elimina las restricciones de contenido del modelo oficial; su uso en produccion debe revisarse frente a las politicas de contenido aplicables.
- No se publican datos de contexto, parametros exactos, benchmarks ni calidad de cuantizacion, por lo que el rendimiento real debe medirse en el caso de uso concreto.
- El repositorio tiene 59,0 GB y 0 descargas en la fecha de consulta, lo que indica que es un lanzamiento nuevo y no probado por la comunidad.
- La licencia del modelo base es Apache 2.0, pero el motor de inferencia PAI-Basalt tiene licencia MIT y el uso conjunto queda sujeto a ambas.
- Riesgo de alucinacion: no se documenta ningun analisis especifico; al ser un modelo de 4B con cuantizacion FP4/INT8, cabe esperar mayor riesgo de errores factuales que en variantes mayores.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Gemma-4-E4B-Basalt-NVFP4-INT8
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Motor PAI-Basalt (releases): https://github.com/P-AI-Studio/PAI-Basalt/releases
- Motor PAI-Basalt (repositorio): https://github.com/P-AI-Studio/PAI-Basalt
- Organizacion P.AI Studio: https://huggingface.co/P-AI-Studio
