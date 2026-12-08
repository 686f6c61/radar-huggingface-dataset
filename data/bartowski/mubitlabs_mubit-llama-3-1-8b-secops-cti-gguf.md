# bartowski/MubitLabs_Mubit-Llama-3.1-8B-SecOps-CTI-GGUF

## Resumen

Mubit-Llama-3.1-8B-SecOps-CTI es un ajuste fino (fine-tuning) del modelo Meta Llama 3.1 8B Instruct, desarrollado por MubitLabs y orientado especificamente a tareas de ciberinteligencia de amenazas (cyber threat intelligence, CTI) y operaciones de seguridad (SecOps). El modelo esta disenado para ayudar a analistas que trabajan con informes de amenazas y descripciones de vulnerabilidades, automatizando tareas como el mapeo de CVE a la causa raiz CWE, la prediccion de vectores CVSS v3.1 y la identificacion de tecnicas MITRE ATT&CK.

La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por bartowski, un conocido creador de cuantizaciones de la comunidad, generada con llama.cpp (release b13019) empleando imatrix para mejorar la calidad de las cuantizaciones de baja precision. El checkpoint original cuenta con 8.030.261.312 parametros y una ventana de contexto heredada de Llama 3.1 de 128.000 tokens, aunque la model card de esta version cuantizada no lo explicita.

La relevancia de este modelo radica en su especializacion: frente a un modelo generalista, ofrece respuestas alineadas con taxonomias de seguridad estandar (CWE, CVSS, ATT&CK) y se distribuye en cuantizaciones que van desde 4,57 GB (IQ4_XS) hasta 16,07 GB (bf16), lo que permite desplegarlo en hardware modesto. Esta pensado exclusivamente para ingles y bajo la licencia comunitaria de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card de esta version (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M (lista truncada en la card) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (safetensors en el checkpoint original) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B Instruct, con atencion por grupos (GQA) y el tokenizador de Llama 3.1. El ajuste fino se realizo sobre el dataset AI4Sec/cti-bench, segun declara el autor, lo que sugiere un entrenamiento supervisado orientado a tareas de CTI: mapeo de CVE a CWE, generacion de vectores CVSS v3.1 y clasificacion de tecnicas MITRE ATT&CK. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion no esta en el entrenamiento sino en la distribucion: bartowski ha generado cuantizaciones con llama.cpp b13019 usando imatrix (importance matrix), un procedimiento que calibra la cuantizacion con datos representativos para preservar mejor la calidad en precisiones bajas. La model card indica explicitamente que no se emplea decodificacion especulativa. El formato de prompt es el estandar de Llama 3.1 con cabeceras de rol (system, user, assistant).

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat Llama 3.1.
- Mapeo de CVE a la causa raiz CWE (identificacion de clases de debilidad).
- Prediccion de cadenas de vector CVSS v3.1 a partir de descripciones de vulnerabilidades.
- Identificacion de tecnicas MITRE ATT&CK en informes de amenazas.
- Analisis de informes de threat intelligence y descripciones de vulnerabilidades.
- Soporte de conversaciones multi-turno mediante el formato de cabeceras de rol.
- Capacidades heredadas del modelo base Llama 3.1 8B Instruct (generacion general, razonamiento basico), aunque el ajuste fino esta orientado a dominio de seguridad.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision y audio: no soportados (entrada solo de texto).

## Casos de uso

- Triaje de vulnerabilidades: dado un CVE recien publicado con su descripcion, el modelo propone la clase CWE correspondiente, lo que permite clasificar y priorizar el parcheo en un pipeline de gestion de vulnerabilidades.
- Puntuacion CVSS asistida: a partir del texto de una vulnerabilidad, el modelo genera un vector CVSS v3.1 que el analista revisa, reduciendo el tiempo de puntuacion manual en colas de cientos de CVEs.
- Enriquecimiento de informes de threat intelligence: al procesar un informe, el modelo identifica tecnicas ATT&CK mencionadas y las etiqueta, alimentando una base de conocimiento o un SIEM.
- Asistente de analista SOC: despliegue local en formato GGUF mediante llama.cpp u Ollama para responder preguntas sobre vulnerabilidades y amenazas sin enviar datos sensibles a la nube, algo critico en entornos de seguridad.
- Generacion de resumenes de boletines de seguridad: el modelo puede resumir avisos tecnicos y extraer los elementos accionables (producto afectado, severidad, tecnica de ataque) para equipos de operaciones.
- Formacion y simulacion: uso en entornos de entrenamiento de analistas junior, donde el modelo explica la relacion entre una debilidad CWE y su explotacion tipica descrita en ATT&CK.
- Clasificacion de tickets de seguridad: integrado en un sistema de ticketing, el modelo categoriza incidencias por tipo de debilidad o tecnica de ataque para enrutarlas al equipo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el modelo completo debe residir en memoria o en RAM del sistema):
  - bf16: ~16,07 GB de pesos; requiere GPU con 24 GB o mas (RTX 3090/4090, A10, L4 con holgura limitada).
  - Q8_0: ~8,54 GB; cabe en GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, A4000).
  - Q6_K / Q6_K_L: ~7,0-7,3 GB; cabe en GPU de 8-12 GB.
  - Q5_K_M: ~6,10 GB; cabe en GPU de 8 GB con margen ajustado.
  - Q4_K_M: ~5,10 GB; opcion por defecto recomendada por el autor, cabe en GPU de 8 GB (RTX 3060 Ti, RTX 4060) y en Mac con memoria unificada.
  - IQ4_XS: ~4,57 GB; la opcion mas ligera recomendada, apta para GPU de 6-8 GB.
- GPU recomendadas: A100/H100 para servicio de alta concurrencia en bf16; RTX 4090 para Q8_0 con contexto largo; RTX 3060 12 GB o RTX 4060 para Q4_K_M/IQ4_XS.
- Cabe en GPU de consumo: si, en todas las cuantizaciones Q4 y Q5; en Q6 y Q8 en tarjetas de 8-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui; vLLM y TGI requeririan los pesos safetensors del checkpoint original, no los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Llama-3.1-8B-SecOps-CTI (esta ficha) | 8B | No disponible en la card (base 128k) | CTI: CWE, CVSS, ATT&CK | llama3.1 | GGUF / safetensors |
| Meta Llama 3.1 8B Instruct | 8B | 128.000 tokens | Generalista | llama3.1 | safetensors, GGUF (comunidad) |
| Modelos CTI especializados de otros autores | No disponible | No disponible | CTI | Variable | Variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste fino frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion en la generacion de vectores CVSS, mapeos CWE y tecnicas ATT&CK: las salidas deben validarse por un analista antes de su uso operativo.
- La model card no documenta sesgos conocidos, datos de entrenamiento detallados ni evaluaciones de robustez.
- El ajuste fino sobre un dataset de dominio puede degradar capacidades generales del modelo base (olvido catastrofico); no se recomienda como modelo generalista.
- Licencia Llama 3.1 Community License: permite uso comercial con restricciones (por ejemplo, la clausula de usuarios mensuales superiores a 700 millones requiere licencia adicional de Meta) y obliga a incluir el aviso de licencia y la politica de uso aceptable.
- La model card de esta version cuantizada esta truncada en la lista de ficheros (termina en IQ3_M), por lo que pueden existir cuantizaciones adicionales no listadas aqui.
- El autor de la cuantizacion es bartowski, no MubitLabs; para reportar problemas del modelo conviene acudir al checkpoint original.
- No se documenta soporte de tool calling, por lo que integrarlo en pipelines de agentes requiere validacion manual.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/bartowski/MubitLabs_Mubit-Llama-3.1-8B-SecOps-CTI-GGUF
- Modelo base original: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-SecOps-CTI
- Dataset de entrenamiento: https://huggingface.co/datasets/AI4Sec/cti-bench
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Cuantizacion Q4_K_M (recomendada por el autor): https://huggingface.co/bartowski/MubitLabs_Mubit-Llama-3.1-8B-SecOps-CTI-GGUF/blob/main/MubitLabs_Mubit-Llama-3.1-8B-SecOps-CTI-Q4_K_M.gguf
