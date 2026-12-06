# cantonese-dev/cantonese-v1-dev

## Resumen

cantonese-v1-dev es un modelo publicado por el colectivo cantonese-dev en Hugging Face, distribuido con licencia Apache 2.0 y pesos en formato safetensors. Su identificador y los pocos datos disponibles en la model card apuntan a un modelo orientado al cantonés (yue), con un conjunto de seis "voces" predefinidas mapeadas a filas concretas de un códec (filas 3000 a 3005), lo que sugiere una arquitectura con componente de generacion o sintesis de voz ademas del modelado de lenguaje.

El repositorio contiene 1.916.676.352 parametros totales en safetensors, es decir, aproximadamente 1,92 mil millones de parametros, con un tamano de repo de 3,8 GB. Se trata, por tanto, de un modelo de escala pequena-media, adecuado para inferencia en hardware de consumo segun cuantizacion. La model card es extremadamente escueta: no detalla arquitectura, datos de entrenamiento, contexto ni benchmarks.

La relevancia de este modelo radica en su especializacion linguistica: el cantonés es una variedad del chino con recursos limitados en comparacion con el mandarin, y los modelos abiertos dedicados son escasos. No obstante, la informacion publica disponible es minima, por lo que muchas de las especificaciones que siguen se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos safetensors suman ~1,92 B de parametros; no se detalla la topologia) |
| Parametros totales | 1.916.676.352 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre y las voces "yue_*" sugieren cantonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo: la model card no especifica si se trata de un transformer denso, un modelo MoE, un modelo hibrido o una arquitectura con decoder de audio. El unico indicio tecnico es la presencia de seis "baked voice rows" mapeadas a filas del codec (3000 a 3005) con etiquetas yue_f1, yue_f2, yue_f3, yue_m1, yue_m2 y yue_m3, lo que sugiere un componente de generacion de voz con voces femeninas (f1-f3) y masculinas (m1-m3) preintegradas en los pesos.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en cantonés: el nombre del modelo y las etiquetas de idioma "yue" sugieren capacidad de modelado de lenguaje en esta variedad, aunque no se documenta formalmente.
- Sintesis o generacion de voz: la model card describe seis voces predefinidas mapeadas a filas de codec, lo que indica un componente de audio con voces femeninas y masculinas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo se infiere cantonés por el nombre.
- Capacidades especiales (modo thinking, vision, audio): la unica capacidad especial documentada es la de voces de audio integradas.

## Casos de uso

- Generacion de texto en cantonés para contenido editorial: el modelo puede emplearse para redactar articulos, resenas o publicaciones en cantonés escrito, una variedad con menos cobertura en modelos generalistas.
- Asistentes conversacionales en cantonés: integrado en un chatbot, permitiria atender a usuarios que prefieren esta variedad linguistica en lugar del mandarin.
- Prototipado de interfaces de voz en cantonés: las seis voces predefinidas (tres femeninas y tres masculinas) permiten generar locuciones con distintas identidades sin entrenamiento adicional.
- Localizacion de contenido para Hong Kong y Macao: el modelo puede servir para adaptar materiales de marketing o documentacion al cantonés.
- Investigacion linguistica: util como base para experimentos de NLP en variedades del chino con pocos recursos, dado su tamano manejable (~1,92 B de parametros).
- Educacion y aprendizaje de idiomas: generacion de ejemplos y ejercicios en cantonés para plataformas de aprendizaje.
- Pruebas de concepto de audio en produccion: el mapeo explicito de voces a filas de codec facilita seleccionar una voz concreta en un pipeline de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,92 B de parametros, en FP16 se requieren aproximadamente 3,8 GB solo para pesos; en cuantizacion de 8 bits, unos 1,9 GB; en 4 bits, alrededor de 1 GB, mas memoria para el contexto y el codec de audio.
- GPU recomendadas: una RTX 3060 de 12 GB o superior es suficiente para FP16; para cuantizaciones de 4 u 8 bits bastan GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, aunque no se ha verificado con pruebas publicadas.
- Opciones de despliegue: no se documentan; por formato safetensors seria compatible con vLLM, TGI o transformers, y con llama.cpp/Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas de la misma categoria. No se conocen modelos abiertos directamente comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cantonese-v1-dev | 1,92 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta validar su calidad antes de usarlo en produccion.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad en tareas de conocimiento factual.
- Sesgos conocidos: no documentados; un modelo especializado en una variedad linguistica puede reflejar sesgos de los datos de entrenamiento, que se desconocen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados; el uso fuera del cantonés no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene verificar las condiciones de los datos de entrenamiento, no publicadas.
- Componente de audio: las voces integradas pueden plantear cuestiones de consentimiento y uso responsable si se emplean para suplantacion; no se documentan salvaguardas.
- Madurez: con 89 descargas y 2 "likes", es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cantonese-dev/cantonese-v1-dev
- DOI de la model card: doi:10.57967/hf/11354
