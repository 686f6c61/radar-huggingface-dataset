# hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt

## Resumen

`Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt` es una cuantizacion IQ4_XS empaquetada en formato Basalt, publicada por el usuario de comunidad `hotdogs`, sobre el checkpoint abierto Qwen4-35B-A3B en BF16 de Qwen. Se trata de un modelo de 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE, segun la nomenclatura A3B del checkpoint base), con soporte multimodal de vision, drafters especulativos DFlash2 y MTP embebidos, y una tabla n-gram PLE cuantizada en Q8_0 de aproximadamente 20,3 GiB.

El paquete aplica dos adaptadores LoRA ya fusionados: un "Multilingual Fix v3.2" (rango 37, orientado a `output.weight`) y un abliteration "LowDrift s1.5" (rango 2, alpha 2, 78 objetivos, fuerza efectiva 1,5), cuyo proposito es reducir el comportamiento de rechazo manteniendo baja la deriva respecto al modelo original. La cuantizacion de destino es `llama-quantize` IQ4_XS partiendo de BF16, con un mapa de tipos de alta precision preservado (353 tensores Q8_0, 30 Q4_K, 22 Q5_K, 3 Q6_K, 58 BF16 y 335 F32).

Es relevante ahora porque representa un esfuerzo comunitario por ofrecer una version agresivamente compactada pero con capas criticas en alta precision de un modelo MoE grande con vision, disenable en hardware de consumo. El autor advierte explicitamente de que no es una cuantizacion oficial GSQ-RCO, no esta afiliado a los autores originales y no se ejecutaron benchmarks de calidad, rendimiento ni de "bucle" sobre el binario solo-CPU usado para construir el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con atencion QSA y secciones DFlash2 y MTP; multimodal (vision) |
| Parametros totales | 35B (segun nomenclatura del checkpoint base; no disponible el desglose exacto) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (objetivo), Q8_0, Q4_K, Q5_K, Q6_K, BF16 y F32 en el mapa preservado |
| Idiomas soportados | no disponible (etiqueta "multilingual" presente, lista sin especificar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`) con cuantizacion IQ4_XS y tabla n-gram PLE Q8_0 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de 35B parametros totales y 3B activos por token, con atencion QSA y soporte de vision. El paquete Basalt anade dos adaptadores fusionados en el checkpoint: un `Multilingual Fix v3.2` (LoRA de rango 37, escala 1,0, aplicado sobre `output.weight`, guardado en Q8_0) y un `LowDrift s1.5` (LoRA de rango 2, alpha 2, 78 objetivos, fuerza efectiva 1,5, escala de fusion 1,0, tambien en Q8_0). El LowDrift funciona como regularizador de deriva tras la abliteration, orientado a reducir rechazos manteniendo promedios de activacion y pesos cercanos al original.

La cuantizacion IQ4_XS se genero directamente desde BF16 con `llama-quantize`, usando la asignacion de precision antigua (IQ1/IQ2/IQ3) como suelo de precision: 110 tensores de baja precision se re-cuantizaron una sola vez a IQ4_XS, mientras se preservaron tensores de alta sensibilidad (353 Q8_0 incluyendo LowDrift, Multilingual y atencion QSA; 30 Q4_K; 22 Q5_K; 3 Q6_K; 58 BF16; 335 F32). La tabla n-gram PLE va en Q8_0 (~20,3 GiB). El contenedor tiene 18 secciones, incluyendo la seccion DFlash2, MTP embebido y vision en BF16. El autor declara verificacion completa de conversion con 1.022 tensores y 0 diferencias.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 3B parametros activos por token.
- Razonamiento y generacion de codigo: capacidades heredadas del checkpoint Qwen4-35B-A3B, no verificadas en este paquete.
- Multilingue: la etiqueta "multilingual" y el adaptador "Multilingual Fix v3.2" estan presentes, pero no hay evaluacion publicada.
- Vision: seccion de vision en BF16 embebida y opcion `--vision dynamic` en el CLI de Basalt.
- Decodificacion especulativa: DFlash2 (por defecto) y MTP embebido como drafter alternativo (`--drafter mtp` o `--spec 0`).
- Tool calling / function calling y comportamiento de agentes: no disponible explicitamente en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible; no se menciona en la model card.
- Abliteration / mitigacion de rechazo: caracteristica explicita del paquete (LowDrift s1.5).

## Casos de uso

- Despliegue en GPU de consumo: con ~46,3 GiB de pesos en IQ4_XS y 3B parametros activos, puede caber en configuraciones de 48 GB (por ejemplo A6000 o multiples tarjetas menores) usando el runtime Basalt; el autor proporciona el comando `bin/basalt serve ... --kv int8 --vision dynamic`.
- Investigacion de inferencia con drafters especulativos: el paquete es un banco de pruebas para comparar DFlash2 vs. MTP (`--drafter mtp`) y `--spec 0` sobre el mismo checkpoint cuantizado, algo raro en cuantizaciones comunitarias.
- Evaluacion de abliteration en modelos MoE: permite estudiar si LowDrift s1.5 mantiene capacidades sin rechazos; util para investigadores interesados en seguridad y censura de modelos.
- Aplicaciones multilingues moderadas: el adaptador "Multilingual Fix" sugiere que el paquete intenta mejorar el rendimiento en idiomas fuera del ingles, pero su efecto real no esta medido ni documentado.
- Demo local con vision: la seccion de vision embebida permite tareas de imagen-a-texto basicas sobre el mismo contenedor, algo poco frecuente en cuantizaciones IQ4_XS.
- Experimentos de memoria y throughput en el runtime Basalt: la opcion `--ple-io ram` permite fijar la tabla n-gram en RAM, util para medir latencias segun estrategia de cache.
- No recomendable como modelo de produccion sin evaluacion: el autor no realizo benchmarks de calidad, throughput ni bucles de prueba, por lo que falta validacion empírica antes de uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que "no GPU throughput, quality or loop benchmark was run on the CPU-only build host". No hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas en la model card.

## Requisitos de hardware

- Tamaño del archivo: 49.710.713.567 bytes (~46,3 GiB), practicamente todo el repo.
- VRAM estimada para inferencia completa: del orden de 48 GB en IQ4_XS, según el tamaño del archivo; no disponible una cifra oficial del autor.
- Cabe en GPU de consumo solo con dificultad: una RTX 4090 (24 GB) o 5090 no albergan los ~46 GiB; alternativa seria descargar una cuantizacion adicional o dividir entre varias GPU de 24 GB (por ejemplo, dos RTX 4090 = 48 GB).
- GPU recomendadas: A6000 (48 GB), A100 80GB, H100, o configuraciones multi-GPU de 24 GB con suficiente VRAM agregada; no se publican cifras de latencia ni throughput.
- Opciones de despliegue: runtime Basalt (binario `bin/basalt` del repositorio con libreria `basalt`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Opciones de runtime: `--kv int8`, `--vision dynamic`, `--drafter mtp`, `--spec 0`, `--ple-io ram`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | Apache 2.0 | Safetensors / BF16 | Modelo base oficial, sin abliteration ni Multilingual Fix |
| Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt | 35B (3B activos) | no disponible | Apache 2.0 | Basalt (IQ3_XXS GSQ-RCO) | Variante oficial ISTA GSQ-RCO IQ3_XXS del mismo autor; no comparable en cuantizacion |
| Este modelo (IQ4_XS Basalt) | 35B (3B activos) | no disponible | Apache 2.0 | Basalt | `llama-quantize` IQ4_XS, no GSQ-RCO; ~46,3 GiB |

No hay datos publicados para comparar rendimiento con otras cuantizaciones Qwen4 ni con modelos de codigo abierto de tamano similar.

## Limitaciones y advertencias

- El paquete no es una cuantizacion oficial GSQ-RCO; el autor lo advierte: es `llama-quantize` IQ4_XS desde BF16.
- No hay benchmarks de calidad, throughput ni bucles de prueba; el binario solo-CPU no permitio medirlos.
- El adaptador Multilingual Fix no tiene evaluacion publicada; su efecto real sobre idiomas remaine sin verificar.
- La abliteration LowDrift s1.5 introduce un riesgo de deriva respecto al modelo base no cuantificado; los "rechazos" del modelo pueden haberse reducido a costa de otras capacidades.
- Licencia Apache 2.0 en el contenedor, pero el modelo base Qwen4-35B-A3B tiene su propia licencia (no detallada aqui); verificar terminos antes de uso comercial.
- No afiliado ni respaldado por los autores de Qwen.
- Formato `.basalt` es no estandar; solo se anuncia soporte mediante el runtime `basalt`.
- No se especifican idiomas soportados; la cobertura multilingue no esta documentada.
- Vision embebida en BF16: incrementa el tamaño del archivo y puede requerir GPU con suficiente VRAM para ser usada.
- Tamaño del repositorio (49,7 GB) condiciona el despliegue: no cabe en una GPU de consumo aislada.

## Enlaces

- Repositorio Hugging Face:\
  https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Modelo base:\
  https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO IQ3_XXS del mismo autor:\
  https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Documentacion IQ4_XS referenciada en la model card: `IQ4_XS.md`
- Documentacion DFlash2 referenciada en la model card: `DFlash2.md`
