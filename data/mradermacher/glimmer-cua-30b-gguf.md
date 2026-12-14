# mradermacher/Glimmer-CUA-30B-GGUF

## Resumen

Glimmer-CUA-30B-GGUF es la version cuantizada en formato GGUF del modelo Glimmer-CUA-30B, desarrollado originalmente por arihantbansal y convertido a GGUF por mradermacher. Se trata de un modelo de vision-lenguaje especializado en computer-use (CUA) y gui-grounding, es decir, en la interpretacion de capturas de pantalla e interfaces graficas para localizar elementos y ejecutar acciones sobre ellos. El modelo forma parte del ecosistema de la competicion HALO y emplea tecnicas de aprendizaje por refuerzo (GRPO) en su entrenamiento.

Con aproximadamente 27.850 millones de parametros, el modelo esta disenado para tareas de automatizacion de interfaces: identificar botones, campos de texto y otros componentes visuales, y traducir instrucciones en lenguaje natural a coordenadas y acciones sobre la pantalla. Esta orientado a un unico idioma, el ingles, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que la version GGUF permite ejecutar el modelo en hardware mas modesto mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en precision completa. Las cuantizaciones disponibles abarcan desde Q2_K hasta Q8_0, con tamanos que van de 10,8 GB a 29,7 GB, mas los ficheros mmproj necesarios para el procesamiento multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con proyeccion mmproj); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para el componente multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por las etiquetas y el nombre se deduce que es un modelo de vision-lenguaje (vision-language) orientado a computer-use y gui-grounding, con un componente de proyeccion multimodal (mmproj) que en el formato GGUF se distribuye como fichero separado. El modelo base es arihantbansal/Glimmer-CUA-30B y esta pensado para procesar imagenes de interfaces graficas junto con instrucciones textuales.

En cuanto al entrenamiento, la model card menciona el uso de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, y vincula el modelo a la competicion HALO. Se emplearon los datasets arihantbansal/glimmer-cua-train y arihantbansal/glimmer-cua-eval. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO citado.

## Capacidades

- Interpretacion de capturas de pantalla e interfaces graficas (gui-grounding): localizacion de elementos visuales como botones, campos y menus.
- Computer-use: traduccion de instrucciones en lenguaje natural a acciones sobre la interfaz.
- Procesamiento multimodal de imagen y texto (vision-lenguaje).
- Generacion de texto conversacional (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz (UI testing): el modelo puede localizar elementos en capturas de pantalla y verificar su presencia o posicion, integrandose en pipelines de pruebas end-to-end para validar regresiones visuales.
- Asistentes de escritorio controlados por lenguaje natural: dado que trabaja con capturas de pantalla, puede traducir ordenes como "pulsa el boton de guardar" a coordenadas concretas sobre la interfaz, habilitando agentes de automatizacion de escritorio.
- Rellenado automatizado de formularios: identificacion de campos de entrada en paginas web o aplicaciones y generacion de las acciones necesarias para completarlos, util en procesos de back-office.
- Accesibilidad: asistencia a usuarios con dificultades motoras o visuales para interpretar y operar interfaces mediante instrucciones en lenguaje natural.
- Automatizacion de flujos RPA (Robotic Process Automation): sustituto o complemento de los selectores fragiles de RPA clasicos, usando comprension visual de la interfaz para localizar elementos aunque cambie el DOM.
- Extraccion de informacion de pantallas: lectura de datos mostrados en aplicaciones legacy sin API para su volcado a sistemas modernos.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 10,8 GB en Q2_K), puede ejecutarse en estaciones de trabajo con GPU de consumo, lo que facilita prototipado local de agentes de computer-use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni el fichero mmproj):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
- Ficheros mmproj adicionales: 2,2 GB (Q8_0) o 3,9 GB (f16), necesarios para el procesamiento de imagenes.
- GPU recomendadas: no disponibles de forma especifica. Por tamano, las cuantizaciones Q4 requieren al menos ~17 GB, lo que encaja en GPUs de 24 GB (RTX 3090, RTX 4090) y en GPUs profesionales (A100, H100) para las cuantizaciones mayores.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas para cuantizaciones Q4 y superiores; las cuantizaciones Q2/Q3 podrian caber en GPUs de 12-16 GB, aunque con perdida de calidad.
- Opciones de despliegue: llama.cpp y frontends compatibles con GGUF (Ollama, LM Studio, entre otros). El uso multimodal requiere cargar el fichero mmproj correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables explicitamente identificados en la informacion proporcionada. Como referencia de categoria, se trata de un modelo de vision-lenguaje de ~28B parametros especializado en computer-use, pero no se aportan cifras que permitan una comparacion rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glimmer-CUA-30B-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Especializado en computer-use y gui-grounding |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como modelo generativo, puede producir coordenadas o acciones incorrectas sobre la interfaz; en computer-use esto puede traducirse en clics erroneos, por lo que se recomienda validacion y limites de seguridad en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (arihantbansal/Glimmer-CUA-30B) y de los datasets empleados.
- Cuantizaciones de baja precision (Q2_K, Q3) pueden degradar notablemente la precision en tareas de grounding, donde pequenos errores de coordenadas importan; se recomienda Q4_K_M o superior para uso real.
- El componente multimodal requiere cargar el fichero mmproj; sin el, el modelo no procesara imagenes.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el rendimiento real debe validarse en el caso de uso concreto.
- El repositorio original no registra descargas ni un pipeline declarado, lo que sugiere que el modelo es reciente o poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Glimmer-CUA-30B-GGUF
- Modelo base original: https://huggingface.co/arihantbansal/Glimmer-CUA-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/arihantbansal/glimmer-cua-train
- Dataset de evaluacion: https://huggingface.co/datasets/arihantbansal/glimmer-cua-eval
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Glimmer-CUA-30B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
