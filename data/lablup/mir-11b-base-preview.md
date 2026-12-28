# lablup/MIR-11B-base-preview

## Resumen

MIR-11B-base-preview es un modelo de lenguaje de tipo *diffusion-language-model* (dLLM) con decodificacion por *block diffusion*, publicado por el laboratorio lablup bajo el identificador `lablup/MIR-11B-base-preview`. Frente al paradigma autorregresivo clasico, este modelo formula la generacion de texto como un proceso de difusion sobre bloques de tokens, lo que permite generar varios tokens por paso de decodificacion y paralelizar la sintesis de secuencias.

Se trata de un checkpoint base preentrenado (`pretrained`) marcado explicitamente como experimental, de investigacion y temprano (`early-checkpoint`), por lo que su objetivo es servir de base para estudio de la familia deepseek_v4 aplicada a difusion y no como modelo de produccion. El nombre indica un orden de magnitud de 11B parametros, pero la informacion disponible no verifica el recuento y no debe inferirse tamano de pesos ni requisitos de VRAM a partir de el.

El modelo soporta unicamente ingles y coreano y se distribuye en cuantizacion nativa con pesos `safetensors` de aproximadamente 33,4 GB. Su relevancia actual reside en que los dLLM con *block diffusion* son una de las lineas de investigacion mas activas para romper el cuello de botella secuencial de la generacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (dLLM) con block diffusion, familia deepseek_v4 |
| Parametros totales | No disponible (el identificador sugiere 11B, no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,4 GB) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia `deepseek_v4` adaptada a generacion generativa por difusion (`diffusion-language-model`, `dllm`). En concreto emplea *block diffusion*: la secuencia se divide en bloques y el modelo predice (o desenmascara) tokens dentro de cada bloque mediante un proceso iterativo en lugar de un token a token de izquierda a derecha. Esto habilita decodificacion semi-paralela y control sobre el numero de pasos de refinamiento, a costa de un proceso de inferencia distinto al habitual.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El checkpoint se etiqueta como preentrenado, de investigacion y temprano, sin datos tecnicos de entrenamiento publicados junto al repositorio.

## Capacidades

- Generacion de texto en ingles y coreano mediante decodificacion por difusion (no autorregresiva).
- Decodificacion por bloques con numero de pasos configurable, lo que permite intercambiar calidad por velocidad.
- Aplicaciones conversacionales, segun la etiqueta `conversational` del repositorio.
- Investigacion sobre dLLM: analisis de comportamiento de la difusion, curvas de refinamiento y comparativas frente a modelos autorregresivos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo *thinking*, vision, audio ni otras modalidades.
- Al ser un checkpoint base experimental, la utilidad en tareas con formatos estrictos no esta garantizada.

## Casos de uso

- Investigacion academica sobre difusion de lenguaje: el modelo sirve como referencia reproducible (Apache 2.0) para comparar la calidad de la decodificacion por bloques frente a transformers autorregresivos del mismo rango de parametros.
- Estudio de control de pasos de difusion: ajustar el numero de pasos de refinamiento permite medir el compromiso calidad/latencia, un experimento que los modelos autorregresivos no ofrecen directamente.
- Generacion acelerada de texto corto en coreano e ingles: la generacion paralela por bloques puede reducir el numero de pasos de decodificacion en tareas de respuesta breve, siempre que se valide la calidad frente a un modelo autorregresivo.
- Base para *fine-tuning* experimental: al ser un checkpoint preentrenado con licencia permisiva, puede adaptarse a dominios concretos en ingles o coreano antes de que el proyecto publique versiones estables.
- Evaluacion de tecnicas de decodificacion no autorregresiva en infraestructura existente: permite a los equipos de plataforma probar si los motores de inferencia actuales soportan un dLLM y que mejoras de latencia reales se obtienen.
- Experimentos de *inpainting* de texto: los modelos de difusion permiten rellenar regiones enmascaradas de una secuencia, util para tareas de correccion o completado parcial dentro de un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 33,4 GB en `safetensors`; si los pesos se almacenan en precision 16 y el tamano nominal de 11B se confirma, la inferencia en bf16 requeriria del orden de 22-25 GB de VRAM antes de overhead de activaciones y estado de difusion, pero este dato no esta verificado.
- GPU recomendadas: no disponible. Por tamano aparente, una GPU de datacenter tipo A100 40/80 GB o H100 seria el entorno natural; no se documenta soporte en consumer.
- Consumer GPU: no disponible. No hay confirmacion de que quepa en una RTX 4090 (24 GB) en bf16 ni de que existan cuantizaciones GGUF.
- Opciones de despliegue: no disponible. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; los motores habituales asumen decodificacion autorregresiva, por lo que un dLLM puede requerir implementacion especifica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma familia de difusion ni resultados numericos que permitan una comparativa fundamentada. Como referencia de categoria, los dLLM con block diffusion suelen compararse con transformers autorregresivos de tamano equivalente, pero no hay datos concretos en esta ficha para establecer dicha comparacion.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, por lo que la automatizacion de descarga necesita un token con permisos.
- Es un checkpoint experimental y temprano, sin garantias de calidad o estabilidad para produccion.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Longitud de contexto no disponible: no puede planificarse el uso en conversaciones largas ni en tareas sobre documentos extensos.
- Riesgo de alucinacion estandar en modelos preentrenados base y no alineados; no consta RLHF, DPO ni mecanismos de rechazo.
- Sesgos no evaluados en la informacion disponible.
- Compatibilidad con motores de inferencia de uso comun no documentada; la integracion en produccion puede exigir codigo a medida para la decodificacion por bloques.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza de investigacion del checkpoint desaconseja su despliegue directo ante usuarios finales.

## Enlaces

- [Hugging Face: lablup/MIR-11B-base-preview](https://huggingface.co/lablup/MIR-11B-base-preview)
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
