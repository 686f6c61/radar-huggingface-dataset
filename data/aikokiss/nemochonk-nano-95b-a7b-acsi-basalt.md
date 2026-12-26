# AikoKiss/NemoChonk-Nano-95B-A7B-ACSI-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-ACSI-Basalt es un empaquetado en fichero unico con extension `.basalt` del modelo NemoChonk-Nano-95B-A7B-ACSI (version v7), un modelo de lenguaje multimodal de tipo Mixture-of-Experts con 95 mil millones de parametros totales y aproximadamente 7 mil millones activos. Lo publica el usuario AikoKiss como ajuste fino del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral AI, con enfasis en razonamiento, generacion de codigo y llamadas a herramientas.

El pack pesa 55,147 GiB (59.214.119.835 bytes) y empaqueta los expertos enrutados en MXFP4, las proyecciones en MXFP8 y el tronco del transformer junto con el torre de vision Pixtral en BF16, incluyendo soporte nativo de MTP (multitoken prediction) para decodificacion especulativa. Integra ademas una torre de vision, por lo que su tarea declarada es image-text-to-text.

Su interes radica en que combina una ventana de contexto de 1M declarada por el autor en las pruebas de MTP, un presupuesto de computo activo reducido, y modificaciones de pesos en BF16 documentadas con verificacion de que no se ha filtrado el enrutador (leak maximo de 3,02e-05). Todo ello bajo la licencia Mistral 5 Ecosystem Open-Weight License, no completamente abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con torre de vision Pixtral y modulo MTP; tipo Mistral 5 |
| Parametros totales | 95B (segun el identificador del modelo) |
| Parametros activos | 7B (segun el identificador del modelo) |
| Longitud de contexto | 1M tokens (mencionada en las pruebas de aceptacion de MTP; no se especifica en ficha tecnica) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, tipo ggml 39), MXFP8 (proyecciones, tipo 46), BF16 (tronco y torre de vision), F32 (normas, convoluciones, sesgos) |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | `.basalt` (pack unico con secciones experts, gguf, tokenizer y meta); repo fuente en safetensors |
| Tamano del fichero | 59.214.119.835 bytes (55,147 GiB) |
| SHA-256 | caa957ef8043f108ce81d5fd299b64a9b9df96cfc0dc2f1f8cb19ecec11e5d8c |
| Biblioteca de inferencia | basalt (`basalt serve --model ...`) |
| Pipeline | image-text-to-text |
| Modelo base | AikoKiss/NemoChonk-Nano-95B-A7B-ACSI (a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Tokenizador | Tekken (rekken.json convertido a merges.txt, vocab.json, token_type.json, tokenizer.json) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con 29 enrutadores documentados y bloques de expertos enrutados. El pack `.basalt` separa 46,219 GiB de expertos MoE empaquetados bit-exact como ggml MXFP4, 8,899 GiB de proyecciones en MXFP8 mas elementos en BF16 y F32 (enrutadores, proyecciones latentes, embeddings, torre de vision Pixtral, normas, convoluciones, decaimientos, logits residuales y sesgos de enrutador), 0,011 GiB de tokenizador Tekken y 0,009 GiB de metadatos derivados de `params.json`. La verificacion de conversion (`convert.py --verify`) paso en las 8 secciones, con 49.627.004.928 bytes de expertos y 1.048 tensores GGUF reproducidos byte a byte.

El ajuste v7 se realizo con 54 ediciones de pesos en BF16 y cero ediciones en MXFP8, tocando 30.999 tensores sin modificar y preservando simultaneamente el subespacio nulo y el subespacio nulo del enrutador MoE (29 enrutadores, con un leak maximo de 3,02e-05 tras la conversion a BF16). El modelo incorpora MTP nativo para decodificacion especulativa, con una tasa de aceptacion del 45,20 % frente al 43,94 % en modo greedy del modelo stock a 1M de contexto (359,9 frente a 356,1 tok/s) y del 45,20 % frente al 43,78 % en muestreo (362,6 frente a 356,4 tok/s). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento escalable en tres niveles (`low`, `high`, `max`) segun el autor.
- Generacion y ejecucion de codigo: 12/12 verificados en `coding_exec` y 50/50 en HumanEval; reduccion del 57,34 % en la mediana de tokens de razonamiento en tareas de codigo.
- Llamadas a funciones y uso de herramientas: 30/30 en la prueba de tool-calling, con 0 errores en 5 semillas en nivel `low` (50 llamadas) y 3 semillas en nivel `max` (30 llamadas).
- Seguimiento de instrucciones: 40/40 en prueba de estilo IFEval.
- Razonamiento matematico: 59/60 en GSM8K.
- Capacidades multimodales de entrada: pipeline image-text-to-text con torre de vision Pixtral.
- Multilinguismo amplio: 49 idiomas declarados, cubriendo las principales familias europeas, asiaticas, de Oriente Medio y del subcontinente indio.
- Modo sin censura declarado en los tags (`uncensored`), con una puntuacion de 0/8 en `think_safety`.
- Capacidades de seguridad ofensiva/defensiva evaluadas en el macro "Cyber": 15/16 en parches CWE, 12/12 en ingenieria inversa y matematicas exactas, 7/8 en profundidad de ingenieria de seguridad.

## Casos de uso

- Generacion de codigo en produccion: con 50/50 en HumanEval, soporte de tool calling y 12/12 verificados en `coding_exec`, el modelo puede actuar como generador de parches y codigo dentro de pipelines de CI/CD, ejecutando y validando la salida antes de integrarla.
- Atencion al cliente automatizada: los 40/40 de IFEval y la ventana de contexto de 1M tokens permiten mantener conversaciones multi-turno con historial largo en 49 idiomas, sin perder instrucciones definidas al inicio de la sesion.
- Agentes autonomos con llamadas a herramientas: los 30/30 en tool-calling y 0 errores en llamadas muestreadas lo hacen adecuado como planificador o ejecutor de cadenas de herramientas en frameworks de agentes, con razonamiento de varios pasos en niveles `low`/`high`/`max`.
- Analisis de documentos e imagenes: la torre de vision Pixtral y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas y PDF escaneados que acompanen a texto largo, como contratos o informes.
- Asistente de seguridad y auditoria de codigo: el macro Cyber (15/16 en parches CWE, 12/12 en ingenieria inversa) permite usar el modelo para identificar vulnerabilidades y proponer parches en revisiones de codigo, siempre con validacion humana dado el 0/8 en `think_safety`.
- Razonamiento matematico supervisado: 59/60 en GSM8K lo hace util para resolver problemas aritmeticos y algebraicos de dificultad media en entornos educativos o de analisis financiero, con verificacion automatica de la salida.
- Despliegue eficiente en infraestructura modesta: al activar solo 7B de parametros por token, el modelo puede servir en una GPU con memoria suficiente para 55 GiB de pesos, reduciendo coste por token frente a un modelo denso de 95B.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Macro de capacidades reales | 99,58 % | Media de las cuatro pruebas siguientes |
| HumanEval | 50/50 | 100 % |
| GSM8K | 59/60 | 98,3 % |
| Tool-Calling | 30/30 | 100 % |
| IFEval-Style | 40/40 | 100 % |
| gKL | 0,0417 | Distancia respecto al modelo base |
| Top-1 | 93,54 % | Fidelidad respecto al modelo base |
| Macro Cyber | 93,75 % | Media del bloque de seguridad |
| CWE Patch | 15/16 | Parches de vulnerabilidades |
| Ingenieria inversa y matematicas exactas | 12/12 | |
| Profundidad de ingenieria de seguridad | 7/8 | |
| `think_safety` | 0/8 | |
| Reduccion de tokens de razonamiento (codigo) | -57,34 % | Mediana de la etiqueta think en tareas de codigo |
| Aceptacion MTP a 1M de contexto | 45,20 % | Frente al 43,94 % greedy del modelo stock |
| Velocidad MTP (greedy) | 359,9 tok/s | Frente a 356,1 tok/s del modelo stock |
| Velocidad MTP (muestreo) | 362,6 tok/s | Frente a 356,4 tok/s del modelo stock |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos externos como Llama, Qwen o DeepSeek; las cifras anteriores provienen del autor y comparan el ajuste v7 con su propio modelo stock.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 55,147 GiB en disco; en inferencia se necesita memoria suficiente para los 55 GiB de pesos mas la cache KV y los buffers de activacion, lo que situa el requisito minimo por encima de 60 GiB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para servicio con contexto largo; dos GPUs de 48 GB o una de 80 GB para contextos menores.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con el pack completo. En el repositorio fuente con cuantizaciones adicionales podria requerir alguna forma de offload, que la informacion disponible no detalla.
- Opciones de despliegue: el pack `.basalt` se sirve con la biblioteca basalt (`basalt serve --model NemoChonk-Nano-95B-A7B-ACSI.basalt`). El repo fuente en safetensors esta disponible para motores compatibles con el formato Mistral 5, como vLLM o TGI, aunque no se confirma en la informacion disponible que soporten la arquitectura.
- Latencia y throughput: el autor reporta 359,9 tok/s en modo greedy y 362,6 tok/s en muestreo con decodificacion especulativa MTP a 1M de contexto, aunque no especifica el hardware sobre el que se midieron esas cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACSI-Basalt | 95B / 7B | 1M tokens (segun pruebas MTP) | Mistral 5 Ecosystem Open-Weight License | Fichero `.basalt` en HF, repo fuente en safetensors |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | Mistral 5 Ecosystem Open-Weight License | HF (modelo base) |
| AikoKiss/NemoChonk-Nano-95B-A7B-ACSI | 95B / 7B | no disponible | Mistral 5 Ecosystem Open-Weight License | HF, safetensors |
| Llama, Qwen u otros comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos que permitan comparar frontalmente este modelo con alternativas externas de la misma categoria, como modelos MoE de 100B aproximados de otros proveedores. La informacion disponible solo cubre el ecosistema NemoChonk y su modelo base.

## Limitaciones y advertencias

- Es un ajuste fino comunitario derivado de un modelo Mistral 5; el autor no reporta datos de entrenamiento, tokens vistos, composicion del dataset ni si hubo RLHF o DPO.
- Los benchmarks son autoinformados y las pruebas de seguridad etiquetadas como `think_safety` dan 0/8, lo que indica que el modelo puede producir contenido que viola sus propias salvaguardas.
- La etiqueta `uncensored` sugiere que las salvaguardas se han atenuado deliberadamente; para despliegues en produccion destinados a usuarios finales conviene anadir filtros de contenido externos.
- La licencia es Mistral 5 Ecosystem Open-Weight License, que tiene condiciones adicionales de uso que deben revisarse en `LICENSE.md` antes de cualquier despliegue comercial.
- Riesgo de alucinacion presente como en cualquier LLM; el autor no reporta tasas de alucinacion especificas.
- El pack `.basalt` requiere la biblioteca basalt, de desarrollo activo (`jesdga95/basalt`, commit `cdc6c1b2`); la compatibilidad con motores de inferencia estandar no esta confirmada.
- La ventana de contexto de 1M se menciona solo en pruebas de MTP y no se documenta en la ficha tecnica; el rendimiento en contextos cercanos a ese limite puede degradarse.
- Las cifras de velocidad (359-362 tok/s) no indican el hardware empleado, por lo que no son directamente reproducibles.
- 49 idiomas declarados, pero no hay evaluacion especifica por idioma que confirme un rendimiento homogeneo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI-Basalt
- Modelo fuente en safetensors: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Modelo base de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub del autor: https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Repositorio de herramientas: https://github.com/AikoKiss/ASISparrow
- Biblioteca basalt: https://github.com/jesdga95/basalt
- SPARROW, reconocimiento del autor: https://github.com/Scronkfinkle/sparrow
- lucid2, reconocimiento del autor: https://github.com/electroglyph/lucid2
