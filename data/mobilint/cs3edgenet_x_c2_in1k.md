# mobilint/cs3edgenet_x_c2_in1k

## Resumen

cs3edgenet_x_c2_in1k es un modelo de clasificacion de imagenes de tipo CNN, concretamente una variante de CS3EdgeNet (familia CSPNet/EdgeNet) exportada y empaquetada por mobilint para su runtime ARIES-RB. El checkpoint original procede del repositorio timm (pytorch-image-models) de Hugging Face, donde se publico como `timm/cs3edgenet_x.c2_in1k` y fue entrenado sobre ImageNet-1k. mobilint lo redistribuye en formato MXQv7 (un formato propietario de su toolchain) junto con una evaluacion reproducible de release check.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet con una arquitectura orientada a eficiencia computacional (bloques tipo CSP/EdgeNet con atencion ligera o convoluciones optimizadas para edge). Su relevancia radica en que ofrece una precision top-1 de 0,8241 sobre las 50.000 imagenes de validacion de ImageNet con un artefacto de apenas 51,7 MB, lo que lo hace adecuado para despliegues en dispositivos de borde o aceleradores de bajo consumo. No es un modelo generativo ni multimodal: es un clasificador de vision puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo CSPNet / CS3EdgeNet (familia cspnet, variante EdgeNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto empaquetado en MXQv7; no se detallan precisiones) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de mobilint); checkpoint original en timm/safetensors no incluido en este repo |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CS3EdgeNet, una arquitectura de red convolucional disenada para clasificacion de imagenes con un equilibrio entre precision y coste computacional. La categoria declarada en los metadatos es `cspnet`, lo que indica el uso de bloques Cross Stage Partial (CSP) que dividen los mapas de caracteristicas para reducir redundancia en el calculo y mejorar el flujo de gradiente. La variante `x` corresponde al escalado de mayor capacidad de la familia, y `c2_in1k` indica la configuracion de canales/etapas y el entrenamiento sobre ImageNet-1k.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento) segun la model card. No se dispone de informacion sobre el numero exacto de tokens equivalentes, composicion del dataset mas alla de ImageNet-1k, ni sobre tecnicas de aumento de datos, destilacion o ajuste fino especificas. El artefacto publicado por mobilint ha sido compilado con su toolchain (hash `2ce0bc8a4676`) en modo de inferencia `all` y soporta cuatro modos de ejecucion en el runtime ARIES-RB: `single`, `multi`, `global4` y `global8`, que probablemente corresponden a estrategias de paralelizacion o agrupacion de lotes en el acelerador.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (top-1 de 0,8241 sobre 50.000 muestras de validacion).
- Inferencia optimizada para hardware de borde mediante el runtime ARIES-RB de mobilint.
- Soporte de multiples modos de ejecucion (`single`, `multi`, `global4`, `global8`) para adaptarse a distintos esquemas de paralelizacion o lotes.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo, con 51,7 MB en formato MXQv7, puede desplegarse en aceleradores de bajo consumo para etiquetar imagenes en camaras inteligentes, drones o sensores industriales sin depender de la nube.
- Filtrado y moderacion de contenido visual: en pipelines de subida de imagenes, el clasificador puede asignar categorias ImageNet para detectar contenido no deseado o clasificar automaticamente activos visuales antes de su almacenamiento.
- Organizacion automatica de bibliotecas fotograficas: integrado en un backend, permite etiquetar y agrupar imagenes por categoria (animales, vehiculos, objetos cotidianos) para busqueda y archivado.
- Control de calidad en lineas de produccion: en inspeccion visual industrial, el modelo puede clasificar piezas o defectos en categorias predefinidas si se reentrena o adapta la cabeza de clasificacion a las clases del dominio.
- Clasificacion de productos en comercio electronico: asignacion automatica de categorias a imagenes de catalogo, reduciendo el trabajo manual de etiquetado en inventarios grandes.
- Prototipado rapido de sistemas de vision: al estar empaquetado para ARIES-RB y disponible en timm, sirve como baseline para comparar precision y latencia antes de entrenar modelos especificos del dominio.
- Investigacion en eficiencia de modelos: el artefacto incluye un release check reproducible con hashes de datos y toolchain, lo que facilita la comparacion de resultados entre versiones y la auditoria de experimentos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,8241 | Release check 1.5.1, run `20261205T111608Z-f74be40b` |
| ImageNet-1k (val) | Retencion top-1 | 99,6277 % | Respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 51.742.579 bytes (aproximadamente 49,4 MiB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo esta orientado al runtime ARIES-RB de mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; el formato MXQv7 es propietario de mobilint y no es directamente ejecutable en CUDA estandar sin conversion.
- Opciones de despliegue: runtime ARIES-RB (mobilint); el checkpoint original de timm puede cargarse con la libreria `timm` de PyTorch si se dispone de los pesos originales, pero este repositorio solo publica el artefacto MXQv7.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cs3edgenet_x_c2_in1k (este) | no disponible | no aplica | 0,8241 | Apache-2.0 | Hugging Face (MXQv7) y timm |
| timm/cs3edgenet_x.c2_in1k (upstream) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes CS3EdgeNet / CSPNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas (por ejemplo, EfficientNet, RegNet o ConvNeXt) en la informacion proporcionada; se indica "no disponible" para sus metricas en este contexto.

## Limitaciones y advertencias

- El modelo solo clasifica imagenes en las 1.000 clases de ImageNet; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento o ajuste de la cabeza.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o dominios muy distintos al de entrenamiento (por ejemplo, imagenes medicas o industriales).
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de representacion de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la licencia del codigo de timm y la del checkpoint son independientes y que la publicacion no otorga derechos adicionales; conviene revisar los terminos del dataset ImageNet-1k para uso comercial.
- El formato MXQv7 es propietario de mobilint y requiere su toolchain y runtime ARIES-RB; no es portable a otros frameworks sin conversion.
- No se documentan precisiones de cuantizacion ni requisitos exactos de memoria, lo que dificulta estimar el rendimiento en hardware concreto.
- El modelo no procesa texto ni tiene capacidades generativas, por lo que no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cs3edgenet_x_c2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/cs3edgenet_x.c2_in1k/tree/45b829eeae5bdee0b9223aa1da78ae5277e917e0
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3edgenet_x_c2_in1k
