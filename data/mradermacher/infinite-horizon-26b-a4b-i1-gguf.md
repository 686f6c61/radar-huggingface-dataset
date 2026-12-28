# mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF

## Resumen

Infinite-Horizon-26B-A4B-i1-GGUF es un conjunto de cuantizaciones GGUF en formato imatrix del modelo base Sorihon/Infinite-Horizon-26B-A4B, publicado por el usuario mradermacher el 25 de diciembre de 2026. El modelo original es un merge creado con mergekit, con 25.971.339.550 parametros totales (unos 26B) y una nomenclatura "A4B" que sugiere, sin confirmacion en la informacion disponible, alrededor de 4B de parametros activos.

El objetivo de este repositorio es poner a disposicion del ecosistema llama.cpp y compatibles un abanico amplio de niveles de cuantizacion (desde i1-IQ1_S de 8,6 GB hasta i1-Q6_K de 23,3 GB) generados mediante importancia/imatrix, de modo que el modelo pueda ejecutarse en hardware consumer donde un checkpoint de 26B sin cuantizar de ~52 GB no cabria. La model card indica ademas que el modelo es de vision, remitiendo los ficheros mmproj al repositorio estatico hermano.

Es relevante ahora porque permite evaluar y desplegar localmente un modelo de ~26B con modulos de vision y soporte de endpoints compatibles, aunque el ecosistema etiqueta el repo como transformers/gguf, con apenas 7.539 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base obtenido con mergekit; nomenclatura A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted); modelo base en safetensors/transformers |
| Tamano del repositorio | 309,0 GB |
| Quant optima recomendada por el autor | i1-Q4_K_M (17,3 GB, "fast, recommended") |
| Repo estatico complementario | mradermacher/Infinite-Horizon-26B-A4B-GGUF (incluye mmproj si existe) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base no se detalla en la model card del repositorio GGUF. Los metadatos indican que Sorihon/Infinite-Horizon-26B-A4B es un merge producido con mergekit (tags `mergekit` y `merge`), con alrededor de 26B de parametros totales. La etiqueta "A4B" en el nombre sigue la convencion habitual para modelos de mezcla de expertos (MoE) con aproximadamente 4B de parametros activos, pero este dato no aparece confirmado en la documentacion disponible.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos, ni si se emplearon tecnicas de alineamiento como RLHF o DPO. La cuantizacion de mradermacher usa los denominados quants ponderados i1 (imatrix), generados a partir de un fichero imatrix (`Infinite-Horizon-26B-A4B.imatrix.gguf`, 0,2 GB) que permite ajustar el ruido por tensor segun su importancia. La model card indica que el modelo base es de vision y que los ficheros mmproj se distribuyen en el repositorio estatico hermano.

## Capacidades

- Generacion de texto en ingles como idioma principal declarado.
- Capacidades de vision indicadas en la model card ("This is a vision model"), con mmproj en el repo estatico.
- Compatible con endpoints (tag `endpoints_compatible`), lo que permite su despliegue tras APIs compatibles con Hugging Face.
- Inferencia local mediante llama.cpp y ejecutores compatibles con GGUF.
- Posibilidad de cuantizaciones muy agresivas (IQ1/IQ2) para hardware limitado.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible.

## Casos de uso

- **Ejecucion local en GPU consumer**: cargar la cuantizacion i1-Q4_K_M (17,3 GB) o i1-Q4_K_S (16,0 GB) en una GPU con 24 GB de VRAM (p. ej. RTX 4090) para disponer de un modelo de ~26B con calidad cercana a cuantizacion Q4 sin acceso a una GPU de datacenter.
- **Experimentos comparativos de cuantizacion**: usar las 23 variantes publicadas (desde 8,6 GB a 23,3 GB) para medir la degradacion de perplejidad segun nivel de IQ/Q_K en una misma tarea, siguiendo la guia de ikawrakow enlazada en la model card.
- **Creacion de cuantizaciones propias**: descargar el fichero `imatrix.gguf` (0,2 GB) y reutilizarlo en el pipeline de llama.cpp para ajustar pesos por importancia con distintos algor mos o niveles de bit.
- **Inferencia con vision en local (acotada)**: en escenarios donde el mmproj disponible en el repo estatico se pueda emparejar con la cuantizacion, usar el modelo para describir imagenes o extraer texto de capturas en un entorno local sin servicios en la nube.
- **Prototipos con API compatible**: aprovechar el tag `endpoints_compatible` para exponer el modelo detras de un endpoint y probar integraciones con SDK de Hugging Face/transformers en entornos de experimentacion.
- **Evaluacion de impactos de cuantizacion extrema**: usar i1-IQ1_S (8,6 GB) o i1-Q2_K_S (11,0 GB) en placas con 12-16 GB para medir latencia y calidad en tareas sencillas, a modo de referencia frente a las configuraciones recomendadas.
- **Despliegue en CPU**: con i1-Q3_K_S (12,6 GB) o i1-IQ3_S (12,6 GB) el modelo puede ejecutarse en estaciones de trabajo con RAM suficiente mediante llama.cpp, si bien la latencia sera notablemente mayor que en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente igual al tamano del fichero GGUF mas una sobrecarga del contexto y del mmproj si se usa vision. Algunos rangos: 8-11 GB para IQ1/Q2, 11-14 GB para IQ3/Q3, 14-17 GB para IQ4/Q4, 18-23 GB para Q5/Q6.
- **GPU recomendadas**:
  - RTX 4090 (24 GB) o similar: i1-Q4_K_M (17,3 GB), i1-Q5_K_M (19,7 GB) o i1-Q6_K (23,3 GB) con contexto corto.
  - RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (16 GB): i1-Q4_K_S (16,0 GB) o i1-IQ4_XS (14,4 GB).
  - Tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070): i1-IQ3_S/i1-Q3_K_S (12,6 GB) o i1-IQ2_M (10,8 GB).
  - A100 40/80 GB, H100 80 GB: cualquier cuantizacion, con holgura para contexto largo.
- **Cabe en GPU consumer**: si, en cualquier GPU con al menos 12 GB de VRAM si se elige IQ3; con 16 GB o mas se opta por Q4.
- **Opciones de despliegue**: llama.cpp (llama-server, llama-cli), Ollama importando el GGUF, interfaz web tipo text-generation-webui u otros frontales compatibles con GGUF. Para el modelo base (safetensors), transformers/vLLM/TGI si el repositorio base lo soporta, aunque aqui la documentacion no lo confirma.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; dependeran de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Infinite-Horizon-26B-A4B-i1-GGUF | ~26B totales | No disponible | No disponible | GGUF imatrix | Repo cuantizado para locales; vision segun model card |
| mradermacher/Infinite-Horizon-26B-A4B-GGUF | ~26B totales | No disponible | No disponible | GGUF estatico | Quants estaticos y posible mmproj |
| Sorihon/Infinite-Horizon-26B-A4B | ~26B totales | No disponible | No disponible | safetensors/transformers | Modelo base (merge con mergekit) |

No se dispone de datos sobre otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada; la comparativa queda limitada al propio linaje del modelo.

## Limitaciones y advertencias

- **Idioma**: solo ingles (`en`) declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- **Licencia**: no disponible en los metadatos ni en la model card; riesgos legales si se pretende uso comercial antes de verificar la licencia del modelo base Sorihon/Infinite-Horizon-26B-A4B y de los pesos originales.
- **Cuantizaciones agresivas**: las etiquetas IQ1/IQ2 (8,6-10,8 GB) conllevan perdida notable de calidad; la propia model card advierte "for the desperate" y "very low quality" en varias de ellas.
- **Origen merge**: al proceder de un merge con mergekit no se documentan datos de entrenamiento, composicion del dataset ni alineamiento, lo que limita la trazabilidad en produccion.
- **Vision**: los ficheros mmproj no estan en este repo; hay que cogerlos del repo estatico hermano, y su compatibilidad con cada cuantizacion debe verificarse antes de usar.
- **Riesgo de alucinacion y sesgos**: no hay evaluaciones publicadas que cuantifiquen alucinacion ni sesgo; tratar con cautela en tareas sensibles.
- **Contexto**: no se declara la longitud de contexto; los usuarios deben consultar la configuracion del modelo base para no exceder limites.
- **Tamano del repo**: 309 GB en total si se descargan todos los ficheros; descargar solo la variante necesaria.
- **Popularidad baja**: 7.539 descargas y 3 likes; ecosistema y testing limitados.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF
- Repositorio GGUF estatico (y mmproj): https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Infinite-Horizon-26B-A4B
- Pagina del autor para este modelo: https://hf.tst.eu/model#Infinite-Horizon-26B-A4B-i1-GGUF
- Preguntas frecuentes / solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
