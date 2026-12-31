# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-i1-GGUF` es una distribucion cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario comunitario ggufvault. El modelo base es un modelo condicional de Google perteneciente a la familia Gemma 4, disenado para tareas imagen-texto (pipeline `image-text-to-text`), con capacidad declarada de entrada/salida multimodal (`any-to-any`). Esta version concreta aplica cuantizacion con iMatrix (perfil `i1-GGUF`) mediante `llama.cpp` y `mmproj`, pensada para ejecucion local en Ollama, LM Studio, Jan y Open WebUI.

El repositorio ocupa 11,8 GB e incluye los ficheros GGUF en cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M`, junto con los ficheros `mmproj` necesarios para el procesamiento visual. Los metadatos del Hub indican 4.647.450.147 parametros de pesos completos, mientras que la model card del autor declara 5,12B; se documentan ambas cifras por discrepancia entre metadatos y documentacion. La licencia es Apache 2.0 y el modelo cuenta con 6.938 descargas en el momento de la consulta.

Su relevancia actual radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en hardware de consumo mediante cuantizacion agresiva de 3 y 4 bits, manteniendo el chat template oficial de Gemma 4 con soporte de tool calling y contenido de razonamiento (etiquetas think). No obstante, no se publican resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, imagen-texto) |
| Parametros totales | 5,12B segun la model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, de la familia Gemma 4, con arquitectura `Gemma4ForConditionalGeneration` para tareas de imagen-texto. El repositorio no documenta detalles adicionales de la arquitectura interna (tipo de atencion, componentes de vision, etc.), salvo el chat template oficial de Gemma 4, que incluye soporte para tool calling, cierre de turnos y ordenacion de contenido de razonamiento (etiquetas think).

En cuanto al proceso de cuantizacion, la model card indica que se genero con `llama.cpp` y un fichero `mmproj` para el componente visual, aplicando cuantizacion ponderada con iMatrix. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, compuesto por chat, tool calling, codigo y cadena de pensamiento), formado por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se usaron `--chunks 40` y `--chunk 512`, lo que equivale a aproximadamente 20.480 tokens de calibracion. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`) con corpus de referencia `bartowski_v6`. Los valores de muestreo por defecto del `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante el chat template oficial de Gemma 4 (formato de turnos Gemma 4).
- Procesamiento de imagenes y texto conjunto (`image-text-to-text`), con soporte de entrada/salida multimodal declarado en los tags (`any-to-any`).
- Soporte de tool calling / function calling, con un chat template Jinja2 que formatea parametros, tipos, enums y arrays de herramientas.
- Soporte de contenido de razonamiento mediante etiquetas think.
- Capacidad de ejecucion local en motores compatibles con GGUF: `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad declarada con `transformers` y endpoints (`endpoints_compatible`).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede gestionar conversaciones imagen-texto en escritorio o servidor domestico usando las cuantizaciones IQ4/IQ3 y los ficheros mmproj, adecuado para prototipos y pruebas de concepto sin depender de APIs en la nube.
- Descripcion y analisis de imagenes en el navegador o en herramientas de escritorio: integrable en interfaces como Open WebUI o LM Studio para subir imagenes y obtener respuestas textuales.
- Agentes con tool calling en local: el chat template oficial de Gemma 4 permite definir funciones con parametros, enums y arrays, util en flujos de automatizacion que invocan herramientas locales.
- Razonamiento paso a paso en calculo y matematica: el soporte de etiquetas think y la calibracion con `openai/gsm8k` favorecen escenarios de resolucion de problemas con traza de razonamiento.
- Asistencia a la programacion en entornos aislados: la combinacion de tool calling y cuantizaciones de 3-4 bits permite ejecutarlo en equipos de desarrollo con GPU de consumo para autocompletado y explicacion de codigo.
- Prototipado academico y docente: el reducido peso en cuantizaciones IQ3_M/IQ4_XS facilita demostraciones en aula o laboratorio con portatiles y GPUs modestas.
- Chatbots tecnicos autoalojados con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, permite despliegues en entornos controlados sin exfiltracion de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `eval-results`, pero no se proporcionan valores de MMLU, HumanEval, GSM8K ni metricas equivalentes ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un repositorio total de 11,8 GB con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M sugiere ficheros por shard en el rango de unos pocos GB cada uno, pero el repositorio no detalla el tamano por fichero ni la VRAM exacta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente viable con cuantizaciones IQ3_M e IQ4_XS en GPUs de consumo, pero sin datos confirmados en la model card.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI y `transformers`. Los ficheros `mmproj` son necesarios para el procesamiento visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-i1-GGUF | ~5,12B (4,65B en metadatos) | no disponible | IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Edicion i1-GGUF con iMatrix y mmproj |
| ggufvault/gemma-4-E2B-it-GGUF | no disponible | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | K-quants estaticos del mismo autor |
| google/gemma-4-E2B-it | ~5,12B | no disponible | pesos originales (safetensors) | Apache 2.0 | Modelo base multimodal oficial |
| google/gemma-4-E2B | ~5,12B | no disponible | pesos originales | Apache 2.0 | Modelo base pre-entrenado (sin instruccion) |

No se dispone de datos de rendimiento comparativos ni de otros modelos equivalentes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible verificar el impacto de la cuantizacion IQ3_M/IQ4 en la calidad frente al modelo base original.
- Discrepancia entre el numero de parametros declarado en la model card (5,12B) y los metadatos del Hub (4.647.450.147), lo que debe tenerse en cuenta al estimar requisitos.
- La cuantizacion a 3-4 bits puede degradar el rendimiento en tareas de razonamiento, tool calling complejo y vision, especialmente con IQ3_M.
- Los idiomas soportados no estan documentados; no se garantiza, por tanto, un comportamiento multilingue equilibrado.
- Riesgo de alucinaciones inherente a un modelo de ~5B sin datos de evaluacion publicados; conviene validar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de los terminos del modelo base `google/gemma-4-E2B-it` y de la licencia de Gemma, dado que el repositorio hereda la cuantizacion del modelo de Google.
- El uso de tool calling y el contenido de razonamiento (etiquetas think) dependen de que el entorno de ejecucion respete el chat template Jinja2 embebido; configuraciones incorrectas pueden romper el formato de turnos.
- Para vision es imprescindible cargar correctamente los ficheros `mmproj`; su omision desactiva la capacidad multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Lineage upstream: https://huggingface.co/google/gemma-4-E2B
- Repositorio alternativo con K-quants: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
