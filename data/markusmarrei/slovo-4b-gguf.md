# MarkusMarrei/slovo-4b-GGUF

## Resumen

Slovo-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Slovo-4B, un modelo de lenguaje de 4.022 millones de parametros desarrollado por MarkusMarrei y especializado en 46 lenguas indigenas, regionales y minoritarias de la Federacion Rusa (Caucaso, Siberia, Volga-Ural y Extremo Oriente), junto con rusos e ingles como idiomas ancla. El modelo base se denomina internamente `slovo-qwen3-4b-v3`, lo que indica que la arquitectura subyacente deriva de la familia Qwen3 de 4B parametros.

El problema que aborda es la escasez de cobertura de calidad en modelos de lenguaje para lenguas de bajos recursos como tatar, bachkir, chuvasio, sajá, checheno, avar, lezguino, buryat, tuvano, udmurt, komi, moksha, erzya, carelio, vepsio o yupik siberiano. Al ofrecer cuantizaciones Q4_K_M (2,33 GB) y Q8_0 (3,99 GB) listas para llama.cpp, Ollama y LM Studio, permite inferencia local en portatiles y equipos sin GPU dedicada, lo que resulta relevante para investigacion linguistica de campo, digitalizacion de patrimonio cultural y despliegue en entornos con conectividad o presupuesto limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (denominacion interna `qwen3-4b-v3`); detalles finos no disponibles |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF v3) |
| Idiomas soportados | 46 lenguas: ru, tt, ba, cv, sah, ce, inh, av, lez, dar, lbe, tab, kum, krc, nog, kbd, ady, abq, os, tyv, bxr, xal, alt, kjh, chm, myv, mdf, udm, kpv, koi, krl, vep, yrk, eve, evn, gld, ckl, kpy, itl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3); pesos FP16 del modelo base en safetensors presumiblemente, no confirmado en la informacion disponible |
| Plantilla de chat | ChatML (`<|im_start|>rol\ncontenido<|im_end|>`) |
| Tamano del repositorio | 6,9 GB |
| Parametros de muestreo recomendados | temperature 0,2-0,5; repeat_penalty 1,1; top_p 0,9 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es `MarkusMarrei/slovo-4b` y que los ficheros GGUF se han generado directamente desde los pesos consolidados en FP16 mediante las herramientas de `llama.cpp`. El nombre de los ficheros (`slovo-qwen3-4b-v3-*`) sugiere que la arquitectura subyacente es Qwen3 de 4B parametros, aunque la model card no detalla la configuracion de capas, cabezas de atencion ni si se emplea atencion lineal o ventana deslizante.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni sobre tecnicas de alineacion o decodificacion especulativa. Tampoco se documenta si el ajuste se realizo mediante continuacion de preentrenamiento sobre el modelo Qwen3 o mediante fine-tuning supervisado con datos paralelos de las 46 lenguas. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto multilingue en 46 lenguas, con enfasis en lenguas indigenas y regionales de la Federacion Rusa.
- Traduccion y transliteracion entre lenguas minoritarias y rusos o ingles.
- Conversacion multi-turno mediante plantilla ChatML.
- Generacion de texto creativo, refranes, relatos y material didactico en lenguas de bajos recursos.
- Razonamiento general y respuesta a preguntas en ruso e ingles, heredados de la base Qwen3.
- Capacidad de ejecucion local en CPU, GPU integrada o GPU discreta mediante llama.cpp, Ollama y LM Studio.
- Soporte de servidor compatible con la API de OpenAI a traves de `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Documentacion y revitalizacion linguistica: el modelo puede generar textos divulgativos, ejercicios y glosarios en lenguas como tatar, chuvasio o sajá, con la ventaja de ejecutarse en portatiles usados en trabajo de campo sin conexion a internet.
- Traduccion asistida de lenguas minoritarias: traduccion de frases entre rusos y lenguas del Caucaso (checheno, avar, lezguino) o de Siberia (tuvano, buryat, yupik), usando Q8_0 para maximizar fidelidad en tareas academicas.
- Sistemas de atencion ciudadana regional: despliegue via `llama-server` en modo compatible con OpenAI para responder consultas en la lengua local de la region, con contexto de 4096 tokens suficiente para conversaciones multi-turno breves.
- Creacion de contenido educativo: generacion de cuentos, refranes y material escolar en lenguas con pocos recursos digitales, aprovechando la temperatura baja recomendada (0,2-0,5) para mantener correccion gramatical en lenguas aglutinantes.
- Investigacion linguistica comparada: evaluacion de fenomenos morfologicos en lenguas aglutinantes (tatar, bachkir, chuvasio) mediante prompts controlados, con la cuantizacion Q8_0 como referencia casi equivalente al FP16.
- Prototipado de asistentes locales en entornos con restricciones de conectividad: integracion con Ollama en equipos de museos, bibliotecas regionales o administraciones locales para consultas en lenguas cooficiales o minoritarias.
- Generacion de datasets sinteticos para entrenamiento posterior: produccion de pares de frases en lengua minoritaria y rusos para aumentar corpus paralelos en proyectos de NLP de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es la velocidad de inferencia medida en un AMD Ryzen 7 con grafica integrada Radeon 780M y descarga parcial a CPU:

| Cuantizacion | Tamano | RAM/VRAM recomendada | Velocidad |
|---|---|---|---|
| Q4_K_M | 2,33 GB | ~2,8 GB libres | 18-19 tokens/s |
| Q8_0 | 3,99 GB | ~4,5 GB libres | 14-16 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,8 GB libres con Q4_K_M y ~4,5 GB libres con Q8_0, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; la medicion de referencia se realizo con grafica integrada Radeon 780M y descarga a CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (por ejemplo GTX 1650, RTX 3050) y al menos 6 GB para Q8_0 (RTX 3060, RTX 4060). Tambien funciona en CPU pura o con graficas integradas tipo Radeon 780M o Intel Iris Xe.
- Opciones de despliegue: llama.cpp (CLI y `llama-server`), Ollama (via Modelfile), LM Studio, Jan y `llama-cpp-python`.
- Latencia y throughput: 18-19 tokens/s con Q4_K_M y 14-16 tokens/s con Q8_0 en Ryzen 7 + Radeon 780M; no se documentan cifras en GPU dedicada.
- Contexto operativo en los ejemplos: 4096 tokens (`-c 4096`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura linguistica | Licencia | Formato |
|---|---|---|---|---|---|
| Slovo-4B-GGUF | ~4,02 B | 4096 tokens (operativo) | 46 lenguas de la Federacion Rusa + ru + en | Apache 2.0 | GGUF |
| Qwen3-4B (base probable) | ~4 B | No disponible en esta ficha | Multilingue general, sin especializacion en lenguas minoritarias rusas | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | ~3,2 B | 128K tokens | Multilingue general (8 idiomas oficiales) | Llama 3.2 Community License | GGUF, safetensors |
| Gemma 2 2B | ~2,6 B | 8K tokens | Multilingue general | Gemma Terms of Use | GGUF, safetensors |

La ventaja diferencial de Slovo-4B-GGUF frente a los modelos generalistas es la cobertura explicita de 46 lenguas indigenas y regionales que los modelos multilingues convencionales no tratan con calidad. La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de calidad por lengua; el rendimiento puede variar mucho entre las 46 lenguas segun los datos disponibles durante el entrenamiento.
- Riesgo de alucinacion en lenguas de muy bajos recursos, donde el modelo puede generar formas gramaticales plausibles pero incorrectas.
- La longitud de contexto documentada en los ejemplos es de 4096 tokens; no se confirma si el modelo soporta contextos mayores de forma nativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 puede tener condiciones adicionales que conviene verificar antes de desplegar en produccion.
- El nombre de los ficheros indica `v3` y `qwen3-4b`, pero la model card no documenta la arquitectura exacta ni el proceso de entrenamiento, lo que dificulta auditar el origen de los datos.
- Las metricas de velocidad se han medido en un unico equipo con grafica integrada; el rendimiento en otras configuraciones puede diferir.
- El modelo esta orientado a texto; no se documentan capacidades multimodales.
- La temperatura recomendada es baja (0,2-0,5) para preservar la correccion gramatical en lenguas aglutinantes, lo que puede reducir la diversidad en tareas creativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- Modelo base: https://huggingface.co/MarkusMarrei/slovo-4b
- Repositorio GitHub: https://github.com/MarkusMarrei/slovo-llm
- DOI Zenodo: https://doi.org/10.5281/zenodo.25148374
- ORCID del autor: https://orcid.org/0009-0008-8098-2652
- llama.cpp: https://github.com/ggerganov/llama.cpp
