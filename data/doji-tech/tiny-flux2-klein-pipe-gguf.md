# doji-tech/tiny-flux2-klein-pipe-gguf

## Resumen

`doji-tech/tiny-flux2-klein-pipe-gguf` es un conjunto de ficheros GGUF de pesos aleatorios derivados del pipeline de difusion FLUX.2 Klein, publicados por el desarrollador doji-tech. No se trata de un modelo entrenado ni utilizable para generar imagenes reales: la propia model card indica explicitamente que los pesos son aleatorios y que las imagenes que produce son ruido. Su funcion es servir como fixture de pruebas para la implementacion de soporte GGUF en la libreria `tools.doji.diffusers`.

El repositorio contiene dos artefactos principales: el transformer del pipeline FLUX.2 Klein (con los nombres de tensores de Black Forest Labs, siguiendo el esquema de los GGUF de `unsloth/FLUX.2-klein-4B-GGUF`) y un text encoder Qwen3 de tamano minusculo con los nombres de tensores y metadatos de llama.cpp. Ambos se ofrecen tambien en cuantizacion Q8_0.

Por su naturaleza (pesos aleatorios, parametros totales de 67.424 segun los metadatos de safetensors), este repositorio no compite con modelos de generacion de imagen reales. Su relevancia es exclusivamente de ingenieria: permite validar rutas de carga, mapeo de tensores y compatibilidad de metadatos GGUF sin necesidad de descargar los checkpoints completos de FLUX.2 Klein.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion FLUX.2 Klein (transformer) + text encoder Qwen3 minusculo |
| Parametros totales | 67.424 (pesos aleatorios) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (ficheros `*_q8_0.gguf`); resto sin especificar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio replica la estructura del pipeline FLUX.2 Klein: un transformer de difusion con los nombres de tensores de Black Forest Labs y un text encoder basado en Qwen3 con los nombres de tensores y metadatos que espera llama.cpp. Los ficheros `tiny_flux2_transformer.gguf` y `tiny_qwen3_text_encoder.gguf` contienen pesos inicializados aleatoriamente, sin ningun proceso de entrenamiento, ajuste fino ni alineacion (no hay RLHF ni DPO).

La innovacion tecnica no esta en el modelo sino en el formato: los ficheros se generan con el script `tools/tiny_pipelines/make_tiny_gguf.py` del repositorio `julienkay/com.doji.diffusers` y se emplean en las pruebas GGUF de esa libreria. Esto permite verificar la conversion y carga de pesos con la nomenclatura real de FLUX.2 Klein y de llama.cpp sin requerir los checkpoints originales, que son de mayor tamano.

## Capacidades

- Generacion de imagen: tecnicamente el pipeline produce salidas, pero al ser pesos aleatorios la salida es ruido, no imagenes coherentes.
- Carga y validacion de GGUF: sirve para comprobar el mapeo de tensores del transformer FLUX.2 Klein y del text encoder Qwen3.
- Pruebas de integracion: valida rutas de conversion y metadatos en `tools.doji.diffusers`.
- Compatibilidad de nomenclatura: reproduce los nombres de tensores de Black Forest Labs y de llama.cpp.
- No soporta tool calling, agentes, razonamiento multilingue ni modo thinking: no es un modelo de lenguaje funcional.
- No apto para inferencia real de texto ni de imagen.

## Casos de uso

- Pruebas unitarias de carga GGUF: usar los ficheros como fixture en la suite de tests de `tools.doji.diffusers` para verificar que el cargador acepta los nombres de tensores de FLUX.2 Klein sin descargar el checkpoint completo.
- Validacion de conversion de pesos: comprobar que el script `make_tiny_gguf.py` genera metadatos y tensores conformes al esquema esperado antes de ejecutar conversiones sobre modelos reales.
- Integracion continua: incluir el repositorio en pipelines de CI para detectar regresiones en el parser GGUF con un coste de descarga minimo (repo de 0.0 GB).
- Desarrollo de herramientas de inspeccion GGUF: probar visores o validadores de metadatos contra un fichero con la estructura de FLUX.2 Klein y Qwen3.
- Reproduccion de bugs: disponer de un caso minimo y determinista para aislar fallos de carga o de mapeo de tensores reportados con modelos grandes.
- Formacion y documentacion: ilustrar la estructura interna de un pipeline de difusion GGUF sin necesidad de hardware de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier metrica de calidad (FID, CLIP score, MMLU, HumanEval) carece de sentido.

## Requisitos de hardware

- VRAM estimada: minima; con 67.424 parametros totales el modelo cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con soporte CUDA o ROCm sirve para ejecutar las pruebas.
- GPU consumer: cabe en cualquier RTX, GTX o iGPU moderna.
- Opciones de despliegue: llama.cpp y las herramientas de `tools.doji.diffusers`; no esta pensado para vLLM, TGI ni Ollama como modelo de lenguaje.
- Latencia y throughput: no disponibles; irrelevantes para el proposito del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-flux2-klein-pipe-gguf | 67.424 | no disponible | Fixture de pruebas GGUF | Apache 2.0 | Hugging Face |
| unsloth/FLUX.2-klein-4B-GGUF | ~4B (segun nombre) | no disponible | Generacion de imagen real en GGUF | no disponible | Hugging Face |
| doji-tech/tiny-flux2-klein-pipe-onnx | no disponible | no disponible | Fixture de pruebas ONNX | no disponible | Hugging Face |

La comparativa con modelos de generacion de imagen reales no es aplicable: este repositorio solo comparte esquema de tensores con FLUX.2 Klein, no capacidad generativa.

## Limitaciones y advertencias

- Pesos aleatorios: las imagenes generadas son ruido; no debe usarse para produccion ni para evaluacion de calidad.
- Sin entrenamiento: no hay datos de entrenamiento, RLHF ni ajuste; no existe comportamiento aprendido.
- Sin soporte linguistico: no es un modelo de lenguaje y no procesa texto de forma significativa.
- Licencia Apache 2.0: permite uso comercial del codigo y los ficheros, pero al no haber capacidad funcional el uso comercial practico se limita a pruebas de infraestructura.
- Riesgo de confusion: el nombre puede llevar a error si se interpreta como un modelo FLUX.2 Klein funcional; conviene revisar la model card antes de integrarlo.
- Mantenimiento: repositorio con 0 likes y 229 descargas; su continuidad depende del proyecto `com.doji.diffusers`.
- Sin garantias de compatibilidad futura con versiones nuevas de llama.cpp o de FLUX.2 Klein.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-flux2-klein-pipe-gguf
- Repositorio de herramientas: https://github.com/julienkay/com.doji.diffusers
- Pipeline ONNX de referencia: https://huggingface.co/doji-tech/tiny-flux2-klein-pipe-onnx
- GGUF de referencia de FLUX.2 Klein: https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF
