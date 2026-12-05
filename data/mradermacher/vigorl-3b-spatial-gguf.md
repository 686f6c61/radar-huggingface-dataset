# mradermacher/ViGoRL-3b-Spatial-GGUF

## Resumen

ViGoRL-3b-Spatial-GGUF es la version cuantizada en formato GGUF del modelo ViGoRL-3b-Spatial, desarrollado originalmente por gsarch y convertido por mradermacher. Se trata de un modelo multimodal de 3.397.103.616 parametros (aproximadamente 3,4 mil millones) orientado a tareas con componente espacial, tal como indica su nombre y la presencia de ficheros mmproj (multi-modal supplement) en el repositorio. El modelo base combina un backbone de lenguaje con un proyector multimodal, lo que permite procesar entradas de imagen junto con texto.

La relevancia de esta ficha radica en que el repositorio ofrece una bateria completa de cuantizaciones estaticas que van desde Q2_K (1,5 GB) hasta f16 (6,9 GB), lo que permite desplegar el modelo en hardware de consumo. El modelo esta etiquetado como conversational y compatible con endpoints, y su idioma declarado es unicamente el ingles.

Cabe senalar que la informacion publica disponible es limitada: la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y no incluye detalles sobre arquitectura, entrenamiento, contexto o licencia del modelo original. Esta ficha refleja fielmente esa escasez de datos, indicando "no disponible" en los campos que no han podido verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector mmproj; backbone transformer presumiblemente, sin confirmar) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base gsarch/ViGoRL-3b-Spatial en la documentacion proporcionada. El nombre "ViGoRL" sugiere un entrenamiento basado en aprendizaje por refuerzo (RL), posiblemente con un esquema de recompensa visual o grounded, pero esto no puede confirmarse con los datos disponibles. La presencia de ficheros mmproj (multi-modal supplement) en el repositorio GGUF confirma que el modelo incorpora un proyector para entradas visuales, lo que lo situa en la categoria de modelos vision-language.

Tampoco se han publicado en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El repositorio cuantizado incluye unicamente metadatos del proceso de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf), que indican una conversion desde pesos Hugging Face a GGUF con cuantizacion de tensores de salida.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y es compatible con endpoints de inferencia.
- Procesamiento multimodal: la presencia de ficheros mmproj confirma soporte de entrada de imagen junto con texto.
- Razonamiento espacial: el sufijo "Spatial" del nombre indica especializacion en tareas con componente espacial (posiblemente localizacion, relaciones espaciales o grounding visual), aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Asistencia conversacional en ingles con entrada de imagen: el modelo puede mantener dialogos multi-turno combinando texto e imagenes, adecuado para prototipos de asistentes visuales en hardware de consumo gracias a las cuantizaciones Q4_K_M (2,2 GB).
- Analisis de imagenes con descripcion textual: dado su componente multimodal, puede emplearse para generar descripciones o responder preguntas sobre el contenido de una imagen en aplicaciones de accesibilidad o catalogacion.
- Tareas de razonamiento espacial: el sufijo "Spatial" sugiere utilidad en escenarios como interpretacion de planos, relaciones entre objetos en una escena o navegacion asistida, aunque la falta de benchmarks impide cuantificar su rendimiento real.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (1,5 GB) y Q3_K_S (1,7 GB) permiten ejecutar el modelo en GPUs de gama baja o incluso en CPU via llama.cpp, util para demos y pruebas de concepto.
- Integracion en pipelines de investigacion sobre RL y modelos multimodales: al ser un modelo pequeno (3,4B) y abierto en pesos GGUF, sirve como banco de pruebas para experimentos de alineacion o evaluacion de razonamiento visual.
- Chatbot local con privacidad de datos: al poder ejecutarse en local con Ollama o llama.cpp, el modelo es adecuado para escenarios donde no se desea enviar imagenes o texto a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en tareas espaciales y multimodales dentro de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~1,7-1,9 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~2,0-2,2 GB
  - Q5_K_S / Q5_K_M: ~2,5 GB
  - Q6_K: ~2,9 GB
  - Q8_0: ~3,7 GB
  - f16: ~6,9 GB
  - Proyector multimodal adicional: mmproj-Q8_0 (~0,9 GB) o mmproj-f16 (~1,4 GB)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4-Q5 caben en GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070); Q8_0 requiere 8 GB o mas; f16 requiere 12 GB o mas. Los modelos profesionales (A100, H100) no son necesarios para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones Q2 a Q6 caben en GPUs con 6 GB o mas; Q8_0 y f16 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (por ejemplo, llama.cpp con soporte multimodal). El modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia, rendimiento) del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- La model card del repositorio cuantizado no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, es previsible, pero no hay datos que lo cuantifiquen.
- Limitacion de idioma: el modelo declara unicamente ingles, por lo que su uso en castellano u otros idiomas no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base gsarch/ViGoRL-3b-Spatial antes de cualquier despliegue en produccion.
- Longitud de contexto desconocida: no se puede planificar el uso en conversaciones largas o documentos extensos sin este dato.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente el rendimiento en tareas espaciales y multimodales; se recomienda Q4_K_M o superior para uso real.
- El componente multimodal requiere cargar el fichero mmproj correspondiente; sin el, el modelo solo procesa texto.
- Modelo de nicho con muy pocas descargas (183) y un solo like en el momento de la consulta: la comunidad de validacion es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ViGoRL-3b-Spatial-GGUF
- Modelo base: https://huggingface.co/gsarch/ViGoRL-3b-Spatial
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ViGoRL-3b-Spatial-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#ViGoRL-3b-Spatial-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
