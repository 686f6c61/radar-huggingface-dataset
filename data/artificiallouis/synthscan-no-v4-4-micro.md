# artificiallouis/SYNTHSCAN-NO-v4.4-Micro

## Resumen

SYNTHSCAN-NO-v4.4-Micro es un modelo de clasificacion de texto publicado por el usuario artificiallouis en Hugging Face, disenado para la deteccion de texto generado por IA en noruego (bokmal y nynorsk). Se trata de un fine-tuning del modelo FacebookAI/xlm-roberta-large, orientado a investigacion y etiquetado como "flagship" dentro de la familia SYNTHSCAN del autor. El repositorio ocupa 0,5 GB y se distribuye con la libreria MLX, lo que sugiere inferencia optimizada para hardware de Apple Silicon.

El modelo resuelve un problema concreto: distinguir texto humano de texto sintetico en dos variantes del noruego, una tarea con poca cobertura en herramientas de deteccion existentes. Su relevancia actual radica en el auge de contenido generado por IA en lenguas de menor recursos y en la necesidad de clasificadores especializados por idioma. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su acceso esta restringido (gated), lo que limita su evaluacion publica inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (fine-tuning de FacebookAI/xlm-roberta-large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Noruego bokmal (nb), noruego nynorsk (nn) |
| Licencia | synthscan-research (acceso restringido, gated) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un transformer encoder-only multilingue de tipo RoBERTa, y lo ajusta para una tarea de clasificacion de texto binaria o multiclase orientada a la deteccion de texto sintetico. La libreria declarada es MLX, el framework de Apple para inferencia en chips Apple Silicon, lo que implica que los pesos estan adaptados o al menos pensados para ejecutarse en ese ecosistema.

El dataset de entrenamiento declarado es HuggingFaceFW/fineweb-2, un corpus multilingue de gran escala. No se dispone de informacion sobre el numero exacto de tokens utilizados, la composicion del conjunto de fine-tuning, la existencia de RLHF o DPO (poco habitual en un clasificador) ni de innovaciones tecnicas adicionales como decodificacion especulativa. El sufijo "v4.4-Micro" y la etiqueta "flagship" sugieren una iteracion dentro de una familia de modelos del mismo autor, pero no hay documentacion publica en la informacion disponible.

## Capacidades

- Clasificacion de texto orientada a la deteccion de contenido generado por IA.
- Soporte de dos variantes del noruego: bokmal (nb) y nynorsk (nn).
- Pipeline declarado: text-classification.
- Compatibilidad con el framework MLX para inferencia en Apple Silicon.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No se documenta soporte multilingue fuera del noruego.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el modelo puede clasificar publicaciones o comentarios para senalar posible texto generado por IA, gracias a su especializacion en nb y nn.
- Verificacion editorial en medios de comunicacion: redacciones noruegas podrian usar el clasificador como filtro previo para revisar articulos o comunicados sospechosos de ser sinteticos.
- Investigacion academica sobre deteccion de IA en lenguas de bajos recursos: el modelo sirve como baseline o punto de partida para estudiar sesgos y robustez en noruego.
- Analisis de foros y redes sociales: integrado en pipelines de scraping, permitiria etiquetar grandes volumenes de texto en noruego para estudios de opinion o deteccion de campanas coordinadas.
- Filtrado de datasets de entrenamiento: antes de usar corpus noruegos para entrenar otros modelos, se podria aplicar este clasificador para eliminar texto sintetico y reducir contaminacion.
- Evaluacion comparativa de generadores: un equipo de investigacion podria medir la "deteccionabilidad" de distintos modelos generativos en noruego usando este clasificador como juez.
- Sistemas de auditoria de contenidos en administracion publica: para revisar documentos o formularios en noruego y marcar aquellos con alta probabilidad de origen sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,5 GB) sugiere un modelo base con pesos en precision reducida o cuantizados, pero no se detalla.
- GPU recomendadas: no disponible. La libreria MLX apunta a chips Apple Silicon (serie M), no a GPU NVIDIA.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 0,5 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: MLX (declarado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.4-Micro | no disponible | no disponible | Deteccion de texto IA en nb/nn | synthscan-research (gated) | Hugging Face, acceso restringido |
| FacebookAI/xlm-roberta-large | no disponible | no disponible | Modelo base multilingue | MIT (segun el modelo original) | Hugging Face, publico |
| Otros clasificadores de deteccion de IA en noruego | no disponible | no disponible | Deteccion de texto IA | no disponible | no disponible |

No se dispone de modelos comparables directamente documentados en la informacion proporcionada. El unico punto de referencia claro es su modelo base, xlm-roberta-large, que no realiza deteccion de IA por si mismo sino que actua como encoder multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles, pero al entrenarse sobre fineweb-2 y estar especializado en noruego, puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos en la deteccion de contenido sintetico.
- Limitaciones de contexto o idioma: solo soporta nb y nn; no hay datos sobre longitud maxima de secuencia.
- Restricciones de licencia: la licencia es "synthscan-research" y el acceso esta restringido (gated), por lo que el uso comercial no esta claro y requiere aceptar condiciones.
- Caveat para produccion: con 0 descargas y 0 likes, el modelo carece de validacion publica; la ausencia de benchmarks publicados impide estimar su fiabilidad real.
- La dependencia de MLX limita su despliegue fuera del ecosistema Apple Silicon salvo que se conviertan los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.4-Micro
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset declarado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
