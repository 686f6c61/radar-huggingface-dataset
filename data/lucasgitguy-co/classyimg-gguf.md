# Lucasgitguy-co/ClassyImg-GGUF

## Resumen

ClassyImg-GGUF es la distribucion en formato GGUF del modelo ClassyImg, un adaptador de clasificacion de imagenes zero-shot construido sobre la arquitectura SigLIP y publicado por el desarrollador independiente Lucasgitguy-co. El modelo resuelve el problema de asignar etiquetas arbitrarias a imagenes sin reentrenamiento, apoyandose en la correspondencia texto-imagen que proporciona el codificador SigLIP subyacente. La relevancia de esta variante concreta es que empaqueta los pesos en un contenedor GGUF, un formato habitual en el ecosistema llama.cpp.

Conviene subir la advertencia principal a primera linea: pese a la extension `.gguf`, este repositorio no contiene un modelo ejecutable directamente por llama.cpp ni por mlx-lm. Segun la model card, se trata de un adaptador pequeno que requiere el script `adapter_runtime.py` para aplicarse sobre el modelo base fijado en `adapter.json`. El autor verifica que los tensores son identicos valor por valor al checkpoint original, por lo que los resultados del modelo base aplican sin cambios.

El modelo acumula 33 descargas y ningun "like" en el momento de la consulta, lo que lo situa en una fase muy temprana de adopcion. Su tamano real de parametros reportado en safetensors es de 768, coherente con un adaptador ligero y no con un transformer completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (adaptador sobre modelo base SigLIP para clasificacion zero-shot de imagenes) |
| Parametros totales | 768 (adaptador; el modelo base SigLIP no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo declara formato GGUF; no se detallan niveles concretos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador); variantes MLX y original en repos separados |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP, un codificador de vision-lenguaje que sustituye la perdida contrastiva softmax de CLIP por una perdida sigmoide, lo que permite clasificacion zero-shot mediante comparacion de embeddings de imagen y de texto. ClassyImg no es un SigLIP completo, sino un adaptador entrenado que se aplica sobre un modelo base SigLIP fijado (identificado en `adapter.json`). El repositorio GGUF contiene un unico tensor segun la verificacion del autor, lo que confirma que se trata de un artefacto minimo y no de un checkpoint completo.

Sobre el entrenamiento, la model card remite a la carpeta `training/` del repositorio de GitHub para explicar como se entreno el modelo y como reentrenarlo, y a `calibration/README.md` para el procedimiento de calibracion. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, improcedentes en un modelo de clasificacion de imagenes.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas arbitrarias definidas en texto sin necesidad de reentrenar el clasificador.
- Clasificacion de imagenes supervisada mediante el adaptador entrenado sobre el modelo base SigLIP.
- Correspondencia texto-imagen: aprovecha los embeddings conjuntos de SigLIP para puntuar la similitud entre una imagen y un conjunto de etiquetas candidatas.
- Integracion en pipelines de clasificacion: el tag `image-classification` indica uso como clasificador dentro de flujos de procesamiento de imagenes.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de texto).
- Capacidades multilingues: no disponible; la model card no documenta idiomas.
- Capacidades especiales (thinking mode, vision, audio): vision como entrada para clasificacion; no se documentan otras.

## Casos de uso

- Moderacion de contenido visual: el modelo puede puntuar imagenes contra un conjunto de etiquetas definidas por el operador (por ejemplo, categorias de riesgo) y priorizar la revision humana, gracias a la clasificacion zero-shot que evita reentrenar por cada nueva politica.
- Etiquetado automatico de catalogos de producto: clasificar imagenes de e-commerce en categorias arbitrarias definidas en texto, usando el adaptador para ajustar el comportamiento al dominio concreto.
- Organizacion de bibliotecas de imagenes: asignar etiquetas tematicas a grandes volumenes de fotos sin un esquema fijo previo, aprovechando la flexibilidad de las etiquetas en lenguaje natural.
- Filtrado previo en pipelines de vision: descartar o enrutar imagenes segun criterios textuales antes de pasarlas a modelos mas costosos, reduciendo el coste computacional del pipeline.
- Investigacion en clasificacion zero-shot: servir como punto de partida reproducible (licencia MIT, scripts de entrenamiento y calibracion publicos) para experimentar con adaptadores sobre SigLIP.
- Prototipado rapido de clasificadores: validar un esquema de etiquetas antes de invertir en un modelo supervisado dedicado, dado el bajo coste de iteracion del enfoque zero-shot.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 768 parametros sobre un base SigLIP, el coste adicional de almacenamiento y memoria es minimo frente a un modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, al ser los tensores identicos al checkpoint original, los resultados de la ficha de ClassyImg aplican sin cambios a esta copia GGUF, pero no reproduce cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador de 768 parametros es despreciable y el consumo dominante corresponde al modelo base SigLIP fijado en `adapter.json`.
- GPU recomendadas: no disponible; depende del modelo base SigLIP empleado.
- Cabe en GPU de consumo: previsiblemente si, siempre que el modelo base SigLIP quepa en la GPU, pero no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente segun la model card; se requiere `adapter_runtime.py` junto con el modelo base. No se documentan opciones como vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassyImg-GGUF | 768 (adaptador) | no disponible | Clasificacion zero-shot de imagenes | MIT | Hugging Face (33 descargas) |
| CLIP (variantes) | no disponible en la informacion | no disponible | Clasificacion zero-shot de imagenes | no disponible | Amplia |
| SigLIP (modelo base) | no disponible en la informacion | no disponible | Vision-lenguaje | no disponible | Amplia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no es ejecutable directamente con llama.cpp ni mlx-lm pese al formato GGUF; requiere `adapter_runtime.py` y el modelo base fijado en `adapter.json`.
- El adaptador no incluye el modelo base SigLIP; el usuario debe obtenerlo por separado, lo que complica el despliegue en comparacion con un checkpoint autonomo.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al derivar de SigLIP, hereda los sesgos del modelo base, pero no hay datos concretos en la informacion disponible.
- Riesgo de alucinacion: en clasificacion zero-shot, el modelo puede asignar etiquetas incorrectas con alta confianza cuando las clases son ambiguas o el dominio difiere del entrenamiento; no se documentan metricas de calibracion.
- Limitaciones de contexto e idioma: no disponibles; las etiquetas en texto dependen de la cobertura linguistica del modelo base SigLIP.
- Licencia MIT, permisiva para uso comercial, siempre que se respete la licencia del modelo base SigLIP subyacente, que no se detalla en la informacion disponible.
- Adopcion muy temprana (33 descargas, 0 likes) y autor independiente: menor garantia de mantenimiento y soporte a largo plazo.
- Las fechas de creacion y actualizacion (diciembre de 2026) deben tratarse con cautela al planificar su uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Variante MLX: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/classyimg
- Script de verificacion de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
