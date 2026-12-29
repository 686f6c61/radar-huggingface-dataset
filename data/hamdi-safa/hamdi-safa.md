# hamdi-safa/hamdi-safa

## Resumen

El repositorio `hamdi-safa/hamdi-safa` de Hugging Face no contiene un modelo de aprendizaje automatico: aloja la model card de perfil personal de Safa Hamdi, estudiante de Ingenieria de Software en ESPRIT (Tunez) con interes declarado en Machine Learning, NLP, LLMs, RAG y agentes de IA. El contenido publicado es una presentacion profesional con su formacion, tecnologias que utiliza y proyectos academicos o personales.

El espacio no incluye pesos, configuracion de arquitectura, tokenizador ni pipeline asociado, y no declara licencia ni idiomas. Por tanto, no existe un artefacto desplegable que pueda evaluarse como modelo: cualquier intento de carga mediante `transformers`, `vLLM` o `llama.cpp` fallaria al no haber ficheros de modelo.

Su relevancia es documental y de descubrimiento de talento, no tecnica: sirve como perfil publico del autor y como indice de sus proyectos (HireVision AI, GeoChange-AI y SignBridge), pero no aporta nada para evaluar capacidades de inferencia, contexto o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay safetensors, GGUF ni binarios) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura. El repositorio se limita a una model card de tipo perfil personal con secciones sobre intereses en IA, stack tecnologico (Python, Java, C, PyTorch, Transformers, Sentence Transformers, FastAPI, Spring Boot, Angular, MySQL, Oracle, Docker, Linux) y proyectos. No hay detalles de datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas.

Los proyectos mencionados en la model card son aplicaciones construidas sobre herramientas de terceros, no modelos propios con pesos publicados: HireVision AI (plataforma de reclutamiento y emparejamiento de CV), GeoChange-AI (deteccion de cambios en imagenes de satelite con Deep Learning) y SignBridge (reconocimiento y comunicacion con lengua de signos). Se desconoce si cada uno dispone de repositorio publico con artefactos reutilizables.

## Capacidades

- No hay capacidades de inferencia verificables, porque el repositorio no contiene ningun modelo desplegable.
- No consta soporte de generacion de texto, razonamiento, codigo, matematicas, vision ni audio en forma de artefacto publicable.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- El unico contenido utilizable es la documentacion del perfil y los enlaces a proyectos externos.

## Casos de uso

- Descubrimiento de talento tecnico: recurso para reclutadores o equipos que buscan perfiles junior de ingenieria de software con interes en IA, consultando formacion (ESPRIT), stack y proyectos listados en la model card.
- Indice de proyectos academicos: sirve como punto de entrada para localizar las iniciativas HireVision AI, GeoChange-AI y SignBridge y, si publican codigo, revisar su implementacion.
- Referencia para integracion en el ecosistema Hugging Face: el perfil permite identificar las herramientas con las que el autor trabaja (Transformers, Sentence Transformers, PyTorch) y posibles colaboraciones.
- Documentacion de aprendizaje: la seccion "Currently Learning" (ecosistema Hugging Face, Transformers y LLMs, arquitecturas RAG, fine-tuning, despliegue) puede orientar a otros estudiantes sobre rutas de estudio.
- Ejemplo de higiene de model cards: el repositorio ilustra un caso claro de nombre de espacio que no contiene un modelo, util para entender por que conviene separar perfiles personales de repositorios de artefactos.
- Verificacion en pipelines automatizados: como caso de prueba negativa en scripts que listan modelos de Hugging Face, sirve para validar que el filtrado por presencia de `config.json` o pesos descarta repositorios sin modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni configuracion de inferencia, por lo que no hay requisitos de VRAM, GPU ni CPU.
- No es posible ejecutarlo con vLLM, llama.cpp, Ollama, TGI ni Transformers, dado que no existen ficheros de modelo.
- No hay datos de latencia ni throughput.
- Cualquier consumo de recursos se limita a descargar el README y los metadatos del repositorio (unos pocos kilobytes).

## Comparativa con modelos similares

No disponible. Al no tratarse de un modelo de aprendizaje automatico, no existe categoria comparable de parametros, contexto o rendimiento; los unicos elementos equivalentes serian otras model cards de perfil personal, que tampoco son ejecutables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no puede utilizarse para inferencia ni para evaluar capacidades tecnicas reales.
- Ausencia total de licencia declarada: no hay autorizacion explicita de uso, redistribucion ni uso comercial del contenido publicado.
- No hay informacion de idiomas, arquitectura ni datos de entrenamiento, por lo que no es posible valorar sesgos, alucinacion o limitaciones de contexto.
- El contenido de la model card es una presentacion personal, no una ficha tecnica: contiene afirmaciones sobre proyectos sin resultados medibles ni enlaces a codigo de los propios proyectos.
- El nombre del repositorio (`hamdi-safa/hamdi-safa`) puede aparecer en busquedas etiquetadas como modelos de Hugging Face y generar falsos positivos en inventarios automatizados; conviene filtrarlo.
- Los resultados de busqueda web asociados al termino "Hamdi" corresponden a significados del nombre propio y a canales de musica, sin relacion con el repositorio: no deben emplearse como fuentes de informacion tecnica.
- Antes de considerar cualquier uso, verificaria la existencia de artefactos reales en los repositorios de los proyectos enlazados (GitHub, portfolio) en lugar de este espacio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hamdi-safa/hamdi-safa
- GitHub del autor: https://github.com/safa-hmd
- LinkedIn del autor: https://www.linkedin.com/in/safa-hamdi-09332235a
- Portfolio del autor: https://safa-hmd.github.io/portfolio/
