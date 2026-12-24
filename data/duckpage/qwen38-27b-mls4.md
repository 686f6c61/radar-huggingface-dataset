# duckpage/qwen38-27b-mls4

## Resumen

`duckpage/qwen38-27b-mls4` es una conversion del checkpoint multimodal `Qwen/Qwen3.8-27B` (texto + imagenes) al formato **MLS4** del motor de inferencia Malleus, desarrollado por el usuario duckpage para APUs AMD RDNA 3.5 (gfx1150/gfx1151, por ejemplo la Radeon 890M). No es un modelo nuevo: es el mismo modelo base con los pesos recuantizados a 4 bits, empaquetados en un contenedor GGUF v3 con extension `.malleus` de 17,6 GB en disco.

La relevancia de esta conversion esta en el diseno de "una sola copia de pesos": el prefill y el decode leen los mismos pesos de 4 bits en esquema W4A8, en lugar de mantener una copia ancha en fp16 para el prefill. Segun el autor, esto permite ejecutar un modelo denso de 27B en una APU con 32 GB de RAM de sistema, con un rendimiento de prefill y decode ligeramente superior a `llama.cpp` con `Q4_K_M` y flash attention.

El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo conserva la torre de vision del checkpoint original. La ficha se publica bajo Apache-2.0, heredada del modelo base, y el repo tiene 0 descargas y 0 likes en el momento de la consulta (creado el 16 de noviembre de 2026, actualizado el 19 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso multimodal (texto + imagenes), segun modelo base Qwen3.8-27B; detalles de atencion y capas no disponibles |
| Parametros totales | 27B (nominal, segun identificador del modelo base); parametros exactos no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue (`--ctx 32768` / `MALLEUS_CTX`); maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | MLS4: 4 bits con grupo de 128 y rotacion de Hadamard aleatorizada; esquema W4A8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor GGUF v3 con extension `.malleus` (formato especifico de Malleus, no compatible con llama.cpp); 17,6 GB en disco |
| Modelo base | Qwen/Qwen3.8-27B (checkpoint bf16 de referencia, ~55 GB) |
| Motor de inferencia | Malleus (libreria Python `malleus`), API compatible con OpenAI en el puerto 8090 |
| Hardware objetivo | APUs AMD RDNA 3.5, gfx1150 / gfx1151 (p. ej. Radeon 890M) |

## Arquitectura y entrenamiento

Esta publicacion no introduce entrenamiento nuevo: es una conversion de formato y precision del checkpoint `Qwen/Qwen3.8-27B`, tal y como declara el autor ("la conversion cambia el formato de almacenamiento y la precision de los pesos, nada mas"). La arquitectura subyacente es la del modelo base, un transformador denso multimodal de 27B con capacidades de texto e imagen, pero la model card no detalla numero de capas, dimensiones, tipo de atencion ni datos del entrenamiento original.

La innovacion tecnica esta en el formato MLS4. Los pesos se cuantizan a 4 bits con tamano de grupo 128, aplicando previamente una rotacion de Hadamard aleatorizada junto con calibracion GPTQ. La rotacion distribuye los valores atipicos en el espacio de pesos de forma que la rejilla de 4 bits resulta utilizable sin necesidad de conservar outliers en fp16, lo que a su vez permite que el prefill y el decode compartan la misma copia de pesos en W4A8. El formato esta documentado en el repositorio del motor, en `src/crates/malleus-gguf`.

El autor menciona ademas decodificacion especulativa MTP (multi-token prediction) como la tecnica que permite superar el suelo de rendimiento impuesto por el ancho de banda en una APU. La validacion de calidad se realiza contra el checkpoint bf16 original mediante `malleus golden`, que compara top-1 del ultimo token, divergencia KL y una generacion greedy; los tensores de referencia estan publicados en `duckpage/malleus-golden`, de modo que la comprobacion puede repetirse sin descargar los 55 GB del bf16.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto a texto.
- Comprension de imagenes: al conservarse la torre de vision del modelo base, puede describir, resumir o razonar sobre imagenes en el mismo prompt.
- Conversacion multi-turno: el servidor expone `/v1/chat/completions` compatible con OpenAI, con estado KV dimensionado mediante `MALLEUS_CTX`.
- Procesamiento de prompts largos: hasta 32.768 tokens en la configuracion de ejemplo.
- Ejecucion local en hardware AMD integrado: no requiere GPU dedicada ni CUDA.
- Capacidades especificas del modelo base (tool calling, modo de razonamiento con etiquetas think, agentes, codigo o matematicas): no documentadas en esta publicacion; deben consultarse en la model card de `Qwen/Qwen3.8-27B`.

## Casos de uso

- Asistente local multimodal en portatiles con APU AMD: el paquete de 17,6 GB cabe en equipos con 32 GB de RAM de sistema y la Radeon 890M puede servir el modelo a traves de una API compatible con OpenAI, permitiendo prototipos de chat con imagenes sin depender de la nube.
- Document QA con imagenes: subir capturas de pantalla, diagramas o paginas escaneadas junto a una pregunta; el modelo procesa prompt e imagen dentro de la misma ventana de 32.768 tokens.
- Transcripcion y analisis de capturas de registro de errores: introducir una imagen de un stack trace o de un log y pedir al modelo un resumen o una hipotesis de causa; util en soporte tecnico interno.
- Demostraciones offline y entornos sin red: al ejecutarse integramente en local con un contenedor Podman, es adecuado para escenarios con requisitos de privacidad (datos sanitarios, legales) donde no se puede enviar informacion a servicios externos.
- Bank de pruebas para evaluacion de cuantizacion: el repositorio `duckpage/malleus-golden` y la herramienta `malleus golden` permiten comparar la salida MLS4 contra bf16, por lo que sirve para validar pipelines de cuantizacion propios (KL, top-1, comparaciones greedy).
- Backend de agentes en investigacion sobre hardware de bajo consumo: con la API OpenAI y un motor que expone `/v1/chat/completions`, puede integrarse en frameworks de agentes para medir latencia real en un dispositivo RDNA 3.5 sin necesidad de reescribir el cliente.

## Benchmarks y rendimiento

Datos medidos por el autor en gfx1150 (Radeon 890M, 32 GB de RAM de host), frente a `llama.cpp` con `Q4_K_M` y flash attention. No se publican resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Metrica | Qwen3.8-27B MLS4 | llama.cpp Q4_K_M (flash attn) |
|---|---|---|
| Prefill 512 tokens (tok/s) | 209,3 | 191,7 |
| Prefill 1024 tokens (tok/s) | 220,3 | 215,2 |
| Prefill 2048 tokens (tok/s) | 214,6 | 213,9 |
| Prefill 8192 tokens (tok/s) | 203,1 | 200,0 |
| Decode 128 tokens (tok/s) | 5,02 | 4,74 |

El autor advierte que estos numeros corresponden a una APU concreto y que el decode esta limitado por el ancho de banda de memoria del dispositivo. El metodo y las salvedades completas estan en `MODELS.md` del repositorio del motor.

## Requisitos de hardware

- Almacenamiento: 17,6 GB para el archivo `.malleus`. El checkpoint bf16 de referencia ocupa unos 55 GB, pero no es necesario para ejecutar el modelo.
- Memoria: el modelo esta pensado para APU con 32 GB de RAM de host (medido en Radeon 890M con 32 GB). El motor imprime en la fase pre-flight el coste del modelo y de la sesion KV y rehusa arrancar si no caben.
- GPU objetivo: APUs AMD RDNA 3.5 en gfx1150 y gfx1151 (Radeon 890M y familiares). No esta documentada compatibilidad con GPUs NVIDIA ni con RDNA 2/3 dGPU.
- VRAM dedicada: no disponible; el modelo usa memoria de sistema compartida del APU.
- Despliegue: contenedor Podman con `Containerfile` del repositorio (etapa `runtime`), o binario extraido de la imagen. El comando `malleus serve --model ... --ctx 32768` sirve la API en el puerto 8090. La descarga de pesos se hace con `hf download duckpage/qwen38-27b-malleus`. Las opciones para vLLM, llama.cpp, Ollama o TGI no estan documentadas para este formato.
- Rendimiento esperado: 5,02 tok/s de decode a 128 tokens y 203-220 tok/s de prefill en el escenario medido. No hay datos de latencia end-to-end ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prefill 2048 (tok/s) | Decode 128 (tok/s) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.8-27B MLS4 (este) | 27B denso | 32.768 (configurado) | 214,6 | 5,02 | Apache-2.0 | GGUF v3 `.malleus` (W4A8) |
| Qwen3.8-27B en llama.cpp Q4_K_M | 27B denso | No disponible | 213,9 | 4,74 | Apache-2.0 (heredada) | GGUF Q4_K_M |
| Qwen3.8-27B bf16 | 27B denso | No disponible | No disponible (~55 GB de pesos) | No disponible | Apache-2.0 | safetensors bf16 |

Las cifras de la fila de llama.cpp provienen de las mediciones del propio autor para el mismo hardware (gfx1150) y el mismo checkpoint, por lo que solo son comparables entre si en ese dispositivo. Otras alternativas de la misma categoria (p. ej. modelos multimodales densos de 27B en otros formatos) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Formato propietario: el archivo `.malleus` solo lo lee el motor Malleus; no es un GGUF estandar. El comando de descarga del ejemplo de la model card (`hf download duckpage/qwen38-27b-malleus`) apunta a un nombre de repositorio distinto del `duckpage/qwen38-27b-mls4` de esta ficha, por lo que conviene verificar el identificador antes de lanzarlo.
- Dependencia de hardware: la inferencia esta documentada para APUs AMD RDNA 3.5 (gfx1150/gfx1151). No hay datos de rendimiento ni certificacion en otras GPUs, y el modelo no es utilizable en CUDA con este formato.
- Cuantizacion a 4 bits: la perdida de calidad frente a bf16 no se publica como cifra; el autor solo describe la metodologia (`malleus golden` con top-1, KL y comparacion greedy) y los tensores de referencia.
- Decode lento: 5,02 tok/s es suficiente para uso interactivo muy conservador, pero no para aplicaciones de generacion larga en tiempo real.
- Ausencia de datos de sesgos, alucinacion, seguridad y adherencia en idiomas; la ficha del modelo base es la referencia obligada.
- Licencia Apache-2.0 heredada del modelo base: se permite uso comercial, pero la atribucion y las condiciones de la licencia original deben mantenerse; el copyright sigue siendo de los autores del modelo base.
- Soporte y mantenimiento no acreditados: el repo tiene 0 descargas y 0 likes y no se documentan usuarios en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/duckpage/qwen38-27b-mls4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Malleus (repositorio): https://github.com/duckpage/malleus
- Documentacion de rendimiento y caveats: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
- Tensiones de referencia para validacion de calidad: https://huggingface.co/datasets/duckpage/malleus-golden
