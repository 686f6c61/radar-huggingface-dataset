# davolu/modcluster-pitch-planner-v1

## Resumen

modcluster-pitch-planner-v1 es un modelo de lenguaje pequeno (18,0 MB) desarrollado por el usuario davolu y entrenado desde cero para la aplicacion ModCluster Pitch Deck Studio. Su proposito es convertir un brief de negocio pegado o un prompt de una sola frase en un plan de presentacion para inversores de 10 diapositivas, con un ritmo controlado y sin disenos repetidos consecutivos, preservando de forma fiel el nombre de la empresa, las cifras y la peticion de financiacion.

El modelo se distribuye bajo licencia Apache-2.0 y esta disenado para ejecutarse de forma totalmente offline en el navegador, sin llamadas a APIs en la nube ni limites mensuales. Por su tamano (18 MB) y su enfoque vertical, no es un modelo de proposito general, sino un componente especializado de un producto concreto (Pitch Deck Studio).

La informacion publicada es muy limitada: la model card no detalla arquitectura, parametros, contexto, idiomas ni datos de entrenamiento, y el repositorio no contiene pesos en formatos estandar como safetensors o GGUF, sino un unico fichero `.bin` junto con un `tokenizer.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (peso del fichero: 18,0 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | fichero binario propio (`pitch-planner-v1.bin`) y `tokenizer.json`; no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card indica unicamente que el modelo fue "entrenado desde cero" para la generacion de planes de presentaciones para inversores y presentaciones estructuradas. No se especifica si emplea una arquitectura transformer, MoE, SSM o hibrida, ni el numero de capas, dimensiones, cabezas de atencion o vocabulario.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de tokenizacion mas alla de la existencia de un fichero `tokenizer.json` compartido con Pitch Deck Studio.

## Capacidades

- Generacion de planes estructurados de 10 diapositivas para presentaciones a inversores.
- Planificacion narrativa con control de ritmo: evita disenos repetidos de forma consecutiva (0 repeticiones back-to-back segun la model card).
- Preservacion fiel de entidades y datos: nombre exacto de la empresa, cifras y peticion de financiacion.
- Entrada flexible: acepta un brief de negocio pegado o un prompt de una sola frase.
- Ejecucion 100% offline en el navegador (escritorio y movil), sin llamadas a APIs externas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de borradores de pitch deck para startups: el modelo transforma un brief de negocio en un plan de 10 diapositivas con estructura narrativa y ritmo controlado, adecuado para fundadores que necesitan un primer borrador rapido antes de disenar la presentacion final.
- Herramientas de creacion de presentaciones en el navegador: al ejecutarse offline y pesar 18 MB, puede integrarse en aplicaciones web que funcionen sin conexion o con requisitos de privacidad estrictos, sin costes de API.
- Prototipado de narrativas para inversores: permite iterar rapidamente sobre el orden y el enfasis de las diapositivas a partir de un prompt de una frase, util en sesiones de lluvia de ideas con mentores o socios.
- Demos y productos educativos: su licencia Apache-2.0 y su reducido tamano facilitan su inclusion en cursos o talleres sobre emprendimiento y comunicacion financiera.
- Integracion en el SDK de ModCluster: el repositorio `modcluster-sdk` permite a desarrolladores incorporar el planificador en sus propias aplicaciones o flujos internos.
- Generacion de planes para presentaciones internas: aunque esta especializado en pitch decks, el control de ritmo y la preservacion de cifras lo hacen util para presentaciones estructuradas de otro tipo dentro de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de pesos ocupa 18,0 MB, por lo que el modelo cabe holgadamente en memoria RAM de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU dentro del navegador.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: ejecucion en navegador a traves de Pitch Deck Studio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas de la misma categoria (modelos pequenos especializados en planificacion de presentaciones). Los modelos de proposito general de tamano comparable no cubren la tarea especifica de planificacion narrativa de pitch decks con control de ritmo, y no hay datos publicados de rendimiento de este modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modcluster-pitch-planner-v1 | no disponible (18,0 MB) | no disponible | Apache-2.0 | Hugging Face y navegador (Pitch Deck Studio) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta arquitectura, parametros, contexto ni idiomas, lo que dificulta evaluar su robustez y sus limites tecnicos.
- El modelo esta especializado en un dominio muy concreto (planes de pitch deck de 10 diapositivas); no debe esperarse un comportamiento de proposito general.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad; la preservacion fiel de cifras y nombres es una afirmacion del autor no verificada de forma independiente.
- El formato de pesos es propietario (`.bin`) y no se ofrece en safetensors ni GGUF, lo que limita su uso fuera del ecosistema de Pitch Deck Studio.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que no existe evidencia publica de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-pitch-planner-v1
- Aplicacion Pitch Deck Studio: https://modcluster.com/dashboard/pitch-deck-studio
- Sitio de ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
