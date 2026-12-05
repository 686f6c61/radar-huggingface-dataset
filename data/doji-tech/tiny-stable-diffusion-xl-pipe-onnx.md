# doji-tech/tiny-stable-diffusion-xl-pipe-onnx

## Resumen

`doji-tech/tiny-stable-diffusion-xl-pipe-onnx` es un artefacto de pruebas, no un modelo generativo funcional. Se trata de un pipeline Stable Diffusion XL completo exportado a ONNX cuyos pesos son aleatorios (semilla `torch.manual_seed(0)`), extraidos de los componentes dummy del test oficial de diffusers 0.43.0 (`tests/pipelines/stable_diffusion_xl/test_stable_diffusion_xl.py`). El autor lo publica para que las pruebas de regresion de su herramienta `tools.doji.diffusers` dispongan de un pipeline SDXL ONNX ligero y reproducible.

El modelo resuelve un problema de ingenieria concreto: validar la carga, el troceado y la ejecucion de un pipeline SDXL en formato ONNX sin descargar los pesos reales (varios GB) ni depender de GPU. Al ser un pipeline "tiny", su huella es minima y su ejecucion es instantanea, lo que lo hace idoneo para CI. La model card es explicita: "Random weights, for tests only. The images it makes are noise."

Por tanto, no debe evaluarse como un modelo de difusion utilizable en produccion ni en investigacion de calidad de imagen. Su interes es exclusivamente de infraestructura: sirve como fixture de test para validar integraciones de diffusers con ONNX Runtime, no para generar imagenes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + VAE + text encoders), exportada a ONNX |
| Parametros totales | no disponible (pesos dummy "tiny", sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto, sin limite documentado) |
| Tipos de cuantizacion | no disponible (exportacion ONNX estandar con optimum; no se documentan variantes) |
| Idiomas soportados | no disponible (los text encoders dummy no tienen capacidades linguisticas reales) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (via `optimum`) |
| Libreria | diffusers (`StableDiffusionXLPipeline`) |
| Pipeline | text-to-image |
| Tamano del repo | 0.0 GB (aproximado) |
| Descargas / likes | 34 / 0 |

## Arquitectura y entrenamiento

La arquitectura replica la topologia de Stable Diffusion XL: un UNet para el proceso de difusion, un VAE para codificar y decodificar latentes, y dos text encoders (CLIP) para condicionamiento textual, mas los componentes auxiliares del pipeline (scheduler, tokenizers). La diferencia clave es que todos los pesos son aleatorios y de dimensiones reducidas ("tiny"), generados mediante `get_dummy_components` con semilla fija para garantizar reproducibilidad.

No ha habido entrenamiento. Los pesos provienen del conjunto de componentes dummy del test oficial de diffusers 0.43.0 y se han exportado a ONNX con `optimum`. La innovacion tecnica, en sentido estricto, es el propio flujo de exportacion y empaquetado reproducible: el script `tools/tiny_pipelines/make_tiny_pipelines.py` del repositorio `julienkay/com.doji.diffusers` genera el artefacto, y las pruebas de regresion de esa herramienta lo consumen. No hay RLHF, DPO ni dataset de entrenamiento asociado.

## Capacidades

- Carga y ejecucion de un pipeline SDXL en formato ONNX a traves de diffusers y ONNX Runtime.
- Generacion de imagenes de ruido (salida sin valor semantico), util solo para verificar que el pipeline se ejecuta de extremo a extremo.
- Validacion de integraciones: comprobar que una herramienta (en este caso `tools.doji.diffusers`) maneja correctamente componentes SDXL exportados a ONNX.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues reales: los text encoders son dummy.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Pruebas de regresion en CI: ejecutar el pipeline en cada commit para detectar roturas en la carga de componentes ONNX sin descargar pesos reales ni requerir GPU.
- Validacion de exportaciones ONNX: comparar el comportamiento de una nueva version de `optimum` frente a este artefacto de referencia con semilla fija.
- Desarrollo de herramientas de gestion de pipelines: probar el troceado, la carga perezosa y el mapeo de componentes SDXL con un fixture ligero y determinista.
- Test de integracion de ONNX Runtime: verificar providers (CPU, CUDA, CoreML) con un modelo de huella minima antes de pasar a pesos reales.
- Formacion y demos de infraestructura: mostrar como se estructura un pipeline SDXL en ONNX sin incurrir en costes de descarga o computo.
- Reproduccion de bugs: al ser determinista (semilla 0) y pequeno, permite compartir un caso reproducible en issues de diffusers u optimum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios de prueba, cualquier metrica de calidad de imagen (FID, CLIP score) carece de sentido.

## Requisitos de hardware

- VRAM estimada: minima, dado que los componentes son "tiny"; no se publica cifra concreta.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (CI, contenedores ligeros).
- Opciones de despliegue: ONNX Runtime (via diffusers y `optimum`), integrable en pipelines de CI.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, la ejecucion es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| doji-tech/tiny-stable-diffusion-xl-pipe-onnx | SDXL ONNX dummy | no disponible (tiny) | no disponible | Apache 2.0 | Test de pipelines |
| stabilityai/stable-diffusion-xl-base-1.0 | SDXL real | ~3.5B (UNet + encoders) | prompt de texto | CreativeML Open RAIL++-M | Generacion de imagen |
| diffusers dummy components (test suite) | Componentes PyTorch dummy | tiny | no aplica | Apache 2.0 | Test unitario en PyTorch |

La comparativa relevante es con los componentes dummy de diffusers en PyTorch: este artefacto es la version ONNX de esos mismos componentes. Frente a SDXL real, la diferencia es total en calidad y utilidad; solo comparten topologia. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Los pesos son aleatorios: las imagenes generadas son ruido sin ningun valor semantico.
- No debe usarse en produccion, investigacion de calidad de imagen ni demos publicas.
- Los text encoders dummy no comprenden lenguaje; el condicionamiento textual es ficticio.
- No hay datos de sesgo porque no hay entrenamiento; no aplica evaluacion de sesgos.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su unica utilidad legitima es el test.
- El repositorio ocupa 0.0 GB segun la plataforma; verificar el contenido real antes de integrarlo en pipelines automatizados.
- Depende de la version de diffusers (0.43.0) y de `optimum` para la exportacion; cambios de version pueden alterar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-stable-diffusion-xl-pipe-onnx
- Repositorio de la herramienta que lo consume: https://github.com/julienkay/com.doji.diffusers
- Test de origen en diffusers: `tests/pipelines/stable_diffusion_xl/test_stable_diffusion_xl.py` (diffusers 0.43.0)
- Script generador: `tools/tiny_pipelines/make_tiny_pipelines.py` en el repositorio anterior
- Optimum (exportacion ONNX): https://github.com/huggingface/optimum
- Diffusers: https://github.com/huggingface/diffusers
