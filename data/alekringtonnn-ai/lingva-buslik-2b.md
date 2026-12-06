# alekringtonnn-ai/lingva-buslik-2b

## Resumen

Lingva Buslik 2B es un modelo de traduccion compacto de aproximadamente 2.878 millones de parametros, desarrollado por Zubr-AI bajo el identificador alekringtonnn-ai. Su proposito especifico es la traduccion de textos cortos y de documentos extensos en hardware modesto: el modelo se distribuye en formato GGUF y, segun el autor, ocupa entre 1,2 y 1,7 GB en forma cuantizada, lo que permite ejecutarlo en ordenadores personales, portatiles, servidores e incluso telefonos.

El modelo no es un fine-tune convencional de plamo3, sino un entrenamiento propio que destila el conocimiento y los datos de la linea PLaMo en un traductor compacto de 2B. Su innovacion principal es la generacion de tokens con vocabulario restringido (VCTG, Vocabulary-Constrained Token Generation): en lugar de muestrear sobre todo el vocabulario, la generacion se limita a un diccionario restringido adecuado a la tarea, lo que acelera la decodificacion y mantiene la coherencia de estilo y de registro.

Sobre esa base, el autor describe una organizacion jerarquica de grupos semanticos (grupo general, subgrupos y minigrupos de un numero fijo de palabras) que permite traducir documentos largos por bloques, con contexto local por grupo e intercambio de contexto entre grupos. El sistema se complementa con un modelo auxiliar de 1.000 millones de parametros que se activa cuando el texto transita hacia otro grupo semantico. La licencia es Apache 2.0 y cubre 52 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linea plamo3 (transformer) con generacion de tokens restringida por vocabulario (VCTG); detalles de capas y atencion no disponibles |
| Parametros totales | 2.878.595.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (rango declarado de 1,2 a 1,7 GB); niveles concretos no disponibles |
| Idiomas soportados | 52 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria VCTG); safetensors disponibles en el repositorio |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura pertenece a la linea plamo3, un transformer orientado a traduccion, pero el modelo se ha construido con un pipeline de entrenamiento propio que destila los datos y el conocimiento del modelo plamo3 en un unico modelo compacto de 2B. El autor insiste en que no se trata de una copia de pesos ni de un fine-tune estandar. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica central es VCTG (Vocabulary-Constrained Token Generation): la decodificacion se restringe a un diccionario apropiado a la tarea, de modo que el modelo solo elige tokens compatibles con el significado y el estilo de la frase origen. Sobre esta base se construye un arbol de grupos semanticos jerarquico: un grupo general con el tema global, subgrupos con temas mas concretos y minigrupos que almacenan un numero fijo de palabras. Cada frase se traduce dentro del grupo al que pertenece, con el vocabulario y el contexto de su minigrupo, y los grupos intercambian contexto entre si para mantener la coherencia terminologica del documento completo. El sistema incorpora ademas un modelo auxiliar de 1.000 millones de parametros que se activa cuando el texto cambia de grupo semantico, mientras el modelo de 2B mantiene el flujo principal.

## Capacidades

- Traduccion de frases cortas y de documentos extensos entre los 52 idiomas declarados.
- Generacion de tokens restringida por vocabulario (VCTG) para acelerar la decodificacion y estabilizar el registro estilistico.
- Procesamiento de textos largos por grupos semanticos jerarquicos con contexto local por grupo e intercambio de contexto entre grupos.
- Deteccion de cambios de grupo semantico mediante el modelo auxiliar de 1B, que asume la traduccion del nuevo grupo.
- Soporte multilingue amplio, con cobertura de idiomas europeos, asiaticos, de Oriente Medio y africanos (entre ellos es, en, de, fr, ru, zh, ja, ko, ar, hi, sw).
- Pipeline declarado como translation y compatible con endpoints conversacionales.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica extensa: el arbol de grupos semanticos permite traducir manuales de decenas de paginas por bloques manteniendo la terminologia coherente entre secciones y sin perder el hilo del documento.
- Localizacion de sitios web y aplicaciones: al ocupar entre 1,2 y 1,7 GB en GGUF, puede desplegarse en el mismo servidor de la aplicacion o incluso en el dispositivo del usuario final, reduciendo costes de infraestructura.
- Traduccion en dispositivos moviles y entornos sin conectividad: el tamano reducido permite ejecutar el modelo en telefonos, util para aplicaciones de viaje o atencion en campo sin acceso a la nube.
- Traduccion de correspondencia y atencion al cliente multilingue: la cobertura de 52 idiomas y el registro estable que aporta VCTG lo hacen adecuado para respuestas de soporte en varios idiomas desde un unico modelo.
- Procesamiento por lotes de grandes volumenes de texto: la generacion restringida por vocabulario reduce el coste por token y permite traducir corpus completos en hardware de gama media.
- Traduccion de contenido editorial y literario: el contexto local por grupo y el intercambio de contexto entre grupos ayudan a preservar el tono y la terminologia a lo largo de textos narrativos o articulos largos.
- Integracion en pipelines de CI/CD de documentacion: al ser Apache 2.0 y caber en hardware consumer, puede automatizarse la traduccion de documentacion en cada release sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 a 1,7 GB en formato GGUF cuantizado, segun el autor; el repositorio completo en safetensors ocupa 2,9 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar la version cuantizada; para la version en precision completa se recomienda al menos 8 GB.
- Cabe en GPU consumer: si, segun el autor, en equipos de consumo e incluso telefonos.
- Opciones de despliegue: el modelo se distribuye en GGUF y declara compatibilidad con endpoints, por lo que encaja en llama.cpp, Ollama y servidores compatibles con GGUF; la libreria propia es VCTG. No se confirma soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles. El autor afirma que VCTG acelera la generacion al no recorrer todo el vocabulario, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Lingva Buslik 2B | 2,88B | No disponible | 52 | Apache 2.0 | GGUF, safetensors |
| NLLB-200 distilled 1.3B | 1,3B | 512 tokens | 200 | CC-BY-NC 4.0 | safetensors, GGUF |
| M2M-100 1.2B | 1,2B | 1024 tokens | 100 | MIT | safetensors |
| Helsinki-NLP opus-mt (por par) | ~75M por par | 512 tokens | 1 par por modelo | CC-BY 4.0 | safetensors |

La comparativa se limita a datos publicos de parametros, contexto y licencia; no se dispone de resultados de benchmarks de Lingva Buslik 2B que permitan comparar calidad de traduccion con estas alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que la calidad de traduccion no puede verificarse de forma independiente.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La model card esta incompleta (el texto termina en "Other Featu..."), por lo que pueden faltar capacidades, limitaciones o instrucciones de uso relevantes.
- No se especifican la longitud de contexto, los niveles de cuantizacion ni los detalles de arquitectura, lo que dificulta planificar el despliegue en produccion.
- El mecanismo VCTG y el arbol de grupos semanticos son propuestas del autor sin validacion externa publicada; su comportamiento real en documentos largos no esta documentado con metricas.
- El modelo auxiliar de 1B que gestiona los cambios de grupo semantico no se distribuye en este repositorio, lo que puede limitar el rendimiento del sistema completo.
- Riesgo de alucinacion y de sesgos no evaluado: no hay informacion sobre evaluaciones de sesgo, toxicidad o fidelidad de la traduccion.
- La licencia Apache 2.0 permite uso comercial, pero al no haber benchmarks ni auditorias conviene validar el modelo con un conjunto de prueba propio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alekringtonnn-ai/lingva-buslik-2b
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
