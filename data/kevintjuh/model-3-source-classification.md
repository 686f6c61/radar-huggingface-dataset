# Kevintjuh/model-3-source-classification

## Resumen

Model 3 es un conjunto de dos clasificadores de texto implementados con scikit-learn y serializados en formato joblib, publicados por el usuario Kevintjuh en el marco del Onderzoeksnavigator, un proyecto estudiantil de la Hogeschool van Amsterdam (HvA) dentro de Studio Responsible AI. No se trata de un modelo de lenguaje generativo ni de una red neuronal profunda: son pipelines clasicos de procesamiento de lenguaje natural (TF-IDF mas regresion logistica) orientados a una tarea muy concreta de clasificacion documental.

El primero de los artefactos, `content_model.joblib`, predice el tipo de fuente de una pagina web a partir unicamente de su texto, distinguiendo seis clases: documentacion academica, documentacion oficial, blog tecnico, marketing de proveedor, preguntas y respuestas de comunidad y tutorial o curso. El segundo, `signal_model.joblib`, estima cuatro senales de fiabilidad (autor, fecha, bloque de codigo y llamada a la accion comercial) a partir de la URL y el titulo de paginas que no se pudieron descargar.

Su relevancia es acotada y de nicho: sirve como componente de senalizacion dentro de una herramienta de investigacion educativa, no como modelo de proposito general. El repositorio ocupa 0.0 GB, no registra descargas ni interacciones en el momento de la consulta y se distribuye sin una licencia formal mas alla del permiso implicito del proyecto estudiantil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF sobre palabras y pares de palabras con regresion logistica (scikit-learn); un clasificador por senal en el modelo de senales |
| Parametros totales | no disponible (no se publica el numero de coeficientes ni el vocabulario) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del vectorizador TF-IDF, no se documenta) |
| Tipos de cuantizacion | no aplica (modelos clasicos serializados en joblib) |
| Idiomas soportados | ingles unicamente; el servicio rechaza otros idiomas antes de invocar el modelo |
| Licencia | other, con nombre `training-data-without-explicit-licence`; sin licencia mas alla del uso en el proyecto estudiantil |
| Formato de pesos | joblib (`content_model.joblib`, `signal_model.joblib`) |

## Arquitectura y entrenamiento

El modelo de contenido emplea una representacion TF-IDF sobre palabras y bigramas alimentando una regresion logistica con seis clases de salida. Se entreno con paginas del formato WebOrganizer y sus anotaciones tematicas (Wettig et al., 2025), etiquetadas por Llama-3.1-405B y mapeadas a las seis categorias de tipo de fuente, con un maximo de dos paginas por host. La URL no se utiliza como caracteristica en este modelo, lo que evita fuga de informacion por dominio.

El modelo de senales se entreno con aproximadamente 10.000 paginas rastreadas, etiquetadas mediante reglas que leen cada senal del marcado HTML. Consta de una regresion logistica independiente por cada una de las cuatro senales, cada una con un umbral ajustado. La particion de entrenamiento, validacion y prueba se hizo por hosts disjuntos, de modo que ningun dominio aparece en mas de un conjunto. No se documenta el numero de tokens de entrenamiento ni el tamano del vocabulario resultante.

## Capacidades

- Clasificacion del tipo de fuente de una pagina web en seis categorias a partir del texto de la pagina.
- Prediccion de cuatro senales de fiabilidad (autor, fecha, bloque de codigo, llamada a la accion comercial) a partir de URL y titulo.
- Funcionamiento sobre paginas no descargables, ya que el modelo de senales solo necesita metadatos superficiales.
- Salida probabilistica apta para ranking, no solo para veredicto binario.
- Marcado explicito de toda senal como "predicha" por parte del servicio que lo integra.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Senalizacion en fichas de fuentes dentro de herramientas de investigacion academica: el modelo de contenido asigna una de las seis categorias al texto de una pagina para que el investigador pondere su naturaleza (por ejemplo, distinguir marketing de proveedor de documentacion oficial) con una etiqueta orientativa, no vinculante.
- Triaje de resultados de busqueda en un navegador de investigacion: al ordenar candidatos por tipo de fuente, el sistema puede agrupar documentacion oficial y articulos academicos por delante de blogs tecnicos y material promocional.
- Enriquecimiento de catalogos de enlaces: para cada URL recopilada se predicen autor, fecha, presencia de codigo y llamada a la accion comercial, lo que permite filtrar listados y priorizar recursos con senales de calidad.
- Auditoria de paginas caidas o inaccesibles: el modelo de senales funciona solo con URL y titulo, de modo que puede aportar informacion sobre enlaces roto sin necesidad de descargar el contenido.
- Clasificacion previa en pipelines de curacion de contenido: un paso barato en CPU que separa tutoriales y documentacion del ruido comercial antes de aplicar procesos mas costosos.
- Prototipado docente: sirve como ejemplo didactico de pipeline TF-IDF mas regresion logistica con particion por hosts y evaluacion con intervalos bootstrap en un contexto de IA responsable.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia comparativa |
|---|---|---|
| Modelo de contenido, macro-F1 sobre 38 paginas de catalogo de sitios no vistos | 0.830 (intervalo bootstrap del 95 %: 0.577 a 0.961) | 0.709 con reglas sobre metadatos; 0.618 con busqueda por dominio |
| Modelo de senales, capacidad de ranking en el decil superior | entre 1,4 y 5,7 veces mejor que el azar | no disponible |
| Modelo de senales como veredicto si/no | debil segun la model card | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU: los clasificadores TF-IDF mas regresion logistica se ejecutan en CPU sin GPU; el repositorio ocupa 0.0 GB.
- VRAM estimada: no aplica; no requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU convencional es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo no aprovecha aceleracion por GPU.
- Opciones de despliegue: carga directa con joblib dentro de un servicio Python (el proyecto lo empaqueta en una imagen Docker que descarga una revision fijada y verifica el SHA-256 de ambos ficheros).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Model 3 (Kevintjuh) | TF-IDF mas regresion logistica | 6 tipos de fuente y 4 senales | no disponible | other, sin licencia explicita | Hugging Face, 0 descargas |
| Reglas sobre metadatos (referencia interna del autor) | Heuristicas | 6 tipos de fuente | no aplica | no aplica | Referencia citada en la model card |
| Busqueda por dominio (referencia interna del autor) | Lookup de dominios | 6 tipos de fuente | no aplica | no aplica | Referencia citada en la model card |

No se identifican en la informacion disponible otros modelos publicos comparables de clasificacion de tipo de fuente web con estas caracteristicas.

## Limitaciones y advertencias

- El propio autor lo define como una senal orientativa para que un estudiante la pondere, no como un veredicto sobre la calidad de una fuente.
- Solo admite paginas en ingles; el servicio rechaza otros idiomas antes de invocar el modelo.
- No se ha validado contra el juicio de expertos.
- Los tutoriales se predicen con frecuencia como documentacion, y las noticias y otras paginas no TIC reciben igualmente una de las seis clases cuando el modelo no esta inseguro.
- El modelo de senales es debil como veredicto binario; solo resulta util para ordenar candidatos.
- La licencia es `other` con nombre `training-data-without-explicit-licence`: el dataset WebOrganizer no declara licencia y su origen (DCLM) es CC-BY-4.0, por lo que no hay permiso explicito para uso comercial.
- Los ficheros joblib ejecutan codigo al cargarse: el proyecto mitiga el riesgo descargando una revision fijada y verificando el SHA-256 antes de usarlos; cualquier otro consumidor deberia aplicar la misma precaucion.
- No hay descargas ni validacion externa registradas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kevintjuh/model-3-source-classification
- Referencia citada en la model card: Wettig et al., 2025 (WebOrganizer)
- Origen de datos citado: DCLM (CC-BY-4.0)
