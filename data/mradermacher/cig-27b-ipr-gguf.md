# mradermacher/CIG-27B-IPR-GGUF

## Resumen

CIG-27B-IPR-GGUF es una coleccion de cuantizaciones GGUF del modelo Pictor-27B, desarrollado originalmente por CodeImageGen y cuantizado por mradermacher. Pictor-27B es un modelo especializado en generacion de imagenes basada en codigo: en lugar de producir pixeles directamente, genera codigo JavaScript que, al ejecutarse, dibuja la imagen solicitada. Se trata, por tanto, de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) adaptado a una tarea de text-to-image mediante generacion de codigo.

El modelo parte de una arquitectura transformer densa (no se dispone de detalles especificos sobre la arquitectura interna en la informacion proporcionada) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 27B especializado en generacion de imagenes por codigo en hardware de consumo, gracias a las cuantizaciones GGUF de 2 a 8 bits que van desde 11,3 GB hasta 29,1 GB.

Es importante senalar que esta ficha documenta especificamente el repositorio de cuantizaciones estaticas de mradermacher, no el modelo base original. Existe tambien una variante con cuantizaciones ponderadas/imatrix en un repositorio separado. El modelo esta etiquetado para ingles y orientado a la generacion de codigo JavaScript como representacion intermedia de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles); especializado en generacion de codigo para imagenes |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (cuantizaciones estaticas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Pictor-27B en la informacion proporcionada. Por el tamano de parametros (27,3B) y la libreria declarada (transformers), se trata de un transformer de gran escala, pero no se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones. La caracteristica distintiva documentada es su enfoque de "code-based image generation": el modelo produce codigo JavaScript como salida para renderizar imagenes, en lugar de generar directamente tensores de pixeles.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio son estaticas (no imatrix); el autor indica que las variantes ponderadas/imatrix estan en un repositorio aparte. Se ofrecen 11 tipos de cuantizacion distintos, desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Capacidades

- Generacion de imagenes mediante codigo: produce codigo JavaScript que dibuja la imagen solicitada a partir de una descripcion textual.
- Generacion de texto y codigo: al ser un modelo de lenguaje, puede generar texto y codigo en general, aunque su especializacion es la generacion de codigo para imagenes.
- Conversacional: la model card incluye la etiqueta "conversational", lo que sugiere soporte de interaccion multi-turno.
- Compatibilidad con endpoints: etiquetado como "endpoints_compatible".
- Idioma: orientado principalmente al ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision de entrada, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones programaticas: el modelo recibe una descripcion textual y devuelve codigo JavaScript que, ejecutado en un canvas o entorno similar, dibuja la imagen. Es adecuado para pipelines donde se prefiere una representacion vectorial/programatica frente a un mapa de bits.
- Prototipado rapido de graficos para web: integrado en un flujo de desarrollo frontend, permite generar snippets de JavaScript para visualizaciones o elementos graficos sin escribir el codigo a mano.
- Generacion de diagramas y esquemas tecnicos: util para producir codigo que renderice diagramas simples a partir de descripciones, aprovechando que la salida es codigo verificable y editable.
- Automatizacion de assets graficos en documentacion: generar graficos reproducibles y versionables (codigo) para documentacion tecnica, con la ventaja de que el resultado es auditable y modificable.
- Educacion y ensenanza de graficos por computador: sirve para demostrar como se traduce una descripcion en codigo de dibujo, con salidas inspeccionables paso a paso.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_S (15,9 GB) o Q4_K_M (17,1 GB), puede ejecutarse en GPUs de consumo con suficiente VRAM para experimentacion e investigacion sin depender de la nube.
- Generacion de codigo interactivo en notebooks: al producir JavaScript, el resultado puede ejecutarse en entornos como Jupyter con kernels adecuados o en navegadores, facilitando la iteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (11,3 GB): aproximadamente 12-14 GB de VRAM.
  - Q4_K_S (15,9 GB): aproximadamente 17-19 GB de VRAM.
  - Q4_K_M (17,1 GB): aproximadamente 18-20 GB de VRAM.
  - Q6_K (22,5 GB): aproximadamente 24-26 GB de VRAM.
  - Q8_0 (29,1 GB): aproximadamente 31-33 GB de VRAM.
- GPUs recomendadas: para las cuantizaciones mayores (Q6_K, Q8_0) se recomienda A100 40GB, H100 o RTX 4090 24GB (Q6_K justo, Q8_0 no cabe). Para Q4_K_M y Q4_K_S, una RTX 4090 24GB o RTX 3090 24GB es suficiente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones hasta Q6_K; en GPUs de 16 GB solo con Q2_K o Q3_K_S, con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo declara compatibilidad con transformers, pero el formato principal es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Pictor-27B es un modelo especializado en generacion de imagenes por codigo, una categoria poco comun, por lo que no se pueden establecer comparaciones fiables con alternativas de la misma tarea sin datos verificados.

## Limitaciones y advertencias

- La informacion disponible es escasa: no se documentan arquitectura interna, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir JavaScript incorrecto o que no renderice la imagen deseada; la salida debe validarse ejecutandola.
- Idioma: la model card indica solo ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de prompts largos o conversaciones extensas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original (CodeImageGen/Pictor-27B) por si impone restricciones adicionales.
- Este repositorio contiene solo cuantizaciones estaticas; para mayor calidad puede considerarse la variante imatrix en el repositorio enlazado.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para integraciones complejas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones estaticas): https://huggingface.co/mradermacher/CIG-27B-IPR-GGUF
- Repositorio de cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/CIG-27B-IPR-i1-GGUF
- Modelo base original: https://huggingface.co/CodeImageGen/Pictor-27B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#CIG-27B-IPR-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
