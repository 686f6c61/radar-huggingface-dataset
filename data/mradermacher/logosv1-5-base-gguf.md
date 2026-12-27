# mradermacher/LOGOSv1.5-Base-GGUF

## Resumen

LOGOSv1.5-Base es un modelo de lenguaje cientifico de tipo mixture-of-experts (MoE) autoregresivo desarrollado por LOGOS-Hub, orientado al razonamiento cientifico y al trabajo con secuencias biologicas y quimicas: ADN, ARN, proteinas, anticuerpos, moleculas y retrosintesis. El repositorio analizado es la cuantizacion en formato GGUF realizada por mradermacher del modelo base original publicado en `LOGOS-Hub/LOGOSv1.5-Base`.

El modelo cuenta con 34.660.610.688 parametros totales segun los metadatos del Hub, y los tags del autor lo clasifican como MoE, aunque el numero de parametros activos no esta publicado. Su interes practico radica en combinar razonamiento cientifico con tokens propios de dominios biologicos y quimicos, algo poco habitual en modelos generalistas, y en estar disponible en una amplia gama de cuantizaciones GGUF que van de 13,1 GB a 37,0 GB, lo que permite desplegarlo en hardware muy diverso.

La licencia es CC-BY-4.0, permisiva para uso comercial con atribucion, y el idioma declarado es ingles. El repositorio acumula 2505 descargas desde su creacion el 24 de diciembre de 2026. El modelo esta marcado como `conversational` y compatible con endpoints, aunque no se especifica el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) autoregresiva, segun tags del modelo |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); quants imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizado desde el modelo safetensors del Hub) |

## Arquitectura y entrenamiento

La model card y los metadatos clasifican al modelo como un transformer mixture-of-experts (MoE) autoregresivo. El numero total de parametros ronda los 34,7 mil millones, dato extraido de los metadatos del Hub. No se ha publicado en la informacion disponible el numero de expertos, la topologia de routing, el numero de parametros activos por token ni la longitud de contexto.

El modelo esta especializado en dominios cientificos, segun los tags: `scientific-language-model`, `scientific-reasoning`, `dna`, `rna`, `protein`, `antibody`, `molecule`, `retrosynthesis` y `materials-science`. Esto sugiere que el entrenamiento incluye vocabulario o tokenizacion adaptada a secuencias biologicas y representaciones moleculares, y datos de dominio cientifico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco hay informacion sobre entrenamiento multimodal, aunque el repo GGUF incluye ficheros `mmproj` etiquetados como "multi-modal supplement", lo que indica presencia de componente multimodal en el modelo base.

## Capacidades

- Generacion de texto y razonamiento cientifico en ingles.
- Trabajo con dominios biologicos y quimicos: ADN, ARN, proteinas, anticuerpos, moleculas, retrosintesis y ciencia de materiales, segun los tags del modelo.
- Clasificacion como modelo conversacional (`conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Componente multimodal: el repositorio GGUF incluye ficheros `mmproj` (Q8_0 y f16) descritos como suplemento multimodal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible si hay soporte adicional.
- Capacidades especiales (modo thinking, audio, vision): no disponible en la informacion proporcionada; la presencia de `mmproj` sugiere algun componente multimodal sin detallar.

## Casos de uso

- Modelado y anotacion de secuencias biologicas: el modelo esta entrenado en tokens de ADN, ARN y proteinas, por lo que puede usarse para tareas de prediccion o analisis de secuencias en pipelines bioinformaticos, generando anotaciones o representaciones en lenguaje natural a partir de secuencias.
- Diseno asistido de anticuerpos: la especializacion en anticuerpos y proteinas permite integrarlo en flujos de proposicion y refinamiento de secuencias candidatas junto con validacion experimental.
- Retrosintesis y quimica computacional: para proponer rutas de sintesis o analizar moleculas, sirve como capa de razonamiento en herramientas de descubrimiento de farmacos.
- Ciencia de materiales: en tareas de busqueda y razonamiento sobre propiedades y composiciones de materiales, el modelo puede generar hipotesis y resumenes tecnicos.
- Asistente de razonamiento cientifico con componente multimodal: los ficheros `mmproj` permiten desplegar un asistente que combine texto cientifico con entradas adicionales soportadas por dicho componente, aunque su alcance exacto no esta documentado.
- Despliegue local en entornos con recursos limitados: gracias a las cuantizaciones GGUF de 13,1 GB (Q2_K) a 37,0 GB (Q8_0), se puede ejecutar en estaciones de trabajo cientificas o GPUs de gama alta consumer para prototipado y evaluacion.
- Integracion en pipelines de inferencia con endpoints: la marca `endpoints_compatible` y el formato GGUF facilitan servir el modelo con vLLM, llama.cpp u Ollama en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion GGUF (tamanos de fichero del repo): Q2_K 13,1 GB, Q3_K_S 15,3 GB, Q3_K_M 16,9 GB, Q3_K_L 18,3 GB, IQ4_XS 19,1 GB, Q4_K_S 20,0 GB, Q4_K_M 21,3 GB, Q5_K_S 24,1 GB, Q5_K_M 24,8 GB, Q6_K 28,6 GB, Q8_0 37,0 GB; a esto se suma el fichero `mmproj` (0,7-1,0 GB) y el overhead de contexto KV, de tamano desconocido al no publicarse la longitud de contexto.
- GPU recomendadas: para Q8_0 (37 GB) y Q6_K (28,6 GB) se requiere una A100 40/80 GB, H100 o similar, o repartir capas entre varias GPUs; para Q4_K_M (21,3 GB) y Q4_K_S (20,0 GB) cabe en RTX 4090 (24 GB) o RTX 3090 (24 GB) siempre que el contexto sea moderado; las cuantizaciones Q2_K a Q3_K_L (13,1-18,3 GB) caben en GPUs de 16-24 GB.
- Cabe en GPU consumer: si, en RTX 3090/4090 para Q4 y en GPUs de 16 GB para Q2/Q3; el modelo es MoE, por lo que el numero de parametros activos desconocido condiciona el rendimiento pero no necesariamente la memoria.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM/TGI pueden servir el modelo base en safetensors, aunque la informacion sobre soporte GGUF en servidores no esta detallada. Existe tambien un repositorio de cuantizaciones imatrix en `mradermacher/LOGOSv1.5-Base-i1-GGUF`.
- La model card recomienda Q4_K_S y Q4_K_M como "fast, recommended", y Q6_K como "very good quality". Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOGOSv1.5-Base (GGUF, mradermacher) | 34.660.610.688 | no disponible | no disponible | CC-BY-4.0 | GGUF en Hugging Face, 2505 descargas |
| Alternativas de dominio cientifico comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base cuantizado, no ajustado por instrucciones; la etiqueta `conversational` y el diseno de "base model" indican que puede requerir prompting o fine-tuning para tareas concretas.
- Sesgos conocidos: no disponible; al no haber documentacion del dataset, no se pueden evaluar sesgos.
- Riesgo de alucinacion: alto en un modelo base sin alineamiento documentado; en dominios cientificos es critico validar cualquier salida con fuentes o datos experimentales.
- Limitaciones de idioma: solo ingles declarado; el uso en castellano no esta documentado.
- Longitud de contexto desconocida, lo que dificulta estimar costes de memoria KV y planificar el despliegue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones exactas de la licencia y del modelo base original en `LOGOS-Hub/LOGOSv1.5-Base`.
- La cuantizacion introduce degradacion de calidad, especialmente en Q2_K y Q3; la propia model card advierte de "lower quality" en Q3_K_M y recomienda Q4 o superior para uso serio.
- El repositorio ocupa 238,9 GB en total al contener todas las cuantizaciones; no hace falta descargarlo completo.
- Algunos ficheros `mmproj` estan presentes, pero no se documenta para que tareas multimodales son utiles ni su procedencia exacta.
- No hay informacion sobre parametros activos del MoE, lo que afecta directamente a las estimaciones de throughput.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LOGOSv1.5-Base-GGUF
- Modelo base original: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-Base
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/LOGOSv1.5-Base-i1-GGUF
- Guia sobre GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#LOGOSv1.5-Base-GGUF
