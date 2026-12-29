# Liao00a00/MiniCPM5-15B-A2.5B-RK3588-RKP4

## Resumen

MiniCPM5-15B-A2.5B-RK3588-RKP4 es una conversion pre-empaquetada del modelo base openbmb/MiniCPM5-15B-A2.5B y de su modelo borrador DSpark para inferencia heterogenea CPU + 3-Core RKNPU en SoCs Rockchip RK3588 / RK3588S. No se trata de un modelo reentrenado: los pesos originales (licencia Apache-2.0) se transforman de forma determinista a formatos binarios empaquetados especificos para la NPU del RK3588.

El modelo base es un transformer MoE con 15B parametros totales y 2.5B activos, con un router por capa (27 capas) para expertos enrutados. Esta variante aplica rotacion Hadamard QuaRot H2048 a embeddings, routers, capas densas, atencion, expertos compartidos y capas del borrador DSpark, ademas de cuantizacion W4A8 (MSE 4-bit, formato RKP4) y repacking INT4 nativo para los 27 x 160 expertos MoE. Se anade un borrador DSpark de 5 capas para decodificacion especulativa en arbol.

Su relevancia radica en demostrar idioma chino e ingles generacion de texto de calidad en hardware de borde con 16 GB LPDDR4X y accesible economicamente: alcanza ~67 tok/s en prefill y ~12 tok/s en decode baseline, hasta ~20 tok/s con decodificacion especulativa y un TTFT de 0.77 s, lo que habilita aplicaciones de cabina de coche inteligente o asistentes embebidos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 27 capas y router por capa; borrador especulativo DSpark de 5 capas |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2.5B (según nombre del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A8 MSE 4-bit (RKP4) para capas densas/lm_head; INT4 nativo (RMP4) para expertos; FP16 para embeddings rotados (RKE1); DSpark en RKD5 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios empaquetados especificos de RKNPU (RKE1, RMR1, RKP4, RMP4, RKD5), no safetensors ni GGUF |
| Libreria | rknn |
| Tamano del repo | ~9.2 GB (~8.6 GB en archivos empaquetados) |
| Hardware objetivo | Rockchip RK3588 / RK3588S con 16 GB de RAM |

## Arquitectura y entrenamiento

Los pesos no han sido reentrenados ni ajustados finamente por el autor de la conversion; proceden de openbmb/MiniCPM5-15B-A2.5B y del borrador DSpark de OpenBMB, ambos publicados bajo Apache-2.0. La arquitectura base es un transformer con mezcla de expertos (MoE) de 27 capas, con un router por capa que despacha entre 160 expertos enrutados y 2.5B parametros activos sobre 15B totales. La conversion aplica rotacion QuaRot H2048 para mitigar valores atipicos y facilitar la cuantizacion en 4 bits, cuantizacion W4A8 MSE 4-bit en las capas densas, atencion y expertos compartidos, y repacking INT4 nativo para los expertos enrutados optimizado para los 3 nucleos de la NPU.

La innovacion clave es el uso de decodificacion especulativa con borrador DSpark de 5 capas y arbol (`--dspark-tree`), que empaqueta en formato RKD5 y permite aceptar una media de 4.85 a 5.62 tokens por paso en tareas de codigo, con aceleracion de 1.48x a 1.75x adicional frente al decode baseline. Se menciona tambien un esquema "2M-W4A8" y un "10-chunk lm_head". No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens vistos, ni si hubo RLHF/DPO en las fuentes proporcionadas.

## Capacidades

- Generacion de texto en chino e ingles (unico soporte idiomatico documentado).
- Razonamiento y generacion de codigo, con benchmarks mencionados implicitamente por los tests de tareas de codigo donde la decodificacion especulativa rinde mas.
- Decodificacion especulativa con arbol DSpark (hasta 1.75x de aceleracion en decode).
- Servidor HTTP compatible con Ollama en el puerto 8088 mediante el adaptador proporcionado por el autor.
- Inferencia heterogenea CPU + 3-Core RKNPU para prefill y decode.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de cabina de coche inteligente: el proyecto de aplicacion amsc-ai del autor demuestra dialogos con TTFT de 0.77 s y respuestas completas de 25 caracteres en 2.36 s, adecuado para interfaces conversacionales en vehiculo con SoC RK3588.
- Sistemas empotrados con restriccion de consumo y espacio: el modelo cabe en 16 GB LPDDR4X y se ejecuta sin GPU, habilitando generacion de texto local en dispositivos de borde economicos.
- Generacion de codigo en placa de desarrollo: la decodificacion especulativa acelera tareas de codigo hasta 19.82 tok/s, util para autocompletado y generacion en herramientas locales.
- Asistentes de texto en chino e ingles en dispositivos industriales o de automocion: con soporte bilingue zh/en y licencia Apache-2.0, se integra en productos comerciales sin restricciones de licencia.
- Prototipos de investigacion sobre decodificacion especulativa: los formatos empaquetados y la configuracion `--dspark-tree` permiten medir tasas de aceptacion y latencia en hardware de borde.
- Backend local compatible con Ollama: el adaptador HTTP en el puerto 8088 permite enchufar el modelo en clientes Ollama-compatibles para entornos offline.
- Evaluacion de inferencia heterogenea NPU+CPU: util para desarrolladores que quieran medir throughput real de MoE cuantizado W4A8 en RKNPU frente a CPU pura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones de inferencia del autor en RK3588S (16 GB LPDDR4X @ 2112 MHz):

| Metrica | Valor |
|---|---|
| Prefill (3-Core RKNPU) | 67.0 tok/s medio (pub60), pico 73.7 tok/s |
| Decode baseline (2M-W4A8 CPU+NPU) | 11.98 tok/s medio (pub60), load_ms = 3.72 s |
| Decode con `--dspark-tree` | 16.90 - 19.82 tok/s en tareas de codigo (1.48x - 1.75x); longitud media aceptada 4.85 - 5.62 tokens/step |
| TTFT en dialogo de cabina | 0.77 s (4-6x mas rapido que solo CPU) |
| Respuesta completa (25 caracteres, chino tradicional) | 2.36 s (3-4x mas rapido que solo CPU) |

## Requisitos de hardware

- Memoria: 16 GB de RAM LPDDR4X @ 2112 MHz en RK3588S; el repositorio ocupa ~9.2 GB en disco.
- GPU: no requiere GPU dedicada; usa 3-Core RKNPU mas CPU ARM.
- Encaje en hardware consumer: no aplica GPU de consumidor (RTX/AMD); esta disenado exclusivamente para RK3588/RK3588S con NPU.
- Despliegue: motor C++ propio `minicpm5_15b_npu` (compilado con `-march=armv8.2-a+dotprod+fp16` y enlazado contra `-lrknnrt`) y adaptador Python `minicpm_adapter.py` compatible con Ollama en `:8088`.
- Librerias: `rknnrt`, `pthread`, `dl`. Ajuste recomendado `ulimit -n 65536`.
- Latencia y throughput: ver tabla de benchmarks del autor arriba.
- No se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI; el soporte Ollama es solo mediante el adaptador HTTP del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Liao00a00/MiniCPM5-15B-A2.5B-RK3588-RKP4 | 15B totales / 2.5B activos | No disponible | Apache-2.0 | Hugging Face, conversion de borde | Pesos binarios para RK3588, con DSpark y QuaRot |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2.5B activos | No disponible | Apache-2.0 | Hugging Face, pesos originales | Modelo base; no optimizado para NPU |
| Otros modelos MoE de 15B para borde (p. ej. variantes Qwen MoE) | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la informacion proporcionada |

La informacion disponible no permite comparar rendimiento numerico con alternativas de la misma categoria; la unica comparativa documentada es frente al modelo base upstream y frente a ejecucion CPU-only (4-6x mas rapido en TTFT).

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte multilingue extendido documentado.
- Longitud de contexto no especificada; no apto sin verificacion para casos de contexto largo.
- Los pesos no son safetensors ni GGUF; solo funcionan con el motor del autor (`keys-lll/MiniCPM5-15B-RK3588-NPU`) sobre RK3588/RK3588S. No hay portabilidad directa a otros backends.
- La cuantizacion W4A8/INT4 puede degradar la calidad frente a los pesos originales; el autor no reporta mediciones de perplexity ni benchmarks de calidad.
- Las cifras de benchmark provienen del autor y estan limitadas a pub60 y tareas de codigo; podrian no generalizar a otras cargas de trabajo.
- Riesgo de alucinacion propio de un modelo de 15B MoE de borde; conviene validar en produccion.
- La conversion se publica bajo Apache-2.0 heredada del modelo base; no hay restricciones comerciales adicionales conocidas, pero se recomienda revisar los terminos upstream de OpenBMB.
- El repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026; es una publicacion reciente sin comunidad de validacion.
- Se requiere `ulimit -n 65536` para evitar fallos del adaptador HTTP; no se documenta autoescalado ni balanceo de carga.

## Enlaces

- Hugging Face: https://huggingface.co/Liao00a00/MiniCPM5-15B-A2.5B-RK3588-RKP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor de inferencia y guia de despliegue: https://github.com/keys-lll/MiniCPM5-15B-RK3588-NPU
- Aplicacion de cabina inteligente: https://github.com/keys-lll/amsc-ai
- Demo del proyecto: https://keys-lll.github.io/amsc-ai/
