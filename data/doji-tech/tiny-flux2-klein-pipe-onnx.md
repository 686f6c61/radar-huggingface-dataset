# doji-tech/tiny-flux2-klein-pipe-onnx

## Resumen

El repositorio `doji-tech/tiny-flux2-klein-pipe-onnx` no es un modelo generativo utilizable, sino un artefacto de prueba: un pipeline FLUX.2 Klein exportado a ONNX con pesos aleatorios. Lo publica doji-tech como parte de la infraestructura de tests de su herramienta `com.doji.diffusers`, y su propia model card lo advierte sin ambiguedad: "Random weights, for tests only. The images it makes are noise". Cualquier desarrollador que lo descargue esperando generar imagenes obtendra ruido.

Tecnicamente, el pipeline se construye a partir de los componentes dummy del test oficial de diffusers 0.43.0 (`tests/pipelines/flux2/test_pipeline_flux2_klein.py`, funcion `get_dummy_components` con semilla `torch.manual_seed(0)`), exportados a ONNX mediante `tools/flux2/flux2_onnx.py`. El tokenizer, sin embargo, si proviene del modelo real `black-forest-labs/FLUX.2-klein-4B`, lo que permite ejercitar la ruta de tokenizacion con vocabulario autentico.

Su relevancia es exclusivamente de ingenieria: sirve como fixture de regresion para validar la exportacion, carga e inferencia ONNX del pipeline Flux2KleinPipeline sin necesidad de descargar los pesos reales de FLUX.2 Klein (varios GB). El tamano del repo es de 0.0 GB, coherente con pesos diminutos. La licencia Apache 2.0 permite reutilizarlo libremente en CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion FLUX.2 Klein (componentes dummy), exportado a ONNX |
| Parametros totales | no disponible (pesos aleatorios de dimension reducida para tests) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el tokenizer procede de FLUX.2-klein-4B) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision del test de diffusers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto reproduce la topologia del pipeline `Flux2KleinPipeline` de diffusers 0.43.0, pero con los tensores generados por `get_dummy_components` bajo `torch.manual_seed(0)`. Se trata, por tanto, de una arquitectura de difusion condicionada por texto con las mismas etapas que el pipeline real (text encoder, transformer de difusion y VAE/decoder), pero con dimensiones reducidas y pesos sin entrenar. La exportacion a ONNX se realiza con el script `tools/flux2/flux2_onnx.py` del repositorio `julienkay/com.doji.diffusers`.

No ha habido entrenamiento alguno: no existen datos de preentrenamiento, tokens procesados, RLHF ni DPO. La unica pieza con procedencia real es el tokenizer, tomado de `black-forest-labs/FLUX.2-klein-4B`, lo que garantiza que la tokenizacion de prompts se comporta como en el modelo de produccion. El pipeline se regenera con `tools/tiny_pipelines/make_tiny_pipelines.py`.

## Capacidades

- Ejecucion del pipeline `Flux2KleinPipeline` en runtime ONNX: valida que la exportacion y la carga de componentes funcionan de extremo a extremo.
- Tokenizacion de prompts con el tokenizer oficial de FLUX.2-klein-4B.
- Generacion de imagenes de ruido: la salida es aleatoria por definicion, sin valor visual.
- Tarea declarada en el Hub: image-to-image.
- Integracion como fixture en suites de test de regresion (pytest) del stack `com.doji.diffusers`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Tests de regresion en CI: ejecutar el pipeline ONNX en cada commit para detectar roturas en la exportacion o en la API de diffusers, sin descargar pesos reales ni requerir GPU de gran memoria.
- Validacion de exportadores ONNX: comprobar que `tools/flux2/flux2_onnx.py` produce grafos cargables y ejecutables antes de aplicarlo a los pesos reales de FLUX.2 Klein.
- Pruebas de integracion de tokenizers: verificar el comportamiento de la tokenizacion con el vocabulario real de FLUX.2-klein-4B dentro de un pipeline ligero.
- Desarrollo de tooling de difusion: iterar sobre wrappers, schedulers o utilidades de pre/postprocesado con un coste de descarga y computo minimo.
- Docencia y demos de arquitectura: ilustrar la estructura de un pipeline texto-a-imagen FLUX.2 sin necesidad de infraestructura pesada.
- Benchmarking de overhead de framework: medir el coste fijo de carga y orquestacion del pipeline aislando el coste de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier metrica de calidad (FID, CLIP score, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada: muy baja, al usar componentes dummy de dimension reducida; no se especifica cifra concreta.
- GPU recomendadas: cualquiera con soporte ONNX Runtime; no requiere A100 ni H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, e incluso podria ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integrado a traves de diffusers y del stack `com.doji.diffusers`.
- Latencia y throughput: no disponibles; al ser un modelo de test no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-flux2-klein-pipe-onnx | no disponible (dummy) | no aplica | Fixture de test ONNX | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | 4B (segun nombre) | no disponible | Generacion de imagenes real | no disponible en la informacion | Hugging Face |
| Componentes dummy de diffusers 0.43.0 | dummy | no aplica | Tests oficiales en PyTorch | Apache 2.0 | Repositorio diffusers |

La comparativa relevante es con el modelo del que deriva: este artefacto solo comparte tokenizer y topologia de pipeline con FLUX.2-klein-4B; no comparte pesos ni comportamiento generativo.

## Limitaciones y advertencias

- Los pesos son aleatorios: la salida es ruido y no debe presentarse como imagen generada.
- No apto para produccion, demos publicas ni evaluacion de calidad.
- No se han publicado sesgos porque no hay entrenamiento; no aplica analisis de sesgo.
- El riesgo de "alucinacion" no aplica en el sentido de LLM, pero si el riesgo de confundir el artefacto con un modelo funcional.
- La licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero su unico uso sensato es testing.
- Depende de la version de diffusers (0.43.0) y del stack `com.doji.diffusers`; cambios de API pueden romper la compatibilidad.
- El tokenizer real de FLUX.2-klein-4B puede imponer sus propias condiciones de uso si se reutiliza fuera del contexto de test.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-flux2-klein-pipe-onnx
- Repositorio del stack de tests: https://github.com/julienkay/com.doji.diffusers
- Modelo de referencia del tokenizer: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Diffusers (test de origen): https://github.com/huggingface/diffusers/blob/main/tests/pipelines/flux2/test_pipeline_flux2_klein.py
