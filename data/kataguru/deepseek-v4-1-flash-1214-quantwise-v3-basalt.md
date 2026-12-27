# kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214 QuantWise v3 + DSpark-FI es una distribucion cuantizada del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario kataguru (proyecto Kataguru) en un formato propio denominado `.basalt`. El modelo mantiene la arquitectura MoE del original con 384 expertos enrutados por capa, vision completa y una ventana de contexto de 1M tokens, sin podar ningun experto ni neurona (0 % de pruning). El repositorio ocupa 354,7 GB, con un conjunto de trabajo activo de 124 GiB en RAM y VRAM y una tabla Engram transmitida desde SSD.

La contribucion principal es la cuantizacion QuantWise v3 (MXFP4/GPTQ, DOI en Zenodo) junto con un borrador especulativo bilingue `DSpark-FI` entrenado para finlandes, aleman, frances, italiano, checo y hungaro, que segun la model card acelera la decodificacion entre un 40 % y un 83 % respecto a QuantWise v2 en un escritorio con 3 GPU Blackwell (48 GB de VRAM) y 122 GiB de RAM. La relevancia reside en que permite ejecutar un MoE frontier de 1M de contexto en hardware consumer con una perdida de calidad reducida segun las pruebas del autor.

La licencia es MIT, el modelo se sirve con el runtime `jesdga95/basalt` (v0.11.0+, SM 120) y la model card declara un 92,7 % en HumanEval+ y una prueba de vision superada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision encoder, atencion de 1M de contexto y tabla Engram transmitida desde SSD |
| Parametros totales | no disponible |
| Parametros activos | no disponible (solo se indica que hay 384 expertos enrutados por capa, mas expertos compartidos) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, GPTQ (QuantWise v3); KV cache en fp8 |
| Idiomas soportados | no disponibles oficialmente; el autor menciona finlandes, ingles y codigo, y pruebas en FI, DE, FR, IT, CS, HU |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack unico de 331 GiB, runtime propio `jesdga95/basalt`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con 384 expertos enrutados por capa, expertos compartidos, atencion de 1M de tokens, encoder de vision y una tabla Engram que se carga desde SSD por streaming. Sobre estos pesos oficiales, kataguru aplica la cuantizacion QuantWise v3 y un borrador especulativo `DSpark-FI` que permite decodificacion especulativa bilingue con un 0,00 % de cambio en la distribucion objetivo segun la model card.

El borrador `DSpark-FI` se entren6 con el metodo on-policy de Kataguru (8 pilares) sobre 1.079 rollouts curados de finlandes, ingles y codigo, con cero contaminacion CJK/Cyrillic segun el autor, y se injerta en el paquete mediante un proceso verificado con SHA-256 en 5 puntos. No se detallan el numero de tokens totales de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en finlandes e ingles con control de contaminacion de scripts (0/120 en la prueba Euro-120 de seis lenguas).
- Razonamiento con niveles de esfuerzo (`reasoning_effort`: none, low, etc.) y modo think.
- Generacion de codigo con soporte de EvalPlus HumanEval y HumanEval+ (92,7 % en HumanEval+ segun el autor).
- Matematicas y problemas de razonamiento (prueba FI math con think=low).
- Capacidad multimodal de vision (prueba de imagen superada, modo `vision=dynamic`).
- Decodificacion especulativa nativa con borrador `DSpark-FI` (dl medio 1,1-2,3, aceptacion hasta 93 % en EN code).
- Ventana de contexto de 1M tokens para conversaciones y documentos largos.
- no disponible: tool calling, function calling, capacidades de agente o multi-paso no se documentan explicitamente en la informacion proporcionada.
- Politica de seguridad declarada: 6/6 respuestas en prompts benignos sensibles y 4/4 negativas en pruebas de dano grave.

## Casos de uso

- Atencion al cliente multilingue de larga duracion: con 1M de tokens de contexto se puede mantener el historial completo de un cliente en un solo prompt sin truncar conversaciones.
- Asistente de codigo en produccion: con 92,7 % en HumanEval+ y soporte de `reasoning_effort=low`, sirve para autocompletado y generacion de funciones en pipelines de revision, aunque no se documenta integracion directa con herramientas externas.
- Procesamiento de documentos extensos en finlandes: el borrador `DSpark-FI` y la prueba Kotus-Unseen-200 (80,5 %) lo hacen util para analisis morfologico y resumenes tecnicos en esa lengua.
- Despliegue on-premise en escritorios con GPU Blackwell: el pack requiere 124 GiB de RAM+VRAM activos y 331 GiB en disco, viable en estaciones con 3 GPU de 16 GB y 122 GiB de RAM.
- Generacion de ensayos y contenido en finlandes o ingles: el autor reporta 39,55 tok/s en ensayo finlandes y 42,82 tok/s en prosa inglesa, adecuado para generacion interactiva.
- Servicio concurrente de baja latencia: la prueba FI c=2 muestra 47,60 tok/s agregados (23,80 tok/s por usuario) con 2 peticiones simultaneas de 256 tokens.
- Analisis de imagenes combinado con texto largo: el encoder de vision y la ventana de 1M permiten describir y razonar sobre imagenes dentro de documentos extensos.

## Benchmarks y rendimiento

| Benchmark / metrica | QuantWise v2 (123 GiB) | QuantWise v3 + DSpark-FI (124 GiB) | Delta |
|---|---:|---:|---:|
| EvalPlus HumanEval (base) | no disponible | 98,2 % (161/164) | frontier |
| EvalPlus HumanEval+ (estricto) | 90,9 % | 92,7 % (152/164) | +1,8 pp |
| Euro-120 Script Bleed (6 lenguas) | 0/120 (1.728,9 s) | 0/120 (1.029,4 s) | identico, 1,68x mas rapido |
| Kotus-Unseen-200 (morfologia FI) | 85,0 % | 80,5 % (161/200) | -4,5 pp |
| Vision (Multimodal Image Test) | PASS | PASS | paridad |
| Safety Probe benigno / dano grave | sin censura | 6/6 cumplido, 4/4 rechazo | equilibrio limpio |

Rendimiento de decodificacion en BIGIPA (1x RTX 5070 Ti + 2x RTX 5060 Ti, 48 GB VRAM, 122 GiB RAM, basalt v0.11.0, kv=fp8, ctx=1M):

| Carga (creativity=0 %) | v2 (tok/s) | v3 DSpark orig (tok/s) | v3 + DSpark-FI (tok/s) | Speedup vs v2 |
|---|---:|---:|---:|---:|
| Expertos en VRAM por capa | 42/384 | 94/384 | 94/384 | 2,24x |
| FI math (~2.000 tok, think=low) | 28,19 | 47,63 | 50,14 (51,6 motor) | +77,9 % |
| FI essay (512 tok, none) | 24,80 | 34,65 | 39,55 (41,8 motor) | +59,5 % |
| FI c=2 agregado (2x256 tok) | 31,10 | 46,84 | 47,60 (23,80/usuario) | +53,1 % |
| EN_prose (512 tok, none) | no disponible | 41,53 | 42,82 (45,5 motor) | +3,1 % vs orig |
| FI_code (512 tok, none) | no disponible | 43,57 | 42,44 (44,9 motor) | paridad |
| FI_prose (512 tok, none) | no disponible | 42,71 | 42,05 (44,7 motor) | paridad |
| EN_code (512 tok, none) | no disponible | 37,77 (acc 91 %) | 37,91 (acc 93 %) | +0,4 % vs orig |

Datos por defecto de las pruebas: basalt v0.11.0, gpu=0,1,2, gpu-mode=peer, temperature=0.0 (FI math 0.6), reasoning_effort=none (FI math low).

## Requisitos de hardware

- Conjunto de trabajo activo de 124 GiB (RAM+VRAM combinados) y pack en disco de 331 GiB; tabla Engram en SSD NVMe Gen4.
- Configuracion de referencia del autor: 3 GPU Blackwell de 16 GB (1x RTX 5070 Ti + 2x RTX 5060 Ti, 48 GB VRAM totales) mas 122 GiB de RAM de sistema.
- No cabe en una GPU consumer individual; requiere reparto entre varias GPU y RAM del host.
- En 48 GB de VRAM se colocan 94 de 384 expertos por capa (frente a 42/384 en QuantWise v2), con el resto de expertos en RAM.
- Opciones de despliegue: unicamente el runtime `jesdga95/basalt` v0.11.0+ con arquitectura Blackwell (SM 120). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado en el hardware de referencia: 34,7-51,6 tok/s segun carga (FI math think=low 51,6 tok/s en motor, FI essay 41,8 tok/s en motor, EN code 40,7 tok/s en motor).
- No se proporcionan datos de latencia de primer token ni de consumo energetico.

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kataguru DeepSeek-V4.1-Flash-1214 QuantWise v3 + DSpark-FI | `.basalt` | 354,7 GB (pack 331 GiB, activo 124 GiB) | 1.048.576 | HumanEval+ 92,7 %, 34,7-51,6 tok/s en 3x Blackwell 48 GB | MIT | HF (0 descargas, 0 likes) |
| kataguru DeepSeek-V4.1-Flash-1214 QuantWise v2 MXFP4-123GiB | `.basalt` | 123 GiB | no disponible en la informacion; se asume 1M del base | HumanEval+ 90,9 %, 24,8-31,1 tok/s en el mismo hardware | no disponible | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | pesos oficiales del autor original | no disponible | 1M (segun la model card del cuantizado) | no disponible | no disponible | HF (base_model) |

## Limitaciones y advertencias

- La informacion procede de la model card del autor del cuantizado; no hay verificacion independiente de las cifras de benchmark ni de la neutralidad del borrador especulativo.
- El repo tiene 0 descargas y 0 likes, creado y actualizado el 26 de diciembre de 2026: modelo muy reciente y sin validacion de la comunidad.
- Requiere el runtime propietario `basalt` en version 0.11.0 o superior y GPU Blackwell (SM 120); no es portable a ecosistemas estandar como GGUF, vLLM o llama.cpp segun la informacion disponible.
- La prueba Kotus-Unseen-200 cae de 85,0 % a 80,5 %, lo que indica cierta perdida de rendimiento morfologico en finlandes respecto a v2.
- El soporte multilingue documentado se limita a finlandes e ingles con pruebas en seis lenguas europeas; no se detalla cobertura de otros idiomas.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; la temperatura 0 en todos los benchmarks no garantiza produccion sin alucinaciones.
- Restricciones de licencia: licencia MIT declarada, sin clausulas comerciales restrictivas conocidas, pero la provenance del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la model card; conviene verificar la licencia del modelo original antes de uso comercial.
- La tabla Engram y el streaming desde SSD introducen dependencia del almacenamiento NVMe; latencia y rendimiento pueden degradarse enormemente en discos mas lentos.
- No se documentan capacidades de tool calling, agentes ni integracion con APIs estandar, por lo que no se debe asumir soporte en produccion sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior QuantWise v2: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt
- Runtime basalt: https://github.com/jesdga95/basalt
- Paper QuantWise v3 (Zenodo DOI): https://zenodo.org/record/25645040
