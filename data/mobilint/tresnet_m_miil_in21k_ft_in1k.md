# mobilint/tresnet_m_miil_in21k_ft_in1k

## Resumen

`tresnet_m_miil_in21k_ft_in1k` es una publicacion de Mobilint de un checkpoint de clasificacion de imagenes TResNet-M originalmente entrenado por la libreria `timm` (Hugging Face pytorch-image-models). El modelo se preentreno en ImageNet-21k-P y se ajusto finamente en ImageNet-1k, por lo que sirve como clasificador generico de imagenes de 1000 clases con un rendimiento de referencia de 0,8292 de top-1 en el conjunto de validacion de ImageNet (50 000 muestras).

La relevancia de esta ficha concreta no esta en la arquitectura en si, sino en el formato: Mobilint distribuye el checkpoint compilado en su formato propietario MXQv7 dentro de la carpeta `aries-rb/`, orientado a su toolchain y a sus aceleradores, con modos de ejecucion `single`, `multi`, `global4` y `global8`. El repositorio ocupa 0,0 GB segun la metadata de Hugging Face y el artefacto MXQ pesa 33 915 780 bytes.

Se trata de un modelo de vision puro, sin capacidades de generacion de texto, razonamiento ni tool calling. Su utilidad es la inferencia de clasificacion de imagenes en el ecosistema Mobilint, no el desarrollo de aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TResNet-M (familia TResNet, CNN con atencion espacial; detalles exactos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin idioma asociado) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint original de timm no se incluye en este repo |

## Arquitectura y entrenamiento

TResNet es una familia de redes convolucionales disenada para clasificacion de imagenes de alta resolucion, con mejoras sobre ResNet en eficiencia de parametros y uso de atencion espacial. La variante M corresponde a un tamano medio dentro de la familia. La model card no detalla el numero de capas, canales ni parametros del checkpoint.

El entrenamiento declarado en la model card es preentrenamiento en ImageNet-21k-P seguido de ajuste fino en ImageNet-1k, el esquema habitual de los checkpoints `miil_in21k_ft_in1k` de timm. No se documenta el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas de regularizacion especificas mas alla de las del recetario de timm. El checkpoint se compilo con el toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-a32b1d0c`) y se evaluo en el conjunto de validacion completo de ImageNet.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (el backbone TResNet es reutilizable para tareas downstream, aunque este repo no lo documenta).
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, audio ni video.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el modelo se carga en formato MXQv7 y se ejecuta con el runtime de la compania en los modos `single` o `multi` segun el lote, aprovechando la compilacion especifica para el hardware.
- Filtrado y moderacion de contenido visual: con un top-1 de 0,8292 en ImageNet, puede usarse como primera etapa para descartar categorias no deseadas en pipelines de subida de imagenes.
- Etiquetado automatico de catalogos: clasificacion de productos o fotos de inventario en las 1000 clases de ImageNet como paso previo a un etiquetado manual mas fino.
- Extraccion de embeddings para busqueda visual: el backbone TResNet-M puede generar representaciones que alimenten un indice vectorial para recuperacion por similitud, aunque requiere exportar el modelo a otro formato.
- Benchmarking de hardware: el modelo sirve como carga de referencia para medir latencia y throughput del toolchain de Mobilint en los distintos modos de ejecucion.
- Validacion de pipelines de compilacion: util para verificar que una version del toolchain reproduce el top-1 de 0,8292 declarado en el release check 1.5.1.
- Prototipado de clasificadores con fine-tuning: partiendo del checkpoint original de timm, se puede reentrenar la cabeza para un dominio especifico y recompilar despues con Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8292 | 50 000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-a32b1d0c` |
| ImageNet-1k | Retencion de top-1 | 99,8074 % | Mismo conjunto | Respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ pesa 33,9 MB, lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El formato MXQv7 y los modos `single`, `multi`, `global4`, `global8` apuntan a aceleradores Mobilint (linea Aries), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el repo no incluye pesos en safetensors ni GGUF para ejecucion directa en RTX o similares.
- Opciones de despliegue: runtime de Mobilint con el toolchain asociado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| tresnet_m_miil_in21k_ft_in1k (este) | no disponible | no aplica | 0,8292 | apache-2.0 | MXQv7 |
| timm/tresnet_m.miil_in21k_ft_in1k | no disponible | no aplica | no disponible en esta ficha | apache-2.0 | safetensors (timm) |
| Otras variantes TResNet de timm | no disponible | no aplica | no disponible en esta ficha | apache-2.0 | safetensors (timm) |

La comparativa se limita al checkpoint original de timm del que deriva, ya que no se han proporcionado datos de otros clasificadores de la misma categoria.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni genera respuestas; no debe evaluarse con criterios de LLM.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos de ImageNet-21k-P e ImageNet-1k, con las limitaciones de cobertura de clases y de representacion de personas y culturas habituales en esos datasets.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la clasificacion puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el limite es el conjunto de 1000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 segun la model card; la licencia del codigo de timm es Apache-2.0 y la publicacion no concede derechos adicionales. No se registraron terminos de dataset en el onboarding, lo que conviene revisar antes de uso comercial.
- Dependencia del runtime de Mobilint: el formato MXQv7 no es portable a frameworks estandar; la ejecucion requiere el toolchain de la compania.
- Repositorio sin descargas ni likes en Hugging Face en el momento de la consulta; el soporte de la comunidad es inexistente.
- El campo de tamano del repo indica 0,0 GB pese a existir un artefacto de 33,9 MB; posible inconsistencia de metadata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tresnet_m_miil_in21k_ft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/tresnet_m.miil_in21k_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tresnet_m_miil_in21k_ft_in1k
