# mobilint/hrnet_w48_ms_in1k

## Resumen

`mobilint/hrnet_w48_ms_in1k` es una version compilada y empaquetada del modelo de clasificacion de imagenes HRNet-W48 entrenado en ImageNet-1k y distribuido originalmente por el proyecto `timm` (PyTorch Image Models). Lo publica la empresa Mobilint dentro de su libreria `mobilint`, y no es un modelo nuevo en sentido estricto: es un checkpoint de HRNet-W48 recompilado a su formato propietario MXQv7 para ejecutarse sobre su acelerador Aries-RB.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia practica no esta en la arquitectura —HRNet es una red convolucional bien conocida de 2019— sino en que proporciona un artefacto listo para despliegue en hardware de inferencia especifico, con metricas de verificacion publicadas: 79,16 % de top-1 sobre las 50.000 imagenes de validacion de ImageNet.

El repositorio ocupa aproximadamente 0,1 GB y el binario MXQ principal pesa 90.179.254 bytes (unos 86 MiB). No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es un clasificador de vision por computador puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (High-Resolution Network, red convolucional) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el upstream en timm es PyTorch/safetensors |

## Arquitectura y entrenamiento

HRNet (High-Resolution Network) es una red convolucional que mantiene una rama de alta resolucion a lo largo de toda la profundidad de la red, en lugar de reducir resolucion y recuperarla mediante decodificadores. La variante W48 indica un ancho de 48 canales en la rama principal, lo que la convierte en la version mas grande de la familia HRNet. El sufijo `ms_in1k` indica entrenamiento con multi-scale en ImageNet-1k.

El entrenamiento original corresponde al publicado por el proyecto `timm`, con datos de ImageNet-1k. La model card no detalla numero de tokens (no aplica), composicion del dataset, ni si hubo tecnicas de ajuste fino adicionales. La innovacion destacable de esta publicacion concreta no es arquitectonica, sino de despliegue: el checkpoint ha sido compilado al formato MXQv7 de Mobilint mediante su toolchain (hash `2ce0bc8a4676`) y verificado con la release 1.5.1 del pipeline de control de calidad, run `20261205T111608Z-5197ab94`. El campo `retention_percent` de 99,7957 % indica que la version compilada conserva practicamente toda la precision del modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre hardware Aries-RB de Mobilint en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Extraccion de caracteristicas visuales de alta resolucion gracias al diseno de rama paralela de HRNet.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no aplica).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion sobre acelerador Aries-RB: el modelo se carga directamente en formato MXQv7 y se ejecuta con la libreria `mobilint`, sin necesidad de recompilar desde PyTorch.
- Sistemas de control de calidad industrial: clasificacion de defectos o categorias de producto en linea de fabricacion, aprovechando la rama de alta resolucion de HRNet para detectar detalles finos.
- Moderacion de contenido visual: filtrado de categorias de imagen en plataformas, con 79,16 % de top-1 como referencia de precision.
- Etiquetado automatico de catalogos de imagenes: preclasificacion de grandes volumenes de fotos en las 1.000 clases de ImageNet antes de revision humana.
- Investigacion en vision por computador: punto de partida o linea base para comparar experimentos de clasificacion con una arquitectura HRNet-W48 verificada y con metricas reproducibles.
- Sistemas embebidos de bajo consumo: despliegue en dispositivos con acelerador Aries-RB donde no cabe un modelo mayor, dado el tamano de 86 MiB del binario.
- Pipeline de extraccion de caracteristicas: uso de las representaciones intermedias de HRNet como entrada para tareas posteriores de deteccion o segmentacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,7916 (79,16 %) | ImageNet val | 50.000 |
| Retention top-1 accuracy | 99,7957 % | ImageNet val | 50.000 |

Protocolo: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`. Resultados obtenidos con la release check 1.5.1, run `20261205T111608Z-5197ab94`, toolchain `2ce0bc8a4676`.

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El binario MXQv7 pesa unos 86 MiB, por lo que el requisito de memoria es bajo, pero no se especifica cifra exacta.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato MXQv7 es propietario y no se documenta ejecucion en GPU de consumo.
- Opciones de despliegue: libreria `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w48_ms_in1k | no disponible | no aplica | 79,16 % | MIT | Hugging Face (formato MXQv7) |
| timm/hrnet_w48.ms_in1k | no disponible | no aplica | no disponible en la informacion | MIT (checkpoint) / Apache-2.0 (codigo) | Hugging Face (PyTorch) |
| Otras variantes HRNet de timm (w18, w32) | no disponible | no aplica | no disponible en la informacion | MIT / Apache-2.0 | Hugging Face |

La comparativa se limita a la familia HRNet de timm, ya que no se proporcionan datos de modelos alternativos como ResNet, EfficientNet o ConvNeXt. El modelo de Mobilint es funcionalmente equivalente al checkpoint original de timm, con la diferencia del formato de despliegue y la verificacion de metricas publicada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo de proposito general ni un modelo de lenguaje.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza: como todo clasificador, puede asignar una clase incorrecta a imagenes fuera de distribucion.
- Sesgos conocidos: los derivados del dataset ImageNet-1k (desequilibrio de clases, sesgos de representacion), no documentados en la model card.
- Limitaciones de contexto o idioma: no aplica; no procesa texto.
- Restricciones de licencia: el checkpoint declara MIT, pero el codigo timm es Apache-2.0. La model card advierte de que "la licencia upstream sigue siendo aplicable; la publicacion no otorga derechos adicionales". No se registraron terminos de dataset en el onboarding.
- El formato MXQv7 es propietario de Mobilint y requiere la libreria `mobilint` y hardware Aries-RB; no es portable a otros entornos sin recompilacion.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta la planificacion de capacidad en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w48_ms_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/hrnet_w48.ms_in1k/tree/b12d7a3dc26b3d769d6e375c6fab19e1a5f29d7d
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w48_ms_in1k
