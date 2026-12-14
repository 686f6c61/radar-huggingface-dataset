# HowardHsuuu/factoid-clt-llama32-1b-nq-1m

## Resumen

El repositorio `HowardHsuuu/factoid-clt-llama32-1b-nq-1m` contiene cross-layer transcoders (CLT) especializados en dominios concretos, derivados del CLT base `mntss/clt-llama-3.2-1b-524k`, que a su vez opera sobre el modelo `meta-llama/Llama-3.2-1B`. No se trata de un modelo generativo al uso, sino de una herramienta de interpretabilidad mecanicista: los CLT son sparse autoencoders que descomponen las activaciones internas de un transformer en caracteristicas dispersas y, a diferencia de los SAE por capa, conectan multiples capas para reconstruir la salida del bloque MLP a partir de la representacion residual intermedia.

La relevancia de esta publicacion radica en su enfoque domain-specific: en lugar de entrenar un unico CLT generico, el autor ajusta el transcoder base sobre corpus especializados (en este caso, completado de hechos a partir de Natural Questions) para mejorar la reconstruccion y la fidelidad de las atribuciones en ese dominio. El repositorio incluye dos variantes de ajuste —un adaptador residual de 1.024 caracteristicas plegado sobre el CLT base y un fine-tune completo de todos los parametros— con evaluacion formal bloqueada antes del test.

La arquitectura subyacente es Llama-3.2-1B (1.240 millones de parametros, transformer decoder-only), pero los pesos publicados son los del transcoder, no los del modelo de lenguaje. El tamano del repositorio (188,2 GB) refleja la multiplicidad de checkpoints, shards y formatos exportados, no el tamano del modelo base. La licencia figura como "other", sujeta a los terminos de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) con activaciones JumpReLU sobre Llama-3.2-1B; hook de lectura `hook_resid_mid`, reconstruccion de `hook_mlp_out` |
| Parametros totales | No disponible (depende del checkpoint; 32.768 caracteristicas por capa en la variante full, 33.792 en la residual) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada del modelo base Llama-3.2-1B, 128.000 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; pesos exportados en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | other (sujeta a los terminos de Llama 3.2 y del checkpoint upstream) |
| Formato de pesos | safetensors (export circuit-tracer y formato nativo CLT-Forge); config.yaml, export.json y manifest.json con SHA-256 |

## Arquitectura y entrenamiento

Cada checkpoint es un CLT que lee la activacion residual intermedia (`hook_resid_mid`) de Llama-3.2-1B y reconstruye la salida del MLP (`hook_mlp_out`) mediante un diccionario disperso de caracteristicas con activacion JumpReLU. El transcoder base es `mntss/clt-llama-3.2-1b-524k`, con 16 capas cubiertas y exportacion en formato circuit-tracer. Se publican dos metodos de adaptacion al dominio de completado de hechos: (1) un adaptador residual de 1.024 caracteristicas plegado en el CLT base, con 33.792 caracteristicas por capa, y (2) un fine-tune completo de todos los parametros, con 32.768 caracteristicas por capa. Ambos se entrenaron sobre 4.718.592 posiciones.

El corpus de entrenamiento se construye a partir de una revision fijada de `lighteval/natural_questions_clean`, con ejemplos en formato `Question: <question>\nAnswer: <short answer>`; las particiones de validacion y test conservan un hecho por fila. Los puntos de operacion se seleccionan exclusivamente sobre la particion de validacion igualando el L0 total del CLT original sumado sobre las 16 capas, y se bloquean antes de la evaluacion en test y fuera de dominio. Los factores de escala del umbral positivo global (controles de evaluacion, no incorporados a los pesos) son 1,4669679095979213 para la variante residual y 0,943084792237925 para la full. El pipeline reproducible esta en la rama `howard/organized-pipeline` del repositorio `leonardofhy/clt-training`, con la revision fuente exacta fijada en el tag `factual-completion-20261108-source` (commit `09b091bfe39f462bf126053c3cea78740e9977a4`).

## Capacidades

- Descomposicion de activaciones internas de Llama-3.2-1B en caracteristicas dispersas interpretables, con conexiones entre capas.
- Reconstruccion de la salida del MLP a partir de la representacion residual intermedia, con metricas de fidelidad (EV-F, MSE, KL, acuerdo Top-1).
- Analisis de grafos de atribucion (attribution graphs) para rastrear que caracteristicas contribuyen a una prediccion concreta.
- Intervencion causal sobre caracteristicas y evaluacion de model replacement.
- Adaptacion a dominio especifico (completado de hechos) mediante adaptador residual o fine-tune completo.
- Exportacion a dos formatos (circuit-tracer y CLT-Forge) para inspeccion y continuacion del entrenamiento.
- No genera texto, no soporta tool calling ni razonamiento multi-paso: es una herramienta de analisis, no un modelo de lenguaje desplegable.

## Casos de uso

- Interpretabilidad de circuitos factuales: usar el CLT para identificar que caracteristicas del residual intermedio de Llama-3.2-1B predicen la respuesta corta a una pregunta de Natural Questions, y validar la atribucion con grafos de atribucion sobre prompts emparejados.
- Auditoria de alucinaciones en QA factual: comparar la reconstruccion del CLT sobre pares pregunta-respuesta correctos e incorrectos para localizar caracteristicas asociadas a recuperacion de hechos frente a generacion especulativa.
- Investigacion en mechanistic interpretability: emplear la variante full como referencia de alta fidelidad (EV-F 0,7940, KL 0,996) y la residual como alternativa mas barata (EV-F 0,7641) en estudios comparativos de metodos de adaptacion.
- Desarrollo de metodos de transcoders domain-specific: reutilizar el pipeline de `clt-training` y las configuraciones de dominio para entrenar CLT sobre otros corpus (codigo, biomedicina) partiendo del CLT base de 524k posiciones.
- Validacion de tecnicas de model replacement: sustituir componentes del modelo base por la reconstruccion del CLT y medir la degradacion (0,889 en residual, 0,929 en full) como proxy de la calidad del diccionario aprendido.
- Analisis de robustez fuera de dominio: dado que la model card advierte que el fine-tune completo altera mas el comportamiento out-of-domain que el adaptador residual, usar ambos checkpoints para estudiar el compromiso entre fidelidad in-domain y generalizacion.
- Reproducibilidad de experimentos: verificar los SHA-256 de `manifest.json` y reejecutar el launcher de la rama `howard/organized-pipeline` para replicar las tablas publicadas.

## Benchmarks y rendimiento

Resultados sobre la particion de test de completado de hechos (2.048 ejemplos), con L0 total igualado:

| CLT | Total L0 | EV-F | MSE | KL | Acuerdo Top-1 | Model replacement |
|---|---:|---:|---:|---:|---:|---:|
| original | 233,286 | 0,6430 | 0,003529 | 2,121 | 0,346 | 0,852 |
| residual | 233,354 | 0,7641 | 0,002476 | 1,312 | 0,605 | 0,889 |
| full | 233,486 | 0,7940 | 0,002066 | 0,996 | 0,646 | 0,929 |

Comparacion de grafos de atribucion sobre 200 prompts emparejados (mismos documentos, posiciones y objetivos):

| CLT | Graph replacement | Cuota de error directo | Solapamiento Top-10 con el original | Cuota de caracteristicas nuevas |
|---|---:|---:|---:|---:|
| original | 0,671 | 27,4% | 100% | 0,0% |
| residual | 0,773 | 20,0% | 90% | 11,4% |
| full | 0,786 | 18,4% | 84% | 0,0% |

No se han publicado resultados de benchmarks de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el objeto evaluado es un transcoder y no el modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 188,2 GB en total por la acumulacion de checkpoints y formatos; un unico subconjunto `circuit_tracer` en bfloat16 es sustancialmente menor, pero su tamano exacto no se documenta.
- GPU recomendadas: no disponible. Por el formato bfloat16 y la estructura de 16 capas con decenas de miles de caracteristicas, se requiere al menos una GPU con soporte bfloat16 (A100, H100, L40S, RTX 4090); la viabilidad en consumer GPU depende del subconjunto descargado.
- Despliegue: los checkpoints se cargan con `circuit-tracer` o con los scripts de evaluacion del repositorio companion; tambien en formato nativo CLT-Forge para continuar el entrenamiento. No se contempla vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.
- Almacenamiento: conviene descargar un unico subfolder mediante `allow_patterns`, no el repositorio completo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Caracteristicas por capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| factoid-clt-llama32-1b-nq-1m (residual) | CLT domain-specific | Llama-3.2-1B | 33.792 | No disponible | other | Hugging Face |
| factoid-clt-llama32-1b-nq-1m (full) | CLT domain-specific | Llama-3.2-1B | 32.768 | No disponible | other | Hugging Face |
| mntss/clt-llama-3.2-1b-524k | CLT base | Llama-3.2-1B | No disponible | No disponible | No disponible | Hugging Face |
| SAE por capa (familia generica) | Sparse autoencoder | Distintos | Variable | No aplica | Variable | Hugging Face |

La diferencia principal frente al CLT base es la especializacion en dominio: el CLT original obtiene EV-F 0,6430 y acuerdo Top-1 0,346 en el test factual, frente a 0,7641/0,605 (residual) y 0,7940/0,646 (full). Frente a un SAE por capa, el CLT cubre 16 capas de forma conjunta, lo que permite atribuciones que cruzan capas, a costa de un entrenamiento y un almacenamiento mucho mayores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; usarlo como tal es un error de categoria.
- La model card del CLT original no documenta sus datos de entrenamiento ni hiperparametros, lo que limita la trazabilidad del punto de partida.
- El fine-tune completo mejora la reconstruccion in-domain pero altera mas el comportamiento out-of-domain que el adaptador residual; la tabla in-domain no debe interpretarse como ranking general de calidad.
- Los resultados de intervencion causal sobre 10 prompts son diagnosticos, no una estimacion poblacional.
- El piloto historico de Natural Questions 1M (tag `nq-1m-pilot`) uso otra representacion de datos y otro protocolo de evaluacion; no es comparable con las tablas publicadas.
- Los factores de escala de umbral son controles de evaluacion y no estan incorporados a los pesos: reproducir las cifras exige aplicarlos explicitamente.
- Licencia "other": el uso comercial queda sujeto a los terminos de Llama 3.2 y del checkpoint upstream, no a una licencia permisiva propia.
- Sesgos y riesgo de alucinacion del modelo base (Llama-3.2-1B) se heredan en las activaciones analizadas, aunque el CLT no los genere por si mismo.
- Idiomas soportados no documentados; el corpus de entrenamiento es factual en ingles (Natural Questions).
- Cero descargas y un unico like en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HowardHsuuu/factoid-clt-llama32-1b-nq-1m
- CLT base: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset: https://huggingface.co/datasets/lighteval/natural_questions_clean
- Rama del pipeline: https://github.com/leonardofhy/clt-training/tree/howard/organized-pipeline
- Revision fuente del run: https://github.com/leonardofhy/clt-training/tree/factual-completion-20261108-source (commit `09b091bfe39f462bf126053c3cea78740e9977a4`)
- Tag del piloto historico: `nq-1m-pilot` (en el repositorio de Hugging Face)
