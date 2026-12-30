# haseeb/CyberHawk-4B-v1-GGUF

## Resumen

CyberHawk-4B-v1-GGUF es la version cuantizada en formato GGUF de CyberHawk-4B-v1, un modelo de lenguaje de 4.022.468.096 parametros especializado en ciberseguridad y seguridad defensiva, desarrollado por el autor de Hugging Face "haseeb" mediante fine-tuning QLoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es ofrecer asistencia de dominio en analisis de vulnerabilidades, comprension de amenazas, revision de codigo seguro y elaboracion de informes de seguridad, ejecutandose de forma local y offline.

El modelo se publica bajo licencia Apache 2.0, con pesos disponibles en BF16 (aproximadamente 8,05 GB) y Q4_K_M (aproximadamente 2,5 GB), lo que permite su ejecucion en equipos de consumo mediante llama.cpp, Ollama, llama-server o LM Studio. El repositorio ocupa 10,5 GB y usa la arquitectura Qwen3 del modelo base, para el que los metadatos de la model card indican conversacion en ingles.

Su relevancia actual radica en que es una alternativa ligera y de codigo abierto para investigacion defensiva y formacion en seguridad sin depender de APIs externas, si bien la propia model card advierte que es un modelo experimental sin resultados formales de benchmarks publicados todavia, con una hoja de ruta que incluye evaluacion de rendimiento, ampliacion del dataset y reduccion de alucinaciones en futuras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 |
| Idiomas soportados | Ingles (segun la model card; el metadato de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (biblioteca llama.cpp); el repositorio incluye Q4_K_M y BF16 |

## Arquitectura y entrenamiento

CyberHawk-4B-v1 se construye sobre Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. El autor no detalla en la informacion disponible la configuracion interna de la arquitectura Qwen3 (capas, cabezas de atencion, ventana de contexto), por lo que esos datos no estan disponibles. El ajuste se realizo mediante fine-tuning QLoRA con el framework Unsloth, y el modelo se exporto a formato GGUF para inferencia local.

El entrenamiento se centro en el dataset AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, orientado a seguridad en aplicaciones web, escenarios de ciberataque, identificacion y analisis de vulnerabilidades, configuraciones erróneas de seguridad, desarrollo seguro, revision de codigo de seguridad, conceptos de inteligencia de amenazas, analisis de incidentes, remediacion y seguridad defensiva. La model card no indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO, por lo que estos extremos figuran como no disponibles. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con fines conversacionales (pipeline text-generation, etiqueta conversational).
- Conocimiento especializado en ciberseguridad: seguridad en aplicaciones web, patrones de ciberataque, configuraciones incorrectas de seguridad y conceptos de inteligencia de amenazas.
- Analisis e identificacion de vulnerabilidades a partir de descripciones o fragmentos de codigo.
- Revision de codigo fuente seguro y recomendaciones de remediacion.
- Asistencia en desarrollo seguro, por ejemplo explicar como implementar autenticacion de forma segura en una aplicacion web.
- Elaboracion de informes de vulnerabilidad profesionales con riesgo, impacto y recomendaciones de remediacion.
- Analisis de escenarios de incidentes de seguridad y explicacion de riesgos y medidas defensivas.
- Ejecucion local y offline mediante llama.cpp, Ollama, llama-server o LM Studio, compatible con argumento --jinja para plantillas de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de vulnerabilidades en aplicaciones web: el modelo analiza fragmentos de codigo o descripciones de configuracion y explica patrones de vulnerabilidad como SQL injection, XSS o CSRF, indicando practicas de codificacion segura. Es adecuado porque es el eje de su ajuste QLoRA.
- Revision de codigo seguro en pipelines de desarrollo: un desarrollador envia un diff o funcion a llama-server y obtiene recomendaciones de remediacion antes de abrir un pull request; al ejecutarse en local con Q4_K_M (unos 2,5 GB) no hay exposicion de codigo propietario a terceros.
- Formacion y docencia en ciberseguridad: estudiantes plantean preguntas sobre conceptos como diferencias entre SQLi, XSS y CSRF o implementacion segura de autenticacion, y el modelo responde en un entorno offline con licencia Apache 2.0.
- Preparacion de informes de seguridad: el modelo genera borradores de reportes de vulnerabilidad con secciones de riesgo, impacto y remediacion, que el profesional revisa y completa antes de entregar.
- Analisis de escenarios de incidentes: un analista describe un incidente (por ejemplo, acceso no autorizado a un panel web) y solicita al modelo un analisis de riesgos potenciales y contramedidas defensivas como punto de partida para el equipo SOC.
- Asistencia en investigacion defensiva: investigadores que necesitan un modelo de bajo coste para prototipar experimentos sobre analisis de amenazas lo despliegan en portatiles modestos con Q4_K_M o en GPU de gama media con BF16.
- Pruebas de seguridad autorizadas: durante evaluaciones con permiso explicito se utiliza para explicar hallazgos y sugerir mitigaciones, siempre verificando los resultados de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que se trata de un modelo experimental y que los resultados formales de benchmarks estan planificados para una publicacion futura; los ejes de evaluacion previstos son conocimiento de ciberseguridad, comprension de vulnerabilidades, razonamiento de seguridad, recomendaciones de codificacion segura, precision de seguimiento de instrucciones y evaluacion de alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo Q4_K_M y aproximadamente 8,05 GB para BF16, segun los tamanos publicados en la model card; hay que sumar la memoria de la cache KV segun la longitud de contexto (no documentada).
- Cabe en GPU de consumo: el Q4_K_M, de unos 2,5 GB, es adecuado para "muchos portatiles de consumo" segun el autor, lo que en la practica implica GPU integradas con asignacion de memoria compartida o tarjetas de 4 GB o mas; BF16, con 8 GB, requiere tarjetas de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti de 16 GB, RTX 4070).
- GPU de centro de datos compatibles: A100, H100 y similares pueden ejecutar el modelo, aunque su tamano no aprovecha dichas GPU, que estarian sobredimensionadas para 4B parametros.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/haseeb/CyberHawk-4B-v1-GGUF:Q4_K_M) y LM Studio; tambien es compatible con endpoints (etiqueta endpoints_compatible del Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberHawk-4B-v1-GGUF | 4,02B | no disponible | no disponibles | Apache 2.0 | Hugging Face (GGUF Q4_K_M y BF16) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | disponible en la model card del base (no detallado aqui) | Apache 2.0 (segun la model card de CyberHawk) | Hugging Face |
| Otras variantes de Qwen3-4B ajustadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base Qwen/Qwen3-4B-Instruct-2507: comparten arquitectura y numero de parametros, pero CyberHawk se ha ajustado con el dataset Fenrir v2.1 para ciberseguridad. No se dispone en la informacion proporcionada de modelos comparables de 4B especializados en seguridad con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte que el modelo puede generar informacion inexacta, incompleta o enganosa; los hallazgos y recomendaciones de seguridad deben verificarse siempre de forma independiente. La propia hoja de ruta reconoce la mejora de la precision factual y la reduccion de alucinaciones como tareas pendientes.
- No sustituye a una evaluacion de seguridad profesional.
- Sesgos conocidos: no disponible en la informacion proporcionada; los sesgos inherentes al dataset Fenrir v2.1 y al modelo base Qwen3 no han sido documentados por el autor.
- Limitaciones de idioma: la model card indica ingles como unico idioma; no hay informacion sobre rendimiento en castellano u otros idiomas.
- Limitacion de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card impone una firma de uso responsable: el modelo se destina a educacion en ciberseguridad, pruebas de seguridad autorizadas, investigacion defensiva y desarrollo seguro; los usuarios deben obtener permiso explicito antes de evaluar cualquier sistema y no deben utilizarlo para acceso no autorizado ni actividades maliciosas.
- Advertencia para produccion: es un modelo experimental de 4B sin benchmarks formales publicados; para tareas de seguridad criticas en produccion conviene combinarlo con herramientas deterministas y revision humana.
- El modelo fue publicado recientemente (27 de diciembre de 2026) con solo 1 like y 1347 descargas en el momento de redactar esta ficha, lo que reduce la evidencia de la comunidad sobre su calidad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/haseeb/CyberHawk-4B-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Herramienta de fine-tuning y conversion: https://github.com/unslothai/unsloth
- Libreria de inferencia: https://github.com/ggml-org/llama.cpp
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
