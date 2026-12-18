# mradermacher/dust-research-v1-4b-GGUF

## Resumen

dust-research-v1-4b es un modelo de la serie Sand3D, orientado a la generación de código CAD y a la conversión de texto e imagen a geometría 3D, desarrollado por Sandflow. Esta ficha cubre la versión cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con aproximadamente 4.841 millones de parámetros (etiquetado como 4B) y está etiquetado en el Hub con los pipelines text-to-3d e image-to-3d. Su relevancia radica en combinar generación de código (incluido código CAD) con tareas de modelado 3D, un nicho poco cubierto por los modelos generalistas, y en ofrecer cuantizaciones estáticas desde Q2_K hasta f16 junto con suplementos multimodales mmproj.

La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, libreria transformers) |
| Parametros totales | 4.841.450.496 (~4,84B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo base (Sandflow/dust-research-v1-4b) en la informacion disponible. Los metadatos indican que es un modelo de tipo transformer compatible con la libreria transformers y que dispone de componentes multimodales (suplementos mmproj en las cuantizaciones GGUF), lo que sugiere capacidad de procesamiento de imagen ademas de texto.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas del modelo (image-to-3d, text-to-3d, 3d, code-generation, cad, sand3d) indican que el entrenamiento se ha orientado a tareas de generacion de codigo CAD y representaciones 3D, pero no se especifican detalles tecnicos del proceso.

## Capacidades

- Generacion de codigo, con enfasis en codigo CAD y representaciones 3D (etiqueta code-generation y cad).
- Generacion de geometria 3D a partir de texto (text-to-3d).
- Generacion de geometria 3D a partir de imagen (image-to-3d), mediante los suplementos mmproj multimodales.
- Conversacion multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Capacidad multimodal (texto e imagen) segun los ficheros mmproj incluidos.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Generacion de codigo CAD para diseno mecanico: el modelo puede producir scripts o codigo parametrizado a partir de descripciones en lenguaje natural, adecuado para prototipado rapido de piezas en entornos de diseno asistido.
- Conversion de bocetos o imagenes a modelos 3D: gracias a las capacidades image-to-3d y a los suplementos mmproj, puede transformar imagenes de referencia en geometria 3D utilizable en pipelines de visualizacion o impresion 3D.
- Prototipado de activos 3D en videojuegos y realidad aumentada: generacion rapida de mallas o representaciones 3D a partir de texto para iterar sobre conceptos antes de pasar a modelado manual.
- Automatizacion de tareas de diseno parametrico: integracion en scripts que generen variaciones de piezas CAD a partir de plantillas y parametros descritos en texto.
- Asistente conversacional especializado en diseno 3D: el modelo mantiene conversaciones multi-turno (etiqueta conversational) para refinar descripciones y ajustar el resultado generado.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF desde Q2_K (2,3 GB) hasta Q8_0 (5,3 GB) permiten ejecutar el modelo en estaciones de trabajo sin GPU de gran memoria, usando llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto): Q2_K ~2,3 GB; Q3_K_S ~2,4 GB; Q3_K_M ~2,7 GB; Q3_K_L ~2,9 GB; IQ4_XS ~3,0 GB; Q4_K_S ~3,0 GB; Q4_K_M ~3,2 GB; Q5_K_S ~3,5 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB.
- Suplementos multimodales mmproj adicionales: 0,5 GB (Q8_0) y 0,8 GB (f16).
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores en tarjetas de 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060), y con Q8_0 o f16 en tarjetas de 12-16 GB (RTX 4070, RTX 4080).
- GPU recomendadas para produccion: no disponible; el modelo es lo suficientemente pequeno para ejecutarse en GPUs de gama media como RTX 4090 o A10 sin problemas de memoria.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y con endpoints de inferencia (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales conocidos.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dust-research-v1-4b (GGUF) | ~4,84B | no disponible | text/image-to-3D, codigo CAD | cc-by-nc-4.0 | Hugging Face (GGUF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; esto limita su integracion en productos o servicios de pago.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de codigo y 3D, puede producir geometria o scripts invalidos que requieran validacion.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas con documentos o conversaciones largas.
- Arquitectura y datos de entrenamiento no documentados: dificulta evaluar sesgos y comportamiento en dominios fuera del CAD y el 3D.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad; el propio autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido y de calidad.
- No se han publicado resultados de benchmarks que permitan verificar el rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dust-research-v1-4b-GGUF
- Modelo base: https://huggingface.co/Sandflow/dust-research-v1-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#dust-research-v1-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
