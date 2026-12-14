# karwin7664/Qwen4-35B-A3B-KO-DMTP-B16

## Resumen

Qwen4-35B-A3B-KO-DMTP-B16 es un drafter de decodificacion especulativa (speculative decoding) destilado, desarrollado por el usuario karwin7664, que se acopla al modelo Qwen4-35B-A3B (variante `qwen4exp`) para acelerar la inferencia sin perdida de calidad. No es un modelo generativo autonomo: es un componente auxiliar de 5 capas que propone continuaciones paralelas de tokens que el modelo objetivo valida posteriormente. Implementa un esquema DMTP (Diffusion-MTP) con `block_size = 16`, condicionado por la propuesta `T1` del MTP nativo del modelo base.

El modelo resuelve el cuello de botella de latencia en la generacion autoregresiva de un modelo grande (35B totales, 3B activos, presumiblemente MoE) mediante decodificacion especulativa por bloques: en lugar de proponer un solo token, propone hasta 16 de forma paralela, lo que permite validar varios tokens por paso del modelo objetivo. Segun la model card, ofrece entre un 16 % y un 35 % mas de throughput que un DFlash2 independiente en cargas de prosa y codigo con temperatura 0,7, alcanzando 698,3 tok/s en codigo en ingles sobre 2x A100-SXM4-80GB.

Es relevante para quienes despliegan Qwen4-35B-A3B en produccion y necesitan reducir coste por token, especialmente en escenarios de sampling estocastico (T = 0,7) y generacion de prosa, donde los drafters convencionales rinden peor. El repositorio ocupa 0,8 GB y los pesos suman 403.551.488 parametros en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de 5 capas con atencion (16 cabezas, 2 KV heads), esquema DMTP (Diffusion-MTP) condicionado por T1 |
| Parametros totales | 403.551.488 (aprox. 403,6 M) |
| Parametros activos | no disponible (no es MoE el drafter; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (84 tensores BF16) |

Otros parametros tecnicos: `H = 2048`, `intermediate = 6144`, `block_size = 16`, `target_layer_ids = [19, 23, 27, 31, 35]`, tamano del repositorio 0,8 GB. Requiere AmpereXceed v0.3.0 o superior.

## Arquitectura y entrenamiento

El drafter es un transformer pequeno de 5 capas con dimension oculta 2048, capa intermedia de 6144 y 16 cabezas de atencion con 2 cabezas KV (GQA). Incorpora un modulo `mtp_prefix_conditioner` que fusiona la propuesta del token `T1` del MTP nativo del modelo base junto con su estado oculto post-norm (`h_MTP`) como condicion para generar en paralelo los tokens `T2..T15`. El esquema de bloque es `A, T1, 14 x MASK`, es decir, un token ancla, el token T1 heredado del MTP nativo y 14 posiciones enmascaradas que se desenmascaran de forma paralela (paradigma de difusion de tokens).

El modelo se obtuvo por destilacion propia sobre Qwen4-35B-A3B, partiendo de la version anterior `Qwen4-35B-A3B-KO-DMTP-v4` (block_size = 8) y ampliando el horizonte a 16. Los `target_layer_ids` [19, 23, 27, 31, 35] indican que el drafter toma estados ocultos de cinco capas intermedias del modelo objetivo como senal de entrenamiento e inferencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El entrenamiento esta orientado a mantener aceptacion lossless en sampling estocastico (T = 0,7), con un valor esperado de tokens aceptados E[tau] = 4,02 en prosa.

## Capacidades

- Generacion de propuestas de tokens en paralelo (hasta 16 por bloque) para decodificacion especulativa sobre Qwen4-35B-A3B.
- Condicionamiento sobre la propuesta T1 y el estado oculto del MTP nativo del modelo objetivo (modo `@embedded`).
- Funcionamiento en sampling estocastico (T = 0,7) ademas de greedy, con aceptacion sin perdida de calidad.
- Soporte bilingue coreano-ingles, con ficheros de vocabulario empaquetados (`qwen4_enko_vocab128k_ids.txt`, `qwen4_ko_vocab64k_ids.txt`).
- Compatibilidad con GPU unica y multiples GPU, en Linux y Windows.
- No es un modelo de chat, razonamiento, codigo o vision por si mismo: hereda la calidad del modelo objetivo y solo acelera su decodificacion.
- No soporta tool calling ni agentes de forma directa; esas capacidades residen en Qwen4-35B-A3B.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B con latencia reducida: desplegar el drafter junto al modelo objetivo en AmpereXceed para aumentar el throughput de tokens por segundo en produccion, con el consiguiente ahorro de coste por peticion.
- Generacion de prosa a temperatura 0,7: escenarios de redaccion, resumenes o articulos donde el sampling estocastico es habitual y donde el drafter reporta un 16-35 % mas de throughput que DFlash2.
- Generacion de codigo en pipelines de CI/CD o asistentes de programacion: con 698,3 tok/s en codigo en ingles sobre 2x A100, adecuado para autocompletado de baja latencia en IDE o generacion masiva de tests.
- Atencion al cliente bilingue coreano-ingles: el soporte nativo de ambos idiomas y la aceleracion permiten servir conversaciones multi-turno a mayor velocidad manteniendo la calidad del modelo base.
- Despliegue en infraestructura existente con multiples GPU: el soporte multi-GPU y same-GPU permite integrarlo en clusters A100 ya operativos sin cambiar el modelo objetivo.
- Evaluacion comparativa de tecnicas de speculative decoding: util como referencia para medir el impacto de block_size 16 frente a 8 en experimentos de aceleracion de inferencia.
- Prototipado en Windows y Linux: el soporte de ambos sistemas y los ficheros de vocabulario empaquetados facilitan pruebas locales antes de pasar a produccion.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Contexto |
|---|---|---|
| Throughput EN codigo | 698,3 tok/s | 2x A100-SXM4-80GB, T = 0,7 |
| Throughput EN prosa | 370,8 tok/s | 2x A100-SXM4-80GB, T = 0,7 |
| Mejora vs DFlash2 | +16 % a +35 % | Sampling lossless T = 0,7, prosa y codigo |
| Tokens aceptados esperados E[tau] | 4,02 | Prosa |

No se han publicado resultados en la informacion disponible para benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) porque el drafter no se evalua con esas metricas: su rendimiento se mide en aceptacion y throughput, no en precision de tareas.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,8 GB en BF16 (403,6 M parametros), adicionales a la VRAM del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: A100-SXM4-80GB (los datos de rendimiento se midieron en 2x A100). Compatible con GPU unica y multiples GPU.
- Cabe en GPU de consumo: si, el drafter por si solo ocupa menos de 1 GB; el limite lo impone el modelo objetivo de 35B, que requiere cuantizacion agresiva (la model card menciona un GGUF de 4,2 bpw) para caber en GPUs de consumo.
- Opciones de despliegue: AmpereXceed v0.3.0 o superior con el flag `VX_DFLASH2_MODEL` apuntando al drafter y `--lang-guard auto`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 698,3 tok/s en codigo y 370,8 tok/s en prosa en ingles sobre 2x A100-SXM4-80GB con T = 0,7.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Block size | Throughput EN codigo | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-B16 | Drafter DMTP | 403,6 M | 16 | 698,3 tok/s (2x A100) | Apache 2.0 |
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter DMTP | no disponible | 8 | no disponible | Apache 2.0 |
| DFlash2 (standalone) | Drafter | no disponible | no disponible | referencia base (-16 a -35 %) | no disponible |

La comparativa se limita a los drafters citados en la model card. No se dispone de datos de otros drafters de la comunidad para Qwen4-35B-A3B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter acoplado a Qwen4-35B-A3B y a AmpereXceed v0.3.0+, por lo que no puede usarse con otras herramientas de inferencia sin adaptacion.
- El rendimiento reportado (+16-35 %) se midio en configuraciones concretas (2x A100-SXM4-80GB, T = 0,7, prosa y codigo); en otros workloads o temperaturas la ganancia puede reducirse.
- Solo soporta coreano e ingles; no se garantiza calidad en otros idiomas.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad del drafter; la calidad final depende del modelo objetivo.
- No se especifican el dataset de entrenamiento ni el numero de tokens, lo que limita la auditabilidad del proceso de destilacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 14 de diciembre de 2026; se trata de un artefacto muy reciente y sin validacion comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El contexto maximo soportado por el drafter no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-B16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior del drafter: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
