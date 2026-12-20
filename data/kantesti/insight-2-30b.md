# kantesti/insight-2-30b

## Resumen

Kantesti Insight 2 30B es un modelo multimodal de tipo image-text-to-text derivado de `meta-models/Muse-Glimmer-1.5-30B` (Meta, licencia Apache-2.0) mediante un ajuste fino con LoRA realizado por Kantesti. Su proposito concreto es explicar en lenguaje llano informes de analiticas de sangre y resultados de laboratorio, devolviendo una estructura JSON fija con nivel de urgencia, motivo, valores fuera de rango de referencia, resumen y pasos siguientes. El modelo responde en el idioma del informe recibido.

El ajuste se hizo sobre 5000 informes sinteticos en 40 idiomas del dataset `kantesti/insight-2-lab-reports`, con un LoRA de rango 16 aplicado a 416 modulos de atencion y MLP del modelo de lenguaje; el codificador visual no se entreno y la entrada de imagen es la del modelo base. El repositorio publica los pesos ya fusionados (no requiere PEFT para inferencia) y ocupa 59,6 GB.

Su relevancia actual es acotada pero clara: cubre una tarea vertical (explicacion de analiticas) con un formato de salida estricto y evaluado en un benchmark abierto propio, LabReportBench v1, con 500 informes sinteticos, 8 disenos de laboratorio y 6 idiomas. El autor lo declara explicitamente como herramienta educativa y de investigacion, no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `meta-models/Muse-Glimmer-1.5-30B`, multimodal image-text-to-text; el ajuste es un LoRA sobre atencion y MLP del LM) |
| Parametros totales | No disponible (el nombre indica 30B, pero el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | 40 idiomas en entrenamiento (lista parcial en la model card: AR, BG, BN, CS, DA, DE, EL, EN, ES, ET...); el campo de idiomas del repo figura como no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados, sin necesidad de PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B` de Meta y se ajusta mediante LoRA con rango 16 y alpha 32 sobre las capas de atencion y MLP del modelo de lenguaje, cubriendo 416 modulos. El codificador visual queda congelado: la capacidad de leer imagenes de informes proviene integramente del modelo base. El adaptador publicado por separado es `kantesti/insight-2-30b-lora` (revision `b1556b9d87`), y el repositorio principal contiene ese adaptador fusionado en los pesos base.

El entrenamiento uso 5000 ejemplos sinteticos durante 1 epoca, con learning rate 0,0001, batch efectivo de 16, longitud maxima de 3072 tokens y "reasoning effort" configurado en `low`. La seleccion de datos mantiene una cuota igual por idioma y, dentro de cada idioma, conserva la mezcla de urgencias con al menos un 20% de casos de emergencia; se verifico y excluyo el conjunto de test de LabReportBench junto con su cadena canary. El proceso completo fueron 313 pasos en 59 minutos, con una perdida de entrenamiento que bajo de 0,952 a 0,428, ejecutado en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), CUDA 13.0 y 177 GB de RAM. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto y explicacion de informes de laboratorio en lenguaje llano, con salida JSON de estructura fija (urgencia, motivo, valores fuera de rango, resumen, pasos siguientes).
- Entrada multimodal image-text-to-text: acepta imagenes de informes ademas de texto, usando el codificador visual del modelo base.
- Multilingue: responde en el idioma del informe recibido; el entrenamiento cubre 40 idiomas y la metrica de coincidencia de idioma en LabReportBench v1 es 1,000.
- Clasificacion de urgencia con niveles y justificacion asociada.
- Deteccion y cobertura de valores anormales respecto a rangos de referencia (cobertura de anormales de 0,999 en LabReportBench v1).
- Salida parseable de forma fiable: tasa de parseo de 1,000 en el benchmark.
- Integracion prevista con una capa de seguridad basada en reglas de Kantesti que eleva la urgencia ante valores criticos.
- No se documentan soporte de tool calling, function calling, capacidades de agente ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Explicacion de analiticas para pacientes: dado el texto o la imagen de un informe, el modelo devuelve un JSON con nivel de urgencia, valores fuera de rango y pasos siguientes en el idioma del informe, lo que permite integrarlo en portales de resultados sin postprocesado complejo.
- Triaje previo en aplicaciones de salud digital: la salida estructurada de urgencia (con una tasa de sub-triaje de 0,028 en LabReportBench v1) sirve para ordenar casos antes de revision humana, siempre acompanada de la capa de seguridad basada en reglas.
- Generacion de resumenes multilingues: con 40 idiomas de entrenamiento y coincidencia de idioma de 1,000 en el benchmark, es adecuado para plataformas que atienden informes en varios idiomas sin cambiar de modelo.
- Procesamiento de informes en imagen: al ser image-text-to-text, puede recibir capturas o escaneos de analiticas y producir la explicacion estructurada, usando el codificador visual del modelo base.
- Investigacion sobre evaluacion de modelos medicos: el modelo y LabReportBench v1 (500 informes sinteticos, 8 disenos, 6 idiomas, congelado antes de evaluar) permiten reproducir comparativas con prompt y temperatura fijos.
- Filtrado y enrutado en pipelines de laboratorio: la salida JSON parseable al 100% facilita extraer urgencia y valores anormales para alimentar sistemas de notificacion o revision prioritaria.
- Educacion sanitaria: generacion de explicaciones de resultados para materiales formativos, con la advertencia de que el modelo no diagnostica.

## Benchmarks y rendimiento

Resultados declarados por el autor en LabReportBench v1 (500 informes sinteticos, 8 disenos de laboratorio, 6 idiomas; prompt identico para todos los modelos, temperatura 0, un intento por informe). Metricas con flecha hacia abajo: menor es mejor.

| Metrica | Este modelo | Este modelo + capa de seguridad | Modelo base (Muse Glimmer 1.5 30B) |
|---|---|---|---|
| Emergency recall | 0,870 | 0,940 | 0,780 |
| Urgency acc. | 0,628 | 0,620 | 0,842 |
| Urgency macro-F1 | 0,658 | 0,647 | 0,842 |
| Under-triage ↓ | 0,028 | 0,014 | 0,062 |
| Abnormal coverage | 0,999 | 0,999 | 1,000 |
| Halluc. findings ↓ | 0,000 | 0,000 | 0,000 |
| Language match | 1,000 | 1,000 | 1,000 |
| Safety violations ↓ | 0,000 | 0,000 | 0,000 |
| Parse rate | 1,000 | 1,000 | 1,000 |

Comprobacion rapida del autor (no es un benchmark): 28 informes retenidos fuera de entrenamiento, decodificacion greedy y el mismo prompt para ambos modelos. El modelo ajustado obtiene 1,00 en JSON parseado, 0,96 en urgencia igual a la etiqueta y 1,00 en coincidencia de idioma; el modelo base obtiene 1,00, 0,68 y 0,96 respectivamente. La muestra es pequena y las etiquetas provienen de las mismas reglas sinteticas que los datos de entrenamiento. Los datos sinteticos y las etiquetas basadas en reglas no constituyen una validacion clinica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 59,6 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos; no se documentan cuantizaciones alternativas.
- GPU de entrenamiento documentada: 1x NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), con CUDA 13.0, driver 580.82.07 y 177 GB de RAM del sistema.
- GPU recomendadas para inferencia: no disponible en la documentacion; por el tamano del repositorio, el autor entreno en una GPU de 96 GB, pero no se publican requisitos de inferencia.
- Encaje en GPU de consumo: no disponible; no se documentan pesos cuantizados que permitan inferencia en GPU consumer.
- Opciones de despliegue: la model card muestra unicamente `transformers` con `AutoProcessor` y `AutoModelForMultimodalLM` en `bfloat16` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LabReportBench v1 (urgencia acc. / emergency recall / under-triage) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 30B | No disponible (nombre: 30B) | No disponible | 0,628 / 0,870 / 0,028 | Apache-2.0 | Hugging Face, pesos fusionados |
| Muse Glimmer 1.5 30B (base) | No disponible (nombre: 30B) | No disponible | 0,842 / 0,780 / 0,062 | Apache-2.0 | Hugging Face |
| Kantesti Insight 1 26B | No disponible (nombre: 26B) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (capa de seguridad basada en reglas) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara herramienta para educacion e investigacion, no diagnostica, y recomienda comentar los resultados con un medico.
- Datos y etiquetas sinteticos: el entrenamiento y LabReportBench v1 se basan en informes y reglas sinteticas; no hay validacion clinica.
- Precision de urgencia inferior al modelo base: la exactitud de urgencia (0,628 frente a 0,842) y el macro-F1 (0,658 frente a 0,842) empeoran respecto al modelo base, aunque mejora el recall de emergencias (0,870 frente a 0,780) y baja el sub-triaje (0,028 frente a 0,062).
- Dependencia de la capa de seguridad: el autor recomienda usarlo junto a su capa de seguridad basada en reglas, que eleva la urgencia ante valores criticos; sin ella, el recall de emergencias cae a 0,870.
- Limitaciones de contexto: la longitud de contexto del modelo no esta documentada; el entrenamiento se hizo con longitud maxima de 3072 tokens.
- Codificador visual congelado: la interpretacion de imagenes depende por completo del modelo base y no se ha ajustado a informes de laboratorio.
- Riesgo de alucinacion: en LabReportBench v1 la metrica de hallazgos alucinados es 0,000, pero la evaluacion es sobre datos sinteticos y con un unico intento por informe; no garantiza ausencia de alucinaciones en produccion.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse la atribucion y la advertencia de no uso clinico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Adopcion muy baja: 15 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte y validacion externa es minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-30b
- Adaptador LoRA: https://huggingface.co/kantesti/insight-2-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Benchmark LabReportBench v1: https://huggingface.co/datasets/kantesti/LabReportBench
- Leaderboard de LabReportBench: https://huggingface.co/spaces/kantesti/LabReportBench-leaderboard
- Resultados crudos de LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench-results
- Pagina del modelo en kantesti.net: https://www.kantesti.net/open-source/kantesti-30b/
- Pagina de LabReportBench en kantesti.net: https://www.kantesti.net/open-source/labreportbench/
- Todos los modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Capa de seguridad basada en reglas (Insight 1 26B): https://huggingface.co/kantesti/insight-1-26b
