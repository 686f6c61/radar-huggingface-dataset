# JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX

## Resumen

Qwen4-35B-A3B-TJ-Mix3-Math-MLX es una cuantizacion experimental en formato MLX del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario JGrhino bajo el sello teamJupiter. Se trata de un checkpoint de generacion de texto con arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos, orientado a ejecucion local en Apple Silicon mediante Metal y la libreria MLX. El checkpoint combina precision mixta con expertos en 3 bits, una tabla N-gram en 2 bits y excepciones en mayor precision, e incorpora un ajuste final de calibracion matematica en la capa 39.

El modelo resuelve el problema de ejecutar un MoE de 35B en memoria unificada de equipos Apple Silicon, reduciendo los pesos de texto de 31,24 GB (cuantizacion comunitaria de 4 bits) a 20,78 GB, con un aumento medido de velocidad de decodificacion de aproximadamente el 8 % en el arnes del autor. Su relevancia radica en que demuestra la viabilidad de cuantizaciones agresivas de 3 bits en MoE con tablas N-gram de 2 bits, acompanadas de un motor de inferencia propietario en Zig y Metal con decodificacion especulativa mediante Multi-Token Prediction (MTP v2) de una capa.

La licencia es CC-BY-NC-4.0, por lo que su uso queda restringido a fines no comerciales. El autor mantiene un repositorio canonico separado (companyjupiter/Qwen4-35B-A3B-3bit-Metal) para futuras actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: expertos en 3 bits, tabla N-gram en 2 bits, excepciones en mayor precision; MTP en 4 y 8 bits (gs=64) |
| Idiomas soportados | ko, en (segun tags de la model card) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (MLX), 57 archivos, 20.784.572.313 bytes, 2.930 tensores indexados |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Libreria | mlx |
| Tamano del repo | 21,6 GB |
| Descargas | 206 |
| Likes | 0 |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B-FP8, no un entrenamiento desde cero. La arquitectura subyacente es un transformer con mezcla de expertos de 40 capas, segun la verificacion de nombres y formas de tensores realizada por el autor contra mlx-lm 0.32.3. La cuantizacion emplea precision mixta: las matrices de los expertos se almacenan en 3 bits, la tabla N-gram en 2 bits y determinadas capas mantienen mayor precision, con tamanos de grupo y anchos de bit registrados individualmente en la configuracion.

El ajuste matematico final modifica las escalas y sesgos de la proyeccion descendente de los expertos de la capa 39; esta fusionado en el checkpoint y no requiere una pasada de inferencia adicional. El autor indica que la evaluacion de generacion se realizo con su runtime propietario teamJupiter y que no se ha verificado una ejecucion completa de generacion con MLX-LM estandar. Se incluyen ademas activos opcionales de Multi-Token Prediction (MTP v2) de una capa: `mtp.safetensors` (484,9 MB, 78 tensores, `switch_mlp` en 4 bits gs=64 sin perdida y `mlp.gate`/`shared_expert.*` en 8 bits gs=64) y `mtp_shortlist.safetensors` (56,8 MB, shortlist de 49.152 tokens para `lm_head`). El runtime propietario, los kernels, los activos de decodificacion especulativa y el pipeline de entrenamiento no se distribuyen.

## Capacidades

- Generacion de texto conversacional y de proposito general en coreano e ingles.
- Razonamiento matematico: el checkpoint incorpora un ajuste especifico de calibracion matematica y fue evaluado sobre cuestiones de GSM8K.
- Generacion de codigo: el autor reporta pruebas con un prompt de codigo (`CODE`) en su evaluacion M6.
- Decodificacion especulativa mediante MTP v2 de una capa, con aceleraciones medidas de hasta 1,57x en prompts de matematicas.
- Servidor HTTP compatible con la API de OpenAI mediante el binario `sovereign-metal-qwen4-35b-a3b-tjmix3-macos-arm64` con la opcion `--serve 8080`.
- Ejecucion sin Python mediante el motor standalone en Zig + Metal para macOS arm64.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta disenado para ejecutarse en memoria unificada de equipos Apple Silicon con MLX o con el binario Metal incluido, lo que permite generar texto de un MoE de 35B sin GPU dedicada ni servidores en la nube.
- Razonamiento matematico asistido: el ajuste de la capa 39 y la evaluacion sobre GSM8K lo orientan a resolver problemas aritmeticos y de razonamiento numerico en aplicaciones de estudio o tutoria, siempre en ambito no comercial por la licencia.
- Generacion de codigo en entornos de desarrollo local: el autor reporta 101,1 tok/s con MTP v2 (`k=2`) en un prompt de codigo, lo que lo hace adecuado para autocompletado y asistencia de programacion en estaciones de trabajo individuales.
- Chat conversacional multilingue coreano-ingles: los tags declaran soporte para `ko` y `en`, por lo que puede emplearse en asistentes conversacionales para esos dos idiomas.
- Servidor local compatible con OpenAI: el binario expone un endpoint HTTP en el puerto 8080, lo que permite integrarlo como backend de herramientas que esperen la API de OpenAI en un entorno de desarrollo o investigacion.
- Evaluacion e investigacion sobre cuantizacion de MoE: el repositorio documenta configuraciones de precision mixta (3 bits en expertos, 2 bits en N-gram), resultados A/B de MTP y comparativas frente a una cuantizacion comunitaria de 4 bits, lo que lo convierte en material de referencia para estudiar el equilibrio entre tamano, velocidad y precision.
- Prototipado de decodificacion especulativa: los activos MTP v2 y el codigo fuente en sovereignLLM permiten reproducir y extender experimentos de Multi-Token Prediction en Metal.

## Benchmarks y rendimiento

El autor publica resultados internos de una ejecucion emparejada sobre 100 preguntas de GSM8K con entradas tokenizadas identicas y limite de generacion de 192 tokens, ambos modelos ejecutados con el arnes de teamJupiter en el mismo equipo M6. El autor advierte que estas cifras incluyen optimizaciones del runtime y no son predicciones para MLX-LM estandar.

| Metrica | TJ-Mix3-Math | MLX 4-bit comunitario |
|---|---:|---:|
| Pesos de texto, tensores coincidentes | 20,78 GB | 31,24 GB |
| Prefill (tokens/s) | 360,63 | 330,37 |
| Decode incluyendo primer token (tokens/s) | 84,54 | 78,24 |
| Decode excluyendo primer token (tokens/s) | 83,53 | 77,32 |
| Respuestas correctas | 92/100 | 96/100 |

El autor menciona dos muestras posteriores con vocabularios de borrador revisados: 89 frente a 90 y 82 frente a 71; en la ultima se cambio tambien el prompt y se alcanzo el limite de generacion en 14 frente a 26 preguntas. Advierte que estas muestras pequenas no establecen la precision.

Resultados A/B de MTP v2 (128 tokens, greedy, 3/3 128/128 con coincidencia bit a bit del 100 %):

| Prompt | Baseline (sin MTP) | MTP v2 (`k=1` / `k=2`) | Aceleracion |
|---|---:|---:|---:|
| `KO_NPU` | 69,4 tok/s | 77,9 tok/s (`k=1`) / 73,8 tok/s (`k=2`) | 1,12x (`k=1`) |
| `CODE` | 70,0 tok/s | 101,1 tok/s (`k=2`) | 1,44x |
| `MATH` | 70,2 tok/s | 110,1 tok/s (`k=2`) | 1,57x |

Kernel X-ray en M6 con `--bench`: MTP B=1 = 0,732 ms, Verify B=2 = 16,026 ms, B=3 = 19,300 ms, B=4 = 24,729 ms, sin derrame de registros.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: los pesos de texto ocupan 20,78 GB en disco (20.784.572.313 bytes en 57 safetensors); el tamano de archivo no predice la memoria pico en tiempo de ejecucion, segun advierte el autor. Hay que reservar memoria adicional para contexto, caches y asignaciones temporales. El repo completo ocupa 21,6 GB.
- GPU recomendadas: Apple Silicon con Metal y memoria unificada suficiente (el autor indica "Apple Silicon with enough free unified memory"); no se especifican modelos concretos de chip.
- GPU consumer: el modelo esta orientado exclusivamente a Apple Silicon; no se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX-LM (con una version compatible con Qwen4), el binario standalone `bin/sovereign-metal-qwen4-35b-a3b-tjmix3-macos-arm64` (Zig + Metal, macOS arm64, sin Python), y compilacion desde fuente en companyjupiter/sovereignLLM. El binario soporta chat interactivo y servidor HTTP compatible con OpenAI en el puerto 8080.
- Latencia y throughput: prefill de 360,63 tok/s y decode de 84,54 tok/s en el equipo M6 con el arnes teamJupiter; con MTP v2 hasta 110,1 tok/s en prompts de matematicas (`k=2`). No se han verificado ejecuciones completas con MLX-LM estandar.
- MTP v2 se activa automaticamente si `mtp.safetensors` esta presente en el directorio del modelo (`QWEN4_MTP=1`, `QWEN4_MTP_K=2`, `QWEN4_MTP_SL=1`); se desactiva con `QWEN4_MTP=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TJ-Mix3-Math-MLX | 35B totales / 3B activos | no disponible | 92/100 en GSM8K (100 preguntas, arnes teamJupiter); 84,54 tok/s decode | cc-by-nc-4.0 | Hugging Face, 206 descargas |
| Qwen4-35B-A3B-OmniQ3-MLX (JGrhino) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, release anterior del mismo autor |
| Qwen4-35B-A3B 4-bit MLX comunitario | 35B totales / 3B activos | no disponible | 96/100 en GSM8K (100 preguntas); 78,24 tok/s decode; 31,24 GB de pesos | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks ni de licencias de las alternativas mas alla de lo indicado.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente personal, de investigacion, educativo u otro no comercial. El uso comercial esta prohibido.
- El checkpoint es experimental y corresponde a una evaluacion interna (M6); el autor no garantiza estabilidad para produccion.
- No se ha verificado una ejecucion completa de generacion con MLX-LM estandar; la evaluacion se realizo con el runtime propietario teamJupiter, que no se distribuye.
- Las cifras de rendimiento incluyen optimizaciones del runtime del autor y no son extrapolables a MLX-LM u otros motores.
- Precision inferior a la cuantizacion comunitaria de 4 bits en la prueba de GSM8K (92/100 frente a 96/100); las muestras son pequenas y no establecen la precision real.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de generacion de texto cuantizado a 3 bits, cabe esperar degradacion en tareas sensibles a la precision numerica.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Cobertura idiomatica limitada declarada a coreano e ingles; el comportamiento en castellano no esta documentado.
- Longitud de contexto no disponible; el autor advierte de que hay que reservar memoria adicional para contexto y caches.
- Dependencia de hardware: el binario precompilado es solo para macOS arm64 (Apple Silicon); no hay soporte documentado para otras plataformas.
- El repositorio canonico para futuras actualizaciones es companyjupiter/Qwen4-35B-A3B-3bit-Metal, no este.
- Los recuentos de parametros (35B totales, 3B activos) proceden de la nomenclatura del modelo y no estan verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX
- Repositorio canonico: https://huggingface.co/companyjupiter/Qwen4-35B-A3B-3bit-Metal
- Release anterior OmniQ3-MLX: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Motor sovereignLLM: https://github.com/companyjupiter/sovereignLLM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
