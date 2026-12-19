# mradermacher/Carangas-4B-i1-GGUF

## Resumen

Carangas-4B-i1-GGUF es una cuantizacion en formato GGUF del modelo Carangas-4B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher. Se trata de una reedicion del modelo base orientada a la inferencia local y eficiente mediante el ecosistema llama.cpp y herramientas compatibles con GGUF, con un enfoque principal en portugues de Brasil (pt-br) y soporte secundario de ingles.

El modelo base tiene 4B de parametros (segun la nomenclatura del ID) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial. Esta ficha se centra en la version cuantizada i1 (imatrix), que emplea cuantizacion con matriz de importancia para preservar mejor la calidad en tamanos reducidos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B en hardware de consumo, algo especialmente util para desarrolladores que necesitan inferencia en portugues de Brasil sin depender de servicios en la nube. No obstante, la informacion publicada sobre el modelo base es muy limitada: no hay datos de arquitectura detallada, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer segun tags de transformers; detalles no publicados) |
| Parametros totales | 4B (segun nomenclatura del ID; metadatos del Hub indican 1.550.888 parametros de pesos, dato inconsistente con el ID) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion imatrix (i1); el autor lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base Carangas-4B en la informacion disponible. Los tags del repositorio indican que el modelo base es compatible con la libreria transformers y que la version cuantizada se ha generado con el pipeline de conversion de mradermacher (convert_type: hf), lo que sugiere una arquitectura transformer estandar.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La unica innovacion tecnica documentada es el uso de cuantizacion con matriz de importancia (imatrix), que genera archivos GGUF de menor perdida de calidad que la cuantizacion estandar, especialmente en rangos bajos de bits. El repositorio incluye el archivo imatrix (0.1 GB) para que otros usuarios puedan crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles.
- Inferencia local mediante el ecosistema GGUF (llama.cpp y derivados).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de cuantizacion personalizada a partir del archivo imatrix incluido.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling ni agentes en la informacion disponible.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones en pt-br de forma local, reduciendo costes de API y manteniendo los datos en infraestructura propia, siempre que se valide su calidad conversacional, no documentada.
- Generacion de contenido editorial en portugues: redaccion de borradores, resumenes y reescritura de textos en pt-br, aprovechando el enfoque del modelo en ese idioma.
- Clasificacion y etiquetado de texto en portugues: tareas de moderacion, categorizacion o extraccion de informacion en entornos con requisitos de privacidad, ejecutando el modelo en local.
- Prototipado rapido en estaciones de trabajo: desarrolladores que quieran probar un modelo de 4B en formato GGUF en CPU o GPU de consumo sin depender de servicios externos.
- Integracion en aplicaciones de escritorio o moviles: el formato GGUF y los tamanos reducidos permiten incrustar el modelo en aplicaciones locales para funciones de asistencia textual sin conexion.
- Investigacion sobre cuantizacion: el archivo imatrix y la variedad de cuantizaciones publicadas lo convierten en un caso practico para estudiar el impacto de distintos niveles de cuantizacion en la calidad.
- Traduccion asistida portugues-ingles: dado el soporte bilingue declarado, puede usarse como base para tareas de traduccion, aunque la calidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 4B en GGUF, las cuantizaciones Q4_K_M suelen requerir del orden de 2,5 a 3 GB de memoria, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el formato GGUF y el tamano de 4B sugieren que puede ejecutarse en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras); el tag endpoints_compatible indica soporte para endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (contexto, benchmarks, arquitectura) para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Informacion muy escasa sobre el modelo base: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad en produccion.
- Inconsistencia en metadatos: el ID indica 4B de parametros, pero los metadatos del Hub muestran 1.550.888 parametros de pesos; conviene verificar el modelo base antes de usarlo.
- Riesgo de alucinacion: no documentado, pero aplicable a modelos de este tamano sin evaluacion publicada.
- Sesgos conocidos: no disponibles.
- Cobertura idiomatica limitada a portugues (pt-br) e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (Carangueijo-Labs/Carangas-4B) por si hubiera condiciones adicionales.
- Las cuantizaciones de baja precision (Q2, IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda usar Q4_K_M o superior para produccion.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-4B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Carangas-4B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Carangas-4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
