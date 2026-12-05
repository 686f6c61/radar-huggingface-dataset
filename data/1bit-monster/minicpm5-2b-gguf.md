# 1bit-MONSTER/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B es un modelo de lenguaje de 2.516.756.480 parametros desarrollado por OpenBMB, distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde al repositorio `1bit-MONSTER/MiniCPM5-2B-GGUF`, un espejo del GGUF oficial de OpenBMB en cuantizacion Q4_K_M, rehospedado sin modificaciones por el usuario 1bit-MONSTER junto con mediciones de rendimiento en hardware AMD Strix Halo.

El modelo base se enmarca en la familia MiniCPM de OpenBMB, orientada a modelos compactos con capacidades conversacionales. El repositorio analizado no aporta informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks de calidad del modelo original; solo documenta el proceso de rehospedaje y las metricas de inferencia del archivo GGUF.

La relevancia de este repositorio es practica: ofrece un archivo GGUF listo para ejecutar en llama.cpp y en el motor propietario 1bit engine sobre GPU integrada AMD, con datos medidos de throughput. El propio autor advierte que la cuantizacion Q4_K_M queda por debajo de su umbral de calidad interno (85,7 % de coincidencia top-1 frente a BF16), por lo que recomienda Q8_0 o superior para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base MiniCPM5-2B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El repositorio es exclusivamente un espejo del GGUF oficial de OpenBMB en revision `8ad02b786ab81e33d465e1c80562640c55ab2877`. El autor declara explicitamente que no ha cuantizado, convertido ni reescrito la model card original: los bytes son identicos a los publicados por OpenBMB. La unica aportacion tecnica del repositorio son las mediciones de rendimiento del archivo en el motor 1bit engine con backend llama.cpp sobre GPU AMD.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia tipo OpenAI.
- Ejecucion en llama.cpp: el formato GGUF permite desplegarlo en el ecosistema estandar de inferencia local.
- Soporte en 1bit engine: el autor documenta el comando `1bit serve -m MiniCPM5-2B-Q4_K_M.gguf --device hrx` para ejecucion en GPU HRX.
- Tool calling, agentes, vision, audio, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con 2,5 mil millones de parametros y cuantizacion Q4_K_M, el modelo cabe en equipos de gama media y permite iterar sobre prompts sin coste de API, aunque para calidad final conviene Q8_0.
- Inferencia en GPU integrada AMD: las mediciones del autor (112 tok/s de generacion en Ryzen AI Max+ 395) lo hacen viable para aplicaciones interactivas en portatiles o mini-PC con Strix Halo.
- Pruebas de integracion con el motor 1bit engine: el repositorio sirve como referencia reproducible para validar el backend llama.cpp y el flag `--device hrx` en despliegues HRX.
- Evaluacion comparativa de cuantizaciones: el dato de 85,7 % de coincidencia top-1 frente a BF16 permite usar este archivo como caso de estudio del impacto de Q4_K_M en modelos de ~2,5 B.
- Generacion de texto por lotes en CPU: el autor midio pp512 en CPU (2.777 tok/s de prefill), adecuado para tareas de procesamiento por lotes donde la latencia de generacion no es critica.
- Entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial y modificacion sin restricciones adicionales, util para integrar en productos propietarios.
- Base para fine-tuning ligero: al ser un modelo de 2,5 B, es candidato para ajuste en una sola GPU consumer, aunque esta ficha no aporta datos sobre su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son de inferencia, medidas por el autor del repositorio:

| Metrica | Valor | Entorno |
|---|---|---|
| Coincidencia top-1 vs BF16 | 85,7 % (KLD medio 0,0843) | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| Prefill pp512 | 2.777 ± 312 tok/s | Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df, `-ngl 99` |
| Generacion tg128 | 112 ± 1,1 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| Prefill pp512 (medicion anterior) | 4.179 tok/s | Backend Vulkan del motor 1bit (retirado), 2026-09 |
| Generacion tg128 (medicion anterior) | 106 tok/s | Mismo entorno anterior |

El umbral de calidad declarado por el autor para una cuantizacion publicitable es del 95 % de coincidencia top-1; este archivo Q4_K_M no lo alcanza.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,6 GB, por lo que la inferencia en Q4_K_M requiere aproximadamente 2-3 GB de memoria considerando el contexto y overhead del runtime.
- GPU validadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el backend llama.cpp del motor 1bit; el autor no documenta pruebas en NVIDIA.
- GPU consumer: por tamano, cabe en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no hay mediciones publicadas en estas.
- Despliegue: llama.cpp (ruta documentada), 1bit engine (`1bit serve --device hrx`); vLLM, TGI y Ollama no estan documentados en la informacion disponible, aunque el formato GGUF es compatible con Ollama y llama.cpp estandar.
- Throughput medido: 112 tok/s de generacion y 2.777 tok/s de prefill en Strix Halo con `-ngl 99`.
- CPU: el autor midio la calidad de la cuantizacion en CPU, lo que confirma viabilidad de ejecucion sin GPU, aunque sin datos de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base que permitan una comparacion rigurosa con alternativas de tamano similar (Qwen2.5-3B, Llama-3.2-3B, Gemma-2-2B, Phi-3.5-mini). La comparacion se limita a aspectos verificables del repositorio:

| Aspecto | MiniCPM5-2B-GGUF (este repo) | Alternativas de ~2-3 B |
|---|---|---|
| Parametros | 2.516.756.480 | 2-3 B tipicamente |
| Formato | GGUF Q4_K_M | GGUF, safetensors |
| Licencia | Apache 2.0 | variable (Apache 2.0, Llama, Gemma) |
| Contexto | no disponible | no disponible |
| Benchmarks publicados | no disponible | no disponible en esta ficha |
| Calidad de cuantizacion medida | 85,7 % top-1 vs BF16 | no disponible |

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente segun el propio autor: 85,7 % de coincidencia top-1 frente a BF16, por debajo de su umbral del 95 %. Para produccion recomienda Q8_0 o superior.
- Sin informacion sobre sesgos: la model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2,5 B, la tasa de alucinacion esperable es superior a la de modelos grandes, aunque no hay datos.
- Idiomas: no se especifica que idiomas soporta; no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide planificar aplicaciones con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales no reflejados en este repositorio; conviene verificar la model card de `openbmb/MiniCPM5-2B`.
- Repositorio de terceros: este es un espejo no oficial; la fuente autoritativa es `openbmb/MiniCPM5-2B-GGUF`.
- Motor propietario: las mediciones de rendimiento se obtuvieron con el motor 1bit engine; el rendimiento en llama.cpp estandar puede diferir.
- Fecha de creacion futura (2026-09-26): el repositorio presenta metadatos con fechas posteriores a la redaccion habitual de fichas; conviene verificar su vigencia antes de usarlo.

## Enlaces

- Repositorio analizado: https://huggingface.co/1bit-MONSTER/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
