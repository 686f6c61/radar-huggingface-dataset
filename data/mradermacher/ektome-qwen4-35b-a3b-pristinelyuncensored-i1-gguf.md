# mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF es una cuantizacion GGUF del modelo Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored, un modelo derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). El nombre indica una variante "abliterated" y "uncensored" que busca eliminar los mecanismos de rechazo del modelo original preservando sus capacidades ("capability-preserving"), una tecnica de modificacion de pesos orientada a usos de investigacion sobre alineacion y seguridad. Esta version concreta la publica mradermacher, un cuantizador conocido por generar quants con imatrix para la comunidad de llama.cpp.

El modelo base declara 56.376.690.560 parametros totales en safetensors (unos 56,4 mil millones), aunque el nombre comercial indica "35B-A3B", lo que sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token en cada paso de inferencia MoE. Esta discrepancia entre el nombre y el recuento real de parametros es habitual en modelos MoE, donde el recuento incluye todos los expertos aunque solo se active una fraccion por token.

La relevancia de esta ficha reside en que documenta una cuantizacion comunitaria de un modelo modificado para eliminar restricciones de seguridad, un caso de uso frecuente en investigacion de robustez y red-teaming. La licencia Apache 2.0 del modelo base facilita su redistribucion, aunque el caracter "uncensored" plantea consideraciones importantes para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura "A3B" (activos) |
| Parametros totales | 56.376.690.560 (dato real de safetensors); ~35B nominales segun nombre |
| Parametros activos | ~3B (inferido del sufijo "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repo | 697,8 GB |
| Vision | Si (modelo multimodal; mmproj en repositorio estatico) |

## Arquitectura y entrenamiento

La model card del cuantizador no aporta detalles sobre la arquitectura interna mas alla de la nomenclatura Qwen4 y el sufijo "A3B", que en la convencion de Qwen indica un modelo de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token. El recuento real de parametros en safetensors (56,4 mil millones) supera el nominal de 35B, lo que es coherente con un modelo MoE donde el total incluye todos los expertos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

El aspecto tecnico mas destacable es el proceso de "abliteration" y preservacion de capacidades aplicado por el autor del modelo base (Zynerji): se trata de una modificacion de pesos que busca eliminar la direccion de rechazo en el espacio de activaciones sin degradar el rendimiento general. La cuantizacion i1 de mradermacher emplea un fichero imatrix (importance matrix) para ponderar la cuantizacion de cada tensor, lo que mejora la calidad frente a quants estaticos en tamanos bajos. El modelo base se describe como multimodal (vision), con ficheros mmproj disponibles en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Capacidades de vision (modelo multimodal segun la model card; requiere mmproj).
- Razonamiento y respuesta a instrucciones heredadas del modelo Qwen4 base.
- Comportamiento "uncensored": ausencia de rechazos ante peticiones que el modelo original bloquearia.
- Soporte de cuantizacion amplia, desde IQ1 hasta Q6_K, para distintos presupuestos de hardware.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta una variante sin rechazos frente a la original, util para analizar mecanismos de refusal en modelos MoE.
- Red-teaming y evaluacion de robustez: sirve para generar respuestas que un modelo alineado bloquearia y comparar la eficacia de filtros externos.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 (22-28 GB) permiten ejecutar el modelo en GPUs de 24 GB con llama.cpp, algo imposible con los pesos completos.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion o guiones donde el modelo original aplicaria filtros de contenido.
- Pruebas de pipelines de inferencia GGUF: validar el comportamiento de llama.cpp u Ollama con un modelo MoE grande y multimodal.
- Analisis comparativo de cuantizaciones: el repositorio ofrece mas de veinte variantes de quant, util para medir la degradacion de calidad segun el tamano.
- Experimentacion con vision en local: usando el mmproj del repositorio estatico, se puede probar inferencia multimodal en equipos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~20,8 GB (i1-IQ1_S) hasta ~50 GB o mas para Q6_K; las variantes recomendadas (i1-Q4_K_M, 37 GB) requieren GPU de 48 GB o descarga a RAM/CPU.
- GPU recomendadas: A100 80 GB o H100 para pesos completos y quants altos; RTX 4090 (24 GB) solo admite quants IQ2/IQ3 con offload parcial.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2/IQ3 (22-28 GB) en RTX 3090/4090 con offload de capas a CPU; los quants Q4 en adelante no caben en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponible; al ser MoE con ~3B activos, la velocidad por token deberia ser superior a la de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B (este) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante uncensored con vision |
| Qwen4-35B-A3B (base original) | ~35B nominales | no disponible | Apache 2.0 (presumible) | safetensors | Modelo alineado de referencia |
| Otras variantes abliterated de Qwen | variable | variable | variable | GGUF | Comunidad de modelos sin rechazos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El caracter "uncensored" implica ausencia de filtros de seguridad: no es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo elevado de generar contenido danino, sesgado o inexacto; el proceso de abliteration puede degradar la coherencia en tareas sensibles.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Idiomas limitados al ingles; no se garantiza un comportamiento correcto en castellano.
- La discrepancia entre el nombre "35B" y los 56,4B reales en safetensors puede confundir en el dimensionamiento de hardware.
- Longitud de contexto no documentada: no se debe asumir una ventana grande sin verificacion empirica.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura conlleva riesgos legales y reputacionales segun la jurisdiccion.
- El repositorio pesa 697,8 GB; la descarga selectiva de un solo quant es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF
- Modelo base: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Quants estaticos: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
