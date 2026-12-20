# adegier/Ogonek-150M

## Resumen

Ogonek-150M es un modelo de lenguaje pequeno (150 millones de parametros) desarrollado por el usuario adegier, orientado especificamente al polaco administrativo: anuncios de licitacion publica, convocatorias de subvenciones para organizaciones no gubernamentales y documentos de administraciones locales. El modelo se entrena desde cero sobre textos publicos polacos de caracter administrativo y utiliza un tokenizador propio disenado para el polaco, lo que resulta relevante porque los tokenizadores genericos multilingues suelen fragmentar en exceso las palabras polacas con diacriticos (ą, ę, ł, ż, etc.).

El proyecto se encuentra en estado de construccion: segun la model card, la version de prueba esta entrenada y supera las pruebas internas, pero los pesos no se han publicado todavia. La publicacion de pesos, la tarjeta de modelo con resultados y las versiones GGUF estan planificadas para enero de 2027. El objetivo declarado es extraer datos estructurados de anuncios de licitacion (organismo contratante, objeto del contrato, valor, plazos, garantia) y responder "NIE WIEM" (no lo se) cuando la informacion no aparece en el documento, en lugar de inventarla.

La relevancia actual del proyecto radica en su enfoque: un modelo de 150M especializado en un dominio concreto y ejecutable localmente, sin enviar documentos a servicios externos, con licencia Apache-2.0 y entrenado unicamente con documentos publicos sin datos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer pequeno entrenado desde cero; detalles no publicados) |
| Parametros totales | 150M (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se planifican versiones GGUF para enero de 2027) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos aun no publicados; GGUF planificado) |

## Arquitectura y entrenamiento

La model card indica que Ogonek-150M se entrena desde cero sobre textos publicos polacos de caracter administrativo, con un tokenizador polaco propio. No se especifican la arquitectura exacta (familia transformer, numero de capas, dimensiones, atencion), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detalla si el tokenizador emplea BPE, Unigram u otro algoritmo.

El proyecto contempla ademas un modelo mayor basado en Slayer 1B (de SlayerLab), ajustado para la extraccion de datos de anuncios de licitacion con capacidad de responder "NIE WIEM" ante informacion ausente. Este segundo modelo tampoco tiene pesos publicados. Las reglas declaradas del proyecto son: uso exclusivo de documentos publicos sin datos personales, licencia Apache-2.0 y publicacion de resultados de pruebas junto con el codigo para reproducirlas.

## Capacidades

- Extraccion de datos de anuncios de licitacion: organismo contratante, objeto del contrato, valor, plazos y garantia (wadium).
- Gestion de la incertidumbre: respuesta explicita "NIE WIEM" cuando la informacion solicitada no esta en el documento, en lugar de generar contenido inventado.
- Procesamiento de texto en polaco administrativo (anuncios de licitacion, convocatorias de subvenciones, documentos municipales).
- Ejecucion local: el diseno busca funcionar sin enviar documentos a servicios externos.
- Capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles o no declaradas en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de anuncios de licitacion: el modelo procesa el texto de un anuncio y devuelve campos como organismo contratante, objeto, valor y plazos; su tamano de 150M permite ejecutarlo en local sobre lotes de documentos sin coste de API.
- Clasificacion y filtrado de convocatorias de subvenciones para ONG: al estar entrenado sobre este tipo de textos, puede identificar convocatorias relevantes y resumir requisitos, con la ventaja de que el procesamiento ocurre en la propia infraestructura de la organizacion.
- Automatizacion de tareas en administraciones locales: extraccion de metadatos de documentos municipales para alimentar bases de datos internas o registros de contratacion.
- Verificacion con abstenccion: en flujos donde un dato ausente no debe rellenarse por inferencia, la capacidad de responder "NIE WIEM" permite marcar el campo como pendiente de revision humana en lugar de propagar errores.
- Procesamiento conforme a requisitos de privacidad: al ejecutarse localmente y entrenarse solo con documentos publicos sin datos personales, encaja en entornos donde no se permite enviar documentos a servicios en la nube.
- Prototipado y experimentacion con modelos pequenos en polaco: util como base para investigacion sobre tokenizacion polaca y ajuste fino en dominios administrativos, gracias a su licencia Apache-2.0 y a su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de las pruebas se publicaran junto con el codigo de reproduccion en la version prevista para enero de 2027.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 150M de parametros, en cuantizacion de 4 bits el peso ocuparia aproximadamente 75-100 MB, y en FP16 unos 300 MB, aunque estos calculos son estimaciones genericas y no datos publicados por el autor.
- GPU recomendadas: no disponible; por su tamano, el modelo seria ejecutable en CPU y en GPUs de consumo, pero no hay especificaciones oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 150M, aunque no hay confirmacion del autor.
- Opciones de despliegue: se planifican versiones GGUF para ejecucion local; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos polacos; la model card menciona que la comparativa con otros modelos polacos se publicara en enero de 2027. Como referencia del ecosistema, el propio proyecto cita Slayer 1B (SlayerLab) como base de su modelo mayor, pero no se aportan datos comparativos.

## Limitaciones y advertencias

- Pesos no publicados: el modelo no puede utilizarse todavia; la publicacion esta planificada para enero de 2027.
- Idiomas: soporta unicamente polaco; no hay capacidades multilingues declaradas.
- Dominio restringido: entrenado para polaco administrativo (licitaciones, subvenciones, documentos municipales); su rendimiento fuera de ese dominio es desconocido.
- Longitud de contexto no especificada: se desconoce la ventana maxima, lo que impide evaluar su idoneidad para documentos largos.
- Riesgo de alucinacion: aunque el diseno incluye la respuesta "NIE WIEM", no hay resultados publicados que cuantifiquen su tasa de abstenccion correcta frente a errores.
- Sesgos: no se ha publicado informacion sobre sesgos; el entrenamiento con documentos publicos puede heredar sesgos de las fuentes.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar que se mantenga en la version final, ya que la model card la describe como "licencia planificada".
- Estado del proyecto: la model card indica explicitamente "w budowie" (en construccion); no debe tratarse como un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adegier/Ogonek-150M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
