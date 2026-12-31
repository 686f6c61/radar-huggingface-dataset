# nayeemrahman13/YeemLoop-Dialog-DCN-30B

## Resumen

YeemLoop-Dialog-DCN-30B es un adaptador de pesos publicado por el usuario nayeemrahman13 sobre el modelo base PolyAI/Dialog-DCN-1-30B-A3B. No es un modelo independiente: se trata de un conjunto de adaptadores LoRA con pesos compartidos (weight-shared) que envuelve las capas 12 a 28 del transformer MoE base con una recurrencia de Mobius de K=2 por defecto (entrenada para K=4), junto con un front-end de audio no mutante que clona el grafo de la torre de audio con LoRA de rango 8.

Su proposito es resolver tareas de decision calibrada en una sola pasada forward bajo el contrato de DECA Bench (entrada de texto y audio a 16 kHz, salidas del tipo noul, choice o score, sin generar tokens y de forma estrictamente determinista). El adaptador anade aproximadamente 5,14 millones de parametros entrenables en un paquete de unos 20 MiB, lo que lo hace muy ligero frente a los 30B del modelo base.

Es relevante porque propone una aproximacion de bajo coste para evaluar decisiones calibradas multimodales (texto y audio) sobre un MoE de 30B, manteniendo la paridad numerica con el modelo base cuando los adaptadores estan desactivados (diferencia menor o igual a 1e-6). El autor reporta resultados en una suite interna bloqueada de cinco pilares con un compuesto del 84,84 % y latencias de 128,9 ms en texto y 157,2 ms en audio sobre H200 en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE base (PolyAI/Dialog-DCN-1-30B-A3B) con adaptadores LoRA de recurrencia Mobius compartida y front-end de audio LoRA |
| Parametros totales | 5,14 M entrenables en el adaptador (tamano del repo ~20 MiB); totales del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio de adaptadores LoRA cargable con transformers) |

## Arquitectura y entrenamiento

El adaptador aplica una recurrencia de Mobius con pesos compartidos (K=2 por defecto, entrenada para K=4) que envuelve las capas 12 a 28 del transformer MoE del modelo base. Cada iteracion usa LoRA de rango 16 con alpha=32 sobre las proyecciones q, k, v y o, promediado residual de Mobius 1/K y puertas de anclaje de entrada h_0 por canal aprendidas. Ademas, se incluye un LoRA de rango 8 en el proyector y en las 4 capas superiores del codificador de audio, sobre un grafo clonado que comparte los pesos congelados del modelo base original, de modo que el front-end de audio no muta la torre original.

Los pesos finales se obtienen mediante una mezcla (weight soup) 50/30/20 de tres adaptadores convergentes de las olas 3 y 6, entrenados con pares de contraste contrafactual (base, flip e invariant). El adaptador conserva la paridad con el base cuando se desactiva (diferencia menor o igual a 1e-6). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decision calibrada en una sola pasada forward con salidas de tipo noul, choice y score (sin generacion de tokens).
- Ingesta multimodal: texto y audio a 16 kHz en el mismo contrato de peticion.
- Determinismo estricto: la verificacion con tries=3 reporta 0/20 cambios y una diferencia maxima de probabilidad de 0,00e+00.
- Recurrencia de Mobius configurable (K=2 por defecto, entrenada para K=4) que reutiliza pesos compartidos en las capas 12 a 28.
- No disponible: tool calling, function calling, razonamiento multi-paso, soporte de agentes y capacidades multilingues, ya que la informacion proporcionada no las documenta.

## Casos de uso

- Evaluacion de decisiones calibradas en benchmark DECA: el adaptador permite ejecutar peticiones de texto y audio bajo el contrato noul/choice/score con salida determinista, util para reproducir la suite de cinco pilares y comparar configuraciones de K.
- Filtrado y moderacion de audio de contacto con clientes: al combinar texto y audio a 16 kHz en una sola pasada, puede clasificar llamadas grabadas (n=64 en deca-realistic reporta 93,75 %) descartando las que requieren revision humana.
- Clasificacion de audio real con acentos y solapamiento de habla: la evaluacion AppTek con n=60 reporta 88,33 %, un escenario adecuado para triaje de llamadas en centros de atencion con hablantes no nativos.
- Verificacion contrafactual de invariantes: la mezcla de adaptadores se entreno con pares base/flip/invariant, lo que facilita pruebas de robustez donde se altera un atributo del estado y se exige una respuesta coherente.
- Prototipado rapidico sobre un MoE de 30B: al anadir solo unos 20 MiB de pesos LoRA, se puede acoplar a PolyAI/Dialog-DCN-1-30B-A3B con el cargador load_yeemloop.py sin duplicar el modelo base.
- Validacion de modelo en pipelines de evaluacion continua: la latencia mediana de 128,9 ms (texto) y 157,2 ms (audio) en H200 bf16 permite incluir el adaptador como etapa de scoring en una bateria de CI con verificacion de determinismo en tres intentos.
- Investigacion sobre recurrencia de Mobius en MoE: la configuracion K=2 frente a K=4 entrenado sirve para estudiar el efecto de la profundidad efectiva y el anclaje h_0 en tareas de decision.

## Benchmarks y rendimiento

Resultados reportados por el autor en la suite interna bloqueada de cinco pilares (H200 bf16, latencia mediana sincronizada, tries=3 con 0/20 cambios y 0,00e+00 de diferencia maxima de probabilidad):

| Metrica | Resultado |
|---|---:|
| Compuesto de 5 pilares (K=2) | 84,84 % |
| deca-realistic texto (n=180) | 96,11 % |
| deca-realistic audio (n=64) | 93,75 % |
| OOD rule (0,5 * (sh_trul + a2_rule)) | 81,25 % |
| Audio externo real (0,5 * (ADB-128 + BBA-128)) | 64,77 % |
| AppTek acento real y solapamiento (n=60) | 88,33 % |
| NLL medio (12 suites) | 0,4437 |
| DECA-9 publico (n=9, comprobacion de sanidad) | 6/9 (66,7 %) |
| Latencia p50 en H200 (K=2, texto / audio) | 128,9 ms / 157,2 ms |

El propio autor senala que DECA-9 publico (n=9) es solo una comprobacion de puesta en marcha: Bluejay custodia 300 preguntas de texto y 90 de audio en su leaderboard privado del DECA Bench, cuyos resultados se miden mediante deca-bench. No se publican comparativas con MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- El adaptador ocupa unos 20 MiB, pero requiere cargar el modelo base PolyAI/Dialog-DCN-1-30B-A3B en memoria; la VRAM necesaria para el conjunto no esta detallada en la informacion proporcionada.
- GPU de referencia en la evaluacion del autor: NVIDIA H200 en bf16 (latencia p50 de 128,9 ms en texto y 157,2 ms en audio con K=2).
- No se documenta el comportamiento en GPU de consumo ni cuantizaciones disponibles para el adaptador.
- Despliegue: el cargador propio load_yeemloop.py expone load_model(adapter_dir, base_dir, passes=2) y una funcion answer(req) con estado, pregunta y audio opcional en bytes WAV.
- No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, ni estimaciones de throughput en tokens por segundo, dado que el modelo no genera tokens en este contrato.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. El unico punto de referencia es el modelo base PolyAI/Dialog-DCN-1-30B-A3B (Apache-2.0), sobre el que este adaptador se aplica.

| Aspecto | YeemLoop-Dialog-DCN-30B | PolyAI/Dialog-DCN-1-30B-A3B |
|---|---|---|
| Tipo | Adaptador LoRA con recurrencia de Mobius y front-end de audio | Modelo base MoE |
| Parametros entrenables | 5,14 M (~20 MiB) | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 |
| Tarea | Decision calibrada en una pasada (DECA Bench) | No disponible |
| Determinismo | Verificado: 0/20 cambios en tries=3 | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos no documentados en la informacion disponible.
- Riesgo de alucinacion no aplicable en la misma medida que en modelos generativos, ya que el contrato no genera tokens; no obstante, la calibracion fuera de dominio cae a un 81,25 % en la regla OOD.
- El rendimiento en audio externo real baja a un 64,77 %, muy por debajo del 93,75 % en deca-realistic de audio; debe tenerse en cuenta antes de usarlo en produccion sobre audio no controlado.
- El conjunto de evaluacion publico DECA-9 es muy reducido (n=9) y el autor lo describe como comprobacion de sanidad, no como resultado representativo.
- El adaptador depende de la revision fija 8aedfdd55304aa4915ed6fdc6633183274bf004e del modelo base; usar otra revision podria romper la paridad numerica.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta y tiene un tamano de 0,0 GB, lo que sugiere que los pesos podrian no estar subidos o no ser accesibles; conviene verificar la disponibilidad real de los archivos.
- Licencia Apache-2.0 tanto para adaptador como para base, sin restricciones documentadas para uso comercial.
- Soporte de idiomas no declarado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nayeemrahman13/YeemLoop-Dialog-DCN-30B
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Repositorio de codigo y registros experimentales: https://github.com/nayeemrahman13/looped-decision-models
- DECA Bench: https://github.com/bluejay-ai-dev/deca-bench
