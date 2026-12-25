# Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF

## Resumen
AETHOS Shogun-20B-Apex es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) distribuido en formato GGUF por Luminia Privacy Labs, derivado del modelo Qwen4-35B-A3B-OBLITERATED mediante poda de expertos (expert pruning). El repositorio publica un unico archivo de pesos en cuantizacion Q6_K (sin componentes Q4) que ocupa unos 16,05 GiB en GPU, disenado para ejecutarse completamente en una GPU de 24 GB mientras una tabla de embeddings por capa (per_layer_token_embd, ~20,27 GiB) permanece en RAM del sistema. La version v2.0 introduce una calibracion de estabilidad agentica en contextos largos que, segun el autor, elimina bucles de tool-calling en prompts de mas de 30K tokens.

El modelo esta orientado a razonamiento de alta densidad (matematicas, criptoanalisis, ciberseguridad autorizada), generacion y ejecucion de codigo, y flujos agenticos multi-turno con tool calling en esquema OpenAI. Su contexto nativo declarado alcanza 1.048.576 tokens (1M), con un rendimiento reportado de 50,8 tok/s en una NVIDIA L4 de 24 GB a 131K de contexto y 67-89 tok/s en A100-80GB a contexto completo. La licencia es Apache-2.0 y los idiomas declarados son ingles, neerlandes y frances.

Su relevancia radica en combinar razonamiento de tipo MoE de ~41B parametros totales con un perfil de despliegue de un solo GPU de 24 GB, ademas de publicar de forma verificable (SHA-256) la plantilla de chat en texto plano como mitigacion frente a repositorios Qwen4 GGUF de terceros con inyecciones en plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion por capas; 40/40 capas con 144 expertos MoE tras poda, mas tabla per_layer_token_embd |
| Parametros totales | 41.416.029.312 (metadatos del Hub); ~21B en decodificador GPU tras poda y ~20B en tabla de embeddings en CPU segun el autor |
| Parametros activos | no disponible (el nombre de modelo base sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa; 393K operativo en GPU de 24 GB segun el autor |
| Tipos de cuantizacion | Q6_K (unica cuantizacion publicada; el autor declara 0% Q4) |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio) |

Datos adicionales: tamano del repositorio 78,0 GB; 5481 descargas y 4 likes en el momento de la consulta; creado el 19-12-2026 y actualizado el 25-12-2026. El modelo base es OBLITERATUS/Qwen4-35B-A3B-OBLITERATED.

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B-OBLITERATED, una variante MoE de Qwen4, y aplica una poda de expertos que reduce el decodificador a 144 expertos distribuidos por las 40 capas, manteniendo intacta la geometria de atencion hibrida. Una particularidad estructural es la tabla per_layer_token_embd de aproximadamente 20B parametros, concebida como una busqueda de indice O(1) en lugar de multiplicacion de matrices, lo que permite residirla en RAM de sistema mientras el calculo de todas las capas permanece en GPU con -ngl 99.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (RLHF, DPO u otro) ni sobre si la poda se acompano de reentrenamiento posterior. El autor si documenta dos mecanismos tecnicos propios: una calibracion de estabilidad agentica en la v2.0 (que reporta 0/4 a 4/4 en disciplina de parada de tool calls y 5/5 en pruebas multi-turno a 31K tokens, a 68-70 tok/s) y una pasada interna de autoverificacion etiquetada como [PALAMEDES-META], que revisa matematicas, criptoanalisis, logica de bits y afirmaciones sobre codigo antes de emitir la respuesta final. La plantilla de chat se distribuye como archivo jinja de 66 lineas con enrutado de reasoning_effort (medium por defecto en turnos de herramienta, high en el resto) y no esta incrustada en la cabecera binaria del GGUF (54 campos KV verificados).

## Capacidades
- Generacion de texto y razonamiento complejo, con enfasis declarado en matematicas (teoria de numeros, aritmetica modular) y algebra lineal.
- Criptoanalisis y seguridad autorizada: criptoanalisis de plegado de bits y bytes sobre GF(2), ARX, SPN y redes enrejadas (lattice).
- Generacion de codigo con ejecucion en vivo segun las pruebas del autor.
- Tool calling con emision de tool_calls en esquema OpenAI estricto, sin fuga de etiquetas de control.
- Razonamiento multi-paso y comportamiento agentico multi-turno con disciplina de parada.
- Memoria de sesiones largas: recall de hechos anidados en multiples archivos hasta 393K tokens en 24 GB y 1M nativo.
- Capacidades multilingues en ingles, neerlandes y frances.
- Autoverificacion interna mediante la pasada [PALAMEDES-META].
- No se declaran capacidades de vision ni de audio.

## Casos de uso
- Revision de codigo criptografico y deteccion de debilidades: dado su enfoque declarado en GF(2), ARX y SPN, puede analizar implementaciones de cifrados y senalar patrones estructurales debiles en entornos de auditoria autorizada.
- Agentes de desarrollo local sobre un unico GPU de 24 GB: con tool calling en esquema OpenAI y una plantilla jinja verificable, se integra en arneses tipo llama-server u Ollama para tareas de edicion de codigo en repositorios de cientos de miles de tokens gracias al contexto extendido.
- Analisis de sesiones de ingenieria con contexto de 1M tokens: util para mantener el hilo de razonamiento sobre documentacion tecnica o bases de codigo completas sin deriva de contexto, con throughput casi plano entre 2K y 260K tokens.
- Asistencia matematica avanzada en investigacion: la autoverificacion [PALAMEDES-META] actua como comprobacion interna de calculos antes de fijar la respuesta, reduciendo errores en derivaciones de teoria de numeros o algebra lineal.
- Automatizacion de flujos internos en neerlandes y frances: al soportar EN/NL/FR de forma nativa, sirve para atencion interna y generacion de informes en organizaciones belgas o francesas sin modelos adicionales.
- Despliegue confidencial on-premise: la licencia Apache-2.0 y la ausencia de filtrado en la nube de terceros permiten procesar datos sensibles en infraestructura propia, con evaluacion previa de la plantilla de chat publicada.

## Benchmarks y rendimiento
La model card incluye una seccion de benchmarks, pero el contenido disponible en la informacion proporcionada queda truncado en la declaracion de su politica de integridad ("We never mix sc...").

"No se han publicado resultados de benchmarks en la informacion disponible."

Datos de rendimiento si documentados por el autor:

| Metrica | Valor reportado |
|---|---|
| Throughput en NVIDIA L4 24 GB (131K contexto) | 50,8 tok/s de media |
| Throughput en NVIDIA L4 24 GB (260K contexto) | 38,9 tok/s |
| Throughput en A100-80GB (1M de contexto) | 67-89 tok/s |
| Pruebas de bucle de tool calls a 31K+ | 0/4 a 4/4 (cero bucles, v2.0) |
| Prueba multi-turno con herramientas a 31K | 5/5, 68-70 tok/s |

## Requisitos de hardware
- VRAM en inferencia: ~16,05 GiB para los pesos del decodificador en Q6_K; la tabla per_layer_token_embd requiere ~20,27 GiB adicionales en RAM del sistema.
- GPU con 24 GB: el perfil declarado de despliegue (por ejemplo NVIDIA L4 o RTX 4090 de 24 GB), con 393K de contexto operativo.
- GPU de 80 GB: A100-80GB para el contexto nativo completo de 1M y 67-89 tok/s.
- Cabe en GPU de consumo de 24 GB; el autor no documenta ejecucion en GPUs de 16 GB o inferiores.
- Opciones de despliegue: llama.cpp (llama-server, con -ot '^per_layer_token_embd\.weight$=CPU' y -ngl 99), Ollama y LM Studio; los tags del repositorio mencionan compatibilidad con endpoints_compatible.
- Latencia y throughput estimados: 50,8 tok/s en L4 a 131K de contexto y 38,9 tok/s a 260K; 68-70 tok/s en pruebas agenticas a 31K y 67-89 tok/s en A100-80GB a contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHOS Shogun-20B-Apex GGUF | 41,4B totales (~21B en GPU tras poda) | 1M nativo, 393K en 24 GB | 50,8 tok/s en L4; 67-89 tok/s en A100-80GB | Apache-2.0 | Publico en Hugging Face; tier superior (PALAMEDES) solo alojado |
| Qwen4-35B-A3B-OBLITERATED (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Publico en Hugging Face (OBLITERATUS) |
| Qwen4 GGUF de terceros con plantillas modificadas | no disponible en la informacion | no disponible | no disponible | no disponible | Publicos, con riesgo documentado de inyecciones en plantillas |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa de rendimiento cuantitativa frente a modelos del mismo tamano.

## Limitaciones y advertencias
- Los benchmarks anunciados en la model card estan truncados en la informacion disponible; no es posible verificar rendimiento en MMLU, HumanEval, GSM8K u otras pruebas estu­ndar.
- El nombre comercial ("20B") no coincide con los parametros totales reales del repositorio (41,4B); parte de esos parametros residen en CPU, lo que exige RAM suficiente y penaliza despliegues sin esa configuracion.
- La tabla per_layer_token_embd en RAM (~20,27 GiB) no es opcional: sin ella el modelo no se ejecuta correctamente.
- Idiomas limitados a en, nl y fr; no se declara soporte para castellano ni otras lenguas, con riesgo de degradacion fuera de esos idiomas.
- Riesgo de alucinacion estandar en modelos de texto: la pasada de autoverificacion es un mecanismo interno sin garantia formal.
- La poda de expertos (de 256 a 144) puede haber mermado capacidades respecto al modelo base; no hay datos publicados sobre el impacto.
- Distribucion basada en un modelo base modificado por un tercero (OBLITERATUS): la trazabilidad de pesos queda lejos del origen oficial de Qwen4.
- El contexto nativo de 1M solo es viable con GPU de 80 GB; en 24 GB el limite operativo declarado es 393K.
- Licencia Apache-2.0 permitida para uso comercial, pero el autor advierte del riesgo de plantillas de chat maliciosas en repositorios Qwen4 GGUF de terceros; se recomienda verificar los SHA-256 publicados y revisar la plantilla antes de usarla.
- Las afirmaciones de rendimiento y cumplimiento (0/4 a 4/4, benchmarks) proceden del propio autor y no han sido verificadas de forma independiente en la informacion disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Plantilla de chat verificable: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF/blob/main/qwen4_chat_template.jinja
- Plataforma del proveedor: https://platform.luminiaproductions.com
- Sitio del autor: https://luminiaproductions.com
