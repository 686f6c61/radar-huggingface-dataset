# ji-farthing/RalphQwen3.8-Flash-Next-GGUF

## Resumen

RalphQwen3.8 Flash Next es un modelo de 193 millones de parametros creado por ji-farthing como banco de pruebas (test fixture) para la arquitectura Qwen3.8-Flash-Next. No es un modelo de lenguaje utilizable: sus pesos se inicializaron de forma aleatoria y se entrenaron desde cero sobre un corpus sintetico muy pequeno, con el unico objetivo de reproducir las estructuras del modelo real a escala reducida para que los desarrolladores puedan implementar y validar el soporte de dicha arquitectura sin necesidad de cargar el modelo completo.

La arquitectura, denominada `qwen4exp` en Transformers, es un transformer hibrido con atencion lineal y atencion completa, mezcla de expertos (MoE) y atencion dispersa con indexador, pero escalada a 4 capas, 320 dimensiones ocultas y 8 expertos enrutados (2 activos). El modelo real Qwen3.8-Flash-Next emplea 48 capas, 2560 dimensiones ocultas y 512 expertos enrutados (10 activos), ademas de un torre de vision y un contexto configurado de 262.144 tokens; esta version reducida carece de vision y tiene un contexto de 4.096 tokens.

Su relevancia es puramente instrumental: permite a los mantenedores de runtimes (llama.cpp, ik_llama) verificar la carga de pesos, la geometria de tensores y el layout de tensores fusionados de la arquitectura Qwen3.8-Flash-Next. El autor advierte explicitamente de que "no es un modelo de lenguaje utilizable" y de que responde con hechos falsos de forma confiada, ya que asi fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer hibrido: atencion lineal + atencion completa, MoE, atencion dispersa con indexador) |
| Parametros totales | 193.015.448 (193,02 M) |
| Parametros activos | no disponible (8 expertos enrutados, 2 activos por token) |
| Longitud de contexto | 4.096 tokens (configurado); el modelo de referencia Qwen3.8-Flash-Next: 262.144 |
| Tipos de cuantizacion | F32 (ambos GGUF publicados son F32); no se publican otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (F32 y F32 con layout de tensores fusionados) |
| Capas | 4 (3 de atencion lineal, 1 de atencion completa) |
| Dimension oculta | 320 |
| Cabezas de atencion / KV / dim de cabeza | 4 / 1 / 128 |
| Cabezas clave/valor de atencion lineal | 2 / 4 |
| Expertos enrutados / usados | 8 / 2 |
| Anchura de experto y experto compartido | 640 |
| Flujos de hiperconexion | 4, rango bajo 320 |
| Indexador de atencion dispersa | 2 cabezas, ratio de compresion 4, presupuesto 16 |
| Embedding de token por capa | en `blk.1`, tamano de n-grama 3, 2 cabezas hasheadas de 4.099 y 4.111 filas, 160 de ancho |
| Parametros de embedding por capa | 1,33 M |
| Vocabulario | 248.320 |
| Capas MTP | 0 |
| Torre de vision | ninguna |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura `Qwen4Exp` de Transformers (modelo de texto `qwen4_exp_text`, version 5.18.0.dev0), con la geometria escalada a la baja a partir del `config.json` de Qwen/Qwen3.8-Flash-Next. Combina tres mecanismos: atencion lineal en 3 de las 4 capas y atencion completa en la cuarta; una mezcla de expertos con 8 expertos enrutados de los que se activan 2 por token, mas un experto compartido de anchura 640; y un indexador de atencion dispersa de 2 cabezas con ratio de compresion 4 y presupuesto 16. Ademas incluye 4 flujos de hiperconexion de rango bajo 320 y un embedding de token por capa en `blk.1` con n-gramas de tamano 3 y dos cabezas hasheadas (4.099 y 4.111 filas, 160 de ancho), que aporta 1,33 M de parametros.

El entrenamiento partio de inicializacion aleatoria y uso el corpus sintetico de RalphSeek: 6.560 ejemplos de entrenamiento, 816 de validacion y 816 de test. Los prompts emplearon la plantilla de chat de Qwen con el modo de razonamiento desactivado (etiquetas think vacias) y la funcion de perdida cubrio unicamente la respuesta. Se ejecutaron 664 pasos iniciales y 2.142 adicionales durante dos epocas, con una perdida de validacion final de 0,441 y de test de 0,442. El tokenizador y la plantilla de chat se copiaron del repositorio de Qwen/Qwen3.8-Flash-Next para que los prompts y tokens especiales se comporten igual que en el modelo real; ese es el motivo de la licencia heredada.

## Capacidades

- Generacion de texto: tecnicamente produce texto, pero sin valor informativo; el autor indica que responde con "hechos falsos seguros e infantiles" porque asi se entreno.
- Razonamiento y matematicas: no disponible; el modelo no fue entrenado para tareas reales.
- Codigo: no disponible.
- Vision: no soportada (sin torre de vision, a diferencia del modelo de referencia).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: sirve como fixture de pruebas para validar la carga de la arquitectura `qwen4exp` y el layout de tensores fusionados en runtimes compatibles.

## Casos de uso

- Validacion de cargadores GGUF: comprobar que un runtime (llama.cpp, ik_llama) carga correctamente la geometria `qwen4exp` (4 capas, atencion lineal + completa, MoE, indexador disperso) antes de invertir recursos en el modelo completo de 262.144 tokens de contexto.
- Pruebas de layout de tensores fusionados: el archivo `RalphQwen3.8-Flash-Next-merged-F32.gguf` permite verificar que el cargador maneja correctamente la concatenacion de `hc_attn_down` + `hc_attn_inject`, `hc_ffn_down` + `hc_ffn_inject`, `attn_qkv` + `attn_gate` y `ssm_beta` + `ssm_alpha`, tal como los escribe el conversor de llama.cpp desde el commit ggml-org/llama.cpp#31028.
- Pruebas de regresion en CI: al pesar 783 MB por archivo, cabe en runners de integracion continua y permite ejecutar tests de carga y generacion en cada cambio del codigo de soporte de arquitectura.
- Desarrollo de kernels de atencion lineal: las 3 capas de atencion lineal con 2 cabezas clave y 4 de valor permiten probar kernels especificos sin necesidad de GPU de gran memoria.
- Validacion de la plantilla de chat y tokenizador: al copiarse del modelo real, sirve para verificar que los prompts, tokens especiales y etiquetas think se procesan igual que en Qwen3.8-Flash-Next.
- Pruebas de decodificacion y muestreo: con contexto de 4.096 tokens y generacion determinista (`--temp 0`), es util para comparar salidas entre implementaciones y detectar divergencias numericas.
- Formacion y documentacion: sirve como ejemplo minimo y reproducible de la arquitectura para articulos tecnicos o tutoriales sobre implementacion de modelos hibridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdidas del entrenamiento sintetico: validacion 0,441 y test 0,442. Estas cifras no son comparables con benchmarks estandar (MMLU, HumanEval, GSM8K) ni indican capacidad real del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ambos archivos GGUF son F32 y pesan 783 MB cada uno; en la practica caben en cualquier GPU consumer con 2 GB o mas de VRAM, o incluso en CPU.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier GPU consumer (por ejemplo, RTX 3060 en adelante) es suficiente. No hay datos de rendimiento especificos para A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en inferencia por CPU.
- Opciones de despliegue: llama.cpp (converter `qwen4exp` en el commit `f8dbcd6`; la carga en llama.cpp upstream no esta probada), ik_llama (etiqueta del repositorio). No hay informacion sobre soporte en vLLM, TGI, Ollama u otros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Proposito |
|---|---|---|---|---|---|
| RalphQwen3.8-Flash-Next (este) | 193 M | 4.096 | `qwen4exp` reducido, MoE, sin vision | qwen-community-license-1.0 | Fixture de pruebas |
| RalphSeek V4 Flash | no disponible | no disponible | arquitectura RalphSeek reducida | no disponible | Fixture de pruebas |
| RalphSeek V4.1 Flash | no disponible | no disponible | arquitectura RalphSeek reducida | no disponible | Fixture de pruebas |
| Qwen3.8-Flash-Next (referencia) | no disponible en la informacion | 262.144 | `qwen4exp` completo, MoE, con vision | qwen-community-license-1.0 | Modelo de produccion |

Los dos modelos RalphSeek son los hermanos del mismo autor y cumplen la misma funcion de fixture para otras arquitecturas. No se dispone de datos de rendimiento comparables entre ellos ni con el modelo Qwen completo.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable: sus pesos se inicializaron aleatoriamente y se entrenaron sobre un corpus sintetico minimo; produce hechos falsos con total confianza.
- Riesgo de alucinacion: total y por diseno; el autor lo describe como "respuestas infantiles y seguras" sin base factual.
- Contexto muy limitado: 4.096 tokens frente a los 262.144 del modelo de referencia.
- Solo ingles; sin capacidades multilingues.
- Sin torre de vision ni capa MTP (a diferencia del modelo real).
- Licencia qwen-community-license-1.0: los pesos son originales, pero el tokenizador y la plantilla de chat se copiaron de Qwen/Qwen3.8-Flash-Next, lo que impone la licencia. Revisar los terminos antes de cualquier uso mas alla de pruebas.
- Carga en llama.cpp upstream no probada; el conversor usado es el `qwen4exp` en el commit `f8dbcd6`.
- No afiliado ni respaldado por Qwen o Alibaba.
- No debe desplegarse en produccion ni presentarse como un modelo funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ji-farthing/RalphQwen3.8-Flash-Next-GGUF
- Modelo de referencia Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo de referencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- RalphSeek V4 Flash: https://huggingface.co/ji-farthing/RalphSeek-V4-Flash-GGUF
- RalphSeek V4.1 Flash: https://huggingface.co/ji-farthing/RalphSeek-V4.1-Flash-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request del conversor de layout fusionado: https://github.com/ggml-org/llama.cpp/pull/31028
