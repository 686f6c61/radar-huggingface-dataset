# Coldstack/context-compactor-v1-9b

## Resumen

`context-compactor-v1-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack para el modelo base Qwen/Qwen3.5-9B. Su funcion no es generar texto general, sino compactar contextos largos de ingenieria (especificaciones tecnicas, documentos de diseno y ventanas de contexto de agentes) en tarjetas estructuradas de cuatro secciones que preservan anclas exactas: versiones, fechas, flags e identificadores tecnicos. El adaptador se distribuye como una "ColdCartridge" de 64,5 MB, lo que lo hace intercambiable y desplegable en cualquier entorno donde corra el modelo base.

La propuesta encaja en el ecosistema ColdMemory v0.6.0 y ataca un problema concreto de los agentes de codigo: la perdida de fidelidad de datos criticos al resumir contextos extensos. Frente al Qwen3.5-9B sin adaptar, el modelo pasa de un 0 % a un 49 % de cumplimiento estricto en la compuerta de compactacion de ocho criterios, y elimina por completo la invencion de numeros (100 % de cero alucinaciones numericas frente al 65 % del base).

El adaptador tiene rango 16 y 304 tensores, con licencia Apache-2.0 y declaracion explicita de seguridad comercial (`commercial_safe: true`). Su evaluacion se realizo sobre 100 extractos de 50 especificaciones publicas estrictamente reservadas, con verificacion criptografica de resultados mediante recibos firmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 304 tensores) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador); modelo base Qwen3.5-9B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue con llama.cpp |
| Tipos de cuantizacion | adaptador GGUF (compatible con cuantizaciones del base, p. ej. Q4_K_M) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (con LICENSE y NOTICE, `commercial_safe: true`) |
| Formato de pesos | GGUF (adaptador LoRA); bundle `.cold.tar.gz` firmado |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 con 304 tensores (64.508.320 bytes) que se aplica sobre Qwen/Qwen3.5-9B, fijado con `base_sha256` 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8. El adaptador no modifica la arquitectura del modelo base; se carga dinamicamente en llama.cpp mediante `--lora` o a traves de la herramienta `cold-cartridge`.

El entrenamiento uso 500 ejemplos de entrenamiento (175 documentos) y 60 de desarrollo (25 documentos), derivados exclusivamente de especificaciones publicas permisivas: rust-lang/rfcs, kubernetes/enhancements, prometheus/proposals y python/peps. No hay solapamiento documental con las 50 especificaciones reservadas para evaluacion (OpenTelemetry OTEPs, KEPs y PEPs mas recientes). No se declara el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. La innovacion principal es el formato "Anchor-First" de compactacion en cuatro secciones obligatorias: `# EXACT_ANCHORS`, `# SUMMARY`, `# LOCKED_FACTS` y `# CONSTRAINTS_AND_NON_GOALS`.

## Capacidades

- Compactacion de contextos largos en tarjetas estructuradas de cuatro secciones con formato estricto.
- Bloqueo de anclas exactas: versiones, fechas, flags e identificadores tecnicos sin truncamiento.
- Cero invencion de numeros en la evaluacion declarada (100 % de cumplimiento).
- Compresion de contexto con factor 3,54x sobre una media de 767,6 palabras de entrada.
- Generacion sin preambulo ni charla conversacional (100 % de salidas limpias).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: orientado a memoria de agentes (ColdMemory v0.6.0), aunque sin detalle de API.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: verificacion criptografica de bundle y recibo de evaluacion; escaneo de seguridad estatico (`STATUS: CLEAN`, 0 hallazgos).

## Casos de uso

- Memoria de agentes de codigo: el adaptador compacta la ventana de contexto de un agente en una tarjeta de cuatro secciones, preservando versiones y flags exactos para que el agente no alucine dependencias al recuperar memoria entre pasos.
- Resumen de especificaciones de ingenieria: dado un OTEP, KEP o PEP extenso, el modelo produce una tarjeta con anclas exactas y hechos bloqueados, adecuada para revisiones tecnicas donde un numero inventado es inaceptable.
- Pipeline de documentacion en CI/CD: integrado via llama.cpp o cold-serve, puede compactar documentos de diseno en cada commit y almacenar la tarjeta resultante como artefacto verificable.
- Gestion de contexto en asistentes de larga duracion: al reducir el contexto 3,54x, permite mantener conversaciones tecnicas multi-turno dentro de ventanas de 8K tokens sin perder identificadores criticos.
- Extraccion de restricciones y no-objetivos: la seccion `# CONSTRAINTS_AND_NON_GOALS` sirve para alimentar validadores automaticos o revisiones de cumplimiento en propuestas de arquitectura.
- Auditoria de fidelidad documental: el recibo de evaluacion firmado y el escaneo estatico permiten integrar el adaptador en entornos con requisitos de trazabilidad y cadena de suministro verificada.
- Preprocesado para RAG: compactar documentos antes de indexarlos reduce el tamano del corpus manteniendo anclas exactas, lo que mejora la precision de recuperacion en dominios tecnicos.

## Benchmarks y rendimiento

Evaluacion sobre 100 extractos reservados de 50 especificaciones publicas (OTEP, KEP, PEP), determinista con llama.cpp, `scale=0.0` vs `scale=1.0`, `seed=20261206`.

| Metrica (100 extractos) | Qwen3.5-9B base | context-compactor-v1-9b | Delta |
|---|---:|---:|---:|
| Compaction pass estricto (8 compuertas) | 0/100 (0,0 %) | 49/100 (49,0 %) | +49,0 pts |
| Compaction pass semantico | 31/100 (31,0 %) | 49/100 (49,0 %) | +18,0 pts |
| Grounding de `# LOCKED_FACTS` / recall de anclas | 39,4 % | 79,4 % (2,0x) | +40,0 pts |
| Cero numeros inventados | 65,0 % | 100,0 % | +35,0 pts |
| Estructura valida de 4 secciones | 0,0 % | 98,0 % | +98,0 pts |
| Recall total de anclas (467 needles) | 79,2 % (370/467) | 83,1 % (388/467) | +3,9 pts |
| Recall de identificadores tecnicos (298 simbolos) | 78,9 % (235/298) | 85,9 % (256/298) | +7,0 pts |
| Factor de compresion (media 767,6 palabras) | 3,44x (220,2 w) | 3,54x (212,4 w) | +0,10x |
| Sin preambulo / finales limpios | 95,0 % / 95,0 % | 100,0 % / 100,0 % | +5,0 pts |
| Salidas truncadas | 5 | 0 | -5 |
| Throughput efectivo (RTX 2070 Super 8 GB) | 49,85 tok/s | 41,64 tok/s | local u hospedado |

Desglose por repositorio reservado:

| Repositorio | Extractos | Base semantico | Adaptador estricto/semantico | Recall de anclas |
|---|---:|---:|---:|---:|
| open-telemetry/opentelemetry-specification | 74 | 20/74 (27,0 %) | 33/74 (44,6 %) | 79,9 % |
| kubernetes/enhancements | 14 | 7/14 (50,0 %) | 9/14 (64,3 %) | 89,7 % |
| python/peps | 12 | 4/12 (33,3 %) | 7/12 (58,3 %) | 89,6 % |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 64,5 MB; el modelo base Qwen3.5-9B en Q4_K_M requiere aproximadamente 6-7 GB de VRAM, por lo que el conjunto cabe en GPUs de 8 GB.
- GPU recomendadas: RTX 2070 Super 8 GB (medida de referencia del autor), RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en tarjetas de 8 GB o superiores.
- Despliegue: llama.cpp (`llama-server --lora`), cold-serve, cold-cartridge, y cualquier entorno donde corra Qwen3.5-9B.
- Latencia y throughput: 41,64 tok/s en RTX 2070 Super 8 GB (frente a 49,85 tok/s del base sin adaptador, es decir, una penalizacion de aproximadamente el 16,5 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| context-compactor-v1-9b | 32,2 M (adaptador) + base 9B | 8192 (ejemplo) | Compactacion de contexto Anchor-First | Apache-2.0 | Hugging Face, GitHub |
| Qwen3.5-9B (base) | 9B | no disponible | Generacion general | no disponible | Hugging Face |
| Otros compactadores de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos equivalentes de compactacion de contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de funcionamiento en castellano ni otros idiomas.
- El adaptador depende de una version concreta del base (`base_sha256` fijado); cambios en Qwen3.5-9B pueden romper la compatibilidad.
- La tasa de exito estricto es del 49 %: la mitad de los extractos no superan las ocho compuertas de compactacion, por lo que requiere validacion posterior en produccion.
- El throughput baja un 16,5 % respecto al base (41,64 vs 49,85 tok/s), lo que puede ser relevante en pipelines de alto volumen.
- Riesgo de alucinacion no eliminado por completo en hechos no numericos; la garantia de cero numeros inventados se limita a la evaluacion declarada.
- La evaluacion se realizo sobre especificaciones de ingenieria (OTEP, KEP, PEP); el rendimiento en otros dominios (legal, medico, financiero) no esta verificado.
- El bundle y el recibo estan firmados por `coldstack-blitz.pub`; la confianza depende de la verificacion criptografica con la clave publica del emisor.
- Aunque la licencia es Apache-2.0 y se declara `commercial_safe: true`, conviene revisar LICENSE y NOTICE para obligaciones de atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin adopcion comunitaria verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/context-compactor-v1-9b
- Release v1.3.4: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.4
- Homepage: https://coldstack.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
