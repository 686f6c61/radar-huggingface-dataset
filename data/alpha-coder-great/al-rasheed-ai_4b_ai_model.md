# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen
Al-Rasheed-Ai_4b_ai_model es una cuantizacion en GGUF (formato Q4_K_M) del modelo base sherif1313/3arabLM-4B-islamic-v2, publicada por el usuario alpha-coder-great el 18 de noviembre de 2026 y actualizada el 30 de diciembre de 2026. El modelo esta orientado a la generacion de texto en arabe con enfasis en conocimiento islamico clasico: fiqh, tafsir, hadith, aqeedah y gramatica arabe (nahw), con referencias al corpus de Shamela.

El proyecto se presenta como "Al-Rasheed-AI, The Islamic Companion", un asistente de IA islamico pensado para ejecutarse de forma local y sin conexion (offline) en dispositivos Android, con un enfasis explicito en estudiantes de escuela, madrasa y universidad de Pakistan y de la comunidad musulmana global con acceso limitado o poco fiable a internet. Incluye un Modelfile de Ollama con un system prompt extenso en ingles que fija la identidad del asistente y reglas anti-alucinacion sobre citas coranicas, numeros de sura y aleya y grados de autenticidad de hadices.

Con 4B parametros y un contexto configurado de 8192 tokens en el Modelfile, el modelo es relevante ahora por su enfoque en despliegue local de bajo coste (repo de 2,7 GB, cuantizacion 4 bits) y por la escasez de modelos arabes especializados en dominio islamico que se puedan ejecutar en hardware de consumo. El autor ha publicado tambien variantes previas bajo el nombre QuranGuide, de las que este modelo deriva segun la propia documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "Llama 3 architecture" en el system prompt, sin detallar la arquitectura real del modelo base) |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base 3arabLM-4B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 8192 tokens (valor configurado en el Modelfile); longitud nativa de entrenamiento no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Arabe (tag `ar` en la model card y en los tags); se menciona ingles solo en metadatos de una seccion secundaria |
| Licencia | Apache 2.0 (metadatos de Hugging Face); la model card contiene una seccion con `license: other` para los artefactos GGUF, lo que supone una inconsistencia |
| Formato de pesos | GGUF (tambien metadatos de transformers en el repo) |

## Arquitectura y entrenamiento
No se han publicado detalles tecnicos de la arquitectura en la informacion disponible. El modelo es una cuantizacion Q4_K_M de sherif1313/3arabLM-4B-islamic-v2, un modelo de 4B parametros orientado al arabe islamico; la model card no documenta el tipo de transformer, el mecanismo de atencion, ni si hubo RLHF, DPO o ajuste por instrucciones en el modelo base o en la islapa. El propio README indica que el modelo "esta construido sobre la arquitectura Llama 3", pero se trata de una afirmacion dentro de un system prompt y no de una especificacion tecnica verificada.

Los datos de entrenamiento no estan disponibles: no se indica numero de tokens, composicion del dataset ni proceso de alineacion. Los tags mencionan "shamela" (biblioteca digital de textos arabes clasicos) y terminos de dominio islamico (fiqh, tafsir, hadith, aqeedah, nahw), lo que sugiere que el modelo base se ajusto sobre corpus de patrimonio arabe islamico, pero no se proporciona trazabilidad del dataset. El autor publica un Modelfile para Ollama con `temperature 0.3` y `num_ctx 8192` para la variante islamica, y `temperature 0.7` y `num_ctx 8192` para una variante heredada de QuranGuide, con un system prompt en ingles de mas de 40 lineas que define identidad y directrices anti-alucinacion.

## Capacidades
- Generacion de texto en arabe, con sesgo hacia conocimiento islamico clasico (fiqh, tafsir, hadith, aqeedah, nahw).
- Respuestas a preguntas academicas, cientificas, matematicas y de programacion segun el system prompt, manteniendo perspectiva islamica cuando resulta relevante (segun la model card, no verificado con benchmarks).
- Modelfile para Ollama con system prompt de identidad ("Al-Rasheed-AI") y reglas anti-alucinacion sobre citas coranicas, numeros de sura y aleya y grados de autenticidad de hadices.
- Distincion declarada entre citas directas, traducciones, interpretaciones y explicaciones personales.
- Reconocimiento explicito de incertidumbre y recomendacion de consultar a eruditos para dictamenes complejos (siempre segun el system prompt, no verificado).
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al arabe en los metadatos; el system prompt esta en ingles.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso
- Asistente de estudio islamico en Android offline: el modelo se distribuye en GGUF Q4_K_M (2,7 GB de repo) y un Modelfile para Ollama con `num_ctx 8192`, lo que permite responder dudas sobre fiqh, tafsir o aqeedah sin conexion en dispositivos moviles, que es el objetivo explicito del proyecto.
- Apoyo en madrasas y escuelas con conectividad intermitente: estudiantes con acceso limitado a internet pueden hacer consultas repetidas sobre gramatica arabe (nahw) o terminologia islamica; el modelo se ejecuta localmente tras una descarga unica.
- Prototipado de aplicaciones de conocimiento religioso: desarrolladores que necesitan un asistente en arabe pueden cargar el GGUF en llama.cpp u Ollama y construir una interfaz conversacional sobre el system prompt ya definido por el autor.
- Busqueda asistida de referencias coranicas: el system prompt exige no inventar numeros de sura y aleya y distinguir citas de interpretaciones; el modelo puede usarse como primer nivel de consulta, siempre con verificacion humana posterior.
- Generacion de explicaciones en arabe de conceptos de fiqh para materiales educativos: util como borrador para docentes que revisan y validan el contenido religioso.
- Evaluacion de cuantizaciones: al ser una publicacion Q4_K_M de un modelo base de 4B, sirve para medir la degradacion de calidad frente al original en tareas de arabe clasico y dominio islamico.
- Integracion en demos de IA local: el repo incluye un Modelfile ejecutable con `ollama run` y una aplicacion web asociada, lo que facilita pruebas de concepto de asistentes de dominio especifico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,5-3 GB para el GGUF Q4_K_M de 4B parametros; el repo completo ocupa 2,7 GB.
- GPU recomendadas: no hay datos de rendimiento publicados. Por tamano, cabria en GPU de consumo de gama media (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- Cabe en consumer GPU: si, para cualquier GPU con 4 GB o mas de VRAM en cuantizacion Q4_K_M; tambien en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama y llama.cpp (documentados en los tags y en el Modelfile); tambien transformers segun la libreria declarada; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares
Los datos de los modelos alternativos de la misma categoria y tamano (4B orientados a arabe islamico) no estan disponibles en la informacion proporcionada, por lo que no es posible construir una comparativa con cifras verificables. Unico punto de referencia disponible: el propio modelo base sherif1313/3arabLM-4B-islamic-v2, del que este artefacto es una cuantizacion Q4_K_M; frente a el, la unica diferencia documentada es el formato (GGUF frente al original en transformers) y el empaquetado con system prompt para Ollama.

## Limitaciones y advertencias
- Inconsistencia de licencia: los metadatos de Hugging Face declaran Apache 2.0, pero una seccion de la model card para los artefactos GGUF indica `license: other`; conviene verificar la licencia aplicable antes de un uso comercial.
- No hay documentacion tecnica del modelo base ni del proceso de ajuste: sin numero de tokens, composicion del dataset ni metodo de alineacion, el riesgo de comportamiento no previsto en produccion es dificil de evaluar.
- Riesgo de alucinacion en contenido religioso: el propio system prompt advierte de ello y prohibe inventar versiculos, hadices y grados de autenticidad, lo que evidencia que el riesgo se ha observado; toda salida religiosa requiere verificacion humana.
- Sesgo de dominio: el modelo esta orientado al arabe y al conocimiento islamico; su rendimiento en ingles, castellano u otras lenguas no esta documentado y los datos de idiomas en los metadatos se contradicen entre secciones (`ar` frente a `en`).
- Contexto limitado a 8192 tokens en la configuracion de Ollama; no se documenta ventana nativa mayor.
- Documentacion del repositorio mezclada y no verificada: varias ramas `FROM` en el Modelfile corresponden a versiones distintas (incluida QuranGuide) y el README incluye mensajes de captacion de descargas poco tecnicos, lo que reduce la fiabilidad de la ficha.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, lo que limita su uso en pipelines de automatizacion.
- El autor declara que el modelo no sustituye a instituciones religiosas oficiales; para dictamenes (fatwas) exige consultar a eruditos cualificados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Modelo base: https://huggingface.co/sherif1313/3arabLM-4B-islamic-v2
- Variante Al-Rasheed-AI (GGUF) citada en la model card: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
