# mmarreir/Qwen4-35B-A3B-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Basalt-Ampere es un paquete de inferencia autocontenido en formato `.basalt` del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el usuario mmarreir el 18 de diciembre de 2026 a partir de la cuantizacion UD-Q4_K_XL de unsloth (GGUF), adaptada para ejecutarse en GPU Ampere (sm_86) y arquitecturas posteriores mediante el runtime Basalt.

El problema que resuelve es la ejecucion de un MoE de 35B en tarjetas consumer de 24 GB como la RTX 3090: los packs NVFP4 y MXFP8 de Basalt exigen Ada o Blackwell (sm_89 o superior), y este pack almacena las hyper-connections en int8 (`hc8`) para bajar el requisito a Ampere. Todo el modelo cabe en un unico archivo de 35,7 GiB que incluye pesos, tokenizador, protocolo de chat, torre de vision (mmproj) y el drafter de bloques DFlash 2 de RadixArk para decodificacion especulativa.

Es relevante porque combina contexto de hasta 1.048.576 tokens (1M), vision, API compatible con OpenAI y Anthropic, y un rendimiento medido de unos 145 tokens/s en un solo stream sobre una RTX 3090, con licencia Apache-2.0 y 6.182 descargas en diez dias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con hyper-connections en int8 (`hc8`) en este pack |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); configuracion recomendada por el autor: 400.000 en RTX 3090 |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); hyper-connections en int8; KV cache en int8 configurable |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un unico archivo de 35,7 GiB con pesos, tokenizador, protocolo de chat, tower de vision mmproj y drafter DFlash 2) |

Datos adicionales del paquete: SHA-256 `c85268b46af480b6bc00db249bd76b17947da5b1864a6ad051433e77620c7027`; ID servido por la API: `Qwen4-35B-A3B UD-Q4_K_XL`; tamano del repo en Hugging Face: 38,3 GB; libreria: `basalt`.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, identificado internamente como `qwen4exp`. Este publish no es un modelo entrenado desde cero, sino una conversion: parte de la cuantizacion UD-Q4_K_XL de `unsloth/Qwen4-35B-A3B-GGUF` (dos shards) junto con su torre de vision `mmproj-BF16`, y se convierte con la herramienta `tools/convert` de Basalt en modo GGUF, con el drafter DFlash 2 de RadixArk adjunto.

La innovacion especifica del pack es el almacenamiento de las hyper-connections en int8 (`hc8`), lo que permite ejecutar el modelo en Ampere (sm_86) y posteriores sin GPU Ada o Blackwell. El paquete integra ademas el drafter de bloques DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) con su vocabulario de draft, que actua como mecanismo de decodificacion especulativa; en la configuracion de ejemplo se usa `"spec": 8`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos por token.
- Capacidades multimodales de vision: el pack incluye la torre de vision `mmproj-BF16` y la configuracion admite `"vision": "dynamic"`.
- Contexto muy largo: hasta 1.048.576 tokens, con opciones `kv-resident` y `kv-disk` para no mantener toda la KV cache en VRAM.
- Decodificacion especulativa mediante el drafter DFlash 2 integrado en el archivo.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) y con Anthropic, expuesto en el puerto 8080.
- Ejecucion de expertos residentes en VRAM (`"engine": { "resident-experts": true }`) con complemento en RAM.
- Soporte de KV cache en int8 (`"kv": "int8"`).
- Multi-turno y streaming segun el protocolo de chat embebido en el pack.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible (no se detalla en la informacion proporcionada).

## Casos de uso

- Asistente local con contextos de documentos extensos: con hasta 1M de tokens de ventana y `kv-disk` para la KV cache, se puede cargar un repositorio de codigo o un informe completo y hacer preguntas sobre el sin fragmentar en chunks.
- Razonamiento asistido por vision en estacion de trabajo: la torre mmproj integrada permite analizar capturas, diagramas o imagenes tecnicas con el mismo archivo y servidor, sin un pipeline multimodal aparte.
- Servidor privado de inferencia on-premise: el binario `basalt serve` expone una API compatible con OpenAI y Anthropic, de modo que herramientas existentes (clientes de chat, SDKs) apuntan a `localhost:8080` sin cambios de codigo.
- Inferencia interactiva en GPU consumer: con unos 19,6 GiB de pesos en una RTX 3090 de 24 GB y unos 145 tokens/s por stream, es viable para uso individual o de un pequeno equipo con `max-running: 1`.
- Generacion rapida con decodificacion especulativa: el drafter DFlash 2 con `spec: 8` reduce la latencia en tareas de completado o chat, donde el modelo genera texto coherente con el contexto previo.
- Prototipado de agentes y evaluacion de MoEs de 35B: al ser un solo archivo autocontenido con licencia Apache-2.0, resulta practico para benchmarks comparativos, pruebas de cuantizacion y despliegue rapido en infraestructura Ampere existente.
- Automatizacion de extraccion de informacion sobre corpus largos: procesar actas, contratos o registros con la ventana de 400.000 tokens recomendada y devolver salidas estructuradas via la API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es operativo: aproximadamente 145 tokens/s single-stream con especulacion DFlash 2, medido en una RTX 3090, con unos 19,6 GiB de pesos colocados en VRAM (expertos residentes con un pequeno complemento en RAM).

## Requisitos de hardware

- VRAM estimada: el pack coloca unos 19,6 GiB de pesos en VRAM en una GPU de 24 GB; el archivo ocupa 35,7 GiB en disco y el repo 38,3 GB, con parte de los pesos en RAM.
- GPU recomendadas: Ampere sm_86 o posteriores. El autor menciona explicitamente la RTX 3090 (24 GB). Las arquitecturas Ada/Blackwell (sm_89+) tambien son compatibles y pueden usar los packs NVFP4 y MXFP8 de Basalt en lugar de este.
- Consumer GPU: cabe en una RTX 3090 de 24 GB con unos 19,6 GiB residentes y complemento en RAM; el requisito es usar un build de Basalt con soporte Ampere, como `Basalt-Ampere` (fork sm_86 autonomo).
- Opciones de despliegue: runtime Basalt (`basalt serve --config`), con API OpenAI/Anthropic en el puerto 8080. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- KV cache: por defecto el ejemplo usa 400.000 tokens con `"kv": "int8"`; para 1M hay que activar `kv-resident` y `kv-disk` para que la KV cache no tenga que caber entera en VRAM.
- Latencia y throughput: unos 145 tokens/s single-stream con DFlash 2 en RTX 3090; no se dan datos de latencia ni de throughput multi-stream.
- Windows: existe un lanzador opcional `basalt-launcher` para cambiar entre modelos y configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Ampere | 35B totales / 3B activos | Hasta 1M (400k recomendado en 3090) | `.basalt`, UD-Q4_K_XL, hc8 | Apache-2.0 | Hugging Face (mmarreir), 6.182 descargas |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible en esta ficha | GGUF UD-Q4_K_XL (dos shards) + mmproj-BF16 | Apache-2.0 | Hugging Face (unsloth) |
| Packs NVFP4 / MXFP8 de Basalt para Qwen4-35B-A3B | 35B totales / 3B activos | No disponible en esta ficha | Basalt NVFP4 / MXFP8 | Apache-2.0 | Requieren Ada o Blackwell (sm_89+) |

Comparativa de rendimiento: no disponible (no hay benchmarks publicados en la informacion proporcionada).

## Limitaciones y advertencias

- Dependencia del runtime: el formato `.basalt` solo se ejecuta con Basalt (o el fork `Basalt-Ampere` en sm_86); no es portable a llama.cpp, vLLM u Ollama.
- Requisito de arquitectura: en tarjetas Ampere hace falta un build especifico con soporte sm_86; los packs NVFP4 y MXFP8 del mismo modelo no sirven en Ampere.
- Contexto largo: el ejemplo de 400.000 tokens es una eleccion practica para 24 GB, no un limite del modelo. Usar 1M exige activar `kv-resident` y `kv-disk` y disponer de RAM y disco suficientes.
- Colocacion parcial: unos 19,6 GiB residen en VRAM con un complemento en RAM; un sistema con poca RAM o sin swap puede degradar el rendimiento o fallar al cargar.
- Concurrencia limitada: la configuracion de referencia usa `max-running: 1`, pensada para un solo stream; el throughput agregado con varios usuarios no esta documentado.
- Idiomas: no se declaran idiomas soportados en la informacion disponible; no se puede asumir cobertura multilingue concreta.
- Capacidades de tool calling, agentes y modo de razonamiento: no documentadas en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible para este pack; al ser una cuantizacion Q4_K_XL, la perdida de calidad frente al modelo en BF16 no se cuantifica en la model card.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes de terceros (drafter DFlash 2 de RadixArk) por si tienen terminos propios.
- Fecha y mantenimiento: el paquete se publico el 18 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026; con solo 2 likes y 6.182 descargas, el soporte comunitario es escaso.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/mmarreir/Qwen4-35B-A3B-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere (sm_86): https://github.com/dunkman/Basalt-Ampere
- Lanzador opcional para Windows: https://github.com/MarcelodeFreitas/basalt-launcher
