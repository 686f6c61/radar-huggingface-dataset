# alexis974/detecteur-ia-fr

## Resumen

Detecteur-ia-fr es un clasificador binario de texto (humano frente a generado por IA) desarrollado por el usuario alexis974 y publicado bajo licencia MIT. Se construye mediante ajuste fino del modelo base jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT de pequeno tamano, y se distribuye en formato ONNX para su uso con la libreria transformers.js, lo que permite ejecutarlo directamente en el navegador o en entornos JavaScript sin infraestructura de GPU dedicada.

El modelo resuelve el problema de la atribucion de autoria en textos en frances e ingles: dada una porcion de texto, devuelve una clasificacion entre la etiqueta 0 (humano) y la etiqueta 1 (IA). Fue entrenado especificamente para el sitio web Detecteur de texte IA, con textos humanos anteriores a 2023 y sus correspondientes versiones generadas por varios modelos de lenguaje, aplicando una busqueda de ejemplos dificiles para reforzar la frontera de decision.

Su relevancia practica radica en el formato de despliegue (ONNX + transformers.js), que lo hace idoneo para integraciones ligeras en cliente, y en las metricas reportadas por el autor en el conjunto de validacion: AUROC de 0,9989 y una tasa de deteccion de textos de IA del 0,987 con un 1 % de falsos positivos. El repositorio ocupa 1,7 GB, coherente con la inclusion de pesos en varios formatos y precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | no disponible (modelo base de tipo "small"; cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX; el detalle de precisiones no se especifica) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (libreria transformers.js); el modelo base es de tipo safetensors, pero el repo distribuido se orienta a ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder transformer ModernBERT de tamano pequeno (mmBERT-small). Sobre ese backbone se anade una cabeza de clasificacion de dos etiquetas: 0 para texto humano y 1 para texto generado por IA. La eleccion de un encoder pequeno frente a un modelo generativo es deliberada: reduce coste de inferencia y permite exportar a ONNX y ejecutar en transformers.js, con latencias bajas y sin necesidad de GPU.

El entrenamiento parte de textos humanos anteriores a 2023, de modo que el modelo no ha visto en la fase humana textos contemporaneos a los modelos generativos mas recientes, y de sus "miroirs" (versiones espejo) generadas por varios modelos de lenguaje. El autor indica que se aplico una busqueda de ejemplos dificiles (hard example mining) para mejorar la discriminacion en casos fronterizos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de texto: distingue entre texto escrito por humanos y texto generado por IA.
- Soporte bilingue frances-ingles, con enfasis declarado en el frances.
- Salida de probabilidad por clase (etiquetas 0 y 1), apta para umbralizar segun la tolerancia a falsos positivos.
- Ejecucion en navegador y en Node.js mediante transformers.js y pesos ONNX.
- Deteccion robusta segun el autor: 0,987 de textos de IA detectados con solo un 1 % de falsos positivos en validacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas francesas: filtrar envios sospechosos de ser generados por IA antes de la revision humana, usando el umbral de probabilidad para ajustar la sensibilidad.
- Verificacion de originalidad en entornos educativos: marcar trabajos con alta probabilidad de generacion automatica para revision adicional del profesorado, siempre como senal auxiliar y no como prueba definitiva.
- Filtrado de resenas y opiniones en comercio electronico: detectar resenas generadas masivamente por modelos de lenguaje en sitios en frances o ingles y priorizar su inspeccion.
- Analisis de corpus para investigacion: etiquetar grandes volumenes de texto en frances e ingles para estudiar la proporcion de contenido sintetico en un conjunto de datos.
- Integracion en el navegador: al ejecutarse con transformers.js y ONNX, puede incorporarse a una extension o aplicacion web que clasifique texto en el cliente sin enviar datos a un servidor.
- Preprocesado en pipelines de datos: como etapa de limpieza que descarte o marque documentos generados por IA antes de alimentar otros sistemas, gracias a su bajo coste de inferencia como encoder pequeno.
- Control de calidad en generacion de contenidos: verificar que textos supuestamente humanos no presentan patrones de IA antes de su publicacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del autor sobre el conjunto de validacion:

| Metrica | Valor |
|---|---|
| AUROC (validacion) | 0,9989 |
| Tasa de deteccion de textos de IA a 1 % de falsos positivos | 0,987 |

No se han publicado resultados comparativos con otros detectores (MMLU, HumanEval u otros benchmarks no aplican a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un encoder pequeno en ONNX, la huella es reducida y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Una GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria el procesamiento por lotes, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluido el navegador del usuario final.
- Opciones de despliegue: transformers.js (principal, via ONNX), ONNX Runtime, y cualquier runtime compatible con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador encoder de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| detecteur-ia-fr | Clasificador humano/IA (ModernBERT small) | no disponible | no disponible | fr, en | MIT | ONNX |
| Detectores comerciales (p. ej. GPTZero, Originality.ai) | Clasificador humano/IA | no disponible | no disponible | multi | propietaria | API |
| Detectores open source genericos | Clasificador humano/IA | variable | variable | variable | variable | variable |

No se dispone en la informacion proporcionada de metricas comparables de terceros para establecer una comparacion cuantitativa fiable; los datos de la tabla reflejan solo caracteristicas generales.

## Limitaciones y advertencias

- El entrenamiento usa textos humanos anteriores a 2023; puede degradarse frente a texto generado por modelos mas recientes no representados en el conjunto.
- La deteccion de texto de IA es intrinsecamente propensa a falsos positivos y negativos; no debe usarse como prueba definitiva en contextos academicos o disciplinarios.
- Las metricas reportadas (AUROC 0,9989) proceden del conjunto de validacion del propio autor y no de una evaluacion independiente; pueden no generalizar a otros dominios.
- Enfasis en frances; el rendimiento en ingles no se documenta con metricas separadas.
- Longitud de contexto no especificada; textos muy largos pueden requerir truncamiento o segmentacion.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No hay informacion publicada sobre sesgos por dominio, genero o variedad dialectal del frances.
- El repositorio de 1,7 GB incluye varios formatos; conviene seleccionar solo los ficheros ONNX necesarios para reducir el peso de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexis974/detecteur-ia-fr
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del proyecto: https://github.com/alexis-peche-project/detecteur-ia
- Sitio Detecteur de texte IA: https://github.com/alexis-peche-project/detecteur-ia (referenciado en la model card)
