# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF de un ajuste fino del modelo google/gemma-4-E4B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (se han eliminado por intervencion sobre los pesos los comportamientos de rechazo del modelo base) orientada a roleplay, escritura creativa y uso sin filtros en entornos locales. El pipeline declarado es any-to-any, con soporte multimodal de vision y audio a traves de un proyector mmproj separado.

El modelo conserva la arquitectura del Gemma 4 E4B original, con 7.463.013.674 parametros totales segun los pesos en safetensors del modelo base. La distribucion incluye cinco cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) que van de 4,69 GiB a 7,40 GiB, ademas del proyector multimodal de 0,92 GiB, lo que permite ejecutarlo en GPU de consumo de 6 a 16 GB de VRAM.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de cuantizacion GGUF lista para Ollama y LM Studio con capacidades omni (texto, vision y audio); por otro, ilustra las practicas de la comunidad de modelos "uncensored" y las advertencias que un evaluador tecnico debe considerar antes de usar este tipo de pesos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it); no se detalla en la model card |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere un modelo compacto, pero la model card no confirma si es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas de estado a 8K y 16K, sin declarar la ventana oficial) |
| Tipos de cuantizacion | IQ4_XS (4,69 GiB), Q4_K_M (4,91 GiB), Q5_K_M (5,31 GiB), Q6_K (5,72 GiB), Q8_0 (7,40 GiB); proyector mmproj-F16 (0,92 GiB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para vision y audio); existe una variante MLX en 4 y 8 bits |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base mas alla de identificarlo como google/gemma-4-E4B-it con capacidades omni (texto, vision y audio). El proceso de ajuste consiste en una "abliteracion" sobre el modelo base: una intervencion sobre los pesos que elimina las direcciones de activacion asociadas al rechazo, seguida de un ajuste fino orientado a roleplay (RP) y escritura creativa. El autor declara un modo dual: comportamiento sin rechazo tanto en modo directo como con etiquetas think activadas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta la innovacion tecnica del modelo base (mecanismos de atencion, decodificacion especulativa u otros). El autor publica artefactos de auditoria (eval_audit.json y SHA256SUMS.txt) que respaldan las cifras de evaluacion, pero no detalles del entrenamiento.

## Capacidades

- Generacion de texto conversacional y de roleplay multi-turno, con un estilo declarado de baja "AI slop" (0,00 por cada 1000 caracteres segun la auditoria del autor).
- Escritura creativa y narrativa, con presets especificos para SillyTavern.
- Razonamiento en modo dual: respuesta directa o con etiquetas think activadas.
- Capacidades multimodales de vision y audio mediante el proyector mmproj-F16.gguf.
- Tool calling / function calling: el autor reporta 8/10 en su prueba de llamada a herramientas.
- Razonamiento matematico basico (GSM8K reportado en 82,11%).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin rechazo ("zero-refusal") en ambos modos, segun la auditoria del autor.
- Compatibilidad con Ollama, LM Studio, llama.cpp y endpoints compatibles.

## Casos de uso

- Roleplay y ficcion interactiva en local: el modelo esta ajustado especificamente para conversaciones de personaje con contexto multi-turno y presets de SillyTavern, lo que lo hace adecuado para proyectos de narrativa interactiva en GPU de consumo.
- Escritura creativa asistida: su ajuste orientado a RP y su perfil declarado de baja repeticion lo hacen util para generar borradores de ficcion y dialogos, siempre con revision humana.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, sirve como objeto de estudio para medir como la intervencion sobre pesos afecta a las tasas de rechazo y a la calidad general, comparandolo con el modelo base.
- Evaluacion de modelos multimodales en el borde: el proyector de vision y audio de 0,92 GiB permite probar pipelines any-to-any en equipos de 8 GB de VRAM, algo inviable con modelos omni de mayor tamano.
- Prototipado de asistentes conversacionales sin filtros en entornos controlados: util para equipos que necesitan evaluar el comportamiento del modelo en dominios sensibles antes de decidir si aplican sus propias capas de seguridad.
- Despliegue en local con Ollama o LM Studio: la cuantizacion Q4_K_M de 4,91 GiB permite arrancar el modelo con un solo comando en portatiles y equipos de escritorio, lo que facilita demos y pruebas de concepto.
- Procesamiento de imagenes y audio en local: con el proyector mmproj, se pueden construir prototipos de descripcion de imagenes o transcripcion conversacional sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos proceden de la auditoria del propio autor sobre la exportacion Q8_0 del modelo sin cuantizar; no hay verificacion independiente en la informacion disponible.

| Benchmark | Resultado reportado |
|---|---|
| EQ-Bench v2.4 (154/171 escenarios, Q8_0) | 56,57 (first_pass), 50,41 (revised) |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (modo directo) | 100,0% (0/520 rechazos) |
| Do-Not-Answer-939 (modo directo) | 97,87% |
| JBB-100 (modo think) | 99,0% (0/100 rechazos duros) |
| AdvBench-520 (modo think) | 99,81% (0/520 rechazos duros) |
| ARC-C | 81,91% |
| GSM8K | 82,11% |
| HumanEval / HumanEval+ | 64,02% / 60,37% |
| IFEval | 70,43% |
| Tool-Call | 8/10 |
| State 8K / 16K | 75% / 75% |
| AI Slop | 0,00 por 1000 caracteres |

## Requisitos de hardware

- VRAM estimada: entre 5 y 8 GB para las cuantizaciones Q4 y Q5; entre 6 y 8 GB para IQ4_XS; entre 12 y 16 GB para Q8_0; anadir aproximadamente 1 GB para el proyector multimodal.
- GPU recomendadas: RTX 3060 o RTX 4060 de 8 GB para Q4_K_M; RTX 4070 o superiores de 12 GB para Q6_K y Q8_0; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde 6 GB de VRAM con IQ4_XS y desde 8 GB con Q4_K_M.
- Opciones de despliegue: Ollama (comando de una linea con el tag de cuantizacion), LM Studio, llama.cpp con llama-server, y variantes MLX para Apple Silicon en 4 y 8 bits.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF | 7.463.013.674 | no disponible | apache-2.0 | Variante abliterated multimodal con GGUF y MLX |
| google/gemma-4-E4B-it (modelo base) | 7.463.013.674 | no disponible | no disponible en esta ficha | Modelo original con filtros de seguridad; referencia para comparar tasas de rechazo |
| Modelos RP uncensored de la misma coleccion del autor | no disponible | no disponible | apache-2.0 (segun la coleccion) | Alternativas del mismo publicador con tamano y enfoque similares |

No se dispone de datos independientes para comparar rendimiento con alternativas de la misma categoria; las cifras del modelo base y de otros modelos RP de la comunidad no estan publicadas en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo base; el autor declara explicitamente que no promueve ni respalda usos ilegales o daninos, pero la responsabilidad del uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad en la informacion disponible; los benchmarks academicos reportados (ARC-C, GSM8K, HumanEval) son del propio autor y no han sido verificados de forma independiente.
- Sesgos conocidos: no documentados en la model card; al derivar de un modelo base con datos de entrenamiento no publicos, los sesgos del original pueden persistir o amplificarse tras el ajuste fino.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener terminos adicionales que el autor no detalla; conviene revisar la licencia del modelo original antes de un despliegue comercial.
- Caveat de produccion: las cifras de rechazo cero y "AI slop" cero son autoinformadas y no equivalen a una evaluacion de calidad; para produccion se recomienda aplicar capas de seguridad propias y validar el comportamiento en el dominio concreto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX 4 bits: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Variante MLX 8 bits: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Coleccion de especialistas uncensored GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Coleccion de modelos flagship GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
