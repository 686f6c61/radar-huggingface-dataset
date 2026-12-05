# doji-tech/tiny-stable-diffusion-2-pipe-onnx

## Resumen

`doji-tech/tiny-stable-diffusion-2-pipe-onnx` es un pipeline de difusion texto-a-imagen de pesos aleatorios, no un modelo funcional. Lo publica la organizacion doji-tech y su proposito es servir como fixture de pruebas: genera ruido, no imagenes coherentes. La model card lo indica sin ambiguedad ("Random weights, for tests only. The images it makes are noise").

El repositorio contiene los componentes dummy del test oficial de diffusers 0.43.0 (`tests/pipelines/stable_diffusion_2/test_stable_diffusion.py`), obtenidos con `get_dummy_components` y semilla `torch.manual_seed(0)`, exportados a ONNX mediante optimum. La arquitectura subyacente es la de Stable Diffusion 2 (UNet + VAE + text encoder CLIP), pero con dimensiones reducidas y pesos sin entrenar.

Su relevancia es exclusivamente de ingenieria: los tests de regresion de `tools.doji.diffusers` lo emplean para validar la exportacion y ejecucion del pipeline ONNX sin coste computacional. No debe evaluarse como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stable Diffusion 2 (UNet + VAE + text encoder CLIP) con pesos aleatorios, exportado a ONNX |
| Parametros totales | no disponible (componentes dummy de test, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (pipeline texto-a-imagen, sin contexto de texto definido) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado con optimum desde diffusers) |

## Arquitectura y entrenamiento

El pipeline replica la estructura de Stable Diffusion 2: un UNet para el proceso de denoising, un VAE para codificar y decodificar latentes y un text encoder CLIP para las condiciones de texto. Los componentes son los dummy del test oficial de diffusers 0.43.0, instanciados con `get_dummy_components` y semilla fija `torch.manual_seed(0)`, lo que produce dimensiones reducidas y pesos inicializados aleatoriamente.

No hay entrenamiento. No se aplico RLHF, DPO ni ajuste fino de ningun tipo, y no existe dataset de entrenamiento asociado. La unica transformacion es la exportacion a ONNX con optimum, que permite ejecutar el pipeline en runtimes ONNX. La semilla fija garantiza reproducibilidad binaria de los pesos, condicion necesaria para usarlo como referencia en tests de regresion.

## Capacidades

- Ejecucion del pipeline texto-a-imagen completo en formato ONNX, util para validar la ruta de exportacion y el grafo computacional.
- Generacion de salidas deterministas con semilla fija, apropiadas para tests de regresion.
- No genera imagenes coherentes: la salida es ruido por construccion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Sin capacidades multilingues evaluadas.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Tests de regresion de pipelines ONNX: el modelo permite comprobar que la exportacion con optimum de un pipeline SD2 produce un grafo ejecutable y salidas estables entre versiones de diffusers.
- Validacion de integracion en CI: al ocupar un repositorio de 0.0 GB y requerir computo minimo, se puede ejecutar en cada commit sin penalizar el pipeline de integracion.
- Desarrollo de herramientas de conversion: sirve como caso de prueba controlado para nuevas utilidades de exportacion ONNX antes de aplicarlas a modelos reales.
- Verificacion de compatibilidad de runtimes: permite comprobar que un runtime ONNX (onnxruntime, por ejemplo) carga y ejecuta correctamente los componentes de un pipeline de difusion.
- Pruebas de forma y tipos de tensor: los tests pueden validar dimensiones de entrada y salida del UNet, VAE y text encoder sin depender de pesos descargados.
- Docencia y demostracion de la anatomia de un pipeline SD2: al ser componentes dummy, ilustra la estructura interna del pipeline sin la opacidad de pesos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no es evaluable en tareas generativas porque sus pesos son aleatorios.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de componentes dummy de dimensiones reducidas, la huella deberia ser muy inferior a la de un SD2 completo, pero no se publica cifra.
- GPU recomendadas: no disponible. Cualquier GPU capaz de ejecutar onnxruntime es suficiente en la practica.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de los componentes, aunque no se documenta.
- Opciones de despliegue: onnxruntime y cualquier runtime compatible con ONNX; el pipeline se define con diffusers (`diffusers:StableDiffusionPipeline`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-stable-diffusion-2-pipe-onnx | no disponible (dummy) | no aplica | no evaluable (pesos aleatorios) | Apache 2.0 | Hugging Face |
| stabilityai/stable-diffusion-2 | ~865 M (UNet) | no aplica | generacion de imagenes real | CreativeML Open RAIL++-M | Hugging Face |
| hf-internal-testing/tiny-stable-diffusion-pipe | dummy | no aplica | no evaluable | Apache 2.0 | Hugging Face |

La comparativa relevante es con los fixtures de test de Hugging Face, no con modelos generativos reales: ambos sirven para validar codigo, no para producir imagenes.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier imagen generada es ruido y no debe presentarse como resultado valido.
- No apto para produccion ni para uso comercial como generador de imagenes, pese a la licencia Apache 2.0.
- Sin datos de sesgo, alucinacion o calidad porque no hay entrenamiento que los origine.
- No se documentan idiomas soportados ni comportamiento multilingue.
- El pipeline depende de la version de diffusers (0.43.0) y de optimum usadas en la exportacion; cambios de version pueden alterar la reproducibilidad.
- El repositorio ocupa 0.0 GB y tiene 44 descargas y 0 likes: es un artefacto de test, no un modelo mantenido para uso general.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-stable-diffusion-2-pipe-onnx
- Repositorio de herramientas que lo consume: https://github.com/julienkay/com.doji.diffusers
- Test de referencia de diffusers: https://github.com/huggingface/diffusers/blob/main/tests/pipelines/stable_diffusion_2/test_stable_diffusion.py
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- Documentacion de optimum para exportacion ONNX: https://huggingface.co/docs/optimum
