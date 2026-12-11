# arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4

## Resumen

LFM3-1.7B-GoMLX-Hybrid-W6-W4 es una cuantizacion hibrida del modelo LiquidAI/LFM3-1.7B, publicada por el desarrollador arnavprabhu bajo el motor GoMLX, un runtime de inferencia optimizado para Apple Silicon. El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI, disenada para despliegue en el borde (edge) con arquitectura de tipo liquid/state-space hibrida. Esta version concreta aplica cuantizacion simetrica por bloques de enteros (block-integer, GS=128) combinando precision de 6 bits en capas sensibles y 4 bits en el resto, con una rotacion Walsh-Hadamard fusionada de 128 puntos (FWHT-128) para reducir el error de compresion.

El resultado es un artefacto de 1,39 GB que, segun la model card, alcanza 146,2 tok/s de decodificacion y 9.079 tok/s de prefill en un Apple M5 Pro de 64 GB, con un 96,0% de coincidencia exacta respecto al modelo original en BF16. La propuesta es clara: ofrecer la velocidad y el reducido consumo de memoria de una cuantizacion de 4 bits sin la perdida de calidad tipica, manteniendo capas criticas en 6 bits. Es relevante para desarrolladores que despliegan LLM conversacionales en Macs con memoria unificada limitada y necesitan un equilibrio entre latencia, huella de RAM y fidelidad.

El modelo conserva las capacidades conversacionales y multilingues del LFM3-1.7B original (17 idiomas declarados) y se distribuye con licencia LFM 1.0, que impone restricciones de uso comercial. No obstante, conviene senalar que el numero de parametros reportado en los safetensors (484.322.048) no coincide con la denominacion "1.7B" del modelo base, lo que sugiere que el checkpoint cuantizado almacena solo un subconjunto de pesos o emplea un empaquetado especifico del motor GoMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido tipo liquid/state-space (LFM3), cuantizado con bloques enteros simetricos y rotacion FWHT-128 |
| Parametros totales | 484.322.048 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 1.7B |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida W6/W4 (int6 en capas sensibles, int4 en el resto), bloques simetricos GS=128, sin sesgo, sin Ra |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | LFM 1.0 (license: other / lfm1.0) |
| Formato de pesos | safetensors (libreria mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura de tipo Liquid Foundation Model, que combina mecanismos de atencion con componentes de estado (state-space) para mejorar la eficiencia en contextos largos y en despliegue en el borde. Esta version cuantizada no reentrena el modelo: aplica un esquema de compresion post-entrenamiento sobre los pesos originales. La tecnica central es la cuantizacion simetrica por bloques de enteros (`gomlx_sym_block_int`) con tamano de bloque GS=128, sin termino de sesgo ni escala adicional, combinada con una rotacion Walsh-Hadamard rapida de 128 puntos (FWHT-128) fusionada en registro. Esta rotacion ortogonal redistribuye la energia de los pesos para reducir outliers antes de cuantizar, y el clipping por bloque minimiza el error cuadratico medio.

La estrategia hibrida asigna 6 bits a las capas mas sensibles a la precision y 4 bits al resto, buscando un compromiso entre tamano y fidelidad. Segun la model card, el resultado reduce a la mitad el error de compresion frente a la cuantizacion MLX 4-bit estandar (96,0% vs 94,0% de coincidencia exacta) y ocupa un 32% menos que FP8 (1,39 GB vs 2,04 GB). El motor GoMLX sustituye FP8 por estos kernels de enteros por bloques, con soporte para las unidades matriciales NAX de Metal 4 en Apple M5 y M6. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a asistentes locales.
- Razonamiento basico y respuesta a instrucciones, heredado del LFM3-1.7B.
- Capacidades multilingues en 17 idiomas, incluidos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Inferencia optimizada en Apple Silicon con kernels Metal 4 NAX (M5 y M6) y soporte en M1-M4.
- Servidor local compatible con la API de OpenAI y Web UI mediante `omlx serve`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en el dispositivo con una huella de 1,39 GB, dejando RAM libre para otras aplicaciones. Es adecuado por su velocidad de decodificacion (146 tok/s) y su bajo consumo.
- Prototipado rapido de chatbots en Apple Silicon: gracias al servidor compatible con la API de OpenAI, se puede integrar en aplicaciones existentes sin cambiar el codigo cliente, usando `omlx serve` como backend local.
- Procesamiento de documentos y resumenes en el borde: el prefill de 9.079 tok/s permite ingerir prompts largos (por ejemplo, 4K tokens) con baja latencia antes de generar la respuesta.
- Traduccion y atencion multilingue: al cubrir 17 idiomas, sirve para tareas de traduccion ligera o clasificacion de texto en entornos sin conectividad.
- Desarrollo y pruebas offline: util para desarrolladores que necesitan un LLM de referencia en un portatil sin GPU dedicada, con arranque rapido y sin dependencia de la nube.
- Educacion e investigacion en cuantizacion: el checkpoint sirve como caso de estudio reproducible de cuantizacion hibrida W6/W4 con rotacion Hadamard y su impacto en la fidelidad (96,0% de coincidencia exacta).
- Automatizacion de tareas de texto en pipelines locales: generacion de borradores, respuestas a correos o extraccion de informacion en flujos que priorizan privacidad y baja latencia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en un Apple M5 Pro de 64 GB. La "precision" se expresa como coincidencia exacta de la siguiente palabra respecto al modelo original en BF16.

| Version | Precision (exact match) | Prefill (tok/s) | Decode (tok/s) | Tamano |
|---|---:|---:|---:|---:|
| BF16 original | 100,0% | 7.455 | 74,7 | 3,46 GB |
| MLX MXFP8 | 97,3% | 6.992 | 112,7 | 2,04 GB |
| GoMLX W6S | 98,1% | 8.727 | 129,3 | 1,65 GB |
| GoMLX W8S | 99,3% | 9.570 | 112,1 | 2,01 GB |
| GoMLX Hybrid W6/W4 (este modelo) | 96,0% | 9.079 | 146,2 | 1,39 GB |
| MLX 4-bit (Q4) | 94,0% | 7.409 | 161,3 | 1,35 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 1,39 GB para los pesos en esta cuantizacion; el consumo total depende del contexto y del runtime.
- GPU recomendadas: Apple Silicon M1 a M6; optimizado para M5 y M6 con kernels Metal 4 NAX. No esta pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con memoria unificada suficiente (probado en M5 Pro de 64 GB); el tamano reducido lo hace viable en equipos con 8-16 GB de RAM.
- Opciones de despliegue: motor GoMLX (requiere Xcode Metal Toolchain para kernels nativos M5), servidor `omlx serve` con API compatible OpenAI y Web UI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en M5 Pro: 146,2 tok/s de decodificacion y 9.079 tok/s de prefill con prompt de 4K; la model card afirma un 30% mas de velocidad que FP8 en ambas metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision relativa | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GoMLX Hybrid W6/W4 (este) | 484M (checkpoint) / 1,7B base | no disponible | 96,0% | 1,39 GB | LFM 1.0 | Hugging Face |
| GoMLX W6S | 1,7B base | no disponible | 98,1% | 1,65 GB | LFM 1.0 | Hugging Face |
| MLX MXFP8 | 1,7B base | no disponible | 97,3% | 2,04 GB | LFM 1.0 | Hugging Face |
| MLX 4-bit (Q4) | 1,7B base | no disponible | 94,0% | 1,35 GB | LFM 1.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: un 4,0% de discrepancia respecto al BF16 original en coincidencia exacta de siguiente token, lo que puede acumularse en generaciones largas.
- El checkpoint declara 484.322.048 parametros en safetensors frente a la denominacion "1.7B" del modelo base; conviene verificar la integridad y el empaquetado antes de usarlo en produccion.
- Requiere el motor GoMLX y, para kernels nativos en M5, la Xcode Metal Toolchain; no es portable a otros runtimes habituales como llama.cpp u Ollama.
- Dependencia de hardware Apple Silicon: no hay soporte documentado para GPU NVIDIA, AMD ni CPU generica.
- Licencia LFM 1.0: impone restricciones de uso comercial; es necesario revisar los terminos antes de desplegar en productos.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad; el riesgo de alucinacion es el propio de un modelo de 1,7B.
- Longitud de contexto no disponible en la informacion, lo que limita la planificacion de cargas con prompts largos.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse para flujos automatizados complejos.
- El modelo tiene 86 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Fork upstream oMLX: https://github.com/jundot/omlx
- Variante GoMLX W6S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Variante GoMLX W8S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Logo GoMLX: https://raw.githubusercontent.com/arnavprabhu/GoMLX/main/docs/images/gomlx-logo.png
