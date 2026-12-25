# CCmTim/Cobijada_H3_Hybrid_Uncensored_Tela_INT8

## Resumen

Cobijada_H3_Hybrid_Uncensored_Tela_INT8 es una cuantizacion en INT8 de un modelo de generacion de video derivado de la familia MiniMax-H3, publicada por el usuario CCmTim en Hugging Face. El modelo parte de Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI, un checkpoint podado y hibrido orientado a ComfyUI, sobre el que se aplica una cuantizacion de 8 bits con la tecnica convrot y una capa de ajuste "uncensored" y "Tela" (según los tags del repositorio).

El pipeline declarado es image-to-video, con soporte tambien de text-to-video segun las etiquetas. El repositorio ocupa 21,0 GB, lo que es coherente con pesos en precision de 8 bits de un modelo grande de generacion de video. La licencia es la MiniMax-H3 Community License y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo derivado de terceros, sin descargas ni likes en el momento de la consulta, sin datos de benchmarks ni de entrenamiento publicados, y con informacion tecnica muy escasa en la model card. Se documenta tal cual para que desarrolladores e investigadores puedan evaluar su idoneidad antes de invertir tiempo en su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como hibrido y derivado de MiniMax-H3; no se detalla si es transformer, MoE o hibrido con atencion lineal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (cuantizacion convrot); el modelo base esta podado |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (acceso restringido, gated) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 21,0 GB |
| Pipeline | image-to-video (y text-to-video segun tags) |
| Libreria | minimax-h3 |
| Modelo base | Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los tags indican que es un modelo hibrido ("Hybrid") derivado de MiniMax-H3 y podado ("Pruned"), lo que sugiere que se ha reducido el numero de capas o canales respecto al checkpoint original antes de aplicar la cuantizacion INT8. El tag "convrot" hace referencia a la tecnica de cuantizacion empleada, pero no se documenta en la informacion disponible en que consiste exactamente ni que precision efectiva mantiene.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning especifico. El sufijo "Uncensored" y el termino "Tela" en el nombre sugieren ajustes de fine-tuning orientados a eliminar filtros de contenido y a un estilo o dominio concreto, pero no se aporta ninguna descripcion tecnica de esos ajustes. No se documentan innovaciones como decodificacion especulativa, atencion lineal o mecanismos de thinking.

## Capacidades

- Generacion de video a partir de imagen (image-to-video), segun el pipeline declarado.
- Generacion de video a partir de texto (text-to-video), segun los tags del repositorio.
- Ajuste "uncensored" orientado a reducir restricciones de contenido, segun el nombre del modelo (sin documentacion tecnica que lo respalde).
- Integracion con ComfyUI, heredada del modelo base (Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible.

## Casos de uso

- Generacion de clips cortos a partir de una imagen fija en flujos de ComfyUI: el modelo esta pensado para cargarse como nodo en ComfyUI, por lo que encaja en pipelines de produccion de video donde se parte de una imagen de referencia y se anima con un prompt.
- Prototipado rapido de storyboards: para equipos que necesitan previsualizar escenas antes de rodar o renderizar en 3D, el pipeline image-to-video permite convertir un fotograma clave en un plano animado sin salir del entorno de ComfyUI.
- Creacion de contenido para redes sociales: clips verticales u horizontales generados a partir de una imagen base, aprovechando la cuantizacion INT8 para reducir el consumo de VRAM frente al checkpoint original.
- Experimentacion en investigacion sobre cuantizacion de modelos de video: al ser una variante INT8 de un modelo podado, sirve para estudiar el impacto de la cuantizacion convrot en la calidad de generacion de video.
- Evaluacion de ajustes "uncensored" en modelos de video: util para investigadores que comparan el comportamiento de checkpoints con y sin filtros de contenido, siempre respetando la licencia comunitaria.
- Despliegue en entornos con VRAM limitada: la cuantizacion INT8 y el podado reducen el peso del modelo a 21,0 GB en repositorio, lo que facilita su carga en GPUs de gama alta de consumo o profesional con menos memoria que el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un repositorio de 21,0 GB en INT8 requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y buffers de video; en la practica se recomienda una GPU con 24 GB o mas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, encajan GPUs profesionales como A100 (40/80 GB) o H100, y GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) si el overhead de inferencia lo permite.
- Cabe en consumer GPU: probablemente en RTX 3090/4090 (24 GB) con cuantizacion INT8, aunque no hay confirmacion oficial ni datos de latencia.
- Opciones de despliegue: ComfyUI (heredado del modelo base); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no son herramientas orientadas a generacion de video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CCmTim/Cobijada_H3_Hybrid_Uncensored_Tela_INT8 | No disponible | No disponible | minimax-h3-community-license | Gated, 0 descargas |
| Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI (modelo base) | No disponible | No disponible | No disponible en la informacion | Publico en Hugging Face |
| MiniMax-H3 (modelo original de la familia) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria. La unica comparacion posible es con su modelo base, del que este checkpoint deriva mediante cuantizacion INT8 y ajustes de fine-tuning.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El ajuste "uncensored" puede incrementar el riesgo de generar contenido inapropiado o no seguro para entornos de produccion.
- Riesgo de alucinacion: no evaluado; en generacion de video se traduce en artefactos visuales, incoherencias temporales o contenido no solicitado.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la MiniMax-H3 Community License impone condiciones especificas para uso comercial; es obligatorio revisar el texto completo antes de desplegar el modelo en produccion. El acceso esta restringido (gated), por lo que hay que aceptar las condiciones en Hugging Face.
- Caveat importante: el repositorio no tiene descargas ni likes, no incluye model card detallada ni benchmarks, y la cuantizacion convrot no esta documentada en la informacion disponible. La calidad de generacion tras el podado y la cuantizacion INT8 es incierta.
- El modelo deriva de un checkpoint de terceros (Winnougan) y no del modelo oficial de MiniMax, por lo que la trazabilidad de los datos de entrenamiento y de los ajustes no esta garantizada.
- No se documenta soporte multilingue ni de tool calling; no debe asumirse ninguna capacidad no listada.

## Enlaces

- Hugging Face: https://huggingface.co/CCmTim/Cobijada_H3_Hybrid_Uncensored_Tela_INT8
- Modelo base: https://huggingface.co/Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI
- Licencia MiniMax-H3 Community License: no disponible como enlace directo en la informacion proporcionada (referenciada en los metadatos del repositorio)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
