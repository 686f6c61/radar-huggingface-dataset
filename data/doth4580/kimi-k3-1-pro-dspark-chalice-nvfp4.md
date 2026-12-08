# doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4

## Resumen

Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 es una cuantizacion NVFP4 (FP4 de NVIDIA) del borrador especulativo DSpark de Kimi K3.1 Pro, publicada por el usuario doth4580. No es un modelo de lenguaje autonomo: es un drafter de 2.500 millones de parametros en BF16 que se acopla a `moonshotai/Kimi-K3.1-Pro` para acelerar la decodificacion especulativa. Esta version comprime el checkpoint original de `Inferact/Kimi-K3.1-Pro-DSpark` con la tecnica CHALICE de ModelOpt, pasando de 4,62 GiB en BF16 a 1,52 GiB, una reduccion de 3,04x, y lo empaqueta en el formato triplet estandar de ModelOpt NVFP4.

El modelo base es un transformer denso de 5 capas con atencion de query agrupada (GQA) y ventana deslizante de 2.048 tokens en cada capa. Recibe los estados ocultos de 5 capas del modelo objetivo y propone bloques de 7 tokens por pasada, con cabezas Markov (rango 512) y de confianza. El contexto declarado del drafter es de 1.048.576 tokens, aunque cada capa solo atiende a los ultimos 2.048.

Su relevancia es de nicho pero muy concreta: permite ejecutar decodificacion especulativa sin perdida de calidad (muestreo de rechazo exacto de Leviathan) en hardware Blackwell, en concreto en el entorno GB10 con el runtime veloGB10, que aun esta en pre-release. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ha publicado benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (drafter especulativo DSpark), GQA con ventana deslizante de 2.048 tokens, cabezas Markov y de confianza |
| Parametros totales | 1.468.428.417 (segun safetensors); la model card declara 2,5B en BF16 para el checkpoint original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens en el drafter; cada capa atiende a los ultimos 2.048 |
| Tipos de cuantizacion | NVFP4 (E2M1 empaquetado en U8, escalas F8_E4M3 por bloque de 16 y escala F32 por tensor); tensores normativos y cabezas preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other, con nombre `kimi-k3.1-pro` (ver LICENSE en el repo) |
| Formato de pesos | safetensors (triplet ModelOpt NVFP4), con custom_code |

Otros datos tecnicos: hidden size 7168, FFN 14336, 96 cabezas de query y 16 de KV con dimension de cabeza 64, bloque de borrador de 7 tokens por forward, cabeza Markov de rango 512. El repo ocupa 1,6 GB. Se cuantizan 36 matrices lineales (108 tensores, 1,21 GiB) y se preservan 26 tensores en BF16 (0,31 GiB). Todas las matrices estan alineadas a 128 en N y K para TP en {1, 2, 4, 8}. Calidad de cuantizacion reportada: W_SNR entre 21,78 y 22,49 dB, rel_l2 entre 0,0751 y 0,0815 con umbral QDA de 0,095.

## Arquitectura y entrenamiento

El drafter DSpark es un modelo auxiliar de decodificacion especulativa entrenado de forma conjunta con el equipo Speculators de Red Hat AI usando la libreria Speculators del proyecto vLLM. Consta de 5 capas decodificadoras densas que consumen los estados ocultos de 5 capas seleccionadas del modelo objetivo Kimi-K3.1-Pro, comparten el embedding y la LM head con el objetivo y anaden una cabeza Markov de rango 512 y una cabeza de confianza para verificar candidatos. Cada capa aplica atencion GQA con ventana deslizante de 2.048 tokens, lo que limita el coste de atencion del drafter independientemente del contexto total.

La innovacion de esta publicacion concreta no esta en el entrenamiento sino en la compresion: CHALICE optimiza conjuntamente codigos, micro-escalas y macro-escalas de la cuantizacion NVFP4, y el resultado se almacena en el formato triplet estandar de ModelOpt (peso empaquetado, escala por bloque de 16 y escala por tensor), sin empaquetado propietario ni vectores de signo Hadamard en tiempo de ejecucion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al drafter.

## Capacidades

- Generacion de borradores especulativos: propone bloques de 7 tokens por pasada para que el modelo objetivo los verifique en paralelo.
- Verificacion sin perdida: soporta muestreo de rechazo exacto de Leviathan para T >= 0, de modo que la distribucion de salida coincide con la del modelo objetivo.
- Integracion con decodificacion especulativa multi-paso mediante las cabezas Markov y de confianza.
- Carga rapida: el runtime veloGB10 detecta los triplets NVFP4 y carga el drafter completo en menos de 3 segundos.
- Soporte de suffix drafter, historial de borradores y aplicacion de esquema JSON en el runtime de referencia.
- No es un modelo conversacional: no genera respuestas por si mismo, no tiene tool calling propio ni capacidades de vision o audio.

## Casos de uso

- Aceleracion de inferencia de Kimi-K3.1-Pro en clústeres GB10: se descarga junto al pack principal `Kimi-K3.1-Pro-RTAQ-1.86-CHALICE` y se pasa con `--draft-dir` a `gb10_inference`, reduciendo la latencia por token en despliegues TP=8.
- Servicio de chat de alta concurrencia: con contexto de hasta 262.144 tokens configurado en el ejemplo del autor y decodificacion especulativa sin perdida, el drafter mantiene la fidelidad del muestreo en produccion.
- Generacion de codigo asistida: el runtime admite `--json-schema-enforce`, util para pipelines que exigen salidas estructuradas validadas por esquema.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de cuantizacion NVFP4 de un drafter, con script de dequantizacion en Python incluido.
- Despliegue en hardware Blackwell de gama profesional: el formato `sm_121a` / `sm_120` esta pensado para GB10, lo que permite prototipar especulacion en estaciones con esa GPU.
- Evaluacion de tecnicas de cuantizacion: los valores W_SNR y rel_l2 publicados permiten comparar CHALICE frente a otras recetas NVFP4 sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la de cuantizacion (W_SNR 21,78-22,49 dB, rel_l2 0,0751-0,0815) y la compresion de 4,62 GiB a 1,52 GiB (3,04x). No hay datos de velocidad de aceptacion, throughput ni comparativas con otros drafters.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 1,52 GiB en NVFP4, mas el espacio de trabajo del runtime y la cache KV del modelo objetivo.
- El modelo objetivo Kimi-K3.1-Pro requiere su propio despliegue; el ejemplo del autor usa TP=8 con un nodo head y varios workers.
- GPU soportadas: Blackwell `sm_121a` / `sm_120`, en concreto GB10. No hay soporte declarado para A100, H100 ni RTX 4090.
- No cabe ni esta pensado para GPU de consumo convencionales; el formato NVFP4 y el runtime veloGB10 son especificos de Blackwell.
- Despliegue: `gb10_inference` (pre-release) con `--draft-dir`, `--tp 8`, `--max-seq-len 262144`, `--max-tokens 65536`, `--kv-cache bf12`, `--prefix-cache on`, `--suffix-drafter on`, `--history-drafts on` y `--json-schema-enforce on`.
- Carga del drafter en menos de 3 segundos segun el autor. No se publican cifras de latencia por token ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 | 1,47B (2,5B en BF16 original) | 1.048.576 en drafter, ventana 2.048 por capa | safetensors NVFP4 | other (kimi-k3.1-pro) | Hugging Face, runtime pre-release |
| Inferact/Kimi-K3.1-Pro-DSpark | 2,5B | 1.048.576 | BF16 | no disponible | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark-preview | no disponible | no disponible | BF16 | no disponible | Hugging Face (sustituido por el checkpoint actual) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Kimi-K3.1-Pro y el runtime veloGB10 no produce salidas utiles.
- El soporte en veloGB10 esta en pre-release; los binarios y flags definitivos pueden cambiar.
- Requiere hardware Blackwell GB10; no hay ruta de despliegue documentada en otras GPU.
- La licencia `kimi-k3.1-pro` es de tipo other y debe revisarse en el archivo LICENSE antes de cualquier uso comercial.
- La cuantizacion introduce error numerico (rel_l2 de hasta 0,0815 en las proyecciones), aunque el autor afirma verificacion sin perdida en el muestreo.
- No se han publicado evaluaciones de sesgo, alucinacion ni calidad multilingue del drafter.
- El repo tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- El numero de parametros de safetensors (1,47B) no coincide con los 2,5B declarados en la model card original; conviene verificar el inventario real de tensores antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Modelo base del drafter: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pack principal para veloGB10: https://huggingface.co/doth4580/Kimi-K3.1-Pro-RTAQ-1.86-CHALICE
- Checkpoint previo del drafter: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark-preview
- Libreria Speculators de vLLM: https://github.com/vllm-project/speculators
