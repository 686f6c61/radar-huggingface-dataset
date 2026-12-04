# doji-tech/tiny-stable-diffusion-xl-controlnet-pipe

## Resumen

`doji-tech/tiny-stable-diffusion-xl-controlnet-pipe` es un pipeline de difusion de tipo Stable Diffusion XL con ControlNet publicado en Hugging Face por el colectivo doji-tech. No es un modelo generativo entrenado: se trata de un artefacto de prueba con pesos aleatorios construido a partir de los componentes dummy del test oficial de la libreria diffusers 0.43.0 (`tests/pipelines/controlnet/test_controlnet_sdxl.py`, funcion `get_dummy_components`, inicializada con `torch.manual_seed(0)`). El autor lo advierte de forma explicita en la model card: "Random weights, for tests only. Its outputs are noise".

Su relevancia es por tanto instrumental y no funcional. Sirve como fixture de regresion para el repositorio `tools.doji.diffusers` de Julien Kay, que lo utiliza en sus tests automatizados para verificar que el pipeline SDXL + ControlNet de diffusers se carga y ejecuta correctamente sin necesidad de descargar los pesos reales (varios gigabytes). Con 1.976.516 parametros totales y un tamano de repositorio practicamente nulo (0.0 GB), permite validar rutas de codigo en CI con un coste de almacenamiento y computo minimo.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y con la etiqueta `diffusers:StableDiffusionXLControlNetPipeline`, por lo que se instancia con la clase `StableDiffusionXLControlNetPipeline` de la libreria diffusers. No debe confundirse con un checkpoint SDXL funcional: cualquier intento de generar imagenes con el producira ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion Stable Diffusion XL con ControlNet (componentes dummy de diffusers 0.43.0) |
| Parametros totales | 1.976.516 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image, no es un LLM) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | No disponibles (el text encoder dummy no esta entrenado para ningun idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto reproduce la topologia del pipeline `StableDiffusionXLControlNetPipeline` de diffusers: un UNet, un VAE, dos text encoders (CLIP y OpenCLIP en la configuracion SDXL), un scheduler y un modulo ControlNet anidado. Todos los componentes son los dummy generados por el test oficial de diffusers con semilla fija, es decir, tensores de dimensiones reducidas e inicializacion aleatoria, no pesos entrenados. La unica modificacion respecto al dummy original es que las convoluciones de inicializacion cero del ControlNet se rellenan con valores aleatorios (`torch.manual_seed(1)`, desviacion tipica 0.2) en lugar de ceros, de modo que el ControlNet ejerce una influencia no nula sobre la imagen de salida y el test puede detectar si el condicionamiento se aplica.

No existe entrenamiento, ajuste fino, RLHF ni dataset asociado. El script `tools/tiny_pipelines/make_tiny_safetensors.py` del repositorio `julienkay/com.doji.diffusers` es el que materializa estos tensores y los guarda con `save_pretrained`.

## Capacidades

- Carga y ejecucion del pipeline `StableDiffusionXLControlNetPipeline` de diffusers con pesos minimos.
- Verificacion de integracion de ControlNet en el grafo de difusion (el condicionamiento altera la salida).
- Pruebas de regresion en CI para el repositorio `tools.doji.diffusers`.
- Validacion de serializacion y deserializacion en formato safetensors.
- No genera imagenes coherentes: la salida es ruido por diseno.
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Tests de regresion en CI: el repositorio `tools.doji.diffusers` lo emplea para comprobar que sus utilidades cargan y ejecutan un pipeline SDXL + ControlNet sin descargar checkpoints de varios gigabytes, reduciendo el tiempo de build y el ancho de banda.
- Validacion de la API de diffusers: permite verificar que la firma de `StableDiffusionXLControlNetPipeline` y el paso de imagenes de control funcionan tras actualizaciones de la libreria.
- Pruebas de serializacion: sirve para comprobar que `save_pretrained` y `from_pretrained` preservan la estructura de componentes en un entorno controlado.
- Desarrollo de herramientas de inspeccion de modelos: util para probar scripts que enumeran modulos, cuentan parametros o auditan tensores sin coste de almacenamiento.
- Docencia y ejemplos minimos: adecuado para demostrar la anatomia de un pipeline SDXL + ControlNet en un notebook sin requisitos de GPU.
- Pruebas de integracion de servidores de inferencia: permite validar el arranque de un endpoint con diffusers antes de sustituir los pesos por un checkpoint real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que las salidas son ruido, por lo que no procede evaluacion de calidad de imagen (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia con los pesos dummy; el cuello de botella es el grafo del pipeline, no los tensores.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU, dado el reducido numero de parametros.
- Cabe en cualquier GPU consumer y en entornos sin GPU para pruebas de carga.
- Opciones de despliegue: diffusers (`StableDiffusionXLControlNetPipeline`), integrable en pipelines de CI con pytest. No se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles; al ser pesos aleatorios y de dimensiones reducidas, la latencia no es representativa de un SDXL real.

## Comparativa con modelos similares

| Modelo | Parametros | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|
| doji-tech/tiny-stable-diffusion-xl-controlnet-pipe | 1.976.516 | Fixture de test (ruido) | Apache 2.0 | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | ~3.500 millones (UNet + VAE + text encoders) | Generacion text-to-image real | CreativeML Open RAIL++-M | Hugging Face |
| diffusers/stable-diffusion-xl-1.0-inpainting-0.1 | ~3.500 millones | Inpainting con SDXL | CreativeML Open RAIL++-M | Hugging Face |
| stabilityai/controlnet-canny-sdxl-1.0 | ~2.500 millones (ControlNet) | Condicionamiento por bordes Canny | CreativeML Open RAIL++-M | Hugging Face |

La comparativa es asimetrica por diseno: el artefacto de doji-tech no compite en calidad generativa con los checkpoints reales, sino que ocupa el nicho de fixture de test minimo. Frente a los ~3.500 millones de parametros de SDXL base, este pipeline tiene tres ordenes de magnitud menos, lo que explica su idoneidad para CI y su inutilidad para produccion.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier imagen generada es ruido y no tiene valor funcional.
- No ha sido entrenado con datos reales, por lo que no hay sesgos de dataset que reportar, pero tampoco capacidades reales.
- No debe desplegarse en produccion ni presentarse como modelo generativo funcional.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero al no ser un modelo entrenado no aporta valor comercial por si mismo.
- El text encoder dummy no comprende ningun idioma; la generacion de prompts es irrelevante.
- Las convoluciones del ControlNet se inicializan con valores aleatorios en lugar de ceros, lo que altera la salida respecto al dummy original pero no la hace significativa.
- El repositorio tiene 0.0 GB y 15 descargas en el momento de la consulta; no hay garantia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-stable-diffusion-xl-controlnet-pipe
- Repositorio del consumidor (tools.doji.diffusers): https://github.com/julienkay/com.doji.diffusers
- Libreria diffusers: https://github.com/huggingface/diffusers
- Test de referencia en diffusers: `tests/pipelines/controlnet/test_controlnet_sdxl.py` (version 0.43.0)
- Script generador: `tools/tiny_pipelines/make_tiny_safetensors.py` en el repositorio de com.doji.diffusers
