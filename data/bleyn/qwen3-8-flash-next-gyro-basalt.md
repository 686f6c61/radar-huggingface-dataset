# Bleyn/Qwen3.8-Flash-Next-Gyro-Basalt

## Resumen

Qwen3.8-Flash-Next Gyro-S (Basalt pack) es un empaquetado cuantizado del modelo Qwen3.8-Flash-Next de Qwen, preparado por el usuario Bleyn para el motor de inferencia Basalt. El pack contiene los pesos del modelo base transformados a un formato propietario `.basalt` en el que los expertos enrutados se almacenan como codigos APR trellis en una base rotada mediante Hadamard (el denominado "Gyro fold"), con tipos de empaquetado ggml 144-149. El objetivo es reducir el espacio en disco y permitir la inferencia de un modelo de mezcla de expertos de gran tamano en hardware limitado mediante paginacion desde SSD.

El modelo base es un transformer de mezcla de expertos con arquitectura `qwen4exp`: 48 capas, 512 expertos con 10 activos por token, embedding de 2560 dimensiones, 24 cabezas de atencion y 2 cabezas KV. La longitud de contexto nativa es de 262.144 tokens, ampliable con YaRN. El pack ocupa 58,2 GiB e incluye pesos, tokenizador, plantilla de chat, un drafter MTP, copias de hiperconexion de 8 bits y el proyector de vision (907 MB).

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion de un tercero, no de un modelo nuevo, y su utilidad depende de un PR no fusionado del motor Basalt. No se han publicado resultados de benchmarks para este pack, y el propio autor indica que la maquina de verificacion no podia mantenerlo residente, por lo que cualquier metrica mediria paginacion en lugar del formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer de mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos activos por token de 512 totales (no se indica el numero de parametros activos) |
| Longitud de contexto | 262.144 tokens (ampliable con YaRN) |
| Tipos de cuantizacion | APR trellis en tipos ggml 144-149; expertos plegados con rotacion Hadamard; hiperconexiones en 8 bits (`hc8`); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); fuente: GGUF `Qwen3.8-Flash-Next-Gyro-S-TQ1_0.gguf` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 48 capas y 512 expertos, de los cuales 10 se activan por token. La configuracion de atencion usa 24 cabezas de consulta y 2 cabezas KV (GQA), con un embedding de 2560 dimensiones. El pack incorpora ademas un drafter MTP (multi-token prediction) autodestilado con cabeza densa y vocabulario de borrador, lo que habilita decodificacion especulativa dentro del motor.

La innovacion tecnica del pack es el formato Gyro: cada experto plegado almacena `W · diag(s) · H_128ᵀ` por bloque de 128 entradas, donde `H_128` es la matriz de Sylvester-Walsh-Hadamard normalizada y `s` un vector de signos ±1. Toda activacion que entra en un peso plegado pasa por `H_128(s ⊙ x)` antes de cuantizarse. Los pesos se codifican como APR trellis: 128 pesos por bloque equivalen a una escala fp16 mas 64 pasos trellis de K bits, con el estado de 15 bits de cada paso mapeado a un codebook fp16 de 2048 puntos. La conversion se realizo con `tools/convert/convert.py` del arbol Basalt con soporte Gyro, aplicando `--compat-bf16` en las proyecciones que contenian `IQ4_NL` en el origen y registrando el error absoluto maximo medido por tensor. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de vision mediante el proyector `vision/mmproj` incluido en el pack (907 MB).
- Decodificacion especulativa mediante el drafter MTP autodestilado incluido en el archivo.
- Soporte de plantilla de chat y tokenizador embebidos en el pack.
- Servidor compatible con las APIs de OpenAI y Anthropic a traves de `bin/basalt serve`.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada para este pack concreto.

## Casos de uso

- Inferencia local de un MoE de gran tamano en estaciones de trabajo con varias GPU: Basalt reparte atencion y pesos densos en las tarjetas Blackwell, los expertos entre tarjetas pares y el resto en RAM de sistema (`--resident-budget-gib`), leyendo desde SSD lo que no cabe. Adecuado para equipos que no pueden alojar el modelo completo en VRAM.
- Despliegue de un endpoint compatible con OpenAI/Anthropic en infraestructura propia: el servidor de Basalt expone ambas APIs en `127.0.0.1:8080`, lo que permite sustituir proveedores cloud en prototipos sin reescribir clientes.
- Evaluacion de formatos de cuantizacion trellis: investigadores interesados en el formato Gyro pueden usar el pack para comparar la fidelidad de los expertos plegados frente a los cuants NVFP4, Q8_0 o Unsloth del mismo modelo base.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite tareas de resumen y extraccion sobre corpus extensos, ampliable con YaRN si el motor lo soporta.
- Tareas multimodales con imagen y texto: el proyector de vision incluido habilita casos de descripcion de imagenes o extraccion de informacion de capturas, sujeto a la implementacion del sidecar de vision en Basalt.
- Experimentacion con decodificacion especulativa: el drafter MTP embebido permite medir la aceleracion de la generacion frente a decodificacion autoregresiva estandar en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica numeros para este pack porque la maquina de verificacion no podia mantenerlo residente y cualquier medicion reflejaria paginacion en lugar del formato.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 58,2 GiB en disco; no cabe en una sola tarjeta de consumo. Basalt planifica en el arranque que parte reside en GPU, cual en RAM de sistema y cual se lee desde SSD.
- GPU recomendadas: el autor menciona tarjetas Blackwell (sm_120) para atencion y pesos densos; el reparto de expertos se hace entre tarjetas pares.
- Cabe en GPU de consumo: no de forma completa; requiere reparto entre varias GPU, RAM de sistema y SSD.
- Opciones de despliegue: exclusivamente el motor Basalt con soporte Gyro (PR #1782, hasta su fusion en `main`), compilado con `-DBASALT_MODELS=qwen4exp`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Dependen fuertemente del reparto residente/no residente y de la velocidad del SSD.
- Aviso: un binario sin soporte de plegado rechaza el pack al arrancar en lugar de producir resultados incorrectos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleyn/Qwen3.8-Flash-Next-Gyro-Basalt | 512 expertos, 10 activos; total no disponible | 262.144 | `.basalt` (Gyro-S, trellis) | Qwen Community 1.0 | Hugging Face, requiere Basalt con PR #1782 |
| jesdga/Qwen3.8-Flash-Next-Basalt | mismo modelo base | 262.144 | `.basalt` (NVFP4, Q8_0, cuants Unsloth) | Qwen Community 1.0 | Hugging Face, motor Basalt |
| Qwen3.8-Flash-Next (original) | mismo modelo base | 262.144 | safetensors/GGUF segun distribucion oficial | Qwen Community 1.0 | Hugging Face (Qwen) |
| Gyro-M / Gyro-L | mismo modelo base | 262.144 | `.basalt` (trellis de mayor tipo) | Qwen Community 1.0 | Anunciados en el mismo repositorio, aun no publicados |

## Limitaciones y advertencias

- Dependencia de un PR no fusionado: el pack requiere el soporte Gyro de Basalt (PR #1782); hasta que se integre en `main`, hay que compilar una rama concreta.
- Solo Gyro-S esta verificado; Gyro-M y Gyro-L comparten ruta de codigo pero no se decodificaron al publicarse el pack.
- Sin benchmarks publicados: no hay datos de calidad ni de rendimiento que permitan comparar la fidelidad del formato frente a otras cuantizaciones.
- Riesgo de alucinacion y sesgos: no documentados para este pack; se heredan los del modelo base, sobre los que no se aporta informacion.
- Idiomas soportados: no disponibles en la model card.
- Restricciones de licencia: Qwen Community License 1.0, cuyo texto completo va embebido en el pack y debe acompanar cualquier redistribucion. Revisar las condiciones de uso comercial antes de desplegar.
- Rendimiento dependiente del almacenamiento: al no caber residente, la latencia puede degradarse severamente si el SSD es lento o si el reparto residente no esta bien ajustado.
- Ecosistema limitado: no hay soporte en llama.cpp, vLLM, Ollama ni TGI, lo que reduce las opciones de integracion en produccion.
- Procedencia de la cuantizacion: el GGUF de origen fue cuantizado por `Agention` y convertido por el autor del pack; los errores de conversion se registran por tensor, pero no se ofrece una evaluacion de calidad end-to-end.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleyn/Qwen3.8-Flash-Next-Gyro-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- PR con soporte Gyro: https://github.com/jesdga95/basalt/pull/1782
- Documentacion de configuracion de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/configuration/index.md
- Pagina del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
- Documentacion de precision del formato: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen38-flash-next.md
- Packs no Gyro del mismo modelo base: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- PR del trabajo de formato Gyro-M/L por @wo73927: https://github.com/jesdga95/basalt/pull/392
- PR del trabajo de formato Gyro-M/L por @virtueer: https://github.com/jesdga95/basalt/pull/13
