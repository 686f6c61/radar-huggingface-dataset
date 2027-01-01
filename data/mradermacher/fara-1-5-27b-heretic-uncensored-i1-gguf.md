# mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-i1-GGUF es una cuantizacion GGUF realizada por mradermacher sobre el modelo FerroLoop/Fara-1.5-27B-Heretic-Uncensored, una variante decensurada y "abliterada" de un modelo vision-language de 27B orientado a computer-use y automatizacion de navegador (web-agent, CUA). El modelo base procede de la familia Fara y ha sido modificado por FerroLoop aplicando tecnicas de abliteracion y "capability healing" mediante LoRA, con el objetivo de eliminar los rechazos de seguridad del modelo original manteniendo sus capacidades de agente. El repositorio actual ofrece unicamente pesos cuantizados en formato GGUF generados con imatrix, listos para su uso con llama.cpp y derivados. Es relevante porque permite ejecutar localmente un modelo de 27B especializado en interaccion visual y automatizacion de navegador en hardware consumer, con licencia MIT y calidad razonable a partir de cuantizaciones Q4. El repositorio no incluye la model card completa del modelo base, por lo que muchos datos tecnicos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer multimodal vision-language por los tags y el archivo mmproj, sin confirmar) |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (segun la lista de quants del repo) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (imatrix) y archivo imatrix.gguf; el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card de este repositorio. Los tags indican que es un modelo multimodal de vision-lenguaje con capacidades de computer-use (CUA), web-agent y automatizacion de navegador, y que el modelo base ha sido sometido a abliteracion (eliminacion de rechazos) y a tecnicas de "capability healing" y "authorization healing" mediante LoRA para recuperar capacidades tras el proceso de decensurado. El repositorio actual solo contiene cuantizaciones GGUF generadas con imatrix (cuantizacion ponderada con importancia) a partir de FerroLoop/Fara-1.5-27B-Heretic-Uncensored. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la model card disponible.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Capacidades multimodal de vision-lenguaje (segun tags "multimodal" y "vision-language").
- Computer-use (CUA): interaccion con interfaz grafica de usuario.
- Agente web y automatizacion de navegador (web-agent, browser-automation).
- Razonamiento de agente multi-paso (tag "agent", "magentic").
- Modelo decensurado/abliterado: no aplica rechazos de seguridad del modelo original.
- Soporte de cuantizacion GGUF con imatrix para despliegue local.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Automatizacion de tareas de navegador en local: el modelo puede operar como web-agent para rellenar formularios, extraer datos de paginas y ejecutar flujos de varios pasos; la version GGUF permite ejecutarlo en estaciones de trabajo con GPU consumer sin depender de APIs externas.
- Investigacion en seguridad de agentes y red teaming: al ser una variante decensurada, sirve para estudiar comportamientos de agentes sin las restricciones del modelo original, por ejemplo en evaluaciones de alineacion y resistencia a jailbreaks.
- Prototipado de asistentes de escritorio con control de interfaz: el modelo puede integrarse en pipelines de computer-use para automatizar tareas repetitivas de GUI en entornos controlados y aislados.
- Despliegue en entornos air-gapped: los quants GGUF de 7,8 a 19,4 GB permiten ejecutar el modelo sin conexion externa, algo util en entornos donde no se permite enviar datos a la nube.
- Generacion de scripts de automatizacion de navegador: dado su entrenamiento en browser-automation, puede generar acciones Playwright/Selenium como punto de partida para revision humana.
- Evaluacion comparativa de variantes abliteradas: permite comparar el impacto de la abliteracion sobre las capacidades de agente (tags capability-healing, authorization-healing) frente al modelo original Fara.
- Pruebas de concepto de agentes magentic: util para experimentar con patrones de orquestacion multi-agente en local con un modelo de 27B cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia segun cuantizacion, tamanos de archivo del repo):
  - IQ1_S / IQ1_M: 7,8-8,3 GB, apto para GPUs de 8-10 GB.
  - IQ2_XXS a Q2_K: 9,0-11,2 GB, apto para GPUs de 12 GB (RTX 3060 12 GB, RTX 4070).
  - IQ3_XXS a Q3_K_M: 11,6-13,6 GB, apto para 16 GB.
  - IQ3_M a IQ4_XS: 12,9-15,4 GB, apto para 16 GB; Q4_0 / Q4_K_S / Q4_K_M: 15,6-16,8 GB, ambito ideal de 24 GB (RTX 3090, RTX 4090).
  - Q5_K_S / Q5_K_M: 18,8-19,4 GB, para 24 GB o 32 GB.
  - Q6_K: tamano no listado en el extracto; probablemente en el rango de 21-23 GB, para 24 GB justo o 32 GB.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M o Q5; A100 40/80 GB o H100 para Q6_K y versiones sin cuantizar; RTX 3060 12 GB o RTX 4070 para Q2/IQ2.
- Cabe en consumer GPU: si, desde IQ2_XXS (9 GB) hasta Q5_K_M (19,4 GB), segun la VRAM disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, koboldcpp; vLLM y TGI requieren safetensors y no consumen GGUF directamente.
- Nota: este es un modelo de vision, por lo que requiere el archivo mmproj correspondiente, disponible en el repositorio estatico de mradermacher (Fara-1.5-27B-Heretic-Uncensored-GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos directamente comparables en la informacion proporcionada. Alternativas plausibles en la misma categoria (vision-language de ~27B para computer-use) serian otras variantes Fara y modelos web-agent de la misma familia, pero no hay datos verificables en la informacion recibida para construir una comparativa con numeros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored-i1-GGUF (este) | 27B (segun nombre) | no disponible | MIT | Hugging Face, GGUF |
| FerroLoop/Fara-1.5-27B-Heretic-Uncensored | 27B (segun nombre) | no disponible | MIT (segun este repo) | Hugging Face, safetensors |
| Fara-1.5-27B-Heretic-Uncensored-GGUF (static) | no disponible | no disponible | no disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Modelo abliterado/decensurado: se han eliminado los rechazos de seguridad, por lo que puede generar contenido que los modelos alineados bloquean; no es apto para produccion sin capas adicionales de moderacion.
- Alucinacion: los modelos abliterados pueden degradar la coherencia; la model card no reporta datos de evaluacion que lo confirmen, pero es un riesgo conocido.
- Solo ingles: la model card declara unicamente idioma "en"; el castellano no esta soportado oficialmente.
- Sin datos de contexto: se desconoce la ventana maxima, lo que complica planificar tareas de navegador de varios pasos.
- Cuantizaciones muy bajas (IQ1/IQ2): la propia model card advierte "for the desperate", "mostly desperate", "lower quality" y "very low quality"; no recomendables para uso serio.
- Es un modelo de vision: sin el archivo mmproj adecuado no funcionan las capacidades de imagen; el mmproj esta en el repositorio estatico.
- Licencia MIT heredada del modelo base: no se puede verificar independientemente que todas las condiciones de la licencia del modelo Fara original sean compatibles con la redistribucion; se recomienda revisar el modelo base antes de uso comercial.
- El recuento de parametros es "sin verificar" segun la plataforma; el tamano del repo (305,8 GB) corresponde a la suma de todas las cuantizaciones, no a un unico peso.
- La model card de este repositorio no contiene informacion sobre sesgos, benchmarks ni contexto; la ficha original del modelo base no estaba disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-27B-Heretic-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
