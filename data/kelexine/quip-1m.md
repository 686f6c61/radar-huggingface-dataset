# kelexine/quip-1m

## Resumen
Quip-1M es un modelo de lenguaje hibrido de 1.008.116 parametros (aproximadamente 1,0 M) desarrollado por Franklin Kelechi (kelexine) y publicado en Hugging Face el 27 de diciembre de 2026. Su proposito no es la generacion general de texto, sino emitir llamadas a herramientas deterministas (`calc`, `time` y `timer`) y responder en ingles seco y conciso. Esta disenado para entornos edge y on-device: el paquete completo, con pesos, adaptadores y tokenizador BPE byte-level, ocupa 571,4 KiB en un unico archivo `.qbin` que ejecutan motores nativos en Rust y C11 sin dependencias de frameworks de ML.

La arquitectura es un transformer hibrido con bucles (`4 KDA DeltaNet + 2 GQA`, 2 loops que equivalen a 12 capas efectivas), atencion de profundidad AttnRes, mezcla residual mHC doblemente estocastica y embeddings factorizados. Se entreno desde cero con cuantizacion-aware training nativa en W4A8 MXFP4 (`E2M1` con bloques `E8M0` de 32 elementos) e INT8 por token en activaciones. La longitud de contexto es de solo 256 tokens y el unico idioma soportado es el ingles.

Resulta relevante porque demuestra que un enrutador de tool calling util puede caber en medio megabyte y ejecutarse a mas de 1.000 tokens por segundo en la CPU de un portatil (Intel Core i5-8365U), con 658,0 KiB de estado KV y recurrente. Es util como referencia de ingenieria para cuantizacion extrema, inferencia nativa sin framework y despliegue en dispositivos con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bucles: 4 capas KDA DeltaNet + 2 capas GQA, 2 loops (12 capas efectivas), atencion de profundidad AttnRes, mezcla residual mHC, embeddings factorizados con pesos compartidos |
| Parametros totales | 1.008.116 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 256 tokens (`max_seq_len = 256`) |
| Tipos de cuantizacion | MXFP4 nativo (`E2M1` + `E8M0`, bloque de 32) en pesos, W4A8 con activaciones INT8 por token, adaptadores y normalizaciones en FP16; checkpoints PyTorch en `sft/best.pt` y `pretrain/best.pt` |
| Idiomas soportados | Ingles (en) |
| Licencia | Doble: MIT para codigo, motores y pesos originales; Apache-2.0 para el codigo de arquitectura derivado de USTM-1 |
| Formato de pesos | `.qbin` empaquetado (571,4 KiB) para motores Rust/C11, mas checkpoints PyTorch `.pt` (8,4 MiB cada uno) |

Hiperparametros declarados en `config.json`: `vocab_size = 1536`, `d_emb = 64`, `d_model = 128`, `d_ff = 256`, `n_unique_layers = 6`, `n_loops = 2`, `n_q_heads = 4`, `n_kv_heads = 2`, `d_head = 32`, `max_seq_len = 256`, `mxfp4_block_size = 32`. El vocabulario BPE byte-level incluye 7 tokens especiales de protocolo (`pad`, `bos`, `e`, `u`, `a`, `t`, `r`, segun la model card).

## Arquitectura y entrenamiento
El modelo parte de la arquitectura USTM-1 (licencia Apache-2.0) y combina capas KDA DeltaNet, un mecanismo de estado recurrente de coste lineal, con capas GQA de atencion estandar. Sobre esa base aplica dos innovaciones: atencion de profundidad AttnRes y mezcla residual mHC doblemente estocastica, con embeddings factorizados y pesos atados. La estructura en bucles reduce el numero de capas unicas a 6 pero ejecuta 2 pasadas, lo que da 12 capas efectivas manteniendo un recuento de parametros de solo 1.008.116. La cuantizacion MXFP4 (`E2M1` con escalas `E8M0` por bloque de 32) y las activaciones INT8 se introducen mediante QAT, de modo que el modelo se entrena ya en el regimen numerico en el que se desplegara.

En cuanto a datos, la unica fuente declarada en la model card es `allenai/soda` (dialogos en ingles). No se indica el numero de tokens de preentrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO. La model card describe el estado como desarrollo activo: los pesos, el tokenizador y las cifras de benchmark pueden sobrescribirse, por lo que recomienda fijar una revision de commit concreta para descargas reproducibles.

## Capacidades
- Generacion de texto determinista en ingles, con estilo seco y conciso segun la documentacion del autor.
- Tool calling nativo hacia tres herramientas: `calc` (aritmetica infija y division por cero), `time` y `timer`, con sintaxis de tool call exacta.
- Enrutamiento conversacional: seleccion de herramienta frente a respuesta textual, evaluado en 22 prompts de un turno y 2 de varios turnos.
- Extraccion de argumentos en llamadas: operandos aritmeticos con 1 a 8 digitos, y unidades, abreviaturas y errores tipograficos en `timer`.
- Funcionamiento en modo greedy puro (`temp = 0.0`), con salidas identicas byte a byte entre los motores Rust y C11.
- Inferencia on-device sin framework de ML: motores Rust y C11 con kernels AVX2+FMA, AArch64 NEON y fallback escalar portable.
- No dispone de capacidades de vision, audio, razonamiento largo ni contexto extenso; estas no se anuncian en la informacion disponible.

## Casos de uso
- Enrutamiento de comandos en asistentes de voz o chat locales: el modelo decide si una frase debe convertirse en una llamada a `calc`, `time` o `timer` y genera la sintaxis exacta, lo que permite sustituir un clasificador de intenciones por unificador mas una politica de fallback en dispositivos de gama baja.
- Calculadora embebida en aplicaciones moviles o IoT: con 571,4 KiB de pesos y 658,0 KiB de estado, se puede incrustar en el binario de una app para resolver operaciones aritmeticas y division por cero hasta 6 digitos con una exactitud de argumentos del 100 % segun el autor.
- Temporizadores y alarmas por lenguaje natural en firmware o dispositivos de escritorio: la evaluacion de unidades, abreviaturas y erratas en `timer` (76 % de coincidencia exacta de argumentos, 100 % de enrutamiento de herramienta) lo hace adecuado para interpretar ordenes como "set a 5 min timer" en una UI sin teclado.
- Agente multi-turno minimo para automatizacion de escritorio: su evaluacion incluye 2 prompts multi-turno, de modo que puede gestionar cadenas cortas de peticion, llamada y respuesta dentro de la ventana de 256 tokens.
- Prueba de concepto educativa de cuantizacion QAT W4A8/MXFP4: el repositorio incluye checkpoints de preentrenamiento y SFT (`pretrain/best.pt`, `sft/best.pt`) junto al `.qbin`, lo que permite reproducir el pipeline de entrenamiento, cuantizacion y exportacion en un portatil.
- Banco de pruebas de motores de inferencia nativos: al producir salidas identicas byte a byte en Rust y C11, sirve para validar portabilidad de kernels AVX2, NEON y escalares, y como referencia de rendimiento en CPU (1.045 tk/s frente a 834 tk/s).
- Prototipo de atencion al cliente de dominio muy estrecho: para un flujo con respuestas breves y predefinidas en ingles, el modelo cabe en RAM (RSS pico de 3,8-4,6 MiB) y se ejecuta sin GPU, aunque con severa limitacion de contexto e idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (evaluacion greedy, `temp = 0.0`, sobre `quip-1m.qbin` v0.3.0). No constan verificaciones independientes (`verified: false` en el `model-index`).

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Tool Calling & Conversational Routing, Quip-1M Greedy Eval Suite (22 un turno + 2 multi turno) | Full Eval Suite Exact Match | 100 % (24/24) |
| Calc Stress Sweep, 1-8 digitos | Exact Args | 87,5 % (630/720); 100 % en 1-6 digitos |
| Timer Stress Sweep, unidades + abreviaturas + erratas | Exact Args | 76 % (73/96); 100 % en enrutamiento de herramienta |
| Aritmetica infija basica y division por cero (`47*83`, `123+456`, `-12+30`, `9*1234`, `10/0`) | Exact Match | 5/5 (100 % de sintaxis exacta de herramienta) |

Latencia y throughput en CPU, medidos en un solo hilo sobre Intel Core i5-8365U a 1,60 GHz (Linux x86_64, AVX2+FMA), con `-b 150 -n 32` (150 turnos greedy; 1.800 tokens de prompt y 3.900 generados, 5.700 pasos de forward):

| Motor | Prefill | Decode medio (TPOT) | p50 / p95 / max | TTFT medio | RAM de estado | RSS pico (`VmHWM`) | `cycles:u` | `instructions:u` | Fallo de rama |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rust AVX2+FMA | 1.048 tk/s | 1.045 tk/s (0,96 ms/tok) | 1.053 / 2.078 / 2.559 | 11,47 ms | 658,0 KiB | 4.616 KiB | 4,661 B | 9,655 B | 0,28 % |
| C11 AVX2 | 834 tk/s | 834 tk/s (1,20 ms/tok) | 851 / 1.385 / 1.489 | 14,40 ms | 658,0 KiB | 3.860 KiB | 7,015 B | 15,635 B | 0,28 % |

No se han publicado resultados de benchmarks estandar de la industria (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica estrictamente; el modelo esta pensado para CPU. El paquete pesa 571,4 KiB y el estado de inferencia a 256 tokens ocupa 658,0 KiB, con un RSS pico medido de 4.616 KiB en el motor Rust y 3.860 KiB en C11.
- Cabe en cualquier consumer GPU por presupuesto de memoria, aunque no hay motores GPU oficiales en la informacion disponible; los motores documentados son Rust y C11 para CPU (AVX2+FMA, AArch64 NEON y fallback escalar).
- GPU recomendadas: no disponible. No se documenta soporte CUDA, ROCm ni Metal.
- Despliegue: motores nativos `rust_engine` y `c_engine` del repositorio `github.com/kelexine/quip`, ejecutando el archivo unico `quip-1m.qbin`. No se anuncian integraciones con vLLM, llama.cpp, Ollama ni TGI; el `tokenizer.json` y el `config.json` de formato Hugging Face estan presentes en el repo.
- Latencia y throughput: 1.048 tk/s de prefill y 1.045 tk/s de decode en Rust sobre un Core i5-8365U de 2018, con TTFT medio de 11,47 ms; 834 tk/s en C11 con TTFT de 14,40 ms. En AArch64 los kernels NEON existen, pero no se publican cifras de rendimiento.
- Plataformas objetivo: portatiles y dispositivos edge x86_64 y ARM64, incluidos Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quip-1M | 1.008.116 | 256 tokens | Tool calling determinista, MXFP4 W4A8, motores Rust/C11 | MIT + Apache-2.0 | Repo de 0,0 GB en Hugging Face; 112 descargas |
| USTM-1 | No disponible | No disponible | Arquitectura base del transformer con bucles, codigo Apache-2.0 reutilizado | Apache-2.0 | Repositorio publico citado por el autor |
| Otros SLM de ~1 M parametros para tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria y tamano con datos verificables; cualquier comparacion numerica adicional no estaria respaldada.

## Limitaciones y advertencias
- Estado en desarrollo activo: la model card advierte de que los pesos (`quip-1m.qbin`, `sft/best.pt`, `pretrain/best.pt`), el tokenizador y las cifras de benchmark pueden sobrescribirse. Para reproducibilidad hay que fijar una revision de commit.
- Contexto de 256 tokens: insuficiente para conversaciones largas, documentos o razonamiento multi-paso extenso; los 2 casos multi-turno evaluados son muy cortos.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en productos en espanol exigiria reentrenamiento o traduccion previa.
- Ambito funcional reducido: solo tres herramientas (`calc`, `time`, `timer`) y un formato de protocolo fijo de 7 tokens especiales; cualquier otra tarea queda fuera de su entrenamiento declarado.
- Riesgo de alucinacion en dominios fuera del entrenamiento: con 1,0 M de parametros y datos limitados a `allenai/soda` (mas datos no detallados), no hay garantia de generalizacion; las respuestas conversacionales deben tratarse como plantillas rigidas.
- Exactitud imperfecta en argumentos: 87,5 % en operandos de 1 a 8 digitos (cae fuera de 1-6 digitos) y 76 % en `timer` con unidades, abreviaturas y erratas; requiere validacion posterior de argumentos en produccion.
- Benchmarks no verificados: los resultados del `model-index` figuran con `verified: false` y proceden de una suite propia del autor (`quip-eval`) con 24 prompts; no sustituyen a evaluaciones independientes.
- Licencia doble: MIT para el codigo y pesos originales, Apache-2.0 para componentes derivados de USTM-1. Cualquier redistribucion debe respetar ambas y conservar los avisos de licencia; el campo `license: other` del repo puede complicar la revision automatica en pipelines de cumplimiento.
- Dependencia de motores no estandar: la inferencia documentada requiere compilar los motores Rust o C11; no hay ruta oficial de despliegue en vLLM, llama.cpp ni Ollama.
- Sin datos sobre sesgos: la informacion disponible no documenta analisis de sesgo, toxicidad ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kelexine/quip-1m
- Repositorio de codigo y motores: https://github.com/kelexine/quip
- Perfil del autor: https://github.com/kelexine
- Arquitectura base USTM-1: https://github.com/Mingaycat/USTM-1
- Licencia MIT del modelo: https://huggingface.co/kelexine/quip-1m/blob/main/LICENSE-MIT
- Archivo de pesos empaquetado: https://huggingface.co/kelexine/quip-1m/blob/main/quip-1m.qbin
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/allenai/soda
