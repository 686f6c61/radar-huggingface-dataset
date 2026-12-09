# hermitdave/Hemmingway-1-oQ4e

## Resumen

Hemmingway-1-oQ4e es una cuantizacion en formato MLX del modelo Hemmingway-1 de Altworld, un modelo de lenguaje de 27.000 millones de parametros con arquitectura de atencion hibrida construido sobre Qwen3.8-27B. La version oQ4e aplica una cuantizacion mixta de 4 bits con compensacion de error GPTQ, orientada especificamente a la inferencia en Apple Silicon mediante la libreria mlx-lm. El resultado es un artefacto de 16 GB que reduce de forma notable el espacio necesario frente a los pesos originales en bfloat16.

El modelo base esta disenado para generacion de texto conversacional con un enfasis declarado en naturalidad, franqueza y ausencia de estilo "memo" corporativo, segun las metricas de la propia model card. Su ventana de contexto alcanza los 262.144 tokens, con un vocabulario de 248.320 entradas y 64 capas que alternan atencion lineal con atencion completa cada cuarta capa.

Es relevante ahora porque demuestra el flujo tipico de publicacion de cuantizaciones comunitarias para hardware de Apple: un modelo de 27B puede ejecutarse en un Mac con memoria unificada suficiente, algo que hace un ano requeria GPUs de centro de datos. La licencia Apache-2.0, heredada del modelo base, facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (lineal + completa cada 4 capas), base Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | oQ4e (4 bits mixto, ~4.6 bpw, grupo de 64, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

Detalles adicionales de arquitectura: hidden size 5120, 64 capas, 24 cabezas de atencion completa y 16 lineales, 4 KV heads en capas completas y 48 en lineales, intermediate size 17408, RoPE theta 10.000.000.

## Arquitectura y entrenamiento

El modelo emplea un transformer con atencion hibrida: solo una de cada cuatro capas usa atencion completa, mientras que el resto utiliza atencion lineal. Esta combinacion reduce el coste computacional y de memoria del KV cache en contextos largos, lo que explica que pueda sostener 262.144 tokens de ventana. El vocabulario de 248.320 tokens y el RoPE theta elevado son coherentes con ese objetivo de contexto extendido. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles.

La cuantizacion oQ4e se realizo con Hermes Agent y la ruta `oMLX`, aplicando GPTQ con compensacion de error basada en Hessiano, grupo de 64 y calibracion sobre 128 muestras del conjunto `oqe_code_multilingual` con longitud de secuencia 512. Los pesos se almacenan en bfloat16 y el modulo MTP (multi-token prediction) fue eliminado durante la conversion (`preserve_mtp=False`), por lo que no se dispone de decodificacion especulativa nativa en este artefacto.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Redaccion de mensajes y correos con tono directo y natural, segun las metricas de la model card.
- Razonamiento de varios pasos y respuestas a peticiones complejas ("hard asks"), evaluado en la propia model card.
- Generacion creativa, incluida escritura de relatos (metrica "Story Quality").
- Capacidad multilingue: el conjunto de calibracion es multilingue y el vocabulario es amplio, pero no se documenta la lista de idiomas soportados.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Redaccion de comunicaciones personales y profesionales: el modelo destaca en las metricas de franqueza y naturalidad, por lo que encaja en la generacion de correos a propietarios, reclamaciones o mensajes delicados, como ilustra el ejemplo de la model card sobre el boiler roto.
- Asistencia conversacional en local para usuarios de Mac: al ejecutarse con mlx-lm u oMLX sobre Apple Silicon, permite desplegar un asistente privado sin enviar datos a la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede resumir contratos, informes o hilos de correo completos en una sola pasada.
- Generacion creativa y escritura de ficcion: la metrica de calidad de relato (0,94) indica un rendimiento cercano a modelos competidores de mayor tamano en este dominio.
- Prototipado rapido de aplicaciones de texto en entornos de desarrollo con hardware Apple, usando el servidor oMLX para exponer una API local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de oQ4e frente a otros esquemas de 4 bits en tareas conversacionales.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con DeepEval GEval (juez LLM) sobre esta cuantizacion, ejecutados en un M3 Max con oMLX el 2026-09-23. 50 casos por modelo en 5 categorias; la categoria "message-not-memo" muestreo 3 generaciones por prompt.

| Categoria | Hemmingway-1 oQ4e | Ornith-1.5-35B oQ4e |
|---|---|---|
| Directness | 1,00 | 0,78 |
| Human-Likeness | 1,00 | 0,72 |
| Empathy (EQ) | 0,72 | 0,85 |
| Hard asks - Actionability | 0,64 | 0,53 |
| Hard asks - Confidence | 0,62 | 0,75 |
| Message Not Memo | 0,71 | 0,82 |
| Story Quality | 0,94 | 0,96 |

Aproximadamente el 5 % de las generaciones fallaron por errores transitorios del servidor y se excluyeron. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,0 GB, por lo que se necesita al menos esa cantidad libre para cargar los pesos, mas margen para el KV cache y el contexto.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card cita un M3 Max como equipo de referencia; un Mac con 32 GB o mas es el minimo practico para contextos moderados.
- No esta pensado para GPUs NVIDIA: el formato es MLX y requiere la libreria mlx-lm, no compatible con vLLM, TGI o llama.cpp.
- Despliegue: `mlx-lm` (`python3 -m mlx_lm.generate`) para generacion puntual y `omlx serve` para exponer un servidor local.
- Latencia y throughput: no disponibles de forma cuantificada; la model card solo indica que las pruebas se ejecutaron en un M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hemmingway-1 oQ4e | ~27B | 262.144 | MLX 4 bits | Apache-2.0 | Enfoque conversacional, atencion hibrida |
| Ornith-1.5-35B oQ4e | 35B | no disponible | MLX 4 bits | no disponible | Comparado directamente en la model card; mejor en empatia y confianza |
| Altworld/Hemmingway-1 (original) | ~27B | 262.144 | safetensors bf16 | Apache-2.0 | Pesos sin cuantizar, mayor requisito de memoria |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre otros modelos de la misma categoria para ampliar la tabla.

## Limitaciones y advertencias

- La evaluacion se basa en un juez LLM (DeepEval GEval) con 50 casos por modelo, una muestra pequena que limita la significacion estadistica de las diferencias.
- El modelo obtiene peor puntuacion que Ornith-1.5 en empatia (0,72 frente a 0,85), confianza en peticiones dificiles (0,62 frente a 0,75) y estilo no-memo (0,71 frente a 0,82).
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de alucinacion o sesgo sistematico.
- La lista de idiomas soportados no esta disponible; el rendimiento fuera del ingles no esta verificado.
- El artefacto esta limitado a Apple Silicon: no puede desplegarse en infraestructura NVIDIA ni en la mayoria de servicios cloud estandar.
- El modulo MTP fue eliminado, por lo que se pierde cualquier ganancia de decodificacion especulativa presente en el modelo original.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Altworld/Hemmingway-1 antes de un uso comercial a gran escala.
- El modelo tiene solo 15 descargas y ninguna valoracion en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Hemmingway-1-oQ4e
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Herramienta de conversion Hermes Agent: https://hermes-agent.nousresearch.com
- Libreria de inferencia mlx-lm: no disponible enlace directo en la informacion proporcionada
