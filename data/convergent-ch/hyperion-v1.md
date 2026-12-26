# Convergent-ch/Hyperion-v1

## Resumen

Hyperion v1 es un modelo de lenguaje especializado de 4.000 millones de parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se presenta como un "Large Overview Model" (LOM): recibe documentos de texto y los convierte en un grafo de conocimiento interactivo denominado Data-Net, donde las entidades (personas, lugares, organizaciones, obras y fechas) actuan como nodos y las relaciones etiquetadas como enlaces, manteniendo la trazabilidad a las frases originales. El resultado se empaqueta en un unico archivo HTML autocontenido con mapa mental, resumen, buscador, edicion y exportacion a PNG.

El modelo deriva de Qwen/Qwen3-4B-Instruct-2507 mediante un ajuste fino con LoRA de rango 32, entrenado sobre los conjuntos Re-DocRED, RED-FM (ingles y aleman) y 350 resumenes de SmolTalk. Esta orientado a extraccion de relaciones, construccion de grafos de conocimiento y resumen jerarquico, y se distribuye en formato GGUF cuantizado Q8_0 junto con el adaptador LoRA, un pequeno modelo de seleccion de graficos de 3,3 millones de parametros y el codigo Python que orquesta todo el pipeline.

Su relevancia actual radica en que ofrece una alternativa local y sin coste de API para tareas de sintesis documental y estructura de conocimiento a nivel de documentos completos, superando la limitacion de la ventana de contexto mediante particionado en fragmentos de 12 frases. La licencia Apache 2.0 facilita su adopcion comercial, y su integracion directa con Ollama y llama.cpp lo hace viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune con LoRA de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base); adaptador LoRA con 66M pesos entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el pipeline particiona documentos en fragmentos de 12 frases, independiente del limite del modelo) |
| Tipos de cuantizacion | GGUF Q8_0 (distribucion principal); safetensors para el adaptador y el modelo de graficos |
| Idiomas soportados | En, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

Hyperion v1 es un ajuste fino supervisado del modelo base Qwen/Qwen3-4B-Instruct-2507 (transformer denso de 4.000 millones de parametros). El entrenamiento emplea LoRA de rango 32 y alpha 64, con 66 millones de pesos entrenables sobre el modelo base cuantizado a 4 bits, durante una epoca, con 6.515 ejemplos y 3,51 millones de tokens. La funcion de perdida solo cuenta la respuesta, y la perdida de validacion descendio de 1,119 a 0,0995.

Los datos de entrenamiento provienen de tres fuentes: Re-DocRED (MIT), que anade relaciones ausentes a los documentos DocRED y se usa tanto como documentos completos como en fragmentos de 2 a 7 frases; RED-FM (CC BY-SA 4.0), con textos de Wikipedia en ingles y aleman anotados por personas, solo split de entrenamiento; y 350 resumenes cortos de SmolTalk. El pipeline completo divide el texto en fragmentos, extrae un grafo parcial en JSON con puntos, tipos, alias, enlaces y numeros de frases de apoyo, fusiona entidades homonimas o con alias reconocidos, elimina enlaces duplicados, combina resumenes por niveles y genera finalmente la visualizacion en HTML. Un segundo modelo de 3,3 millones de parametros, entrenado desde cero y sin cambios respecto a v0, selecciona el tipo de grafico apropiado para tablas.

## Capacidades

- Extraccion de entidades y relaciones tipadas en JSON estructurado con trazabilidad a frases.
- Construccion de grafos de conocimiento ("Data-Net") a partir de documentos largos.
- Resumen jerarquico en dos niveles.
- Generacion de mapas mentales y visualizaciones HTML interactivas autocontenidas.
- Soporte de documentacion en ingles y aleman.
- Funcionamiento local mediante Ollama y llama.cpp sin dependencias de API externas.
- Seleccion automatica de graficos para datos tabulares (modelo auxiliar de 3,3M de parametros).
- Exportacion a PNG y edicion en el visor integrado.
- Generacion de texto conversacional y sumarizacion de proposito general.
- Salida JSON consistente: el autor reporta JSON valido en todas las respuestas del benchmark.

## Casos de uso

- Construccion de grafos de conocimiento internos: procesar noticias, actas o informes en `.md`/`.txt` para obtener una red de entidades y relaciones enlazadas con citas de apoyo, evitando la dependencia de servicios en la nube y manteniendo los datos dentro de la organizacion.
- Visualizacion exploratoria de documentacion tecnica: ejecutar `python hyperion.py net notes.txt report.md --title "..." --out topic.html` para generar un archivo HTML autocontenido con mapa mental, buscador y edicion, ideal para revisiones por equipos no tecnicos.
- Enriquecimiento incremental de base documental: usar `python hyperion.py add more.txt --into topic.html` para incorporar nuevos documentos a un Data-Net ya existente y mantener un grafo acumulativo con trazabilidad.
- Analisis de corpus multilingue suizo: aprovechar el soporte aleman e ingles para extraer redes de relaciones cruzadas de articulos de Wikipedia o notas internas, con resultados medidos de F1 0,726 en puntos y 0,530 en enlaces sobre RED-FM aleman.
- Generacion de informes ejecutivos con graficos: encadenar `python hyperion.py chart sales.csv --ask "trend over time" --out sales.html` para obtener un HTML con el grafico elegido automaticamente por el modelo auxiliar.
- Revision de literatura cientifica o legal: dado que el pipeline particiona en fragmentos de 12 frases, procesa documentos que exceden la ventana de contexto del modelo 4B sin truncar informacion.
- Sistemas internos de soporte a la investigacion: entornos aislados (air-gapped) que necesitan extraccion de relaciones sin salida a Internet, gracias a la ejecucion local con Ollama y llama.cpp.

## Benchmarks y rendimiento

Resultados reportados por el autor, ambos modelos en Q8_0 con Ollama, temperatura 0 y salida JSON, sobre textos no usados en entrenamiento. Metricas F1.

| Test | Metrica | Hyperion v1 | Hyperion v0 |
|---|---|---:|---:|
| Re-DocRED (60 documentos EN, etiquetas completas) | Puntos | 0,833 | 0,824 |
| Re-DocRED | Enlaces | 0,558 | 0,493 |
| Re-DocRED | Hechos | 0,472 | 0,390 |
| RED-FM aleman (100 textos) | Puntos | 0,726 | 0,570 |
| RED-FM aleman | Enlaces | 0,530 | 0,327 |
| RED-FM aleman | Hechos | 0,449 | 0,239 |
| DocRED (mismos 60 documentos EN, etiquetas originales) | Puntos | 0,709 | 0,740 |
| DocRED | Enlaces | 0,377 | 0,438 |
| DocRED | Hechos | 0,334 | 0,412 |
| Consistencia | JSON valido | todas las respuestas | todas las respuestas |
| Latencia | Segundos por documento EN (RTX 3060 Ti) | 7,1 | 5,9 |

En 60 documentos en ingles, v1 extrajo 1.000 enlaces frente a 684 de v0. La caida aparente en DocRED se explica, segun el autor, porque DocRED omite muchas relaciones verdaderas: al recuperarlas, el modelo penaliza frente a etiquetas incompletas y mejora frente a Re-DocRED (limpio). v1 es aproximadamente un 20 % mas lento por documento.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo de 4B en GGUF Q8_0: aproximadamente 4,1-4,5 GB de pesos, mas overhead de contexto (no disponible el valor exacto del autor).
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM para Q8_0 comodo; la referencia del autor (RTX 3060 Ti, 8 GB) procesa 60 documentos en 7,1 s por documento.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4090.
- Opciones de despliegue: Ollama (proveido con `Modelfile`), llama.cpp (formato GGUF), vLLM no documentado por el autor.
- Modelo auxiliar de graficos: 3,3M de parametros, requiere `torch` y `safetensors`, huella de memoria despreciable.
- Latencia reportada: 7,1 s por documento en ingles en RTX 3060 Ti con Ollama a temperatura 0. Throughput (tokens/s) no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hyperion v1 | 4B | no disponible | Extraccion de relaciones y Data-Net sobre documentos | Apache 2.0 | HF, GGUF via Ollama |
| Hyperion v0 | 4B | no disponible | Version previa, solo ingles, peor en aleman | Apache 2.0 | HF (Convergent-ch/Hyperion-v0) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | LLM conversacional general | Apache 2.0 | HF |
| RED-FM (dataset/linea base) | no disponible | no disponible | Extraccion de relaciones sobre Wikipedia | CC BY-SA 4.0 (dataset) | HF |

Hyperion v1 se distingue de su base Qwen3-4B por el ajuste fino especifico en Re-DocRED y RED-FM, con mayores F1 en puntos y enlaces que lo que el modelo base genera sin entrenar (segun la tabla del autor, comparado solo contra v0 y no contra el base sin ajustar). Frente a enfoques genericos como puentes LLM + grafos (p. ej. pipeline con LLM general y postprocesado), Hyperion integra el pipeline en un unico ejecutable y el modelo entrenado para salida JSON tipada. No hay benchmarks directos publicados frente a modelos como LLaMA-3.1-8B ni frente a extractores clasicos tipo spaCy o REBEL en el material disponible.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se basa fuertemente en Wikipedia (RED-FM) y en documentos DocRED, lo que puede sesgar el modelo hacia el dominio enciclopedico y penalizar generos muy distintos (legal, clinico, tecnico).
- Riesgo de alucinacion: como todo LLM, puede generar entidades o relaciones inexistentes, aunque la trazabilidad a frases originales permite verificacion manual.
- Idiomas: solo ingles y aleman; desempeno en castellano u otros idiomas no esta evaluado y previsiblemente sera bajo.
- Limitacion de contexto: la ventana de contexto del modelo base no se reporta, pero el pipeline impone fragmentacion en bloques de 12 frases. Entidades con nombre muy frecuente pueden fusionarse incorrectamente si el alias coincide.
- Uso comercial: licencia Apache 2.0 sin restricciones, pero el dataset RED-FM esta bajo CC BY-SA 4.0 (atribucion requerida para el dataset de origen). Verificar terminos si se redistribuye produccion derivada.
- Regla de seleccion declarada por el autor: segun su propio criterio previo, v1 no habria reemplazado a v0 por su rendimiento en DocRED original (F1 enlaces 0,377 vs 0,438); se eligio v1 por su mejor comportamiento en Re-DocRED y aleman. Considerar v0 si el caso de uso prioriza etiquetas DocRED clasico.
- Rendimiento: ~20 % mas lento que v0 por documento, lo que puede ser relevante en pipelines a gran escala.
- Dependencias de ejecucion: requiere Python 3.10+, Ollama; el modulo de graficos necesita `torch` y `safetensors`.
- Estado del modelo: modelo reciente (publicado el 19 de diciembre de 2026) con 451 descargas y 0 likes en el momento de redactar; posible inmadurez en evaluacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Hyperion-v1
- Version anterior: https://huggingface.co/Convergent-ch/Hyperion-v0
- Pagina del modelo (autor): https://convergent-web.vercel.app/models/hyperion-v1
- Sobre Convergent: https://convergent-web.vercel.app/about
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos: https://convergent-web.vercel.app/models
- Dataset Re-DocRED (repo): https://github.com/tonytan48/Re-DocRED
- Dataset RED-FM: https://huggingface.co/datasets/Babelscape/REDFM
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
