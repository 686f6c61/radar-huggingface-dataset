# JCFrags/Qwen4-35B-A3B-Crucible-Quality-Fast

## Resumen

Qwen4-35B-A3B-Crucible-Quality-Fast es una cuantizacion EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario JCFrags. El objetivo declarado es ofrecer una version optimizada para inferencia local rapida sobre un equipo con 128 GB de memoria unificada AMD Strix Halo, manteniendo la calidad de next-token lo mas cerca posible del modelo original en BF16. Emplea el formato EXL3 de ExLlamaV3 (version 1.7.0) y esta pensada para agentes de codigo y uso de herramientas en local.

La cuantizacion promedia 5,07 bits por peso en el decodificador, con precisiones diferenciadas por componente: expertos enrutados a 5 bits, atencion Gated DeltaNet a 6 bits, atencion dispersa y expertos compartidos a 8 bits, y embeddings de tokens en su precision original. Incluye una cabeza de borrador (MTP) calibrada para decodificacion especulativa y una torre de vision a 8 bits opcional. El modelo base es de tipo MoE (etiqueta qwen4_moe) con atencion hibrida; el repo pesa 45,7 GB, de los cuales 20,80 GB corresponden a una tabla de lookup n-gram oficial incluida.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantizacion orientada a velocidad en hardware consumer de gama alta (Strix Halo), y por otro, sirve como ejemplo de publicacion de un pack EXL3 con mediciones de calidad (KL y acuerdo top-1) y de rendimiento (tokens/s) frente a alternativas comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (Gated DeltaNet + atencion dispersa), etiqueta qwen4_moe; incluye cabeza MTP y torre de vision |
| Parametros totales | 12.385.951.360 (dato real de safetensors); el nombre del modelo base indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 262.144 tokens por defecto; hasta 1.048.576 tokens con `--ctx 1048576 --streams 1` |
| Tipos de cuantizacion | EXL3 (5,07 bits/peso de media); expertos enrutados 5 bits, Gated DeltaNet 6 bits, atencion dispersa y expertos compartidos 8 bits, embeddings originales, torre de vision 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, para ExLlamaV3 / Crucible) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con atencion hibrida: combina capas Gated DeltaNet (un mecanismo de atencion lineal) con atencion dispersa. Esta cuantizacion no reentrena el modelo, sino que ajusta los pesos a precisiones mixtas mediante ExLlamaV3 v1.7.0. La receta prioriza la velocidad en Strix Halo: 5 bits en expertos enrutados, 6 bits en Gated DeltaNet, un cabezal de borrador mas estrecho, y conserva 8 bits en los componentes mas sensibles (atencion dispersa y expertos compartidos) y los embeddings de tokens originales.

El trabajo de calidad se concentra en el ajuste de pesos, no en mas bits: calibracion sobre sesiones largas de agente de codigo y ajuste de cada experto sobre sus propios tokens. La cabeza MTP calibrada no altera la salida del modelo porque cada token borrador se verifica contra el modelo principal. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la model card menciona etiquetas think en el texto muestreado de calidad).
- Generacion de codigo y uso en agentes de codigo de multiples pasos, segun el enfoque declarado del pack.
- Tool calling / function calling: la model card evalua calidad sobre texto de tool-call y sesiones de agente.
- Entrada de imagen mediante torre de vision a 8 bits, activada con `--vision`.
- Contexto largo: 262.144 tokens por defecto y hasta 1.048.576 tokens con configuracion explicita.
- Decodificacion especulativa con cabeza MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local: el pack esta calibrado sobre sesiones de agente de codigo y alcanza 99,9 tokens/s de mediana en una sesion de 46 minutos, lo que lo hace adecuado para bucles de edicion y ejecucion de herramientas en una maquina de sobremesa con Strix Halo.
- Servidor OpenAI-compatible en local: Crucible expone un endpoint en `http://127.0.0.1:8790/v1`, de modo que se puede conectar cualquier cliente compatible con la API de OpenAI sin salir del equipo.
- Analisis de repositorios grandes: con 262.144 tokens de contexto por defecto puede procesar varios ficheros o un arbol de proyecto completo en una sola pasada; con 1M de contexto cubre monorepos mayores.
- Asistencia con imagenes: con `--vision` puede recibir capturas de pantalla, diagramas o imagenes de errores para tareas de depuracion o documentacion.
- Automatizacion de tareas multi-paso con tool calling: util para pipelines que encadenan busquedas, ejecucion de comandos y edicion de ficheros, gracias a la calidad medida sobre texto de agente (KL de 0,0145 en ventanas de agente).
- Despliegue con presupuesto de memoria ajustado: la variable `CRUCIBLE_PLE_HOST=1` mantiene la tabla de lookup de 20,80 GB en memoria de host, liberando VRAM para el modelo y permitiendo contextos mayores.
- Evaluacion y comparacion de cuantizaciones: el repo incluye metricas de KL y acuerdo top-1 frente al BF16 original, lo que lo convierte en referencia para comparar packs EXL3 y GGUF en el mismo hardware.

## Benchmarks y rendimiento

Calidad frente al modelo original BF16 (KL menor es mejor; acuerdo top-1 mayor es mejor):

| Metrica | Este release | ProCreations 5.05 | turboderp 6.08 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|---:|
| KL, texto corto (128 docs) | 0,0607 | 0,0626 | — | 0,0808 † |
| KL, contexto largo (24 docs) | 0,0465 | 0,0483 | — | 0,0590 † |
| KL, thinking y tool-call muestreados (43) | 0,0808 | 0,0782 | — | 0,0877 † |
| KL, 42 docs publicos a 32K | 0,0348 | 0,0338 | 0,0309 ‡ | — |
| Acuerdo top-1, mismos 42 docs | 93,86% | 93,88% | 94,04% ‡ | — |
| KL, texto de agente (73 ventanas) | 0,0145 | 0,0148 | 0,0139 ‡ | — |
| Peor 1% KL, texto de agente | 0,399 | 0,389 | 0,417 ‡ | — |

Velocidad (tokens/s, Strix Halo de 128 GB, un stream, decodificacion greedy de 128 tokens, media de dos ejecuciones):

| Metrica | Este release | ProCreations 5.05 | turboderp 6.08 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|---:|
| Decode sin drafting, prompt 4K | 62,5 | 56,1 | 55,7 | 58,1 |
| Decode sin drafting, prompt 32K | 61,4 | 55,2 | 54,7 | 57,8 |
| Decode con drafting, prompt 4K | 112,7 | 102,2 | 101,1 | 110,1 |
| Decode con drafting, prompt 32K | 84,6 | 76,7 | 78,5 | 81,0 |
| Prefill, prompt 4K | 3.514 | 3.496 | 3.444 | 3.481 |
| Prefill, prompt 32K | 3.798 | 3.724 | 3.718 | 3.423 |

Sesion real de agente de codigo:

| Metrica | Este release | ProCreations 5.05 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|
| Runtime | Crucible v0.42.13 | Crucible v0.42.9 | Gufo v0.40.0 |
| Decode mediano (tokens/s) | 99,9 | 79,9 | 90,4 |
| Peticiones | 140 | 81 | 51 |
| Tokens generados | 222.181 | 167.708 | 99.043 |

## Requisitos de hardware

- Memoria: el repo ocupa 45,67 GB en disco (24,87 GB de pesos + 20,80 GB de tabla de lookup n-gram). En GPU, la tabla puede moverse a memoria de host con `CRUCIBLE_PLE_HOST=1`.
- Hardware de referencia: AMD Strix Halo con 128 GB de memoria unificada. Es el equipo sobre el que se midieron todos los benchmarks.
- GPU dedicadas: no se han publicado mediciones para A100, H100 o RTX 4090 en la informacion disponible; el pack esta orientado a memoria unificada y a ExLlamaV3/Crucible.
- Despliegue: Crucible (servidor OpenAI-compatible en el puerto 8790 por defecto), sobre ExLlamaV3 v1.7.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Contexto: 262.144 tokens por defecto con un stream; 1.048.576 tokens con `--ctx 1048576 --streams 1`.
- Rendimiento: 112,7 tokens/s con drafting a 4K y 84,6 a 32K; prefill de 3.514 a 3.798 tokens/s. La model card advierte que algunas ejecuciones, incluidas ambas de 32K de este release, coincidieron con presion de memoria en la maquina de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL agente) | Velocidad decode 4K con drafting | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Este release (Crucible Quality Fast) | 12,39B reales en safetensors | 262K / 1M | 0,0145 | 112,7 t/s | apache-2.0 | EXL3 |
| ProCreations 5.05 | no disponible | no disponible | 0,0148 | 102,2 t/s | no disponible | EXL3 |
| turboderp 6.08 | no disponible | no disponible | 0,0139 | 101,1 t/s | no disponible | EXL3 |
| Unsloth UD-Q4_K_XL | no disponible | no disponible | no comparable (†) | 110,1 t/s | no disponible | GGUF |

Este release lidera en velocidad de decode en todas las filas y queda cerca de ProCreations en calidad; turboderp 6.08 es mas fiel al original en los 42 documentos publicos a costa de menor velocidad y mayor tamano.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen4-35B-A3B original, sobre los que no hay informacion en esta ficha.
- Riesgo de alucinacion propio de los modelos generativos; la calibracion sobre agentes de codigo no elimina este riesgo en dominios abiertos.
- La calidad se degrada respecto al BF16: KL de 0,0607 en texto corto y peor 1% de KL de 0,399 en texto de agente.
- La cabeza MTP solo es segura porque el modelo principal verifica cada token; desactivar la verificacion invalidaria esa garantia.
- Dependencia de un runtime concreto (Crucible v0.42.13 y ExLlamaV3 v1.7.0); no hay soporte documentado para otros motores de inferencia.
- Los benchmarks se midieron en un unico equipo (Strix Halo de 128 GB) y con presion de memoria en algunas ejecuciones; los numeros pueden no trasladarse a otro hardware.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- La licencia apache-2.0 se declara en el repo, pero conviene verificar la licencia del modelo base antes de uso comercial.
- El repo incluye una tabla de lookup de 20,80 GB que consume memoria adicional salvo que se mueva a host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Crucible-Quality-Fast
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Crucible (repositorio): https://github.com/jaedync/crucible-strix-halo
- Guia de Qwen4 en Crucible v0.42.13: https://github.com/jaedync/crucible-strix-halo/blob/v0.42.13/docs/QWEN4.md
- Cuantizacion ProCreations 5.05: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion turboderp 6.08: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Cuantizacion Unsloth UD-Q4_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
