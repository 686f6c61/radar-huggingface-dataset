# ambitionmagician/drbrentallenjensen-surgery-education

## Resumen

drbrentallenjensen-surgery-education es un modelo especializado en educacion quirurgica, publicado por el autor ambitionmagician (atribuido en la model card a Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un ajuste fino del modelo base HuggingFaceTB.SmolLM3-3B-Base (3.075.098.624 parametros) con un adaptador de especialidad fusionado en los pesos y posteriormente cuantizado a GGUF en formato Q4_K_M. Su proposito es responder preguntas sobre principios operatorios, anatomia quirurgica, tecnica esteril y cuidados perioperatorios.

El modelo esta pensado para ejecutarse de forma completamente offline en hardware convencional mediante llama.cpp u Ollama, sin dependencia de la nube ni de cuentas de usuario. Su interes practico radica en que es un ejemplo de ajuste fino hiperespecifico de un modelo pequeno: la model card reporta una mejora de F1 en un examen sintetico cerrado de educacion quirurgica (de 0,1593 en el modelo base a 0,3062 en el ajustado, delta +0,1469), con la advertencia explicita del autor de que dicha mejora demuestra aprendizaje sobre esa distribucion sintetica y no dominio real de la materia.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026. Su idioma declarado es unicamente ingles y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base; no se detalla en la informacion disponible si conserva atencion hibrida o decodificacion especulativa del modelo base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repositorio: 1,9 GB) |
| Modelo base | HuggingFaceTB/SmolLM3-3B-Base |
| Relacion con el modelo base | quantized (adaptador fusionado y cuantizado) |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B-Base, un transformer de 3.075.098.624 parametros. Sobre ese modelo base se ha fusionado un adaptador especializado en educacion quirurgica y el resultado se ha cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB de pesos). La model card no detalla la arquitectura interna del modelo base ni el procedimiento exacto de fusion del adaptador.

En cuanto al entrenamiento, la unica informacion disponible es la proporcionada por el autor: el conjunto de datos consistia en preguntas y respuestas sinteticas variadas, no en ejercicios con plantilla, y la evaluacion se realizo sobre un examen de educacion quirurgica cerrado, congelado y sellado antes del entrenamiento. El resultado reportado es una F1 de conjunto de tokens (token-set F1) de 0,1593 para el modelo base y 0,3062 para el ajustado, con un delta de +0,1469 (el umbral fijado era un delta mayor o igual a +0,05). El autor advierte que no se indica el uso de RLHF, DPO u otros metodos de alineacion, y que el delta acredita aprendizaje sobre la distribucion sintetica empleada, no maestria real en la materia.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de educacion quirurgica.
- Explicacion de conceptos de campo esteril: preparacion, lavado quirurgico, campo operatorio, cierre.
- Descripcion de hemostasia, manejo de tejidos y cicatrizacion de heridas.
- Desarrollo de la pausa de seguridad quirurgica de estilo OMS (timeout, recuento de instrumentos, verificacion).
- Respuestas en modo pregunta-respuesta, por ejemplo: "Why are instrument counts done out loud, twice?", "What makes a surgical incision heal well or badly?" o "How do surgeons control bleeding without cautery?".
- Ejecucion local y offline sin conexion a servicios externos.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso para agentes, vision, audio ni modo de pensamiento. No hay informacion sobre soporte multilingue aparte del ingles.

## Casos de uso

- Apoyo al estudio de estudiantes de medicina o personal en formacion quirurgica: el modelo puede responder preguntas conceptuales sobre tecnica esteril, hemostasia y cierre de heridas de forma local y sin coste de API, con la salvedad de que todo contenido debe verificarse frente a fuentes primarias.
- Simulacion de preguntas de repaso tipo examen: dado que el autor menciona un examen sintetico de referencia, el modelo puede usarse como generador de preguntas y respuestas de refuerzo para practicar conceptos basicos de educacion quirurgica.
- Rehearsal de la pausa de seguridad quirurgica de estilo OMS: el modelo puede explicar y desglosar los pasos de la pausa, util como material de repaso previo a simulaciones de equipo.
- Despliegue en entornos con conectividad restringida o sin acceso a la nube: al ejecutarse en llama.cpp u Ollama con un GGUF de 1,9 GB, puede correr en portatiles modestos para consulta de conceptos en aulas o talleres sin infraestructura externa.
- Base para experimentacion con ajuste fino especializado: investigadores que quieran reproducir el flujo adaptador + fusion + cuantizacion GGUF pueden usar este modelo como referencia de un caso real de especializacion de SmolLM3-3B, aunque sin resultados reproducibles publicados mas alla del examen sintetico.
- Prototipado de tutores conversacionales especificos de dominio en ingles: sirve como punto de partida para evaluar si un modelo de 3B cuantizado a Q4_K_M ofrece fluency suficiente en un nicho tecnico antes de invertir en modelos mayores o en mayor calidad de cuantizacion.

## Benchmarks y rendimiento

La unica metrica publicada es el resultado del examen sintetico cerrado de educacion quirurgica descrito en la model card:

| Metrica | Modelo base (SmolLM3-3B-Base) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 de conjunto de tokens (examen sintetico sellado de Surgery Education) | 0,1593 | 0,3062 | +0,1469 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se reportan comparaciones frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que se puede inferir con alrededor de 2,5-4 GB de VRAM o de memoria RAM en modo CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM efectivos para este archivo, como GTX 1650, RTX 3050, RTX 3060 o superiores. Tambien funciona en modo CPU puro via llama.cpp.
- GPU profesionales: no aplica como requisito; el modelo cabe holgadamente en A100, H100 o cualquier GPU de centro de datos, pero no las necesita.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF; Ollama (el autor ofrece el comando `ollama run ambitionmagician/drbrentallenjensen-surgery-education`); la etiqueta endpoints_compatible indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| drbrentallenjensen-surgery-education | 3,075 B | no disponible | GGUF Q4_K_M | Apache-2.0 | Especializado en educacion quirurgica, solo ingles, autor independiente |
| HuggingFaceTB/SmolLM3-3B-Base | 3,075 B | no disponible | safetensors | no disponible en esta ficha | Modelo base generalista sobre el que se construye el anterior |
| Alternativas especializadas en dominio clinico | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada para comparar |

No hay datos suficientes en la informacion disponible para comparar el rendimiento frente a otros modelos de la misma categoria o tamano.

## Limitaciones y advertencias

- **Riesgo de alucinacion elevado en dominio critico**: el propio autor advierte que el modelo "puede ser fluido y equivocado" (_"It can be fluent and wrong"_). No debe usarse como fuente de verdad medica.
- **Uso educacion, no consejo medico**: la model card indica explicitamente que el modelo es solo para educacion y no sustituye al entrenamiento quirurgico ni al juicio clinico. No debe emplearse en decisiones de atencion a pacientes.
- **Evaluacion limitada**: la unica metrica publicada (delta de F1 sobre un examen sintetico) demuestra aprendizaje sobre la distribucion sintetica, no dominio real de la materia. No hay benchmarks estandar ni evaluacion independiente.
- **Monolingue**: solo soporta ingles, lo que limita su uso en contextos hispanohablantes sin traduccion intermedia.
- **Longitud de contexto no documentada**: al no especificarse, no es seguro asumir el contexto del modelo base de 3B para tareas de contexto largo.
- **Cuantizacion Q4_K_M agresiva**: reduce el espacio en disco (1,9 GB) a costa de precision; puede degradar calidad frente a pesos originales en dominios con terminologia tecnica.
- **Sin datos de contacto real con la autoria**: el autor se presenta como investigador independiente, no como institucion medica acreditada; no se incluyen avales academicos o revision por pares.
- **Licencia Apache-2.0**: permite uso comercial y modificacion con las obligaciones habituales (incluir aviso de licencia y cambios); no obstante, el uso comercial en ambito clinico sin validacion independiente es responsabilidad del desplegador.
- **Sin descargas ni comunidad**: 0 descargas y 0 likes en el momento de la consulta implican ausencia de validacion comunitaria o issues reportados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-surgery-education
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-surgery-education
- Pro kits (Gumroad del autor): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
