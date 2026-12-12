# mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-9B-RP-Uncensored, publicada por el usuario mradermacher en Hugging Face. Se trata de una version "abliterated" y "zero-refusal" del modelo base Qwen3.5 de 9B parametros, orientada especificamente a roleplay, escritura creativa y uso en entornos como SillyTavern. El modelo base fue publicado por el usuario master-is-six, y esta version aplica cuantizacion con imatrix (metodo i1) sobre los pesos originales.

El modelo conserva las capacidades multimodales del Qwen3.5 original (etiqueta vlm y multimodal en la model card), lo que implica soporte de vision ademas de generacion de texto. La ablacion de las capas de rechazo (abliteration) busca eliminar los comportamientos de negativa del modelo, dando lugar a una variante "uncensored" que responde a practicamente cualquier peticion sin filtros de seguridad.

Con 9.197.093.888 parametros totales y un repositorio de 117,7 GB que contiene multiples cuantizaciones (desde IQ1_S de 3,3 GB hasta Q6_K de 7,7 GB), esta ficha resulta relevante para desarrolladores que necesiten desplegar un modelo de roleplay sin restricciones en hardware de consumo, con opciones de cuantizacion que van desde configuraciones muy agresivas hasta otras casi sin perdida apreciable de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_0, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B-RP-Uncensored. Por el nombre y el ecosistema (Qwen3.5) se infiere una arquitectura transformer, pero no se confirma en la model card. El modelo base ha sido sometido a un proceso de "abliteration" (ablacion de direcciones de rechazo en el espacio de activaciones) y se etiqueta como "zero-refusal" y "dual-mode-uncensored", lo que sugiere que se ha entrenado o ajustado para eliminar las respuestas de negativa tanto en modo normal como en modos alternativos.

Esta version concreta es una cuantizacion con imatrix (i1) realizada por mradermacher sobre los pesos del modelo base. El proceso de cuantizacion con imatrix utiliza una matriz de importancia calculada a partir de datos de calibracion para preservar mejor la calidad en cuantizaciones agresivas. La model card indica que el modelo es multimodal (vlm) y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y escritura creativa.
- Modo "uncensored" y "zero-refusal": responde sin filtros de seguridad ni negativas.
- Capacidades multimodales (vision) heredadas del modelo base Qwen3.5, segun la etiqueta vlm de la model card.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con SillyTavern y frontends de roleplay similares.
- Idiomas: ingles y chino (en, zh).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar dialogos multi-turno con personajes consistentes, desplegado via llama.cpp u Ollama en hardware de consumo, gracias a las cuantizaciones de 4-6 GB.
- Escritura creativa sin restricciones: util para generar narrativa ficcional que aborde temas que los modelos alineados rechazan, como violencia en ficcion o contenido adulto, con la advertencia legal correspondiente.
- Integracion en SillyTavern: el modelo esta etiquetado explicitamente para este frontend, por lo que se puede cargar como backend GGUF para sesiones de rol interactivo.
- Prototipado de personajes y agentes conversacionales: permite iterar rapidamente sobre personalidades y estilos sin las limitaciones de los filtros de seguridad, en entornos de desarrollo controlados.
- Analisis de imagenes en conversaciones (si se carga el mmproj): al ser multimodal, puede describir o comentar imagenes dentro de un contexto de roleplay o narrativa.
- Investigacion sobre alineacion y ablacion: util para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en distintas tareas, comparando con el modelo base sin ablacionar.
- Despliegue en hardware modesto: las cuantizaciones IQ2 e IQ3 (3,6-4,8 GB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM o incluso en CPU, para pruebas y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. Las cuantizaciones van de 3,3 GB (IQ1_S) a 7,7 GB (Q6_K); se recomienda anadir 1-2 GB para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones altas (Q5, Q6). Para IQ3/IQ4 basta con 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas para cuantizaciones Q4; las cuantizaciones IQ2/IQ3 caben en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para vision se requiere cargar el fichero mmproj del repositorio estatico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-i1-GGUF (este) | 9,2B | no disponible | apache-2.0 | GGUF | Cuantizacion imatrix, multimodal, uncensored |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B (MoE) | no disponible | no disponible | GGUF | Mayor tamano, requiere mas VRAM |
| Qwen3.5-9B-RP-Uncensored (modelo base) | 9,2B | no disponible | apache-2.0 | safetensors | Pesos originales sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "zero-refusal": no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino. El uso en produccion requiere moderacion externa.
- Riesgo elevado de alucinacion, especialmente en las cuantizaciones mas agresivas (IQ1, IQ2), que degradan la coherencia.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; la model card advierte explicitamente de "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incurrir en responsabilidades legales segun la jurisdiccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- La naturaleza multimodal requiere ficheros mmproj adicionales del repositorio estatico; sin ellos, el modelo funciona solo como texto.
- El modelo base ha sido modificado mediante abliteration, lo que puede degradar capacidades generales (razonamiento, matematicas, codigo) respecto al Qwen3.5 original.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-9B-RP-Uncensored-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
