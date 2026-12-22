# HyperionGrayAI/cybermodels-privacy-opsec-hardening-8b

## Resumen

HyperionGrayAI/cybermodels-privacy-opsec-hardening-8b (v0.4) es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-8B, desarrollado por Hyperion Gray para especializarlo en seguridad defensiva, OPSEC (operational security), endurecimiento de endpoints y arquitectura de privacidad. Cubre areas como cifrado de disco completo, privacidad de DNS, llaves de seguridad hardware, MFA, seguridad de routers y arquitectura de la red Tor. El adaptador se ha entrenado con una tecnica propia denominada GPUless native averaged MeZO combinada con pTPU VNNI, y se distribuye junto con un indice SQLite FTS5 de referencias offline, un GGUF v3 LoRA para llama.cpp y los resultados de evaluacion held-out.

La relevancia actual del modelo radica en su enfoque estrictamente defensivo y en la inclusion de un pipeline de recuperacion (RAG) con un indice FTS5 empaquetado, lo que permite obtener respuestas ancladas en fuentes sin depender de conectividad externa. El adaptador esta pensado para integrarse en flujos de asistencia tecnica en ciberseguridad defensiva donde se requiere trazabilidad y ausencia de fuga de pasajes entre particiones de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B; rango 8 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors`, `adapter_config.json`, `adapter.gguf` (GGUF v3 LoRA), `references.sqlite` (indice FTS5) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 entrenado sobre el transformer Qwen/Qwen3-8B. La adaptacion se aplica de forma dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables frente a un LoRA estandar. Segun la model card, el entrenamiento se ha realizado con una tecnica propia llamada GPUless native averaged MeZO (zeroth-order optimization) combinada con pTPU VNNI, disenada para permitir ajuste fino sin GPU dedicada y con cuantizacion VNNI en el backend de computo.

El conjunto de datos de entrenamiento se centra exclusivamente en conocimiento de seguridad defensiva y sistemas: cifrado de disco completo, privacidad de DNS, llaves de seguridad hardware, MFA, seguridad de routers y arquitectura de Tor. La model card declara explicitamente que no existe fuga de pasajes entre las particiones de entrenamiento y held-out (zero train/test passage leakage), y se incluyen artefactos de procedencia (`release.json`) y un indice de referencias offline en SQLite FTS5 que permite ejecutar recuperacion local.

## Capacidades

- Generacion de texto en ingles especializada en seguridad defensiva y OPSEC.
- Conocimiento tecnico sobre cifrado de disco completo, privacidad de DNS, llaves de seguridad hardware, MFA, seguridad de routers y arquitectura de Tor.
- Integracion con recuperacion aumentada (RAG) mediante el indice SQLite FTS5 incluido, con resultados held-out medidos en condicion `test-rag`.
- Soporte de despliegue en llama.cpp mediante el adaptador GGUF v3 LoRA incluido.
- Adaptacion ligera sobre Qwen3-8B, por lo que hereda las capacidades generales del modelo base (generacion de texto, razonamiento, codigo) aunque el ajuste se orienta al dominio defensivo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistencia tecnica en endurecimiento de endpoints: el modelo puede responder consultas sobre configuracion de cifrado de disco completo, politicas de MFA y uso de llaves de seguridad hardware, apoyandose en el indice FTS5 para citar referencias concretas.
- Auditoria de configuracion de privacidad de DNS: se puede integrar en un asistente que revise configuraciones de resolutores DNS y proponga alternativas orientadas a privacidad, con recuperacion de pasajes offline.
- Soporte a equipos de OPSEC en entornos air-gapped: al incluir un indice SQLite FTS5 empaquetado y un adaptador GGUF, el sistema puede desplegarse sin conexion externa para responder consultas sobre arquitectura de Tor y seguridad de routers.
- Formacion interna de personal tecnico: el modelo sirve como tutor de seguridad defensiva en ingles, con evaluacion held-out documentada (90,46% Top-1 con RAG) que permite estimar la fiabilidad de las respuestas.
- Generacion de documentacion de politicas de seguridad: el adaptador puede redactar borradores de guias de endurecimiento y privacidad apoyandose en las referencias indexadas.
- Evaluacion comparativa de configuraciones: dado que se publican metricas held-out en condiciones `test-closed` y `test-rag`, el modelo puede utilizarse como referencia en experimentos internos de RAG sobre dominio defensivo.
- Despliegue en entornos sin GPU: el entrenamiento y el adaptador estan disenados para flujos GPUless, lo que facilita su uso en estaciones de trabajo con CPU y cuantizacion VNNI.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion held-out sin fuga de pasajes entre particiones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 2442 | 42,59% | 42,22% | 3,806 | 3,782 |
| With FTS5 retrieval (`test-rag`) | 3040 | 89,67% | 90,46% | 0,876 | 0,832 |

En condicion cerrada (sin recuperacion), el adaptador LoRA no mejora el Top-1 del modelo base (42,22% frente a 42,59%), aunque si reduce ligeramente la NLL (3,782 frente a 3,806). En condicion con recuperacion FTS5, el LoRA supera al base en Top-1 (90,46% frente a 89,67%) y reduce la NLL (0,832 frente a 0,876). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA es ligero, pero la inferencia requiere cargar el modelo base Qwen3-8B, cuyo consumo depende de la cuantizacion elegida.
- GPU recomendadas: no disponible. El entrenamiento se describe como GPUless (MeZO + pTPU VNNI), lo que sugiere que el flujo de ajuste no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; depende del modelo base Qwen3-8B y de la cuantizacion aplicada.
- Opciones de despliegue: llama.cpp mediante el adaptador GGUF v3 LoRA incluido; PEFT sobre Qwen3-8B para inferencia con la libreria `transformers`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-8B (8.000 millones de parametros, licencia Apache 2.0, ingles y multilingue segun el modelo base), pero no se dispone de comparativas publicadas frente a otros adaptadores de seguridad defensiva.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en seguridad defensiva y OPSEC; fuera de ese dominio su comportamiento depende del modelo base Qwen3-8B.
- El idioma declarado es unicamente ingles; no se garantiza calidad en castellano ni en otros idiomas.
- En condicion cerrada (sin RAG), el adaptador no mejora el Top-1 del modelo base y reduce la NLL de forma marginal, por lo que su uso recomendado es con recuperacion FTS5.
- La evaluacion held-out se realiza sobre un conjunto pequeno (2442 y 3040 tokens), lo que limita la generalizacion de las metricas publicadas.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El recuento de parametros del adaptador no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que indica que el modelo es muy reciente y carece de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben verificarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-privacy-opsec-hardening-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
