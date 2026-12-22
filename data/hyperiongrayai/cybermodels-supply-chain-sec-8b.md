# HyperionGrayAI/cybermodels-supply-chain-sec-8b

## Resumen

HyperionGrayAI/cybermodels-supply-chain-sec-8b es un adaptador LoRA (PEFT) de rango 8 sobre el modelo base Qwen/Qwen3-8B, especializado en seguridad defensiva de la cadena de suministro de software. Lo desarrolla HyperionGrayAI dentro de su familia Cybermodels (version v0.4) y cubre tematicas concretas como procedencia SLSA, firma sin clave con Sigstore/Cosign, generacion de SBOM en formatos CycloneDX y SPDX, mitigacion de dependency confusion y endurecimiento de runners de CI/CD.

El adaptador se entrena con una tecnica que el autor denomina GPUless native averaged MeZO + pTPU VNNI, con adaptacion dispersa de rango 8 sobre la capa `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El repositorio incluye artefactos auxiliares poco habituales: un indice SQLite FTS5 de referencia offline (`references.sqlite`), resultados de evaluacion en `eval/scores.json`, metadatos de procedencia en `release.json` y un LoRA en formato GGUF v3 para llama.cpp (`adapter.gguf`).

Su relevancia practica reside en que el rendimiento solo es competitivo cuando se combina con recuperacion FTS5: en modo cerrado el LoRA apenas mejora al base (41,23 % frente a 41,01 % de Top-1), mientras que con RAG alcanza el 89,55 % frente al 88,94 % del base. Es, por tanto, un especialista pensado para desplegarse junto a un indice de referencias, no como modelo autonomo de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 8, adaptacion dispersa en `lm_head`) sobre transformer Qwen/Qwen3-8B |
| Parametros totales | No disponible (el autor advierte que el recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA GGUF v3; no se documentan cuantizaciones del modelo fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors`, `adapter_config.json`, `adapter.gguf` (GGUF v3 LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un adaptador PEFT de rango 8 montado sobre Qwen/Qwen3-8B. La adaptacion se aplica de forma dispersa sobre la capa de salida `lm_head`, lo que reduce el numero de parametros entrenables y concentra el ajuste en la distribucion de vocabulario asociada al dominio de seguridad de cadena de suministro. El autor indica que el entrenamiento se realizo con una variante nativa sin GPU de MeZO (optimizacion zeroth-order) combinada con pTPU VNNI, y que se controlo explicitamente que no hubiera fuga de pasajes entre los splits de entrenamiento y de evaluacion.

El repositorio incluye un indice SQLite FTS5 de referencias fijado y offline, lo que sugiere que el flujo previsto es RAG con recuperacion lexica sobre ese corpus. El autor publica ademas los resultados exactos de evaluacion held-out y metadatos de procedencia (`release.json`), lo que facilita la reproducibilidad, aunque no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre seguridad defensiva y de cadena de suministro de software.
- Conocimiento especifico de procedencia SLSA, firma sin clave con Sigstore/Cosign, SBOM en CycloneDX y SPDX, mitigacion de dependency confusion y endurecimiento de runners de CI/CD.
- Integracion con recuperacion FTS5 sobre un indice SQLite offline (`references.sqlite`) para respuestas ancladas en referencias.
- Adaptacion ligera sobre Qwen3-8B: hereda las capacidades generales del base (razonamiento, codigo, matematicas) aunque el adaptador no las refuerza.
- No se documentan en la informacion disponible soporte de tool calling, modo thinking, vision, audio ni capacidades de agentes multi-paso especificas del adaptador.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Revision de pipelines de CI/CD: el modelo, alimentado con el indice FTS5 de referencias, puede responder consultas sobre endurecimiento de runners, permisos de tokens y aislamiento de jobs, citando las referencias recuperadas.
- Generacion y validacion de SBOM: sirve para explicar diferencias entre CycloneDX y SPDX y proponer estructuras de SBOM para un proyecto concreto, apoyandose en la recuperacion para no inventar campos.
- Guia de firma y procedencia: asistente interno que explica como configurar Sigstore/Cosign en modo keyless y como emitir atestaciones SLSA en un flujo de build.
- Mitigacion de dependency confusion: ayuda a redactar politicas de resolucion de paquetes, configuracion de registros privados y reglas de pinning para equipos de plataforma.
- Formacion interna de desarrolladores: bot de preguntas y respuestas sobre buenas practicas de cadena de suministro, con respuestas ancladas en el corpus SQLite para reducir alucinacion.
- Triage de hallazgos: apoyo a analistas para clasificar y contextualizar alertas relacionadas con dependencias y artefactos de build, siempre con revision humana.
- Documentacion de politicas: borradores de guias internas sobre gestion de dependencias y verificacion de artefactos, a partir de las referencias recuperadas.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2331 | 41,01 % | 41,23 % | 3,536 | 3,530 |
| Con recuperacion FTS5 (`test-rag`) | 3073 | 88,94 % | 89,55 % | 0,822 | 0,796 |

La mejora del adaptador es marginal en ambas condiciones; la mayor parte del rendimiento proviene de la recuperacion FTS5. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El autor advierte explicitamente que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. El adaptador se entrena sin GPU (GPUless, MeZO + pTPU VNNI), pero la inferencia sobre Qwen3-8B requiere hardware adecuado al modelo base.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: PEFT con la libreria `peft` sobre el base Qwen/Qwen3-8B; llama.cpp mediante el LoRA GGUF v3 incluido (`adapter.gguf`); despliegue con el indice SQLite FTS5 para el modo RAG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se compara internamente contra su propio modelo base Qwen/Qwen3-8B en la tabla de evaluacion held-out (ver seccion de benchmarks), donde las diferencias son de 0,22 puntos en Top-1 en modo cerrado y 0,61 puntos en modo RAG.

## Limitaciones y advertencias

- El adaptador apenas mejora al base sin recuperacion: en `test-closed` la ganancia es de 0,22 puntos de Top-1. No debe usarse como fuente de conocimiento cerrada.
- El rendimiento real depende del indice FTS5 (`references.sqlite`) y de que las consultas esten cubiertas por ese corpus; fuera de el, el comportamiento degrada al del base.
- Riesgo de alucinacion en preguntas fuera del dominio o sin recuperacion efectiva; se recomienda anclar respuestas en las referencias recuperadas.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Alcance declarado estrictamente defensivo; no se documentan evaluaciones de uso dual ni salvaguardas especificas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3-8B tiene sus propios terminos que deben respetarse al combinarlos.
- El recuento de parametros no esta verificado por el autor; no se deben derivar requisitos de VRAM a partir de el.
- Repositorio con muy poca traccion (63 descargas, 0 likes) y publicacion reciente; no hay evidencia externa de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-supply-chain-sec-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
