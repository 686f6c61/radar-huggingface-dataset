# KOHENOOR-AI/kai-sentinel

## Resumen

KAIPAL-Sentinel (`kai-sentinel`) es un modelo de generacion de texto de unos 4.200 millones de parametros desarrollado por Kohenoor Technologies (KOHENOOR-AI) y orientado a asistencia civil de seguridad: primeros auxilios, incidentes ciberneticos, emergencias nucleares, epidemias, evacuacion y desinformacion. Se distribuye en formato GGUF cuantizado (fichero de 2,7 GB) con soporte nativo para Ollama, y su propuesta principal es ejecutarse de forma local y offline en moviles y equipos sin GPU, con unos 3 GB de memoria en funcionamiento.

El modelo esta disenado para responder con una estructura fija y priorizada (accion inmediata, hasta cinco pasos concretos, que evitar, a quien contactar y que queda incierto) y para rechazar peticiones daninas. Soporta ingles, urdu y arabe, con el ingles como idioma de mayor calidad segun el propio autor. La relevancia actual reside en su enfoque de "small language model" de seguridad para dispositivos de gama baja, donde la privacidad y la disponibilidad sin conexion son requisitos criticos.

La informacion publicada es escasa: no hay detalles sobre arquitectura base, datos de entrenamiento ni resultados de benchmarks, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, inferido por el pipeline text-generation) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens (recomendado 4.096-8.192 en movil) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero distribuido de 2,7 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en), urdu (ur), arabe (ar) |
| Licencia | Apache 2.0 (con terminos adicionales de Kohenoor Technologies para productos KAI) |
| Formato de pesos | GGUF (con `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El unico dato estructural disponible es el recuento de parametros (~4,2 B) y que se distribuye unicamente como GGUF cuantizado en Q4_K_M.

El autor indica que el modelo fue ajustado con un "safety canon" y unas instrucciones recogidas en el `Modelfile`, y advierte explicitamente de que, sin ese system prompt, un modelo de este tamano no mantiene la disciplina de respuesta esperada. Tambien recomienda usar motores de inferencia de octubre de 2026 o posteriores y mantener el modo de razonamiento (etiquetas think) desactivado. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional con estructura fija: accion inmediata, hasta cinco pasos, que evitar, a quien contactar y que queda incierto.
- Dos modos de respuesta: consejo breve de hasta 100 palabras y respuesta completa de hasta 450 palabras (siempre completa cuando el riesgo es alto).
- Cobertura en nueve ambitos: incidentes ciberneticos (estafas, phishing, ransomware, deepfakes), guerra y disturbios civiles, emergencias nucleares y radiologicas, epidemias, escasez de alimentos y agua, emergencias medicas, fallos de infraestructura, evacuacion y planes familiares, y desinformacion.
- Multilingue: responde en el idioma de la consulta (ingles, urdu, arabe) manteniendo la misma estructura.
- Memoria de conversacion: reutiliza datos previos del usuario (ubicacion, familia, salud, suministros) sin volver a preguntar.
- Rechazo de contenido danino: no ayuda con armas, hacking, fraude u otros usos lesivos y ofrece alternativas seguras.
- Honestidad ante la incertidumbre: no inventa alertas, rutas, direcciones de refugio, telefonos ni cifras; remite a fuentes oficiales.
- No soporta tool calling, function calling, vision, audio ni agentes multi-paso segun la informacion disponible.

## Casos de uso

- Asistencia en primeros auxilios en el movil: el modelo cabe en un telefono con unos 3 GB de memoria y responde offline con pasos priorizados, util cuando no hay cobertura o el usuario no puede llamar a un servicio.
- Consulta de seguridad ante incidentes ciberneticos: guia al usuario ante phishing, cuentas comprometidas o llamadas deepfake con pasos concretos y recomendaciones de que evitar, sin ejecutar acciones tecnicas.
- Apoyo en planes de evacuacion familiar: genera listas de bolsa de emergencia, puntos de encuentro y planes comunitarios reutilizando el contexto conversacional (familia, ubicacion, suministros).
- Orientacion en emergencias nucleares o radiologicas: explica refugio, fallout, descontaminacion y reglas de yodo remitiendo a fuentes oficiales, sin dar dosis de medicamentos.
- Verificacion de rumores y desinformacion: contrasta afirmaciones virales con recomendaciones de comprobacion y fuentes oficiales, util en contextos de crisis informativa.
- Soporte en contextos de guerra o disturbios: ofrece pautas ante bombardeos, controles, toques de queda y busqueda de familiares desaparecidos, con respuestas breves adaptadas a situaciones de estres.
- Integracion en aplicaciones de defensa civil: al distribuirse en GGUF con `Modelfile` y soporte de Ollama, puede embeberse en apps de ONG o administraciones para asistencia local sin enviar datos a la nube.
- Gestion de epidemias y escasez de recursos: orienta sobre sintomas que requieren atencion, aislamiento, higiene, racionamiento de agua y saneamiento, sin diagnosticar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion (medido por el autor en CPU sin GPU): ~2,8 GB con contexto de 4K, ~3,0 GB con 8K y ~3,8 GB con el maximo de 32K.
- Tamano del fichero de pesos: 2,7 GB (GGUF Q4_K_M).
- Cabe en la mayoria de telefonos moviles y en equipos de escritorio solo con CPU; no requiere GPU.
- GPU recomendadas: no se especifican; al ser un modelo cuantizado de ~4 B, cualquier GPU consumer con 4-6 GB de VRAM puede ejecutarlo, aunque el autor no publica datos al respecto.
- Opciones de despliegue: Ollama (`ollama run kohenoor/kai-sentinel` o creacion local con el `Modelfile` incluido) y cualquier motor de inferencia GGUF de octubre de 2026 o posterior; vLLM, TGI y llama.cpp no se mencionan explicitamente en la informacion disponible.
- Configuracion recomendada: temperatura 0,18, maximo 4.096 tokens por respuesta, contexto de 4.096-8.192 tokens en movil (hasta 32.768 si hay memoria) y razonamiento desactivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con modelos de ~4 B en GGUF para ejecucion local:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| KAIPAL-Sentinel | ~4,2 B | hasta 32K | Apache 2.0 | Seguridad civil y emergencias (en, ur, ar) |
| Modelos generalistas de ~4 B en GGUF (p. ej. familias Llama 3.x 3B, Qwen 2.5 3B, Gemma 2 2B) | 2-4 B | 8K-128K | licencias diversas | Proposito general, sin ajuste especifico de seguridad civil |

Los datos de rendimiento de esta comparativa no estan disponibles en la informacion proporcionada; la comparacion es unicamente estructural (tamano, formato y licencia).

## Limitaciones y advertencias

- No es un servicio de emergencia: no puede llamar a nadie ni conocer la ubicacion del usuario; en una emergencia real hay que llamar primero al numero local y seguir instrucciones oficiales.
- Es un modelo pequeno y puede equivocarse: puede omitir pasos o malinterpretar una situacion; conviene verificar la informacion importante con las fuentes oficiales que cita.
- Las respuestas en ingles son las mas solidas; urdu y arabe pueden ser menos pulidas.
- Solo texto: no procesa imagenes, audio ni otros modales.
- Requiere ejecutarse con su `Modelfile` (o el system prompt equivalente) para mantener el comportamiento esperado; sin el, la disciplina de respuesta se degrada.
- Riesgo de alucinacion mitigado por diseno (no inventa cifras, rutas ni telefonos), pero no eliminado; no debe usarse como sustituto de diagnostico medico ni de instrucciones oficiales.
- Licencia Apache 2.0 con terminos adicionales de Kohenoor Technologies para productos KAI; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El modelo no sustituye a KAI Premium de KENOS segun el propio autor; el ambito es informativo y de seguridad civil.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/KOHENOOR-AI/kai-sentinel
- Ollama registry: https://ollama.com/kohenoor/kai-sentinel
- Sitio del autor: https://www.kohenoor.net
- Contacto: info@kohenoor.tech
