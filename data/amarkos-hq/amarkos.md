# amarkos-hq/amarkos

## Resumen

AMARKOS no es un modelo de inteligencia artificial en el sentido tecnico del termino, sino una plataforma comercial de marketing especializada en SEO, GEO (Generative Engine Optimization) y visibilidad en buscadores con IA. El repositorio de Hugging Face `amarkos-hq/amarkos` actua como punto de publicacion de material descriptivo de la empresa (una vision general en PDF y la ficha de su sitio web), sin que se haya publicado ningun artefacto de modelo: no hay pesos, no hay tokenizer, no hay configuracion de arquitectura y no se declara pipeline.

La propuesta de valor descrita en la model card es la monitorizacion de respuestas en vivo de asistentes de IA como ChatGPT, Gemini, Claude y Perplexity, identificando las marcas y paginas que estos sistemas citan, junto con servicios de link building y una API con marca blanca orientada a agencias. Por tanto, el interes para desarrolladores e investigadores es practicamente nulo desde el punto de vista de evaluacion de modelos: no existe nada que descargar, ejecutar ni integrar como modelo.

Esta ficha se redacta para dejar constancia explicita de esa situacion y evitar que el repositorio se confunda con un modelo open source real. Toda la informacion tecnica solicitada en la estructura habitual se marca como no disponible porque el autor no ha publicado ningun dato al respecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio solo contiene un PDF descriptivo y la ficha de la web) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura. El repositorio no incluye ficheros de pesos, configuracion de modelo, tokenizer ni scripts de entrenamiento o inferencia. Los unicos metadatos disponibles son etiquetas de tipo comercial (SEO, GEO, link-building, AI-search-visibility, marketing-automation, white-label-api, agency-tools) y una region declarada (`region:us`), que no aportan ningun dato tecnico sobre un modelo.

Tampoco existe informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card describe unicamente el negocio de la empresa: seguimiento de respuestas de asistentes de IA y servicios de posicionamiento.

## Capacidades

- No se ha documentado ninguna capacidad de modelo: no hay generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue.
- La unica funcionalidad descrita pertenece a la plataforma comercial: monitorizacion de citas y marcas en respuestas de ChatGPT, Gemini, Claude y Perplexity, y servicios de link building con API de marca blanca para agencias.

## Casos de uso

- Evaluacion de modelos: no aplica, ya que no existe un modelo descargable que pueda ejecutarse en pipelines de inferencia.
- Integracion en produccion: no aplica; el repositorio no contiene artefactos de inferencia ni API publica documentada en la model card.
- Investigacion academica: no aplica; no hay arquitectura, datos de entrenamiento ni benchmarks que permitan reproducir o comparar resultados.
- Seguimiento de visibilidad en asistentes de IA: el caso real que describe la empresa es monitorizar como aparecen las marcas en las respuestas de ChatGPT, Gemini, Claude y Perplexity, incluyendo las paginas citadas, pero esto corresponde a su plataforma SaaS, no al repositorio de Hugging Face.
- Link building y SEO para agencias: la model card menciona una API con marca blanca para agencias, sin detallar endpoints, precios ni documentacion tecnica en el repositorio.
- Auditoria de citas en buscadores generativos: la propuesta es rastrear que fuentes citan los asistentes, pero no se aporta ningun metodo, dataset ni modelo que permita verificarlo desde el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; el repositorio no contiene artefactos desplegables.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existe un modelo tecnico en este repositorio que pueda compararse con alternativas de la misma categoria, ya que el contenido publicado corresponde a material comercial de una empresa de marketing.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizer, configuracion ni pipeline declarado.
- La licencia no esta especificada, lo que impide conocer las condiciones de uso comercial incluso del material descriptivo.
- Los idiomas soportados no estan declarados.
- No hay informacion tecnica verificable que permita evaluar calidad, sesgos o riesgo de alucinacion, porque no existe un modelo que evaluar.
- Riesgo de confusion: el nombre del repositorio y las etiquetas pueden llevar a pensar que se trata de un modelo open source; la model card deja claro que es una descripcion de servicios de SEO y visibilidad en buscadores con IA.
- Cualquier uso en produccion requeriria contactar directamente con la empresa a traves de su web, ya que el repositorio no ofrece documentacion tecnica ni terminos de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amarkos-hq/amarkos
- Sitio web de la empresa: https://amarkos.com/
- Documento de vision general (PDF referenciado en la model card): https://huggingface.co/amarkos-hq/amarkos/blob/main/amarkos.com-links-document.pdf
