# 1bit-MONSTER/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es un mirror en formato GGUF (cuantizacion Q4_K_M) del modelo MiniCPM5-2B desarrollado por OpenBMB, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: el repositorio re-aloja los bytes originales de openbmb/MiniCPM5-2B-GGUF en una revision concreta sin modificarlos, y anade mediciones de rendimiento propias sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU integrada Radeon 8060S).

El modelo base tiene 2.516.756.480 parametros (aproximadamente 2.500 millones) y esta orientado a uso conversacional en local. Su relevancia radica en que permite ejecutar un LLM de ~2,5B parametros en GPUs de consumo o en APUs como Strix Halo con velocidades de generacion superiores a 100 tok/s, lo que lo hace adecuado para prototipado, asistentes locales y despliegues con requisitos de privacidad.

El propio autor advierte de que esta cuantizacion Q4_K_M queda por debajo de su umbral de calidad autoimpuesto (95 % de coincidencia top-1 respecto a F16): la medicion da un 86,5 % de same top-1 y un KLD medio de 0,0682 frente a MiniCPM5-2B-F16.gguf. Para produccion con calidad alta recomienda usar Q8_0 o cuantizaciones superiores del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repo: tamano del repositorio 1,6 GB, descargas 590, likes 1, creado el 2026-09-26 y actualizado el 2026-12-28. Etiquetas del Hub: gguf, conversational, endpoints_compatible, region:us.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card de este repositorio unicamente describe el proceso de mirroring y las mediciones de rendimiento, sin detallar el diseno del modelo.

Lo unico relevante en terminos de proceso es que el archivo GGUF fue generado por OpenBMB (repositorio openbmb/MiniCPM5-2B-GGUF, revision 8ad02b786ab81e33d465e1c80562640c55ab2877) y re-alojado sin cambios. La cuantizacion empleada es Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de precisiones (K-quants) que reduce el tamano del modelo a aproximadamente 1,6 GB en el repositorio.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible), lo que sugiere que puede servirse mediante la API compatible con OpenAI de la infraestructura de Hugging Face o motores equivalentes.
- Ejecucion en llama.cpp: el autor indica que el archivo se ejecuta con llama.cpp (build 5776842df) y la herramienta llama-bench.
- Ejecucion mediante el motor 1bit (fork de llama.cpp) sobre GPU HRX / Strix Halo con backend Vulkan en versiones anteriores.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en escritorio Linux con APU Strix Halo: el modelo alcanza 112 tok/s de generacion (tg128) y 2.777 tok/s de prefill (pp512) en Ryzen AI Max+ 395, lo que permite respuestas interactivas sin salir del equipo y sin conexion a servicios en la nube.
- Prototipado de aplicaciones conversacionales: el formato GGUF con la etiqueta conversational y compatibilidad con llama.cpp permite levantar un chat funcional con pocos comandos (por ejemplo, `1bit serve -m MiniCPM5-2B-Q4_K_M.gguf --device hrx`), ideal para validar ideas antes de escalar a modelos mayores.
- Despliegue en entornos con privacidad estricta: un modelo de ~2,5B en 4 bits requiere poca memoria y puede ejecutarse en local, evitando enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mediciones de KLD y same top-1 frente a F16 (8 x 512 wikitext-2), utiles como referencia para decidir entre Q4_K_M, Q8_0 y F16 segun el equilibrio calidad/recursos.
- Integracion en pipelines de inferencia mediante endpoints compatibles: la etiqueta endpoints_compatible permite exponer el modelo como servicio HTTP con API estilo OpenAI para conectarlo a aplicaciones existentes.
- Educacion e investigacion sobre cuantizacion: sirve como ejemplo documentado de las diferencias de calidad entre una cuantizacion Q4_K_M y el modelo F16 de referencia, con metodologia reproducible (llama-perplexity --kl-divergence).

## Benchmarks y rendimiento

Mediciones publicadas por el autor del repositorio (AMD Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df, --device HRX0 -ngl 99, llama-bench -p 512 -n 128 -r 3, 2026-11-27):

| Metrica | Valor |
|---|---|
| Prefill (pp512) | 2.777 ± 312 tok/s |
| Generacion (tg128) | 112 ± 1,1 tok/s |
| Same top-1 vs F16 | 86,5 % |
| KLD medio vs F16 | 0,0682 |

Mediciones anteriores con el backend Vulkan (2026-09, backend ya eliminado del motor): pp512 4.179 tok/s y tg128 106 tok/s.

La evaluacion de calidad se realizo el 2026-12-16 en CPU sobre 8 x 512 tokens de wikitext-2 con `llama-perplexity --kl-divergence` (fork 345dbad3c), comparando contra MiniCPM5-2B-F16.gguf (sha256 de referencia 0ffba3682a853295…).

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M y un archivo de aproximadamente 1,6 GB, la inferencia cabe en 2-4 GB de memoria, dependiendo de la longitud de contexto y del buffer KV (no se especifica la longitud de contexto).
- Caben en GPU de consumo: si, el tamano del archivo permite ejecutarlo en GPUs con 4 GB o mas de VRAM; no se han publicado pruebas especificas en modelos concretos de NVIDIA o AMD consumer.
- Hardware medido: AMD Ryzen AI Max+ 395 (Radeon 8060S, APU Strix Halo) con Linux; el autor tambien menciona la NPU XDNA 2 en su guia de Strix Halo.
- Opciones de despliegue: llama.cpp (build 5776842df verificado), motor 1bit (fork de llama.cpp, comando `1bit serve`), y cualquier runtime compatible con GGUF. No se menciona soporte verificado en vLLM, Ollama o TGI.
- Latencia y throughput: 112 tok/s de generacion y 2.777 tok/s de prefill en Strix Halo con llama.cpp; en la medicion previa con Vulkan, 106 tok/s y 4.179 tok/s respectivamente.
- Nota de medicion: la prueba se ejecuto en una ventana compartida ("one window on a shared box"), por lo que los valores pueden variar segun la carga del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento medido | Disponibilidad |
|---|---|---|---|---|---|---|
| 1bit-MONSTER/MiniCPM5-2B-GGUF (este) | ~2,5B | no disponible | GGUF Q4_K_M | Apache-2.0 | pp512 2.777 tok/s; tg128 112 tok/s (Strix Halo) | Hugging Face, 590 descargas |
| openbmb/MiniCPM5-2B-GGUF | ~2,5B | no disponible | GGUF (incluye F16 y otras cuantizaciones) | Apache-2.0 | no disponible en la informacion | Repositorio original de OpenBMB |
| MiniCPM5-2B (pesos base) | 2.516.756.480 | no disponible | no disponible | Apache-2.0 (heredada) | no disponible | openbmb |

La comparativa con otros modelos de tamano similar (por ejemplo, familias SmolLM o OLMo, mencionadas en las etiquetas de familia del autor) no esta disponible con datos de rendimiento en la informacion proporcionada. La principal diferencia frente al repositorio original de OpenBMB es que este mirror anade mediciones de rendimiento en Strix Halo y un aviso explicito de calidad sobre el archivo Q4_K_M.

## Limitaciones y advertencias

- Calidad reducida de la cuantizacion: el propio autor indica que el archivo Q4_K_M queda "Below our quality bar" con un 86,5 % de same top-1 y KLD medio 0,0682 frente a F16, por debajo de su umbral del 95 %. Para calidad alta recomienda Q8_0 o superior.
- Es un mirror, no una cuantizacion propia: los bytes son los de openbmb/MiniCPM5-2B-GGUF en la revision 8ad02b786ab81e33d465e1c80562640c55ab2877; cualquier problema del archivo original se hereda.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto; deben evaluarse antes de usar en produccion.
- Rendimiento medido en un unico entorno (Strix Halo, Linux, llama.cpp) con ventana compartida ("shared box"), por lo que los tok/s son orientativos y pueden no reproducirse en otro hardware.
- Mediciones de calidad realizadas en CPU sobre wikitext-2 (8 x 512 tokens), una muestra pequena que no cubre tareas de razonamiento, codigo o conversacion.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial, pero deben verificarse los terminos del repositorio original de OpenBMB.
- La model card menciona una build concreta de llama.cpp (5776842df) y una herramienta especifica (1bit serve); el uso con otras versiones o motores puede requerir ajustes.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades con otros modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/MiniCPM5-2B-GGUF
- Repositorio original de cuantizaciones (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales (con CSV de resultados): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias y punto de partida del autor: https://huggingface.co/1bit-MONSTER#families y https://huggingface.co/1bit-MONSTER#start-here
