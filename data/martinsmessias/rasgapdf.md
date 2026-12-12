# martinsmessias/rasgapdf

## Resumen

RasgaPDF es una herramienta de extraccion de documentos PDF escrita en Rust, publicada por el desarrollador Martins Messias bajo licencia AGPL-3.0. No es un modelo de lenguaje en sentido estricto, sino un parser espacial de PDF que devuelve la geometria fisica 2D exacta de cada elemento del documento: caracteres, palabras, lineas, bloques y tablas, cada uno con sus coordenadas `[x0, y0, x1, y1]`. Su tesis de diseno es que la mayoria de herramientas de extraccion aplican heuristicas fragiles que aplanan el layout multicolumna y destruyen la informacion posicional, mientras que RasgaPDF preserva esa geometria para que los pipelines posteriores (RAG, LLM, modelos vision-language) reciban la estructura real.

El proyecto se distribuye como libreria nativa con bindings C-ABI para Python, Node.js, Go y C# (.NET), y tambien como binario CLI independiente. Ofrece dos modos de extraccion: un modo plano de coordenadas crudas con latencias declaradas de 3 a 8 ms por pagina, y un modo jerarquico estructurado que reconstruye parrafos visuales, lineas y tablas con deteccion automatica por proyeccion horizontal de columnas, con latencias de 8 a 15 ms por pagina.

Es relevante ahora porque la etiqueta `document-question-answering` y sus casos de uso declarados (RAG, indexacion vectorial, alineacion OCR, extraccion de tablas) lo situan como una pieza de preprocesamiento para sistemas de IA documental. El repositorio tiene 0 descargas y 1 like en Hugging Face, y un tamano de 0,2 GB, lo que sugiere un proyecto joven y de adopcion incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parser de PDF en Rust nativo, con paralelismo Rayon y SIMD AVX2/AVX-512; no es una red neuronal |
| Parametros totales | no disponible (no aplica: no es un modelo entrenado) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; procesa documentos pagina a pagina) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, pt (segun metadatos del repositorio) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (no aplica; se distribuye como libreria nativa y binario CLI) |

## Arquitectura y entrenamiento

RasgaPDF no es un modelo entrenado y por tanto no tiene dataset, tokens de entrenamiento ni fases de RLHF o DPO. Es un motor de parsing deterministico implementado en Rust puro que procesa documentos PDF en paralelo por pagina mediante Rayon y utiliza instrucciones SIMD AVX2/AVX-512 para acelerar la extraccion. Se expone a traves de una C-ABI FFI que da soporte nativo a Python, Node.js, Go y C# (.NET), ademas de un binario CLI.

La innovacion tecnica principal es el contrato de coordenadas deterministico: el origen `(0, 0)` se normaliza a la esquina superior izquierda del viewport visible (CropBox con fallback a MediaBox), con `+X` hacia la derecha y `+Y` hacia abajo, en puntos tipograficos PostScript (1/72 de pulgada). Los desplazamientos no nulos de CropBox se restan correctamente y las paginas exponen su rotacion nativa (0, 90, 180, 270), con la opcion `apply_rotation=True` para obtener bounding boxes pre-rotados. El modo estructurado reconstruye la jerarquia `SpatialDocument -> pages -> text_blocks -> lines -> tables`, detectando tablas matriciales mediante proyeccion horizontal de columnas.

## Capacidades

- Extraccion de coordenadas fisicas 2D exactas (`[x0, y0, x1, y1]`) para cada caracter, span de palabra, linea, bloque y tabla.
- Modo 1 (Raw X/Y): lista plana de coordenadas por pagina, con salida en JSON plano, texto formateado, TSV o CSV.
- Modo 2 (estructurado): reconstruccion jerarquica en parrafos visuales, lineas, spans y tablas auto-detectadas.
- Deteccion automatica de tablas matriciales mediante proyeccion horizontal de columnas.
- Soporte de rotacion de pagina (0, 90, 180, 270) y normalizacion respecto a CropBox o MediaBox.
- Bindings nativos para Python, Node.js, Go y C# (.NET); binario CLI independiente.
- Integracion con pipelines Unix mediante salidas TSV/CSV consumibles por `awk` y `grep`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un parser de documentos.

## Casos de uso

- RAG espacial: el modo Raw X/Y entrega coordenadas exactas para indexar fragmentos con su posicion fisica, de modo que el recuperador pueda citar la ubicacion real en la pagina y no solo el texto plano.
- Extraccion de tablas en informes financieros: el modo estructurado detecta tablas matriciales por proyeccion de columnas y devuelve la jerarquia de bloques y lineas, adecuada para convertir estados contables a JSON tabular.
- Alineacion OCR: al conservar bounding boxes por caracter y por linea, permite mapear las salidas de un motor OCR contra el texto nativo del PDF y detectar discrepancias de posicion.
- Preprocesamiento para modelos vision-language: al no aplanar el layout multicolumna, el parser entrega la geometria que un VLM puede usar para razonar sobre la disposicion real del documento.
- Visualizacion e inspeccion de documentos: la salida de coordenadas alimenta visores 2D y la demo web del proyecto para superponer cajas sobre la pagina.
- Pipelines de ingesta masiva: con latencias declaradas de 7,7 ms por pagina en modo crudo y 95 ms para 50 paginas, es viable procesar lotes grandes de PDF en servicios backend.
- Integracion en servicios polyglot: los bindings para Python, Node.js, Go y C# permiten incorporar el parser en backends existentes sin reescribir la capa de extraccion.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en un Intel Core i7-1365U (10 nucleos / 12 hilos, AVX2):

| Herramienta | Lenguaje | 1 pagina | 50 paginas | Memoria | Tipo de salida |
|---|---|---|---|---|---|
| RasgaPDF (Raw X/Y) | Rust nativo | 7,7 ms | 95 ms | ~14 MB | Coordenadas crudas planas |
| RasgaPDF (estructurado) | Rust nativo | 8,5 ms | 142 ms | ~18 MB | Bloques espaciales y tablas |
| PyMuPDF (`fitz`) | C / Python | 28,0 ms | 620 ms | ~45 MB | Texto / Pixmap |
| `pdfplumber` | Python | 410,0 ms | 9.800 ms | ~140 MB | Dicts de Python |
| `pypdf` | Python | 95,0 ms | 2.100 ms | ~85 MB | Cadena de texto plana |
| Apache Tika | Java | 650,0 ms | 12.400 ms | ~320 MB | XHTML |

No se han publicado resultados de benchmarks de calidad de extraccion (precision de tablas, fidelidad de layout) en la informacion disponible; las cifras anteriores son exclusivamente de latencia y memoria.

## Requisitos de hardware

- No requiere GPU: es un parser de CPU.
- VRAM estimada: no aplica.
- CPU: se beneficia de AVX2 y AVX-512; el benchmark de referencia usa un Intel Core i7-1365U de 10 nucleos.
- Memoria RAM: aproximadamente 14 MB en modo crudo y 18 MB en modo estructurado durante el procesamiento segun el benchmark del autor.
- Despliegue: binario CLI (`cargo build --release`), libreria nativa via FFI, y paquetes publicados en PyPI, npm, crates.io y NuGet.
- Latencia declarada: 3-8 ms por pagina en modo Raw X/Y y 8-15 ms por pagina en modo estructurado.
- Throughput: 50 paginas en 95 ms (modo crudo) y 142 ms (modo estructurado) en el hardware de referencia.

## Comparativa con modelos similares

| Herramienta | Lenguaje | Enfoque | Salida | Licencia | Latencia 1 pagina |
|---|---|---|---|---|---|
| RasgaPDF | Rust | Geometria espacial 2D determinista | Coordenadas y jerarquia | AGPL-3.0 | 7,7-8,5 ms |
| PyMuPDF (`fitz`) | C / Python | Extraccion de texto y pixmap | Texto / imagen | AGPL-3.0 / comercial | 28,0 ms |
| `pdfplumber` | Python | Heuristicas de layout en Python | Dicts de Python | MIT | 410,0 ms |
| `pypdf` | Python | Extraccion de texto plano | Cadena de texto | BSD-3-Clause | 95,0 ms |
| Apache Tika | Java | Extraccion documental multiproposito | XHTML | Apache-2.0 | 650,0 ms |

La comparativa se limita a latencia y tipo de salida, los unicos datos publicados por el autor. No hay datos comparativos de precision de extraccion ni de calidad de deteccion de tablas.

## Limitaciones y advertencias

- Proyecto con adopcion muy baja: 0 descargas y 1 like en Hugging Face en la fecha de actualizacion, lo que implica poca validacion externa.
- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas; la etiqueta `document-question-answering` del repositorio puede inducir a confusion.
- Los benchmarks de rendimiento son autoinformados por el autor en un unico hardware; no se han verificado de forma independiente.
- No se han publicado metricas de precision de extraccion, fidelidad de layout ni exactitud en deteccion de tablas.
- Idiomas declarados limitados a ingles y portugues; el comportamiento con otros idiomas no esta documentado.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el codigo fuente del servicio que lo integra; requiere revision legal antes de uso comercial propietario.
- La deteccion de tablas depende de proyeccion horizontal de columnas, lo que puede fallar en tablas sin estructura columnar clara o con celdas combinadas; no se documentan tasas de error.
- No se dispone de informacion sobre sesgos, alucinacion o robustez frente a PDF malformados.

## Enlaces

- Hugging Face: https://huggingface.co/martinsmessias/rasgapdf
- Repositorio GitHub: https://github.com/MartinsMessias/rasgapdf
- Visualizador web: https://martinsmessias.github.io/rasgapdf/
- Documentacion (Diataxis): docs/DIATAXIS.md en el repositorio
- Arquitectura: docs/ARCHITECTURE.md en el repositorio
- Esquema espacial: docs/SCHEMA.md en el repositorio
- llms.txt: llms.txt en el repositorio
- PyPI: https://pypi.org/project/rasgapdf/
- npm: https://www.npmjs.com/package/rasgapdf
- crates.io: https://crates.io/crates/rasgapdf
- NuGet: https://www.nuget.org/packages/RasgaPdf/
