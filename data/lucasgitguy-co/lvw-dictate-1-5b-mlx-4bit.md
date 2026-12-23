# Lucasgitguy-co/LvW-Dictate-1.5B-MLX-4bit

## Resumen

LvW-Dictate-1.5B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo LvW-Dictate-1.5B, desarrollado por Lucasgitguy-co. Se trata de un modelo de generacion de texto de arquitectura Llama con 1.500 millones de parametros, orientado a tareas conversacionales y de limpieza de dictado (correccion de texto dictado, eliminacion de disfluencias), segun se deduce de los datasets empleados en su entrenamiento: `Lucasgitguy-co/lvw-dictate-cleanup` y `amaai-lab/DisfluencySpeech`.

El modelo esta disenado para ejecutarse en Apple Silicon mediante la libreria MLX, lo que permite inferencia local en equipos Mac con memoria unificada. La version 4-bit reduce el peso del repositorio a unos 0,6 GB, facilitando su despliegue en hardware de consumo. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para tareas de post-procesado de voz a texto y generacion conversacional en ingles, con un coste computacional muy bajo.

La cuantizacion se ha realizado con `mlx_lm.convert` y el tooling `lvw-calibrate`, e incluye datos de calibracion y evaluacion de divergencia KL frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.5B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base dispone tambien de variantes 8-bit MLX, GGUF y OpenVINO int8/int4 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 1.500 millones de parametros. La version aqui descrita es una cuantizacion a 4 bits generada con `mlx_lm.convert` a partir del modelo base LvW-Dictate-1.5B (commit `3c46930`), utilizando el conjunto de calibracion incluido en el repositorio (`calibration/`). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datasets referenciados en la model card (`Lucasgitguy-co/lvw-dictate-cleanup` y `amaai-lab/DisfluencySpeech`) sugieren un entrenamiento orientado a la correccion de texto dictado y la eliminacion de disfluencias del habla. El repositorio incluye una carpeta `training/` que documenta el proceso de entrenamiento y fine-tuning, y una carpeta `calibration/` con el conjunto de calibracion, el conjunto de evaluacion (held-out) y los comandos empleados para generar las cuantizaciones dinamicas GGUF.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Limpieza y correccion de texto dictado (eliminacion de disfluencias, repeticiones y muletillas), segun los datasets de entrenamiento.
- Generacion autoregresiva estandar con decodificacion greedy y muestreo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Post-procesado de transcripciones de voz: el modelo puede recibir texto dictado con disfluencias (repeticiones, muletillas, falsos arranques) y devolver una version limpia y gramaticalmente correcta, aprovechando su entrenamiento sobre `DisfluencySpeech` y `lvw-dictate-cleanup`.
- Asistentes de escritura por dictado en macOS: al ejecutarse con MLX sobre Apple Silicon, puede integrarse en aplicaciones nativas de Mac para corregir texto dictado en tiempo real con un consumo de memoria inferior a 1 GB.
- Generacion de texto conversacional ligera en local: adecuado para chatbots o asistentes de bajo coste en ingles que deban ejecutarse en portatiles sin GPU dedicada.
- Prototipado rapido de pipelines de NLP: su tamano reducido (0,6 GB) y su licencia Apache 2.0 lo hacen util para experimentar con tecnicas de cuantizacion y evaluacion de divergencia KL en entornos de investigacion.
- Fine-tuning sobre dominios especificos de dictado: el repositorio incluye documentacion de entrenamiento (`training/`) que facilita adaptar el modelo a vocabularios o estilos de dictado concretos.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de la cuantizacion 4-bit MLX frente a BF16, 8-bit MLX, GGUF y OpenVINO en terminos de KLD y velocidad.

## Benchmarks y rendimiento

La model card incluye una tabla de divergencia KL frente al modelo BF16 (medida sobre 32 chunks de 512 tokens, puntuando la segunda mitad de cada uno, 8.160 tokens en total) y velocidad de generacion (128 tokens nuevos, greedy, Apple M4 con 16 GB):

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0.0030 | 0.015 | 96.9% | 75.0 |
| MLX 4bit (este repo) | 0.2803 | 1.640 | 72.3% | 125.1 |
| OpenVINO int8 (CPU) | 0.0076 | 0.036 | 94.6% | 30.5 |
| OpenVINO int4 (CPU) | 0.1377 | 0.806 | 80.7% | 21.0 |

Como referencia, la tabla GGUF del mismo autor, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con KLD 0.1144 en modo plano y 0.0221 en modo dinamico.

Smoke test greedy incluido en la model card: prompt "The capital of France is", salida "Paris", 40.802 tokens/s de procesamiento de prompt, 176.111 tokens/s de generacion y 0.767 GB de memoria pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,77 GB de memoria pico segun el smoke test del autor (modelo 4-bit, repo de 0,6 GB).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; el autor reporta pruebas en Apple M4 con 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; tambien en GPUs NVIDIA de gama baja si se convierte a otro formato, aunque el repo solo distribuye pesos MLX.
- Opciones de despliegue: `mlx_lm` (libreria nativa del repo), `mlx_lm.generate` para CLI. Para otros entornos seria necesario convertir a GGUF (existe repo GGUF del mismo autor) o a OpenVINO (existen variantes int8/int4).
- Latencia y throughput: 125,1 tok/s en generacion greedy con MLX 4-bit en Apple M4 (16 GB); 40,802 tok/s de procesamiento de prompt y 176,111 tok/s de generacion en el smoke test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-MLX-4bit | 1.5B | no disponible | MLX 4-bit | Apache 2.0 | KLD 0.2803 frente a BF16; 125.1 tok/s en M4 |
| LvW-Dictate-1.5B-MLX-8bit | 1.5B | no disponible | MLX 8-bit | Apache 2.0 | KLD 0.0030; 75.0 tok/s en M4 |
| LvW-Dictate-1.5B-GGUF (Q4_K_M) | 1.5B | no disponible | GGUF | Apache 2.0 | KLD 0.1144 plano / 0.0221 dinamico con llama.cpp |
| OpenVINO int8 (CPU) | 1.5B | no disponible | OpenVINO | Apache 2.0 | KLD 0.0076; 30.5 tok/s en CPU |

Todas las alternativas comparadas son variantes de cuantizacion del mismo modelo base LvW-Dictate-1.5B. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit MLX introduce una divergencia KL notable (0.2803 de media, 1.640 en el percentil 99) frente al modelo BF16, con solo un 72.3% de coincidencia en el token top; para tareas sensibles a la precision puede ser preferible la variante 8-bit o GGUF dinamica.
- El modelo solo soporta ingles; no se documenta soporte multilingue.
- No se dispone de informacion sobre la longitud de contexto maxima, lo que limita su uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion inherente a modelos de 1.5B parametros; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales que no se detallan en la model card.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo esta empaquetado exclusivamente para MLX; su uso fuera de Apple Silicon requiere conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Tooling de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset de limpieza de dictado: https://huggingface.co/datasets/Lucasgitguy-co/lvw-dictate-cleanup
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
