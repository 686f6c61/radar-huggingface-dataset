# 60k41p/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark-engram-mxfp8

## Resumen

Esta ficha describe `60k41p/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark-engram-mxfp8`, un contenedor `.rad` de terceros basado en el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek y, de forma mas concreta, en la conversion intermedia de AustinM731 `AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark`. El autor, 60k41p, reutiliza de esa conversion el tronco, los expertos enrutados, la torre de vision y el drafter especulativo DSpark, y sustituye unicamente la tabla Engram cuantizada a IQ4_NL por la tabla original MXFP8 (E4M3 + E8M0) del checkpoint fuente.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con capacidad de vision y decodificacion especulativa, pensado para inferencia en GPU AMD RDNA4 mediante el motor Radiance 2.14.0 (pila ROCm). El contenedor pesa 370.756.820.992 bytes (345,29 GiB) e incorpora una tabla Engram de forma `[768022850, 256]` en formato `fp8_e4m3*e8m0[1x32]`. La configuracion de servicio publicada declara una longitud de contexto maxima de 1.048.576 tokens.

La relevancia practica de esta publicacion es acotada: no es un modelo nuevo ni una mejora de calidad acreditada, sino una variante de cuantizacion experimental con cero descargas y cero likes en el momento de la consulta, y cuya validacion se limita a comprobaciones estructurales. El propio autor declara como pendientes las pruebas extremo a extremo, las de tool calling y la comparacion de rendimiento frente al contenedor IQ4_NL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con torre de vision, tabla Engram y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero la model card no publica recuentos) |
| Longitud de contexto | 1.048.576 tokens (segun `max-model-len` de la configuracion de servicio publicada) |
| Tipos de cuantizacion | IQ2_XXS en el checkpoint base de la conversion; expertos/tronco heredados de AustinM731; Engram en MXFP8 (E4M3 con escala E8M0); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (Radiance), 370.756.820.992 bytes (345,29 GiB); incluye `config.json` y plantilla de chat `.jinja` |

## Arquitectura y entrenamiento

El contenedor parte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`) y aplica la receta de conversion de AustinM731 (revision `1db7300cffe4c42bd16411a8d2e978523df049bf`). El autor no reentrena ni hace fine-tuning: las unicas modificaciones son de cuantizacion y de empaquetado. En concreto, reutiliza los expertos enrutados, el tronco, la torre de vision y el drafter DSpark ya cuantizados a IQ2_XXS y sustituye la regla del Engram IQ4_NL por la tabla original MXFP8/E4M3 + E8M0, con forma `[768022850, 256]` y tipo `fp8_e4m3*e8m0[1x32]`.

En la parte de inferencia, la model card documenta una configuracion de flota con colocacion `expert_tiered`, `host-pool-mib: 70000`, KV cache en FP8, `ngram-placement: disk` y `vision-tower-placement: disk`, ademas de decodificacion especulativa con `num-speculative-tokens: 5`, `draft-window: fixed`, `dspark-walk: on` y `draft-suffix: on` con `draft-suffix-max: 5`. Los parametros de muestreo declarados son `temp: 1.0`, `top-p: 1.0` y `min-p: 0.02`. El motor es Radiance 2.14.0 sobre AMD RDNA4. No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo chat, con plantilla de chat Jinja propia del checkpoint 1214.
- Razonamiento de contexto largo: la configuracion declara una ventana de 1.048.576 tokens.
- Entrada multimodal de vision: el contenedor incluye la torre de vision heredada (cargada desde disco en la configuracion publicada).
- Tool calling y function calling: la model card lista pruebas de tool-call como pendientes, por lo que la capacidad no esta verificada en esta variante.
- Flujos de agente y razonamiento multi-paso: no verificado; depende del tool calling anterior.
- Decodificacion especulativa nativa con el drafter DSpark y sufijos de borrador de hasta 5 tokens.
- Memoria Engram en MXFP8 de hasta 768.022.850 entradas de 256 elementos.
- Capacidades multilingues: no disponible.
- Capacidades de audio o de thinking mode: no disponible.

## Casos de uso

- Experimentacion en inferencia AMD RDNA4: el contenedor esta empaquetado especificamente para el motor Radiance 2.14.0 sobre ROCm y RDNA4, por lo que su uso inmediato es evaluar variantes de cuantizacion en esa plataforma frente al contenedor IQ4_NL de referencia.
- Analisis de documentos extensos con vision: la combinacion de ventana de 1.048.576 tokens y torre de vision permite procesar libros tecnicos o informes con figuras en una sola pasada, sujeto a la VRAM y al espacio de memoria asignado.
- Asistente interno de consulta sobre repositorios de conocimiento: la memoria Engram de 768 millones de entradas de 256 elementos sirve como almacen asociativo para recuperacion de patrones frecuentes, con la recuperacion de n-gramas desplazada a disco segun la configuracion.
- Servicio de chat con decodificacion especulativa: los 5 tokens de borrador y el sufijo de borrador permiten reducir el coste por token en generaciones largas, siempre que el drafter DSpark este alineado con la distribucion del modelo.
- Prototipado de agentes con tool calling: el checkpoint base 1214 y la plantilla Jinja habilitan pipelines de llamada a funciones, aunque esta variante requiere validar primero las pruebas de tool-call que el autor declara pendientes.
- Pruebas comparativas de cuantizacion en laboratorio: el contenedor sirve como muestra A/B frente a un IQ2_XXS puro para medir el efecto de restaurar el Engram a MXFP8 en perplejidad y velocidad de decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 345,29 GiB en disco; la configuracion declarada reserva `host-pool-mib: 70000` (aproximadamente 68,4 GiB de pool de host) con colocacion `expert_tiered`, es decir, descarga de expertos bajo demanda y no residencia completa en GPU.
- GPU recomendadas: AMD RDNA4 bajo ROCm con el motor Radiance 2.14.0, segun la model card. No se documentan tarjetas concretas ni modelos NVIDIA.
- Cabe en GPU de consumo: no disponible; el tamano de 345 GiB descarta la residencia total en cualquier GPU de consumo y exige esquema de colocacion por capas o descarga desde disco.
- Opciones de despliegue: motor Radiance 2.14.0 con contenedor `.rad`; la model card menciona colocacion de n-gramas y de la torre de vision en disco. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput estimados: no disponible; el autor indica expresamente que la comparacion de rendimiento frente al contenedor IQ4_NL esta pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `60k41p/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark-engram-mxfp8` | no disponible (MoE) | 1.048.576 | IQ2_XXS + Engram MXFP8, `.rad` | MIT | 0 descargas, 0 likes; validacion solo estructural |
| `AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark` | no disponible (MoE) | no disponible | IQ2_XXS + Engram IQ4_NL, `.rad` | MIT | Referencia de partida del contenedor actual |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible | no disponible | Checkpoint original | MIT | Modelo base de la cadena de conversion |

No se dispone de datos de rendimiento para ninguno de los tres, por lo que la comparativa es puramente estructural y de formato.

## Limitaciones y advertencias

- Validacion incompleta: las pruebas de conversion son `plan-only` y las de `rad-info` solo estructurales; el servicio extremo a extremo, el tool calling y la comparacion de rendimiento contra el contenedor IQ4_NL estan sin realizar.
- Cuantizacion agresiva: los expertos y el tronco estan a IQ2_XXS, un nivel de 2 bits efectivos con perdida de calidad no cuantificada.
- Cadena de dependencias: depende de la receta, la plantilla de chat y las revisiones concretas del checkpoint de AustinM731 y del modelo base; un cambio de revision rompe la reproducibilidad.
- Licencia MIT heredada: permite uso comercial, pero la responsabilidad sobre la calidad del resultado recae en quien despliega, ya que no hay evaluacion de calidad publicada.
- Riesgo de alucinacion: no evaluado en esta variante; al no haber benchmarks ni evaluaciones de seguridad, no hay evidencia de fiabilidad.
- Sesgos: no disponible; no se documentan analisis de sesgo dentro, fuera de dominio o multilingues.
- Idiomas soportados: no disponible en la model card.
- Requisitos de infraestructura: 345,29 GiB de contenedor y descarga de expertos, n-gramas y torre de vision desde disco, con implicaciones directas en latencia y en ancho de banda de almacenamiento.
- Uso en produccion: no recomendado sin evaluar previamente calidad, tool calling y estabilidad del motor Radiance en la plataforma objetivo.

## Enlaces

- [Hugging Face: 60k41p/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark-engram-mxfp8](https://huggingface.co/60k41p/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark-engram-mxfp8)
- [Contenedor de partida: AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark](https://huggingface.co/AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
