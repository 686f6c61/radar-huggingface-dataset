# mradermacher/hence-mini-9b-GGUF

## Resumen

hence-mini-9b-GGUF es la version cuantizada en formato GGUF del modelo hence-mini-9b, desarrollado originalmente por ColineApp y empaquetada por mradermacher. Se trata de un modelo de aproximadamente 9.200 millones de parametros orientado especificamente a tareas de autocompletado de codigo, completado de codigo y edicion de siguiente paso (next-edit), con soporte para fill-in-the-middle (FIM). La licencia es Apache 2.0, lo que facilita su uso comercial.

El modelo esta etiquetado como especializado en completado de codigo y "next-edit", lo que sugiere un enfoque en asistentes de programacion integrados en editores mas que en generacion de texto general. Esta disponible en ingles y se distribuye en multiples cuantizaciones GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

La relevancia de esta ficha radica en que el repositorio original (ColineApp/hence-mini-9b) no expone en la informacion disponible detalles sobre arquitectura interna, datos de entrenamiento o benchmarks; la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion. Por tanto, varios campos tecnicos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun libreria transformers; detalles no publicados en la informacion disponible) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_S, Q2_K (estaticas); mmproj-Q8_0 y mmproj-f16 (suplementos multimodales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ColineApp/hence-mini-9b en la documentacion proporcionada. El repositorio cuantizado indica que se genero con la libreria transformers y que el modelo base es un modelo de 9.197.093.888 parametros. Las etiquetas del modelo (autocomplete, code-completion, next-edit, fill-in-the-middle) indican que fue entrenado o ajustado para tareas de asistencia a la programacion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion arquitectonica especifica (atencion lineal, decodificacion especulativa, etc.). La presencia de archivos mmproj (suplementos multimodales) sugiere que el modelo base podria tener capacidades multimodales, aunque no se confirma en el texto disponible.

## Capacidades

- Autocompletado de codigo: el modelo esta etiquetado explicitamente para tareas de autocomplete y code-completion.
- Fill-in-the-middle (FIM): soporte para completar codigo entre un prefijo y un sufijo, tipico de asistentes integrados en editores.
- Next-edit: capacidad de sugerir la siguiente edicion en un flujo de trabajo de programacion.
- Generacion de texto conversacional: la etiqueta "conversational" aparece en los metadatos del repositorio.
- Capacidades multimodales: la existencia de archivos mmproj sugiere soporte de entrada multimodal, aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (thinking mode, vision, audio): no confirmadas; la presencia de mmproj apunta a posible vision, pero no se especifica.

## Casos de uso

- Autocompletado en editores de codigo: el modelo puede integrarse en plugins de VS Code, Neovim o JetBrains para sugerir lineas y bloques de codigo mientras el desarrollador escribe, gracias a su entrenamiento especifico en code-completion y FIM.
- Asistente de edicion de siguiente paso: en flujos de refactorizacion, el modelo puede proponer la siguiente modificacion coherente con el contexto del archivo, usando su capacidad de next-edit.
- Generacion de tests unitarios: a partir de una funcion existente, el modelo puede completar el codigo de pruebas siguiendo el patron del proyecto, aprovechando su especializacion en codigo.
- Relleno de plantillas y scaffolding: en pipelines de generacion de codigo boilerplate, el modelo puede completar secciones entre marcadores (FIM) para producir archivos completos.
- Despliegue en local para privacidad de codigo: al estar disponible en GGUF y con licencia Apache 2.0, puede ejecutarse en estaciones de trabajo sin enviar codigo propietario a servicios en la nube.
- Integracion en herramientas CLI de desarrollo: mediante llama.cpp u Ollama, el modelo puede servir como backend de completado en herramientas de terminal para desarrolladores que trabajan en entornos sin GPU dedicada (usando cuantizaciones Q4_K_S o Q2_K).
- Prototipado rapido de asistentes de codigo: investigadores pueden usar las cuantizaciones ligeras para experimentar con tecnicas de FIM y next-edit sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~4,1 GB de pesos; con overhead de contexto, aproximadamente 5-6 GB de VRAM.
  - Q4_K_S: ~5,6 GB de pesos; aproximadamente 7-8 GB de VRAM en uso real.
  - Q8_0: ~9,9 GB de pesos; aproximadamente 11-12 GB de VRAM.
  - f16: ~18,5 GB de pesos; aproximadamente 20-22 GB de VRAM.
  - Suplementos mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales si se usa la parte multimodal.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_S/Q8_0; RTX 4090 (24 GB) para f16; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_S y Q2_K; 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como alternativas de la misma categoria (modelos de completado de codigo de ~7-9 B) podrian considerarse CodeLlama-7B, DeepSeek-Coder-6.7B o Qwen2.5-Coder-7B, pero no se han publicado comparaciones directas con hence-mini-9b en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hence-mini-9b | ~9,2 B | no disponible | Apache 2.0 | GGUF, safetensors (base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion: al estar orientado a completado y edicion de codigo, su comportamiento en generacion de texto general o conversacion puede ser limitado.
- Falta de documentacion: no se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, lo que dificulta una evaluacion rigurosa para produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo sintacticamente plausible pero incorrecto; se recomienda validacion automatica (tests, linters) en produccion.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar el manejo de archivos grandes o conversaciones multi-turno largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original (ColineApp/hence-mini-9b) por si hubiera terminos adicionales no reflejados en los metadatos.
- Cuantizaciones bajas (Q2_K): pueden degradar notablemente la calidad; para produccion se recomienda Q4_K_S o superior.
- Suplementos mmproj: si se usan, anaden requisitos de VRAM y complejidad de despliegue no documentados en detalle.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hence-mini-9b-GGUF
- Modelo base: https://huggingface.co/ColineApp/hence-mini-9b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hence-mini-9b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
