# doji-tech/tiny-stable-diffusion-1-pipe-onnx

## Resumen

`doji-tech/tiny-stable-diffusion-1-pipe-onnx` es un modelo de difusion texto-a-imagen de pesos aleatorios, publicado por el usuario doji-tech. No es un modelo entrenado ni pensado para generar imagenes utiles: la propia model card indica explicitamente que los pesos son aleatorios, que su unico proposito es servir de fixture de test y que las imagenes que produce son ruido. Se trata, por tanto, de un artefacto de ingenieria de software, no de un modelo generativo funcional.

El modelo reproduce la arquitectura de un pipeline Stable Diffusion 1 (UNet, VAE y text encoder condicionados por texto) pero con dimensiones reducidas y pesos inicializados aleatoriamente con semilla fija (`torch.manual_seed(0)`). Los componentes provienen de la funcion `get_dummy_components` del test oficial `tests/pipelines/stable_diffusion/test_stable_diffusion.py` de diffusers 0.43.0, exportados a formato ONNX mediante la libreria optimum.

Su relevancia es acotada pero concreta: sirve como caso de prueba reproducible para las pruebas de regresion del proyecto `tools.doji.diffusers` (repositorio com.doji.diffusers de julienkay), que necesita un pipeline SD1 minimo en ONNX para validar su integracion sin descargar ni ejecutar los pesos reales de Stable Diffusion. Para desarrolladores que trabajen en tooling de diffusers u ONNX, es un ejemplo de pipeline exportado de tamano minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stable Diffusion 1 (UNet + VAE + text encoder) con componentes dummy de diffusers 0.43.0 |
| Parametros totales | no disponible (componentes dummy de test, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el text encoder es un componente dummy de test) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX |
| Idiomas soportados | no disponible (pesos aleatorios, sin capacidades linguisticas reales) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (exportado con optimum) |

## Arquitectura y entrenamiento

El pipeline sigue la topologia clasica de Stable Diffusion 1: un text encoder que proyecta la condicion textual, una UNet que realiza el proceso de denoising iterativo en el espacio latente y un VAE que decodifica los latentes a pixeles. La diferencia con un SD1 real es que todos los submodelos son los componentes dummy definidos en el test oficial de diffusers 0.43.0, con dimensiones reducidas y pesos generados aleatoriamente con semilla fija para garantizar reproducibilidad.

No ha habido entrenamiento: no existe dataset, no hay fase de preentrenamiento ni ajuste fino, y no se aplicaron tecnicas de alineacion como RLHF o DPO. La unica transformacion aplicada es la exportacion de los componentes de PyTorch a ONNX con optimum. La innovacion tecnica, en sentido estricto, es servir de fixture exportado que permite probar rutas de inferencia ONNX de un pipeline SD1 completo sin coste computacional ni de descarga.

## Capacidades

- Generacion de imagenes texto-a-imagen a nivel de interfaz: acepta un prompt y devuelve una imagen, pero el contenido es ruido aleatorio.
- Exportacion ONNX: el pipeline esta en formato ONNX, por lo que puede ejecutarse con runtimes ONNX compatibles.
- Compatibilidad con la API de `diffusers.StableDiffusionPipeline` (etiqueta `diffusers:StableDiffusionPipeline`).
- Etiqueta `endpoints_compatible`, lo que indica que puede desplegarse en los endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues reales.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Pruebas de regresion de tooling diffusers/ONNX: usar el pipeline como fixture para verificar que una integracion (por ejemplo, com.doji.diffusers) carga, ejecuta y decodifica correctamente un SD1 exportado a ONNX sin depender de pesos reales.
- Test de integracion continua (CI): incluirlo en suites de test para validar rutas de carga de pipelines ONNX con un artefacto de tamano minimo y descarga rapida.
- Validacion de exportadores y conversores: comprobar que una herramienta de conversion a ONNX produce grafos compatibles comparando contra este pipeline de referencia.
- Pruebas de humo de endpoints: verificar el despliegue y la respuesta de un endpoint text-to-image con un modelo de pesos aleatorios antes de sustituirlo por uno real.
- Benchmarking de infraestructura: medir latencia de carga y ejecucion de un pipeline ONNX sin que el coste de inferencia del modelo real contamine la medida.
- Desarrollo de interfaces de usuario: prototipar formularios y flujos de generacion de imagenes con un backend barato y determinista antes de conectar el modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de componentes dummy de test, la huella es muy inferior a la de un SD1 real (el repositorio ocupa 0.0 GB).
- GPU recomendadas: no disponible; cualquier GPU con soporte ONNX Runtime deberia bastar, incluida CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano minimo de los componentes dummy, aunque no hay datos publicados de consumo.
- Opciones de despliegue: ONNX Runtime, endpoints de Hugging Face (etiqueta `endpoints_compatible`); no se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-stable-diffusion-1-pipe-onnx | no disponible (dummy) | no disponible | Fixture de test ONNX | apache-2.0 | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M (UNet) | 77 tokens de prompt | Generacion texto-a-imagen real | CreativeML OpenRAIL-M | Hugging Face |
| runwayml/stable-diffusion-v1-5 | ~860 M (UNet) | 77 tokens de prompt | Generacion texto-a-imagen real | CreativeML OpenRAIL-M | Hugging Face |
| hf-internal-testing/tiny-stable-diffusion-pipe | dummy | no disponible | Fixture de test en PyTorch | apache-2.0 | Hugging Face |

La comparativa con SD1.5 es solo estructural: comparten topologia de pipeline, pero este modelo no genera imagenes utiles. Frente a otros fixtures de test de diffusers, la diferencia es el formato de distribucion (ONNX en lugar de PyTorch).

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo genera ruido, no imagenes coherentes con el prompt. No debe usarse en produccion ni en demos de cara al publico.
- No ha sido entrenado, por lo que no tiene capacidades linguisticas, de composicion visual ni de seguimiento de instrucciones.
- No dispone de datos de sesgo, alucinacion o seguridad porque no existe entrenamiento subyacente; cualquier evaluacion de sesgo carece de sentido.
- La licencia apache-2.0 permite uso comercial del artefacto, pero su unico valor practico es como fixture de test; no hay restricciones adicionales documentadas.
- Depende de la version de diffusers 0.43.0 y de optimum para reproducir el export; cambios en esas librerias pueden romper la compatibilidad del grafo ONNX.
- No debe confundirse con un modelo de difusion funcional pese a la etiqueta `stable-diffusion` y al pipeline `text-to-image`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-stable-diffusion-1-pipe-onnx
- Repositorio com.doji.diffusers: https://github.com/julienkay/com.doji.diffusers
- Libreria diffusers: https://github.com/huggingface/diffusers
- Libreria optimum: https://github.com/huggingface/optimum
- Test de referencia de diffusers: https://github.com/huggingface/diffusers/blob/main/tests/pipelines/stable_diffusion/test_stable_diffusion.py
