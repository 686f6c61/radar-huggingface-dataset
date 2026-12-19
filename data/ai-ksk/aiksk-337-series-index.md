# AI-KSK/aiksk-337-series-index

## Resumen

AI-KSK 337-Episode Series Index es un repositorio de indice publicado por AI-KSK, un estudio independiente de produccion de video con IA, que mapea de forma legible por maquina las 337 entradas planificadas de su serie editorial. No contiene pesos de ningun modelo ni es un lanzamiento de modelo: es un registro de estado y un indice que permite pasar de un numero de episodio al repositorio de Hugging Face que lo documenta, y de ahi al video original en Bilibili y al articulo tecnico en ingles.

La serie AI-KSK publica episodios tecnicos construidos principalmente sobre ComfyUI, cada uno centrado en un problema concreto de produccion (consistencia facial entre planos, animacion de retratos con audio, aceleracion de samplers sin perdida visible de calidad, edicion de imagen con modelos recien publicados). El indice existe porque los nombres de repositorio siguen el tema del episodio y no su numero, de modo que no hay una ruta alfabetica desde "episodio 147" hasta su repositorio.

El repositorio incluye el README con la tabla completa de 337 filas, un `series_index.csv` y un `series_index.json` con el mismo contenido para scripts. Su relevancia actual es como caso de estudio de trazabilidad editorial: documenta explicitamente dos numeros vacios (147 y 181) en lugar de rellenarlos artificialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de indice, sin pesos de modelo) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | No aplica; contiene README.md, series_index.csv y series_index.json |

Datos de cobertura del indice:

| Metrica | Valor |
|---|---|
| Episodios planificados | 337 |
| Episodios publicados | 335 |
| Repositorios HF en la organizacion | 341 (incluido este indice) |
| Episodios con BV de Bilibili registrado | 319 |
| Numeros vacios | 2 (147, 181) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. Su "arquitectura" es un conjunto de tres ficheros de datos (README con tabla Markdown, CSV y JSON) que describen el estado de cada episodio de la serie con los valores `PUBLISHED`, `VOID_SKIP` y `MISSING`.

El contenido tecnico de la serie que indexa se apoya en flujos de trabajo de ComfyUI: grafos de nodos, ajustes de sampler, presupuestos de VRAM y modos de fallo observados en produccion. AI-KSK declara explicitamente que no entrena modelos fundacionales y que cada modelo referenciado en un episodio es un lanzamiento de terceros documentado con su fuente original. Cada episodio publicado tiene cuatro anclas publicas: video en Bilibili (fuente primaria), articulo tecnico en ingles, repositorio en Hugging Face con el JSON del workflow y manifiesto `episode.json`, y espejos o derivados en ModelScope, Civitai y otras plataformas.

## Capacidades

- Indexacion de 337 numeros de episodio con estado, ID de repositorio de Hugging Face, URL del repositorio y BV de Bilibili.
- Exportacion en CSV y JSON para consumo programatico por scripts de automatizacion.
- Auditoria de cobertura: distingue publicaciones reales de numeros vacios.
- Documentacion del razonamiento detras de los dos huecos de numeracion (147 y 181) con evidencia de la linea de tiempo de subidas a Bilibili y del recuento de la base de datos del sitio.
- No ofrece generacion de texto, codigo, vision, tool calling ni razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Navegacion editorial: un lector que conoce el numero de episodio consulta `series_index.csv` y obtiene el ID del repositorio de Hugging Face correspondiente, resolviendo la falta de ruta alfabetica entre numero y tema.
- Automatizacion de catalogacion: un script lee `series_index.json` para construir un indice local, generar enlaces o comprobar que cada episodio publicado tiene BV de Bilibili asociado.
- Auditoria de cobertura: un editor filtra por `status` para separar los 335 episodios `PUBLISHED` de los dos `VOID_SKIP` y verificar que no se han rellenado huecos artificialmente.
- Reconstruccion de un episodio: tras localizar el repositorio del episodio, se descarga el JSON del workflow y se contrasta la lista de modelos con las fuentes originales citadas en su README.
- Citacion academica o tecnica: se cita el repositorio de Hugging Face del episodio (copia durable) y el video de Bilibili (fuente primaria), no este indice.
- Control de calidad de una organizacion: el patron de registro de estado con valores explicitos de hueco sirve como plantilla para otras series editoriales que quieran documentar cobertura sin inflar cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio contiene solo ficheros de texto (README, CSV, JSON) y no requiere GPU.
- GPU recomendadas: ninguna.
- Cabe en cualquier equipo: el coste de almacenamiento es el de tres ficheros de texto.
- Opciones de despliegue: descarga directa desde Hugging Face, clonado del repositorio o lectura via API de Hugging Face Hub.
- Latencia y throughput: no disponibles; no hay inferencia implicada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de indice de series editoriales de IA.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal; no contiene pesos ni pipeline de inferencia.
- La licencia es `other`, sin texto de licencia detallado en la informacion disponible; conviene revisar el repositorio antes de cualquier uso comercial o de redistribucion.
- Cobertura incompleta de enlaces: 319 de los 335 episodios publicados tienen BV de Bilibili registrado, por lo que 16 episodios carecen de ese ancla en el indice.
- Los datos de la serie estan en ingles y chino; no hay version en castellano.
- El recuento de videos del archivo publico del uploader (801) no coincide con los catalogados (795); seis entradas no pudieron resolverse por errores de control de riesgo de Bilibili (412 / -352) y por requerir sesion autenticada.
- El indice no es la fuente primaria de ningun episodio: para citar o reconstruir hay que acudir al repositorio del episodio y al video de Bilibili.
- Los repositorios de episodios pueden contener solo una descripcion de la estructura de nodos cuando el grafo no es redistribuible, en lugar del JSON completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/aiksk-337-series-index
- Organizacion en Hugging Face: https://huggingface.co/AI-KSK
- Bilibili (fuente primaria de los videos de la serie): no disponible en la informacion proporcionada
- ModelScope, Civitai y otros espejos: mencionados en la model card sin URL concreta
- Paper, blog tecnico o demo: no disponibles en la informacion proporcionada
