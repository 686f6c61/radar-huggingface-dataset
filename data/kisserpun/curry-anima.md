# kisserpun/curry-anima

## Resumen

Curry Anima es un fine-tuning completo (FFT, *full fine-tuning*) del modelo base Anima, desarrollado por el usuario kisserpun sobre el modelo original de Circlestone Labs. Se trata de un modelo de difusion orientado a la generacion de imagenes de tematica furry, entrenado sobre un dataset curado de aproximadamente 3500 imagenes procedentes de e621 con filtros estrictos de calidad y contenido.

El modelo se distribuye bajo licencia Apache 2.0 y, segun la model card, solo estan disponibles los pesos personalizados en formato diffusers. No se proporcionan datos sobre arquitectura interna, parametros, resolucion nativa ni proceso de entrenamiento (la seccion de informacion de entrenamiento figura como "TBA").

Su relevancia es limitada y de nicho: se trata de un modelo comunitario con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y sin documentacion tecnica detallada. Resulta util unicamente como referencia para quienes exploren fine-tunings especializados de Anima en el ecosistema diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion; arquitectura base no especificada en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Diffusers (pesos personalizados); no se indica GGUF, safetensors ni otros formatos |

## Arquitectura y entrenamiento

La model card indica que Curry Anima es un FFT (full fine-tuning) del modelo base Anima de Circlestone Labs. No se detalla la arquitectura del modelo base (tipo de backbone, parametros, mecanismo de atencion ni resolucion de entrenamiento), por lo que no es posible describirla con rigor.

El dataset de entrenamiento consta de aproximadamente 3500 imagenes de e621 sujetas a filtros estrictos: se excluyen contenido NSFW, animaciones, figuras humanas o humanoides y obras con texto, y se aplica un filtro de puntuacion superior a 300. No se especifica el numero de pasos de entrenamiento, la tasa de aprendizaje, el hardware utilizado ni si hubo etapas de ajuste adicionales. La seccion "Training info" de la model card figura como "TBA" (pendiente de publicacion).

## Capacidades

- Generacion de imagenes de tematica furry a partir de prompts de texto, segun la finalidad declarada del fine-tuning.
- Especializacion en el dominio del dataset de entrenamiento (imagenes de e621 con filtros de calidad y contenido).
- No se documentan capacidades de edicion de imagen, inpainting, outpainting, control de estilo, tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue ni capacidades de vision o audio.
- No se documenta modo de pensamiento ni ninguna capacidad especial adicional.

## Casos de uso

- Generacion de ilustraciones de personajes furry: el modelo esta entrenado especificamente sobre imagenes de e621 filtradas por calidad, por lo que es adecuado para producir ilustraciones de personajes antropomorficos dentro de ese dominio estetico.
- Prototipado rapido de conceptos visuales: al ser un fine-tuning de Anima en formato diffusers, puede cargarse en pipelines de Python para generar variaciones de un concepto antes de encargar arte final.
- Exploracion de estilos dentro de la comunidad furry: el filtro de puntuacion superior a 300 del dataset sugiere que el modelo ha aprendido rasgos de obras bien valoradas por la comunidad, util para estudiar tendencias esteticas.
- Integracion en flujos de trabajo con diffusers: al distribuirse como pesos personalizados de diffusers, puede incorporarse a scripts de generacion por lotes o a interfaces que ya soporten la libreria.
- Base para fine-tunings posteriores: al ser un FFT completo sobre Anima, puede servir como punto de partida para otros ajustes de dominio dentro del ecosistema de la comunidad.
- Investigacion sobre curacion de datasets: el criterio de filtrado (exclusion de NSFW, animaciones, humanoides y texto, mas umbral de puntuacion) es un ejemplo documentado de pipeline de curacion que puede replicarse en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros ni resolucion del modelo base).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo de difusion en formato diffusers, es probable que requiera una GPU con memoria suficiente para el backbone de Anima, pero no se aportan cifras.
- Opciones de despliegue: diffusers (unico formato declarado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Curry Anima (kisserpun) | No disponible | No aplica | Sin benchmarks publicados | Apache 2.0 | Diffusers |
| Anima (circlestone-labs) | No disponible | No aplica | No disponible | No disponible en la informacion | Modelo base referenciado |
| Otros fine-tunings de Anima | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset procede de e621 con filtros de la comunidad, lo que puede introducir sesgos esteticos y de representacion propios de esa fuente; no se documenta ningun analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de artefactos visuales y de generacion deficiente fuera del dominio de entrenamiento.
- Limitaciones de dominio: el entrenamiento excluye explicitamente contenido NSFW, animaciones, humanoides y texto, por lo que el modelo puede rendir mal en esas categorias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Anima y el dataset de origen (e621) pueden tener condiciones adicionales no detalladas en la model card; conviene verificar la licencia de Anima antes de un uso comercial.
- Documentacion incompleta: la seccion de entrenamiento esta marcada como "TBA", no hay parametros declarados, ni resolucion, ni guia de uso; el modelo tiene cero descargas y cero likes, lo que indica ausencia de validacion por la comunidad.
- Solo pesos diffusers: no hay versiones GGUF ni safetensors independientes, lo que limita su uso en herramientas que no soporten diffusers.

## Enlaces

- Hugging Face: https://huggingface.co/kisserpun/curry-anima
- Modelo base: https://huggingface.co/circlestone-labs/Anima
