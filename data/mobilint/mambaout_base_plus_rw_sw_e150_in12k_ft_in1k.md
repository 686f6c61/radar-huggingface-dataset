# mobilint/mambaout_base_plus_rw_sw_e150_in12k_ft_in1k

## Resumen

`mambaout_base_plus_rw_sw_e150_in12k_ft_in1k` es un modelo de clasificacion de imagenes publicado por mobilint, derivado del checkpoint original de `timm` (pytorch-image-models) y empaquetado en formato MXQv7 para su despliegue en la plataforma ARIES-RB de mobilint. La arquitectura subyacente es MambaOut, una familia de redes de vision que sustituye los bloques SSM (state space models) por bloques de atencion con convoluciones, disenada para clasificacion de imagenes a escala ImageNet.

El checkpoint ha sido entrenado en dos fases: preentrenamiento en ImageNet-12k y ajuste fino en ImageNet-1k, con 150 epocas de entrenamiento y una variante `rw_sw` (probablemente pesos reescalados y ventana desplazada, aunque la model card no lo detalla). El modelo reporta una precision top-1 de 0,86868 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,95 % respecto al checkpoint original.

Su relevancia radica en que mobilint distribuye el modelo ya compilado y verificado para su runtime ARIES-RB, con modos de ejecucion `single`, `multi`, `global4` y `global8`, lo que facilita el despliegue en hardware de aceleracion propio sin necesidad de recompilar desde PyTorch. La licencia Apache-2.0 del checkpoint y del codigo de timm permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (red de vision basada en bloques de atencion con convolucion, sin SSM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; resolucion de entrada no disponible) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de mobilint) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamano 108.604.647 bytes, ~0,1 GB) |

## Arquitectura y entrenamiento

MambaOut es una familia de modelos de vision propuesta para evaluar si los bloques SSM (como los de Mamba) son realmente necesarios en tareas de clasificacion de imagenes. La conclusion del trabajo original es que, en clasificacion, los bloques de atencion con convolucion superan a los SSM, por lo que MambaOut emplea una arquitectura de tipo transformer con atencion y convoluciones locales en lugar de SSM. La variante `base_plus` corresponde a un tamano intermedio de la familia, aunque la model card no especifica el numero exacto de parametros ni la resolucion de entrada.

El entrenamiento se realizo en dos etapas: preentrenamiento sobre ImageNet-12k durante 150 epocas (`e150_in12k`) y ajuste fino posterior sobre ImageNet-1k (`ft_in1k`). El sufijo `rw_sw` hace referencia a una variante de pesos reescalados y ventana desplazada, segun la nomenclatura habitual de timm, aunque la model card no proporciona detalles adicionales sobre esta configuracion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo discriminativo de vision.

La publicacion de mobilint anade una capa de compilacion y verificacion: el checkpoint se convierte a MXQv7, se ejecuta una comprobacion de release (release 1.5.1, run `20261205T111608Z-09f53c24`, toolchain `2ce0bc8a4676`) y se valida sobre las 50.000 muestras de ImageNet, obteniendo una precision top-1 de 0,86868 y una retencion del 99,949 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en modo `single`, `multi`, `global4` y `global8` sobre el runtime ARIES-RB de mobilint.
- Ejecucion compilada en formato MXQv7, lista para despliegue sin recompilacion desde PyTorch.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un modelo puramente discriminativo de vision.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 categorias de ImageNet con una precision top-1 del 86,87 %, adecuado para sistemas de moderacion de contenido, organizacion de fototecas o filtrado automatico de imagenes en pipelines de datos.
- Despliegue en hardware de aceleracion mobilint: al estar compilado en MXQv7 para ARIES-RB, se puede ejecutar en los aceleradores de mobilint sin necesidad de portar el modelo desde PyTorch, reduciendo el tiempo de integracion en entornos embebidos.
- Clasificacion en el borde (edge): con un tamano de repo de 0,1 GB y un unico fichero de pesos de ~108 MB, el modelo cabe en dispositivos con memoria limitada y permite inferencia local en camaras inteligentes o sistemas de vision industrial.
- Pipeline de etiquetado automatico de datasets: el modelo puede preetiquetar imagenes a escala ImageNet-1k para acelerar la anotacion humana en proyectos de vision por computador.
- Sistema de recuperacion de imagenes por categoria: combinado con un indice de caracteristicas, el modelo puede actuar como clasificador previo para filtrar candidatos antes de una busqueda mas fina.
- Evaluacion comparativa de runtimes: los modos `single`, `multi`, `global4` y `global8` permiten medir el compromiso entre latencia y precision en el runtime ARIES-RB, util para seleccionar la configuracion optima en produccion.
- Deteccion de contenido no deseado en plataformas: la clasificacion en categorias de ImageNet sirve como primera capa de filtrado para imagenes que requieren revision humana.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,86868 |
| ImageNet (val, 50.000 muestras) | Retencion respecto al checkpoint original | 99,949 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en dominios fuera de ImageNet) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el fichero de pesos ocupa 108.604.647 bytes (~0,1 GB) en formato MXQv7, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponibles; el modelo esta compilado para el runtime ARIES-RB de mobilint, no para GPU genericas.
- Compatibilidad con GPU de consumo: no confirmada; el formato MXQv7 es propietario de mobilint y no se distribuye en safetensors ni GGUF.
- Opciones de despliegue: runtime ARIES-RB de mobilint con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mambaout_base_plus_rw_sw_e150_in12k_ft_in1k | no disponible | no disponible | Top-1 ImageNet 0,86868 | Apache-2.0 | MXQv7 (mobilint) |
| timm/mambaout_base_plus_rw.sw_e150_in12k_ft_in1k | no disponible | no disponible | no disponible en la informacion | Apache-2.0 | PyTorch (timm) |
| Otras variantes MambaOut de timm | no disponible | no disponible | no disponible | Apache-2.0 | PyTorch (timm) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como ViT, ConvNeXt o Swin en terminos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto ni responde a instrucciones; su unico uso es la clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre ImageNet, hereda los sesgos de dicho dataset (desequilibrio de clases, sesgos culturales y de representacion).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de la distribucion de ImageNet.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del codigo de timm (Apache-2.0) sigue siendo aplicable y la publicacion no otorga derechos adicionales. No se registraron terminos de dataset en el onboarding, por lo que el uso de los datos de entrenamiento (ImageNet-1k e ImageNet-12k) debe verificarse por separado.
- Formato propietario: los pesos solo se distribuyen en MXQv7 para ARIES-RB; no hay versiones en safetensors, GGUF ni ONNX en este repositorio, lo que limita su portabilidad a otros runtimes.
- Caveat de produccion: la model card no especifica la resolucion de entrada ni el numero de parametros, datos necesarios para dimensionar correctamente el despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion comunitaria ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_base_plus_rw_sw_e150_in12k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mambaout_base_plus_rw.sw_e150_in12k_ft_in1k/tree/512f5e03db8b417c68d5ebc428df4416904aff6a
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_base_plus_rw_sw_e150_in12k_ft_in1k
