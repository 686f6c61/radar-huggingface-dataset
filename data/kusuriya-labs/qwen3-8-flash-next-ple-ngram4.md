# kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4

## Resumen

Qwen3.8-Flash-Next-PLE-Ngram4 es un artefacto de cuantizacion de tablas de embeddings posicionales (PLE, *positional language embedding*) publicado por kusuriya-labs para el modelo base Qwen/Qwen3.8-Flash-Next. No es un modelo autonomo: contiene unicamente las tablas PLE cuantizadas en formato `ngram-q` (perfil `ngram4`, codec `lloyd-row-f16`) y debe combinarse con un cuerpo de modelo compatible, como las variantes EXL3-INT8 de 3.05 bpw o 4 bpw del mismo autor.

El artefacto sustituye a `ngram_embedding.safetensors` en el directorio del modelo principal y reduce el peso de las tablas PLE (1 capa x 16 cabezas, 320.001.446 filas x 160 dimensiones en BF16 en el original) mediante cuantizacion de 4 bits con escalas FP16 por fila. Es relevante porque permite reducir el consumo de memoria de un modelo de gran tamano sin tocar los pesos del transformer, a costa de una degradacion medida de la tabla (error L2 relativo medio de 0,0923).

El repositorio tiene un tamano de 26,2 GB y esta marcado para eliminacion despues del 31 de diciembre de 2026, tras su consolidacion en el repositorio `kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8` (revision `ple-ngram4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de tablas PLE para un modelo base Qwen3.8-Flash-Next; no incluye pesos del transformer) |
| Parametros totales | No disponible (el modelo base no declara cifras en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits Lloyd-Max con escalas FP16 por fila (formato `ngram-q`, version 1, perfil `ngram4`, codec `lloyd-row-f16`) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | `table_*.safetensors` + `ngram_manifest.json` (safetensors) |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: cuantiza las tablas PLE del modelo base Qwen/Qwen3.8-Flash-Next (revision original `de4b8e4`). Las tablas originales en BF16 tienen 1 capa x 16 cabezas y suman 320.001.446 filas de 160 dimensiones. La cuantizacion aplica un codec Lloyd-Max de 4 bits con una escala FP16 por fila, lo que reduce el almacenamiento a costa de un error de reconstruccion medido de 0,0923 en L2 relativo (media) y 0,0926 (maximo) sobre la muestra evaluada.

El runtime requerido es shelf (repositorio `kusuriya-labs/shelf`) en la rama main a partir del commit `1dfff507`; se recomienda ademas el commit `1fb31fd9`, que anade la comprobacion fail-closed de las tablas PLE necesarias en tiempo de carga y corrige el orden de recuperacion de filas cuando se procesan varias posiciones de entrada en bloque. La integracion consiste en copiar `ngram_manifest.json` y todos los `table_*.safetensors` al directorio del modelo principal, de modo que shelf use Ngram4 en lugar de `ngram_embedding.safetensors`.

## Capacidades

- No es un modelo generativo autonomo: no puede ejecutarse por si solo y no aporta capacidades propias de generacion, razonamiento o codigo.
- Actua como tabla de embeddings posicionales cuantizada para el modelo base Qwen3.8-Flash-Next, por lo que las capacidades finales dependen del cuerpo del modelo con el que se combine.
- Verificacion de formato automatica en C++ con politica fail-closed (`tools/quantize/ngram_quantize.py verify`).
- Compatible con ejecucion en host para el procesamiento PLE (hasta 384 expertos por capa en host, segun la configuracion de prueba).
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Reduccion de huella de memoria en despliegues del modelo base: sustituir las tablas PLE en BF16 por la version cuantizada a 4 bits para disminuir el espacio en disco y en RAM de las tablas, manteniendo los pesos del transformer en el formato EXL3-INT8 elegido.
- Inferencia en GPU de gama profesional con expertos en host: el autor valida el artefacto con una Radeon R9700 (TP=1) y `--moe-host-experts 384`, un escenario donde el ahorro de memoria de las tablas PLE es relevante.
- Servicio de generacion de texto con requisitos de memoria ajustados: combinado con el cuerpo de 3.05 bpw, permite servir el modelo en un unico acelerador con los expertos descargados a CPU.
- Experimentacion en investigacion sobre cuantizacion de tablas de embeddings: el formato `ngram-q` y el codec `lloyd-row-f16` son documentados y verificables, lo que facilita reproducir y comparar errores de reconstruccion.
- Integracion en pipelines de build de shelf: los scripts de verificacion permiten validar el artefacto antes de desplegarlo en un entorno de produccion.
- Evaluacion comparativa de perfiles de cuantizacion (3.05 bpw frente a 4 bpw) sobre el mismo modelo base, midiendo el impacto en TTFT y throughput con expertos en host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad a gran escala en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor | Condiciones |
|---|---|---|
| Error L2 relativo de reconstruccion | 0,0923 (media), 0,0926 (maximo) | Muestra de verificacion del formato |
| Generacion E2E | 8,07 tok/s (decode) | R9700, TP=1, `--moe-host-experts 384` |
| Tiempo de procesamiento PLE en host (256 posiciones) | 1.222,06 us (main `1fb31fd9`) / 1.050,93 us (PR #53) | Mismo numero de nucleos CPU, mediana de 11 ejecuciones tras 2 de calentamiento |
| TTFT con 128 tokens de entrada | 1.354,27 ms / 1.353,38 ms | R9700, 448 expertos por capa en host |

La generacion de prueba produjo `Paris. The capital of Germany is Berlin. The capital of Italy is Rome.` a continuacion de `The capital of France is`.

## Requisitos de hardware

- VRAM: no disponible de forma especifica para el artefacto; el repositorio ocupa 26,2 GB en disco y debe cargarse junto al cuerpo del modelo.
- GPU recomendadas: el autor valida con una AMD Radeon R9700 en TP=1; no se proporcionan datos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo base es de gran tamano y el artefacto no reduce los pesos del transformer, por lo que no se espera que quepa en GPU de consumo.
- Despliegue: exclusivamente mediante shelf (`build/shelf-compute`), con soporte de expertos MoE en host (`--moe-host-experts`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,07 tok/s en decode y TTFT de aproximadamente 1,35 s para 128 tokens en la configuracion de prueba descrita.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (artefactos de cuantizacion de tablas PLE para Qwen3.8-Flash-Next).

## Limitaciones y advertencias

- El artefacto no es inferible por si solo: requiere un cuerpo de modelo compatible (por ejemplo, `kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw` o `-4bpw`) y el runtime shelf.
- La cuantizacion introduce un error de reconstruccion medido de 0,0923 en L2 relativo; no se ha evaluado su impacto en la calidad final del modelo a gran escala.
- El repositorio esta marcado para eliminacion despues del 31 de diciembre de 2026; las descargas nuevas deben usar la revision `ple-ngram4` del repositorio consolidado.
- Requiere shelf main en el commit `1dfff507` o posterior, y se recomienda `1fb31fd9` por la correccion del orden de recuperacion de filas en procesamiento por lotes.
- La licencia Qwen Community License 1.0 impone obligaciones de atribucion, avisos para uso comercial a partir de cierto umbral y clausulas especificas sobre MaaS y AI Work Assistant; debe revisarse el archivo LICENSE incluido.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- El rendimiento medido (8,07 tok/s) depende de las condiciones de la prueba y no es extrapolable a otras configuraciones de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4
- Repositorio consolidado: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8 (revision `ple-ngram4`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Especificacion del formato de cuantizacion: https://github.com/kusuriya-labs/shelf/blob/main/docs/developer/ngram_quantization.md
- Commit de correccion de carga: https://github.com/kusuriya-labs/shelf/commit/1fb31fd963cc4c71210aa0c9c461679af150be71
- Pull request de optimizacion PLE: https://github.com/kusuriya-labs/shelf/pull/53
- Registro de verificacion: https://github.com/kusuriya-labs/shelf/blob/2e5e9d68b1a985598defb43c95455d059ee8fe09/docs/research/20261125/qwen4exp_hy4_port_audit.md
