# mradermacher/Seg2Click-Qwen3-VL-2B-GGUF

## Resumen

Seg2Click-Qwen3-VL-2B-GGUF es la version cuantizada en formato GGUF del modelo Seg2Click-Qwen3-VL-2B, un modelo de vision-lenguaje de aproximadamente 1.720 millones de parametros orientado a grounding visual y GUI grounding (localizacion de elementos de interfaz a partir de imagenes y texto). El modelo base fue publicado por jcwang0602 y esta construido sobre la familia Qwen3-VL-2B; esta variante GGUF ha sido generada por mradermacher, conocido por producir cuantizaciones listas para usar en llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal especializado en grounding de acciones e interfaces en hardware de consumo, mediante cuantizaciones que van desde 0,9 GB (Q2_K) hasta 1,9 GB (Q8_0), ademas del fichero mmproj para el proyector multimodal. El modelo esta etiquetado con las tareas `gui-grounding`, `visual-grounding`, `action-mask` y `seg2click`, lo que indica un enfoque especifico en la prediccion de clics o regiones de accion sobre capturas de pantalla.

La licencia es CC-BY-NC-4.0, por lo que su uso comercial esta restringido. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la informacion proporcionada, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-VL-2B (multimodal vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 1.720.038.400 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en); no se detallan otros idiomas |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base jcwang0602/Seg2Click-Qwen3-VL-2B se construye sobre Qwen3-VL-2B, un modelo multimodal de vision-lenguaje de 2.000 millones de parametros de la familia Qwen3-VL. Las etiquetas indican especializacion en grounding visual y GUI grounding, con soporte de action-mask y seg2click, lo que sugiere un entrenamiento orientado a predecir regiones o puntos de click sobre imagenes de interfaz. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO.

Esta variante ha sido cuantizada por mradermacher en formato GGUF estatico, manteniendo el proyector multimodal en ficheros separados (mmproj-Q8_0 y mmproj-f16). No se dispone de detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion linear.

## Capacidades

- Grounding visual: localizacion de objetos o regiones en imagenes a partir de instrucciones en lenguaje natural.
- GUI grounding: identificacion de elementos de interfaz (botones, campos, iconos) en capturas de pantalla.
- Prediccion de acciones tipo click (seg2click) sobre interfaces graficas.
- Generacion de action-mask: representacion de regiones de accion sobre la imagen.
- Procesamiento multimodal imagen-texto en formato conversacional (`conversational` en los tags).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte multilingue: no se documenta mas alla del ingles.
- Tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso

- Automatizacion de agentes GUI: el modelo puede identificar el elemento de una interfaz sobre el que debe hacer clic un agente a partir de una captura de pantalla y una instruccion, integrandose en bucles de automatizacion de tareas de escritorio.
- Testing de interfaces: generacion de puntos de accion para pruebas end-to-end sobre aplicaciones web o moviles, reduciendo la dependencia de selectores CSS o XPath.
- Accesibilidad: localizacion de controles de interfaz para asistentes que ayuden a personas con dificultades motoras a interactuar con pantallas mediante instrucciones en lenguaje natural.
- RPA (robotizacion de procesos): sustituto o complemento de tecnicas de vision clasica para localizar campos y botones en flujos de negocio.
- Asistencia en escritorio remoto: identificacion de elementos en capturas para guiar al usuario o automatizar acciones repetitivas.
- Investigacion en grounding visual: punto de partida para experimentos con modelos multimodales pequenos desplegables en local, gracias a las cuantizaciones de 0,9-1,9 GB.
- Prototipado con llama.cpp: integracion rapida en entornos de desarrollo que ya usan GGUF para modelos de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso del fichero GGUF):
  - Q2_K: ~0,9 GB.
  - Q3_K_S a Q3_K_L: ~1,0-1,1 GB.
  - IQ4_XS: ~1,1 GB.
  - Q4_K_S y Q4_K_M: ~1,2 GB.
  - Q5_K_S y Q5_K_M: ~1,3-1,4 GB.
  - Q6_K: ~1,5 GB.
  - Q8_0: ~1,9 GB.
  - f16: ~3,5 GB.
- Proyector multimodal: mmproj-Q8_0 ~0,5 GB; mmproj-f16 ~0,9 GB.
- GPU recomendadas: no disponible en la informacion; por tamano, el modelo cabe en GPU de consumo con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060/4090) usando cuantizaciones Q4-Q8. Para f16 seria recomendable al menos 6-8 GB.
- Cabe en consumer GPU: si, con cuantizaciones Q2 a Q8_0.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (por ejemplo, llama-server); no se mencionan vLLM, TGI ni Ollama en la informacion disponible, aunque el formato GGUF es compatible con herramientas que lo soporten.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seg2Click-Qwen3-VL-2B-GGUF (este) | 1.720.038.400 | no disponible | no disponible | CC-BY-NC-4.0 | GGUF en Hugging Face |
| jcwang0602/Seg2Click-Qwen3-VL-2B (base) | ~2B | no disponible | no disponible | CC-BY-NC-4.0 | Pesos originales en Hugging Face |
| Alternativas de grounding GUI de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso comercial restringido; si se requiere uso comercial, debe consultarse la licencia del modelo base y del modelo Qwen3-VL-2B subyacente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; como modelo multimodal, puede generar coordenadas o elementos inexistentes en la imagen, por lo que conviene validar las predicciones en produccion.
- Limitaciones de contexto o idioma: solo se documenta ingles; no se especifica la longitud de contexto.
- Cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad del grounding; se recomienda Q4_K_M o superior para uso practico.
- El modelo es una cuantizacion estatica; no hay quants ponderados/imatrix disponibles segun la model card.
- Requiere fichero mmproj adicional para el procesamiento multimodal; sin el, el modelo no puede interpretar imagenes.
- Para produccion, debe verificarse el soporte completo de entrada multimodal en la herramienta de despliegue GGUF utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Seg2Click-Qwen3-VL-2B-GGUF
- Modelo base: https://huggingface.co/jcwang0602/Seg2Click-Qwen3-VL-2B
- Pagina de resumen de quants: https://hf.tst.eu/model#Seg2Click-Qwen3-VL-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitud de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
