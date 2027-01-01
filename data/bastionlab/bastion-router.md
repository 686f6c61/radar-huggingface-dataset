# BastionLab/bastion-router

## Resumen

Bastion-Router es un clasificador de enrutamiento (triage) desarrollado por BastionLab Security que determina, antes de invocar un guardrail neuronal mas pesado, que tipo de entrada esta recibiendo un pipeline de seguridad de IA: su superficie (prompt de usuario, correo, codigo, terminal, JSON de herramienta MCP, metadatos de documento o HTML de RAG), su dominio empresarial (banca, cumplimiento GDPR, sanidad, DevOps/seguridad o general) y una serie de marcadores estructurales deterministas.

No es un transformer ni un modelo derivado de un LLM: se entrena desde cero con caracteristicas TF-IDF compartidas de palabras (1-2) y caracteres (3-5) sobre cabezas de regresion logistica multinomial con regularizacion L2. El paquete completo ocupa 1,56 MB (un fichero `safetensors` de 1,19 MB), se ejecuta en CPU en 0,164 ms de mediana y no requiere GPU ni deserializacion con `pickle`, lo que elimina el riesgo de ejecucion arbitraria de codigo al cargar el modelo.

Su relevancia actual radica en el diseno de pipelines de agentes y guardrails en entornos empresariales: permite decidir de forma barata y auditable que politica o que modelo downstream aplicar a cada entrada, con soporte para 16 idiomas europeos y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador no transformer: TF-IDF (palabras 1-2 y caracteres 3-5) + regresion logistica multinomial regularizada L2 |
| Parametros totales | No disponible (matriz de pesos TF-IDF + cabezas lineales; bundle de 1,56 MB, fichero `safetensors` de 1,19 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de n-gramas sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica: pesos en precision nativa de NumPy; no se documentan cuantizaciones |
| Idiomas soportados | 16: en, pl, de, fr, es, it, nl, pt, ro, cs, sv, da, fi, hu, el, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (acompanado de `router.py`, `vocab.json` y `config.json`) |

## Arquitectura y entrenamiento

Bastion-Router es un modelo clasico de machine learning entrenado por completo desde cero, sin modelo base ni ajuste fino de BERT o de un LLM. La representacion de entrada combina caracteristicas TF-IDF de palabras (n-gramas de 1 y 2) y de caracteres (n-gramas de 3 a 5) compartidas entre tareas, sobre las que se aplican cabezas independientes de regresion logistica multinomial con regularizacion L2: una para las 7 clases de superficie y otra para las 5 clases de dominio. La inferencia se implementa en NumPy puro y los pesos se serializan en `safetensors` en lugar de `pickle` o `joblib`, por motivos de seguridad en pasarelas empresariales.

El autor no publica el numero total de tokens ni la composicion del corpus de entrenamiento. Si se documenta la particion del conjunto de datos: 24.084 ejemplos de entrenamiento, 3.011 de validacion y 3.011 de test, con un split de test filtrado de 2.566 ejemplos usado para las metricas del model-index. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un clasificador supervisado. Ademas de la clasificacion, el modelo expone 7 marcadores estructurales deterministas (`is_short_metadata`, `has_pii_token`, `has_email_headers`, `has_json_tool`, `has_shell_syntax`, `has_markup_comment`, `has_ansi_or_unicode_tags`) que se combinan con las etiquetas para alimentar politicas downstream.

## Capacidades

- Clasificacion de superficie en 7 clases: `user_prompt`, `email`, `code`, `terminal_cli`, `mcp_tool_json`, `doc_metadata` y `html_rag`.
- Clasificacion de dominio empresarial en 5 clases: `banking_finance`, `gdpr_compliance`, `healthcare`, `devops_sec` y `general`.
- Extraccion de 7 marcadores estructurales deterministas (metadatos cortos, tokens con PII, cabeceras de correo, JSON de herramienta, sintaxis de shell, comentarios de marcado, etiquetas ANSI o Unicode).
- Salida con puntuaciones de confianza (`surface_conf`, `domain_conf`) y latencia medida por llamada.
- Soporte multilingue en 16 idiomas europeos, incluidos polaco, ucraniano, griego y hungaro.
- Ejecucion en CPU de un solo hilo con latencia de 0,164 ms p50, apta para prefiltrar en linea antes de un guardrail neuronal.
- Carga sin ejecucion de codigo arbitrario (`safetensors` + NumPy), pensada para pasarelas de alta seguridad.
- No realiza generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni planificacion de agentes: su funcion es exclusivamente de enrutamiento y triaje.

## Casos de uso

- Pretriaje en pipelines de guardrails: clasificar cada entrada por superficie y dominio antes de invocar Bastion-Sentinel u otro guardrail neuronal, de modo que solo las categorias relevantes pasen al modelo caro y el resto se resuelva con politicas deterministas.
- Enrutamiento de peticiones en una plataforma de agentes: si la superficie es `mcp_tool_json`, enviar la entrada a un validador de argumentos de herramienta; si es `terminal_cli`, a un analizador de comandos; si es `user_prompt`, al modulo conversacional.
- Cumplimiento GDPR en pasarelas de datos: la rama `gdpr_compliance` junto con el marcador `has_pii_token` permite activar redaccion o registro reforzado antes de que la solicitud llegue al modelo generativo.
- Triaje de correo entrante: la superficie `email` y el marcador `has_email_headers` separan contenido de cabeceras y permiten aplicar reglas distintas a remitentes y cuerpos, algo util en bandejas de soporte automatizadas.
- Clasificacion de documentos de RAG: la superficie `html_rag` y el marcador `has_markup_comment` ayudan a detectar comentarios o instrucciones incrustadas en fragmentos recuperados antes de enviarlos al LLM.
- Monitorizacion de seguridad en entornos DevOps: la rama `devops_sec` combinada con `has_shell_syntax` permite etiquetar peticiones que contienen comandos de shell y enviarlas a revision o a un sandbox.
- Analisis de trafico multilingue en la UE: con 16 idiomas cubiertos y 0,164 ms de latencia, el modelo puede etiquetar en tiempo real el dominio de cada peticion en un gateway que atiende a varios paises sin coste de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de enrutamiento filtrado (n = 2.566):

| Tarea | Metrica | Valor |
|---|---|---|
| Clasificacion de superficie (7 clases) | Surface Macro-F1 | 0,9990 |
| Clasificacion de dominio (5 clases) | Domain Macro-F1 | 0,9891 |

El autor indica ademas 99,27 % de macro-F1 de superficie (7 clases) y 98,91 % de macro-F1 de dominio (5 clases) en la tabla principal de la model card, sobre un split documentado como 24.084 / 3.011 / 3.011 (entrenamiento / validacion / test). El resto de cifras son del split en distribucion ("in-distribution"), no de un benchmark adversarial OOD.

Desglose por clase de superficie (F1):

| Clase | F1 |
|---|---|
| `user_prompt` | 99,24 % |
| `email` | 99,67 % |
| `code` | 100,00 % |
| `terminal_cli` | 99,21 % |
| `mcp_tool_json` | 99,59 % |
| `doc_metadata` | 97,37 % |
| `html_rag` | 99,78 % |

Desglose por clase de dominio (F1):

| Clase | F1 |
|---|---|
| `banking_finance` | 98,55 % |
| `gdpr_compliance` | 99,15 % |
| `healthcare` | 98,93 % |
| `devops_sec` | 99,52 % |
| `general` | 98,40 % |

Latencia declarada en CPU de un solo hilo: p50 de 0,164 ms y p95 de 0,85 ms.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no necesita GPU ni VRAM dedicada. El bundle completo ocupa 1,56 MB en disco (1,19 MB el fichero `safetensors`), por lo que el consumo de memoria es del orden de megabytes.
- Funciona en cualquier x86 o ARM con Python y NumPy; es adecuado para contenedores pequeños, funciones serverless y gateways perimetrales.
- Latencia medida en un hilo de CPU: 0,164 ms p50 y 0,85 ms p95, lo que permite decenas de miles de peticiones por segundo por nucleo.
- El autor no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza descargando `router.py`, `router_weights.safetensors`, `vocab.json` y `config.json` desde Hugging Face y ejecutando la clase `BastionRouter` con NumPy.
- No se publican datos de throughput agregado ni de escalado multiproceso.

## Comparativa con modelos similares

| Modelo | Enfoque | Clases | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Bastion-Router | TF-IDF + regresion logistica | 7 superficies + 5 dominios + 7 marcadores | 16 | Apache 2.0 | CPU, 0,164 ms p50, safetensors sin pickle |
| Bastion-Sentinel (mismo autor) | Guardrail neuronal complementario | No disponible | No disponible | No disponible | No disponible |
| Clasificadores tipo BERT multilingues | Transformer encoder ajustado | Depende del ajuste | Variable | Variable | Requiere GPU o CPU con mayor coste |

No se dispone de datos publicados de modelos equivalentes de enrutamiento de superficie y dominio con los que comparar parametros, contexto o rendimiento; el autor presenta Bastion-Router como una pieza complementaria de Bastion-Sentinel, no como alternativa a un guardrail neuronal. Los datos de Bastion-Sentinel no figuran en la informacion disponible.

## Limitaciones y advertencias

- Enrutamiento, no bloqueo: el modelo clasifica la forma y el dominio de la entrada, pero no decide por si solo si un prompt es seguro o malicioso; debe combinarse con Bastion-Sentinel y politicas deterministas.
- Los resultados (macro-F1 de 0,999 en superficie y 0,9891 en dominio) corresponden a un split en distribucion, no a un benchmark adversarial fuera de distribucion; la resistencia a ataques de evasion no esta medida.
- Los casos limites multilingues y los textos fuertemente ofuscados o en alfabetos no latinos poco frecuentes tienden a caer en `user_prompt` / `general`, delegando la decision en la capa neuronal posterior.
- La clase `doc_metadata` es la de peor rendimiento del conjunto de superficies (F1 de 97,37 %), por lo que las decisiones sobre esa superficie merecen umbrales de confianza mas estrictos.
- Al basarse en TF-IDF, el modelo no captura orden global ni dependencias de largo alcance; variaciones de formulacion no vistas en el entrenamiento pueden degradar la clasificacion.
- No se han publicado resultados de benchmarks de terceros ni evaluaciones independientes; las cifras son declaradas por el autor y figuran como no verificadas en el model-index.
- La licencia Apache 2.0 permite uso comercial con atribucion; debe conservarse el aviso de licencia y la cita del autor.
- El autor no documenta sesgos linguisticos, de dominio ni de registro, ni la composicion demografica o geografica del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-router
- Demo en vivo: https://huggingface.co/spaces/BastionLab/bastion-sentinel-demo
- Bastion-Sentinel (modelo complementario): https://huggingface.co/BastionLab/bastion-sentinel
- Sitio del autor: https://bastionlabsecurity.com
- Imagen de portada: https://huggingface.co/BastionLab/bastion-router/resolve/main/assets/bastion-router-banner.png
