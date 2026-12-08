# benANONYMOUS/WAN2.2-TI14B-Uncensored-GGUF

## Resumen
WAN2.2-TI14B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Phr00t/WAN2.2-14B-Rapid-AllInOne, un derivado de la familia Wan 2.2 de generacion de video. El autor, benANONYMOUS, publica esta version sin censura (marcada como not-for-all-audiences) empleando la herramienta de conversion automatica del repositorio ComfyUI-GGUF de city96. El modelo cuenta con 16.394.878.784 parametros reales segun los pesos en safetensors del modelo base, lo que lo situa en la categoria de 14B-16B.

La relevancia de esta ficha es acotada: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin model card tecnica mas alla de una linea que identifica el origen. El repositorio ocupa 175,1 GB, coherente con un conjunto de cuantizaciones GGUF de varios niveles para un modelo de video de gran tamano. No se dispone de informacion sobre arquitectura interna, contexto, datos de entrenamiento ni evaluaciones.

La licencia declarada es Apache 2.0, heredada del modelo base, aunque la etiqueta not-for-all-audiences y la denominacion "Uncensored" implican consideraciones de uso que conviene revisar antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Wan 2.2 de generacion de video) |
| Parametros totales | 16.394.878.784 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 175,1 GB) |

## Arquitectura y entrenamiento
No se dispone de informacion tecnica sobre la arquitectura interna en la documentacion proporcionada. El modelo base Phr00t/WAN2.2-14B-Rapid-AllInOne pertenece a la familia Wan 2.2, orientada a generacion de video, pero la model card de esta cuantizacion no detalla si se trata de un transformer de difusion, un modelo multimodal o una combinacion. Tampoco se indican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La unica informacion sobre el proceso de construccion es que se aplico la herramienta de conversion automatica de ComfyUI-GGUF (rama auto_convert) sobre el checkpoint WAN2.2-14B-Rapid-AllInOne-GGUF-NSFW-v10. No se documentan innovaciones tecnicas adicionales, metodos de decodificacion especulativa ni optimizaciones de atencion.

## Capacidades
- Generacion de video a partir de entradas de texto e imagen, segun la estirpe Wan 2.2 del modelo base (no confirmado en la model card de esta cuantizacion).
- Variante sin censura, orientada a contenido marcado como not-for-all-audiences.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de video en local con ComfyUI: el formato GGUF y la herramienta de conversion empleada (ComfyUI-GGUF) apuntan a un uso directo en flujos de trabajo de ComfyUI, donde el modelo puede cargarse como nodo de difusion para producir clips a partir de prompts.
- Prototipado de pipelines de video generativo: al estar cuantizado, permite experimentar con un modelo de 16B en hardware mas modesto que el checkpoint original en precision completa.
- Investigacion sobre cuantizacion de modelos de video: util para estudiar la perdida de calidad y el comportamiento de distintos niveles GGUF en tareas de generacion temporal.
- Creacion de contenido creativo sin restricciones de filtrado: la variante uncensored puede emplearse en entornos controlados para explorar prompts que los modelos alineados rechazan.
- Evaluacion comparativa de derivados de Wan 2.2: sirve como referencia para medir diferencias entre el modelo base Rapid-AllInOne y sus cuantizaciones.
- Despliegue en estaciones de trabajo con GPU consumer de gran VRAM: el formato GGUF permite ajustar el nivel de cuantizacion al presupuesto de memoria disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; para un modelo de 16B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 9-12 GB y las de 8 bits en torno a 16-18 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en RTX 4090 (24 GB) con cuantizaciones bajas y en A100/H100 para niveles altos.
- Compatibilidad con GPU consumer: probable en tarjetas con 16 GB o mas para cuantizaciones de 4-5 bits, no confirmado.
- Opciones de despliegue: ComfyUI con el nodo GGUF de city96; llama.cpp u Ollama no estan confirmados para modelos de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAN2.2-TI14B-Uncensored-GGUF | 16.394.878.784 | no disponible | GGUF | apache-2.0 | Hugging Face, 0 descargas |
| Phr00t/WAN2.2-14B-Rapid-AllInOne (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones GGUF de Wan 2.2 | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias
- Ausencia total de documentacion tecnica: la model card solo indica el origen y la herramienta de conversion, sin detalles de arquitectura, entrenamiento ni evaluacion.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Contenido sin censura: la etiqueta not-for-all-audiences implica riesgo de generar material inapropiado; requiere moderacion y control de acceso en cualquier despliegue.
- Riesgo de alucinacion y artefactos: no evaluado; las cuantizaciones GGUF de modelos de video pueden degradar la coherencia temporal.
- Idioma limitado al ingles segun la etiqueta declarada.
- Licencia Apache 2.0 heredada, pero conviene verificar que el modelo base y el checkpoint NSFW original permitan redistribucion comercial, ya que la cadena de derivacion no esta documentada.
- Fecha de creacion futura (2026-12-08) en los metadatos, lo que sugiere posible inconsistencia en el registro del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/benANONYMOUS/WAN2.2-TI14B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne
- Herramienta de conversion: https://github.com/city96/ComfyUI-GGUF/tree/auto_convert/tools
