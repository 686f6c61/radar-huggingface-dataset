# koalaccc/JointEdit3D

## Resumen

JointEdit3D es un modelo de edicion de escenas 3D y video mediante difusion, presentado en ICLR 2027 y desarrollado por Xinnan Zhu y colaboradores. El repositorio `koalaccc/JointEdit3D` contiene unicamente los pesos de la rama SceneAnchor (`VideoControlBranch`), una rama compacta de 70,8 millones de parametros en BF16 que inyecta contexto estructural de la escena original en 8 capas del DiT del backbone congelado `JaceyH919/Gen3R`.

El modelo resuelve la edicion de escenas 3D de forma feed-forward en un espacio latente unificado RGB-geometria: en lugar de reconstruir la escena completa, la rama SceneAnchor condiciona al backbone con la estructura de la escena fuente para que la edicion sea coherente a lo largo de toda la secuencia de video. Es relevante porque propone un enfoque de edicion 3D sin optimizacion por escena (feed-forward), lo que reduce drasticamente el coste computacional frente a metodos de edicion 3D basados en optimizacion por instancia.

El repositorio pesa 0,1 GB y se distribuye bajo licencia MIT. Requiere descargar por separado el backbone Gen3R y el codigo del proyecto para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rama de control (`VideoControlBranch`) sobre backbone DiT de difusion unificado RGB-geometria (Gen3R) |
| Parametros totales | 70,8 M (solo la rama SceneAnchor; el backbone Gen3R se distribuye aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de video/3D, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`control_branch.safetensors`, 141,6 MB) + `config.json` |

## Arquitectura y entrenamiento

JointEdit3D congela el backbone de difusion unificado RGB-geometria `JaceyH919/Gen3R` y entrena una rama compacta SceneAnchor de 70,8 M de parametros. Esta rama inyecta contexto estructural de la escena fuente en 8 capas del DiT (capas 0, 4, 8, 12, 16, 20, 24 y 28) con un ancho interno `control_dim=512`. Los pesos publicados corresponden al paso 10.000 de entrenamiento.

El entrenamiento utiliza el dataset `koalaccc/SceneEdit3D-15K`, orientado a edicion de escenas 3D. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion). La innovacion tecnica destacable es la edicion feed-forward en un espacio latente unificado que combina RGB y geometria, evitando la optimizacion por escena.

## Capacidades

- Edicion de escenas 3D y de video a partir de una instruccion de edicion (`edit_prompt`) y un fotograma editado de referencia.
- Edicion feed-forward en un espacio latente unificado RGB-geometria.
- Inyeccion de contexto estructural de la escena fuente mediante la rama SceneAnchor en 8 capas del DiT.
- Procesamiento de video por fotogramas o carpetas de fotogramas (`--frame_path`).
- Control de la edicion mediante un fotograma editado y su indice (`--edited_frame`, `--edited_frame_index`).
- No es un modelo de lenguaje: no dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Edicion de video con coherencia 3D: dado un video fuente y un fotograma editado, el modelo propaga la edicion a lo largo de la secuencia manteniendo la estructura de la escena gracias a la rama SceneAnchor.
- Anadir o eliminar objetos en una escena: el ejemplo incluido (`bench_add_computer`) muestra como anadir un ordenador a una escena existente indicando el fotograma editado y el prompt de edicion.
- Prototipado de edicion 3D en investigacion: al ser feed-forward, permite experimentar con edicion de escenas 3D sin optimizacion por escena, adecuado para laboratorios con recursos limitados.
- Generacion de variaciones de escenas para sintetizacion de datos: puede producir versiones editadas de escenas para aumentar datasets de entrenamiento de otros modelos 3D.
- Edicion de video para previsualizacion en produccion audiovisual: permite generar borradores editados de secuencias antes de un render final.
- Investigacion en edicion 3D unificada RGB-geometria: sirve como base para experimentos sobre espacios latentes unificados y ramas de control en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del backbone Gen3R (descargado aparte) y de la resolucion y longitud del video.
- La rama SceneAnchor en si es ligera (141,6 MB en BF16, 70,8 M de parametros), por lo que el requisito dominante es el del backbone Gen3R.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el repositorio oficial `github.com/xinnan-zhu/JointEdit3D` (`infer_edit.py`, `demo.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de video/3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JointEdit3D (rama SceneAnchor) | 70,8 M (rama) + backbone Gen3R | no disponible | no disponible | MIT | Hugging Face + GitHub |
| Alternativas de edicion 3D feed-forward | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene solo la rama SceneAnchor; sin el backbone `JaceyH919/Gen3R` y el codigo del proyecto el modelo no es funcional.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de difusion, el riesgo se manifiesta como artefactos visuales o geometricos en la edicion.
- Limitaciones de contexto o idioma: no disponibles; el modelo no procesa texto libre como un LLM, sino prompts de edicion.
- Restricciones de licencia: MIT permite uso comercial, pero el backbone Gen3R puede tener su propia licencia que debe verificarse por separado.
- Los pesos corresponden al paso 10.000 de entrenamiento; no se indica si es el checkpoint final o intermedio.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/koalaccc/JointEdit3D
- Pagina del proyecto: https://xinnan-zhu.github.io/JointEdit3D-Page/
- Paper (arXiv): https://arxiv.org/abs/2606.13345
- Codigo: https://github.com/xinnan-zhu/JointEdit3D
- Dataset: https://huggingface.co/datasets/koalaccc/SceneEdit3D-15K
- Backbone Gen3R: https://huggingface.co/JaceyH919/Gen3R
