# hudanoor-app/quran-fonts

## Resumen

`hudanoor-app/quran-fonts` no es un modelo de inteligencia artificial, sino un repositorio de artefactos tipograficos: un espejo de las 604 fuentes de pagina (QCF_P001 a QCF_P604, en formato WOFF2) que componen la impresion del Mushaf de Medina, producidas por el Complejo de Impresion del Noble Coran del Rey Fahd (Arabia Saudi). El repositorio lo mantiene la aplicacion Huda & Noor (هدى ونور) y no contiene pesos, codigo de inferencia ni configuracion de modelo.

El contenido son copias sin modificar tomadas del espejo publico `github.com/mustafa0x/qpc-fonts` (commit 8a4f39d), alojadas en Hugging Face para que la aplicacion pueda cargarlas desde un punto estable. No hay pipeline asociado, no se declara licencia y no se indican idiomas en los metadatos.

Su relevancia es exclusivamente practica para el desarrollo de aplicaciones de lectura del Coran: cada fichero WOFF2 corresponde a una pagina del Mushaf y permite renderizar el texto coranico con la disposicion y la tipografia exactas de la edicion impresa, en lugar de depender de fuentes de texto arabe genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de fuentes tipograficas, no es un modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (las fuentes representan texto arabe coranico) |
| Licencia | No disponible en el repositorio; el autor indica que las fuentes son propiedad del King Fahd Glorious Qur'an Printing Complex |
| Formato de pesos | No aplica; ficheros WOFF2 (604 ficheros, QCF_P001 a QCF_P604) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El repositorio contiene 604 ficheros de fuente web WOFF2, uno por pagina del Mushaf de Medina, con los glifos y metricas necesarios para reproducir la composicion tipografica de la edicion impresa. Los ficheros se copian sin modificacion desde el commit 8a4f39d del repositorio `mustafa0x/qpc-fonts`.

El origen editorial de los glifos es el trabajo del King Fahd Glorious Qur'an Printing Complex de Medina. No se documenta en la informacion disponible ningun proceso de generacion automatica, conversion de formato ni validacion adicional por parte del autor del espejo.

## Capacidades

- Renderizado de las 604 paginas del Mushaf de Medina mediante una fuente dedicada por pagina.
- Representacion de glifos coranicos con la disposicion de la edicion impresa, incluidas las particularidades caligraficas propias de esta tradicion.
- Uso como recurso estatico en aplicaciones web o moviles que empleen WOFF2.
- Consumo desacoplado de la red: al estar alojado en Hugging Face, la aplicacion puede descargar cada fuente por separado o empaquetarlas.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues: no es un modelo.
- No incluye datos de segmentacion de paginas, indices de versiculos ni metadatos de lectura; solo los ficheros de fuente.

## Casos de uso

- Visor de Mushaf en una aplicacion movil: cargar QCF_P001 a QCF_P604 de forma perezosa segun la pagina que el usuario consulta, garantizando la misma composicion que el libro impreso.
- Aplicacion de lectura con modo de pagina fija: renderizar cada pagina como una unidad completa en lugar de mediante texto arabe reflow, lo que simplifica la navegacion por paginas y la memorizacion.
- Modo sin conexion: empaquetar el conjunto de fuentes (o un subconjunto) en la aplicacion para que el Mushaf se muestre sin acceso a red una vez instalada.
- Control de versiones y trazabilidad: al ser un espejo con origen identificado (commit 8a4f39d), permite fijar una version concreta de las fuentes y detectar si el catalogo cambia.
- Integracion en pipelines de compilacion de aplicaciones: descargar las fuentes durante el build y servirlas desde un CDN propio, evitando depender de terceros no documentados.
- Edicion e investigacion tipografica: estudiar la distribucion de glifos por pagina o comparar la composicion de la edicion de Medina con otras ediciones, siempre respetando la titularidad de las fuentes.
- Aplicaciones de escucha sincronizada: asociar cada fuente de pagina a un segmento de audio para resaltar el texto mientras se reproduce la recitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de IA, no existen metricas de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM: no aplica; no requiere GPU.
- GPU recomendadas: ninguna. El recurso es un paquete de ficheros WOFF2 que el navegador o el motor de renderizado decodifica en CPU.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: servidor HTTP/CDN estatico, carga local desde el dispositivo, o empaquetado dentro de la aplicacion. No intervienen vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; dependen del numero de fuentes cargadas simultaneamente y del ancho de banda. Como referencia de diseno, cargar una fuente por pagina bajo demanda evita el coste de descargar las 604 de golpe.

## Comparativa con modelos similares

| Recurso | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| hudanoor-app/quran-fonts | Repositorio de fuentes | 604 WOFF2 (QCF_P001 a QCF_P604) | No disponible; fuentes propiedad del King Fahd Glorious Qur'an Printing Complex | Hugging Face |
| mustafa0x/qpc-fonts | Repositorio de fuentes (origen) | Mismo conjunto, commit 8a4f39d | No disponible en la informacion | GitHub |
| Modelos de lenguaje de la misma ID | No aplica | No es una categoria comparable | No disponible | No disponible |

No se conocen modelos comparables porque el recurso no es un modelo de IA.

## Limitaciones y advertencias

- No es un modelo: no debe registrarse ni evaluarse en pipelines de inferencia, benchmarks o comparativas de LLM.
- Licencia no declarada en el repositorio. El autor afirma que las fuentes son propiedad del King Fahd Glorious Qur'an Printing Complex y que no se han modificado, por lo que el uso comercial o la redistribucion deberian verificarse con la entidad titular antes de llevarse a cabo.
- Dependencia de un espejo de terceros: la integridad del contenido depende de que el espejo de GitHub y este repositorio se mantengan sin alteraciones.
- Sin metadatos asociados: no hay indice de paginas, de versiculos ni de recitadores, por lo que la aplicacion debe aportar esa informacion.
- Sin garantia de compatibilidad con todos los motores de renderizado: el uso de fuentes por pagina del Mushaf suele exigir un motor que respete posicionamiento de glifos y sustitucion contextual; conviene probar en los navegadores y sistemas objetivo.
- Riesgo de corte o truncado tipografico si se aplica estilado CSS que fuerce kerning, ligaduras o sustituciones no previstas en estas fuentes.
- No se documenta versionado semantico ni changelog en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hudanoor-app/quran-fonts
- Espejo de origen (GitHub): https://github.com/mustafa0x/qpc-fonts (commit 8a4f39d)
- Entidad productora de las fuentes: King Fahd Glorious Qur'an Printing Complex (Medina, Arabia Saudi)
