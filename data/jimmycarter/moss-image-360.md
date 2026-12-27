# jimmycarter/moss-image-360

## Resumen

`jimmycarter/moss-image-360` es un ajuste fino de rango completo (full-rank finetune) de MOSS-Image-Base, el modelo base de generacion de imagen texto-a-imagen de OpenMOSS-Team, especializado en la generacion de panoramas equirectangulares de 360 grados. El modelo toma una descripcion en lenguaje natural y produce una imagen con proporcion 2:1 en resoluciones de 2048x1024 o 4096x2048, lista para su uso en visores de panorama o entornos de realidad virtual.

El punto tecnico diferencial es la continuidad en la costura de enrollado (wrap seam): el finetune incorpora RoPE circular, un solapamiento predicho de 32 px y decodificacion VAE con envoltura, de modo que el borde izquierdo y el derecho del panorama deben coincidir sin discontinuidades. El autor publica metricas de "seam ratio" que cuantifican esa diferencia, mostrando reducciones de hasta un orden de magnitud frente al modelo base en las muestras de la model card.

Se trata de un proyecto en desarrollo activo: el ultimo checkpoint documentado es la epoca 6 (paso 27022), tras unas 216.176 muestras de entrenamiento. El repositorio pesa 61,2 GB y contiene 5.082.308.624 parametros segun los metadatos del Hub, con licencia Apache 2.0 y pipeline `diffusers:MOSS360Pipeline`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen (tipo difusion latente, con RoPE circular y decodificacion VAE con envoltura); el modelo base no especifica arquitectura concreta en la informacion disponible |
| Parametros totales | 5.082.308.624 (metadatos del Hub) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica una ventana de contexto de tokens como tal) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors; no se documentan cuantizaciones GGUF, AWQ ni GPFQ) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |
| Resolucion de salida | 2048x1024 y 4096x2048 (proporcion 2:1 equirectangular) |
| Pasos de denoising (ejemplos) | 50 pasos, CFG 3, shift 5, skip de capa 22 en rama negativa |
| Solapamiento | 32 px predichos |
| Tamano del repo | 61,2 GB |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |

## Arquitectura y entrenamiento

El modelo deriva de MOSS-Image-Base mediante un ajuste fino de rango completo orientado a la geometria equirectangular. Para resolver el principal defecto de los modelos de difusion genericos al generar panoramas —la discontinuidad en la costura de enrollado—, el finetune introduce RoPE circular (rotary position embeddings aplicadas de forma periodica en la dimension horizontal), un solapamiento predicho de 32 px y decodificacion VAE con envoltura (wrapped VAE decoding). El checkpoint documentado corresponde a la epoca 6 (paso 27022), tras aproximadamente 216.176 muestras de entrenamiento; la model card indica que es trabajo en curso y que la resolucion objetivo es 4096x2048.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens (no aplica en sentido estricto en difusion) ni el uso de tecnicas de alineacion como RLHF o DPO. Los ejemplos de la model card emplean prompts en ingles muy descriptivos, con descripcion de primer plano, plano medio y fondo, lo que sugiere que el ajuste se beneficia de prompts detallados y estructurados. No se han documentado innovaciones como muestreo especulativo o atencion lineal en esta informacion.

## Capacidades

- Generacion de imagenes texto-a-imagen en formato equirectangular 2:1, a 2048x1024 y 4096x2048.
- Coherencia de enrollado 360 grados: el borde izquierdo y el derecho coinciden, lo que elimina la costura visible en visores panoramicos.
- Interpretacion de prompts descriptivos largos (los ejemplos de la model card tienen tres parrafos con detalle de primer plano, plano medio y fondo).
- Replicabilidad de muestras: misma semilla, mismo prompt y mismos ajustes de denoising equivalentes a los del modelo base para comparacion.
- Compatibilidad con la libreria `diffusers` mediante el pipeline `MOSS360Pipeline`.
- No se documenta soporte de image-to-image, inpainting, control por profundidad o navegacion condicionada.
- No se documenta soporte de tool calling, razonamiento agente ni capacidades multimodales de entrada.

## Casos de uso

- Fondos de realidad virtual: generar panoramas equirectangulares 4096x2048 que se cargan directamente como skybox en motores como Unity o Unreal, donde una costura visible rompe la inmersion; el modelo esta entrenado para eliminarla.
- Prototipado de escenarios para videojuegos: crear conceptos rapidos de entornos exteriores e interiores a partir de una descripcion textual, sin modelado 3D previo, y usar el panorama como referencia de direccion de arte.
- Visualizacion arquitectonica y de paisajes: generar vistas de 360 grados de entornos naturales o urbanos para presentaciones interactivas en visores web panoramicos.
- Turismo y cultura: producir vistas envolventes de lugares descritos por texto para demos interactivas o experiencias VR de bajo coste de produccion.
- Investigacion en generacion panoramica: servir como baseline reproducible frente a MOSS-Image-Base, comparando seam ratio con la misma semilla y CFG.
- Divulgacion y periodismo inmersivo: ilustrar escenarios descritos en articulos con panoramas navegables, manteniendo coherencia en toda la vuelta.
- Eficiencia de datos de entrenamiento: el checkpoint (epoca 6, 216.176 muestras) puede reutilizarse como punto de partida para otros ajustes finos de la familia MOSS-Image en tareas de imagen gran angular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si incluye metricas cualitativas y cuantitativas de costura (seam ratio) comparando el modelo base con este finetune, muestras en 4096x2048 de la epoca 6 (paso 27022). Ejemplos de la propia model card:

| Prompt | MOSS-Image-Base (seam ratio) | Este finetune (seam ratio) |
|---|---|---|
| Redwood trail | 2,16 | 0,95 |
| Salt flat sunset | 3,31 | 1,28 |
| Alpine lake jetty | 12,51 | 1,02 |
| Tokyo night street | no disponible | no disponible |

Un seam ratio mas bajo indica menor diferencia en la costura de enrollado. La model card define la metrica en una seccion propia, pero no explica el calculo en detalle en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5,08 mil millones de parametros y generacion a 4096x2048, el requisito de memoria es considerable; las cifras concretas no se han publicado.
- GPU recomendadas: no disponibles. Por tamano de modelo (5 B) y resolucion objetivo, las comparaciones razonables serian GPU de datacenter como A100/H100 para 4096x2048 y consumer de gama alta como la RTX 4090 para 2048x1024, pero esto es una estimacion no confirmada por la documentacion.
- Capacidad en consumer GPU: no disponible en la informacion publicada.
- Opciones de despliegue: pipeline `diffusers` `MOSS360Pipeline` (integracion oficial en libreria diffusers); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de comparacion con alternativas de generacion panoramica equirectangular.

En terminos de la familia indicada por la model card, la comparativa directa es con MOSS-Image-Base, que aparece en la web del modelo. La tabla de seam ratio anterior recoge las diferencias documentadas.

## Limitaciones y advertencias

- Es un trabajo en curso: el checkpoint documentado es la epoca 6 (paso 27022), con unas 216.176 muestras de entrenamiento; no hay garantias de estabilidad ni de calidad final.
- No se documentan sesgos conocidos. Dado que el entrenamiento y los prompts de ejemplo estan en ingles, es probable que el rendimiento con prompts en castellano sea inferior; no se ha probado ni publicado.
- Riesgo de alucinacion: como modelo de difusion, puede generar detalles visuales incorrectos respecto al prompt (objetos, geometria, orientacion); no se aportan datos de fidelidad al prompt.
- Los ejemplos de la model card muestran prompts muy largos y estructurados; el rendimiento con prompts cortos o genericos no esta documentado.
- Ala mina de la costura de enrollado no se elimina del todo en todos los casos: la tabla muestra seam ratio de 0,95 a 1,28 en los ejemplos, por lo que existe un residuo medible.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial y modificacion, pero conviene revisar la licencia del modelo base (OpenMOSS-Team/MOSS-Image-Base) y de los datasets empleados, cuya informacion no se detalla.
- No hay documentacion sobre el tratamiento de contenido sensible ni filtros de seguridad.
- El repositorio pesa 61,2 GB, lo que implica requisitos de almacenamiento importantes y descargas lentas.

## Enlaces

- Hugging Face: https://huggingface.co/jimmycarter/moss-image-360
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Referencias arXiv citadas en los tags de la model card: arxiv:2610.23374, arxiv:2104.09864, arxiv:2606.32033, arxiv:2311.13141, arxiv:2612.22573, arxiv:2112.10752, arxiv:2212.09748, arxiv:2210.02747, arxiv:2207.12598, arxiv:1412.6980, arxiv:2602.01105, arxiv:1308.3432. No se dispone en la informacion proporcionada del titulo, autores ni del enlace completo de cada uno; solo el identificador arXiv.
- No se han encontrado repositorios, blogs ni demos adicionales en la informacion disponible.
