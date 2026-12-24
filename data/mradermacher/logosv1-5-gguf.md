# mradermacher/LOGOSv1.5-GGUF

## Resumen

LOGOSv1.5 es un modelo de lenguaje cientifico de tipo mixture-of-experts (MoE) y autoregresivo, publicado por el hub LOGOS-Hub y cuantizado a GGUF por mradermacher. Con 34.660.610.688 parametros totales segun los metadatos del Hub, esta disenado especificamente para dominios cientificos: ADN, ARN, proteinas, anticuerpos, moleculas, retrosintesis y ciencia de materiales, ademas de razonamiento cientifico general. Solo declara soporte para ingles.

La relevancia de esta ficha radica en que la version GGUF permite ejecutar un modelo cientifico de gran tamano en entornos locales mediante llama.cpp y derivados, algo poco habitual en modelos de dominio cientifico especializado. La model card original no publica detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables en los metadatos del repositorio y en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) autoregresiva, segun etiquetas del Hub; detalles internos no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Modelo base | LOGOS-Hub/LOGOSv1.5 |
| Tamano del repositorio | 21,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que LOGOSv1.5 es un modelo autoregresivo con arquitectura mixture-of-experts, orientado a razonamiento cientifico y a dominios biomoleculares (ADN, ARN, proteinas, anticuerpos, moleculas), retrosintesis y ciencia de materiales. No se han publicado en la informacion disponible el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La model card de esta version GGUF corresponde a una cuantizacion estatica realizada por mradermacher a partir del modelo base LOGOS-Hub/LOGOSv1.5. Se incluyen tambien ficheros mmproj (Q8_0 y f16), lo que sugiere que el modelo base incorpora algun componente multimodal, aunque la naturaleza exacta de esa modalidad (por ejemplo, vision o representaciones estructurales de moleculas) no se detalla en la informacion disponible. No hay constancia de innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento cientifico en dominios de biologia molecular y quimica.
- Trabajo con secuencias de ADN, ARN, proteinas y anticuerpos, segun las etiquetas del modelo.
- Razonamiento sobre moleculas, retrosintesis y ciencia de materiales.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Presencia de ficheros mmproj, lo que indica soporte multimodal en el modelo base; la modalidad concreta no esta detallada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Analisis de secuencias biologicas: el modelo puede procesar y razonar sobre representaciones textuales de ADN, ARN y proteinas, lo que resulta adecuado para tareas de anotacion, clasificacion funcional o generacion de hipotesis en bioinformatica.
- Diseno y analisis de anticuerpos: con la etiqueta especifica de anticuerpos, puede emplearse para explorar variantes, describir regiones de union o asistir en la redaccion de informes tecnicos sobre candidatos.
- Retrosintesis quimica asistida: el modelo esta etiquetado para retrosintesis, por lo que puede proponer rutas sinteticas o justificar decisiones de sintesis en un asistente de quimica organica.
- Ciencia de materiales: puede apoyar la redaccion y el razonamiento sobre propiedades de materiales, comparacion de candidatos y sintesis de literatura tecnica.
- Asistente de investigacion en local: al disponer de cuantizaciones GGUF, puede desplegarse en estaciones de trabajo sin GPU de datacenter para consultas cientificas confidenciales que no deben salir de la organizacion.
- Generacion de documentacion tecnica cientifica: puede redactar resumenes, fichas y explicaciones de protocolos o resultados experimentales en ingles.
- Integracion en pipelines de evaluacion: mediante su compatibilidad con endpoints y su formato GGUF, puede conectarse a servidores de inferencia compatibles con la API de OpenAI para prototipos de aplicaciones cientificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M el peso ronda los 20 GB; con Q8_0 se acerca a los 35 GB; con Q2_K puede bajar de 12-14 GB. Estas cifras son estimaciones a partir del numero de parametros y no estan confirmadas en la model card.
- GPU recomendadas: para cuantizaciones altas (Q8_0, f16) se requiere una GPU de 40-80 GB (A100 40/80 GB, H100). Para Q4_K_M o Q5_K_M son razonables GPUs de 24-32 GB (RTX 4090, A6000, L40S).
- Cabe en GPU de consumo: si, en cuantizaciones bajas (Q2_K, Q3_K_S) puede ejecutarse en GPUs de 12-16 GB, con perdida de calidad esperable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo comparte categoria (MoE de ~35.000 millones de parametros, licencia permisiva CC-BY-4.0, cuantizaciones GGUF) con otros modelos abiertos de ese orden de tamano, pero no se pueden establecer comparaciones de rendimiento sin datos publicados.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas cientificas no esta verificado de forma independiente.
- Al ser un modelo de dominio cientifico, puede alucinar referencias, secuencias o rutas sinteticas plausibles pero incorrectas; requiere validacion experta en entornos de produccion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar los terminos del modelo base LOGOS-Hub/LOGOSv1.5 por si impone condiciones adicionales.
- Las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; para uso cientifico se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad.
- El numero de parametros activos y la longitud de contexto no estan publicados, lo que dificulta planificar despliegues y costes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LOGOSv1.5-GGUF
- Modelo base: https://huggingface.co/LOGOS-Hub/LOGOSv1.5
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LOGOSv1.5-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
