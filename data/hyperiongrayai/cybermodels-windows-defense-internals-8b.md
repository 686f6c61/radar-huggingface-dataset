# HyperionGrayAI/cybermodels-windows-defense-internals-8b

## Resumen

HyperionGrayAI/cybermodels-windows-defense-internals-8b (v0.4) es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-8B, especializado en seguridad defensiva de Windows y arquitectura del kernel. Lo desarrolla Hyperion Gray y forma parte de la familia de "cybermodels" orientados a conocimiento tecnico de seguridad, con un alcance estrictamente defensivo: Security Reference Monitor, tokens, ACL y MIC, Credential Guard, VBS y HVCI, WDAC, PPL, ETW-Ti y arquitectura defensiva de drivers.

El adaptador se ha entrenado con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion dispersa de `lm_head` de rango 8, y declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion retenida. El repositorio incluye el adaptador PEFT en safetensors, su configuracion, un indice offline SQLite FTS5 de referencias y una version GGUF v3 del LoRA para `llama.cpp`.

Su relevancia practica es acotada pero clara: no es un modelo generalista, sino un especialista de dominio que se apoya en recuperacion (RAG) sobre un indice de referencias fijado, lo que permite respuestas trazables en un area donde la precision factual importa mas que la fluidez. El modelo base aporta el conocimiento general y el adaptador orienta la generacion hacia terminologia y procedimientos de seguridad defensiva de Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptacion dispersa de `lm_head` de rango 8 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible; se distribuye adaptador PEFT en safetensors y LoRA en GGUF v3 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`), GGUF v3 (`adapter.gguf`), configuracion JSON |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 8, no un modelo completo. Se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros del que no se detallan en la informacion disponible datos de contexto, composicion del dataset base ni proceso de alineamiento. La adaptacion se concentra en una modificacion dispersa de la capa `lm_head`, lo que sugiere un ajuste orientado a la distribucion de tokens de salida mas que a una reescritura profunda de las representaciones internas.

El entrenamiento se realizo con una tecnica propia descrita como GPUless native averaged MeZO + pTPU VNNI. MeZO es un metodo de optimizacion sin gradientes (zeroth-order) que reduce drasticamente los requisitos de memoria; el autor lo combina con promediado nativo de actualizaciones y con instrucciones VNNI (vectorizacion de enteros) sobre pTPU. El autor declara explicitamente que no hay fuga de pasajes entre los splits de entrenamiento y de evaluacion retenida, lo que refuerza la validez de las metricas de evaluacion presentadas.

Junto al adaptador se publica un indice SQLite FTS5 de referencias fijado offline, pensado para recuperacion de pasajes en tiempo de inferencia. El flujo previsto es, por tanto, hibrido: recuperacion FTS5 de fragmentos de referencia y generacion condicionada por el adaptador.

## Capacidades

- Generacion de texto en ingles sobre seguridad defensiva de Windows y arquitectura del kernel.
- Conocimiento especifico de Security Reference Monitor, tokens, ACL y MIC, Credential Guard, VBS y HVCI, WDAC, PPL y ETW-Ti.
- Respuestas orientadas a arquitectura defensiva de drivers y kernel de Windows.
- Integracion con recuperacion documental mediante el indice SQLite FTS5 incluido en el repositorio.
- Soporte de despliegue en `llama.cpp` mediante el LoRA en GGUF v3.
- Capacidad de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata (`language: en`).

## Casos de uso

- Revision de configuracion de WDAC: el modelo puede explicar el modelo de politicas de control de aplicaciones de Windows y ayudar a redactar reglas, apoyandose en el indice FTS5 para citar referencias concretas en lugar de improvisar.
- Analisis de arquitectura de drivers defensivos: util como asistente para discutir requisitos de firma, PPL y aislamiento de procesos en el diseno de componentes de seguridad del kernel.
- Formacion tecnica interna: generacion de explicaciones sobre Credential Guard, VBS y HVCI para equipos de operaciones, con la ventaja de que las respuestas se pueden contrastar contra el indice de referencias incluido.
- Asistencia en triaje de eventos ETW-Ti: el modelo puede ayudar a interpretar la semantica de eventos de telemetria de amenazas y proponer hipotesis de investigacion, siempre con validacion humana.
- Documentacion de procedimientos defensivos: redaccion de guias y runbooks sobre hardening de Windows a partir de los pasajes recuperados del indice.
- Evaluacion comparativa de controles: apoyo a la hora de explicar diferencias entre mecanismos (por ejemplo, WDAC frente a AppLocker, o PPL frente a aislamiento de procesos) en contextos de auditoria.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion retenida del propio autor, sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1478 | 47,63 % | 47,50 % | 3,256 | 3,244 |
| Con recuperacion FTS5 (`test-rag`) | 2370 | 92,41 % | 93,08 % | 0,624 | 0,570 |

La lectura tecnica es relevante: sin recuperacion, el adaptador no mejora de forma apreciable al modelo base (incluso empeora ligeramente en Top-1, con una mejora marginal en NLL). Con recuperacion FTS5, ambos modelos suben por encima del 92 % de Top-1, y el LoRA aporta una mejora pequena pero consistente (93,08 % frente a 92,41 % en Top-1; 0,570 frente a 0,624 en NLL). Esto indica que el valor practico del artefacto depende criticamente del pipeline de recuperacion, no del adaptador por si solo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo de 8.000 millones de parametros, los requisitos vendran determinados por el modelo base y la cuantizacion elegida, no por el adaptador.
- GPU recomendadas: no disponible. El autor enfatiza el caracter "GPUless" del entrenamiento, no de la inferencia.
- Cabe en GPU consumer: no disponible con datos verificados; depende del modelo base Qwen3-8B y de la cuantizacion aplicada.
- Opciones de despliegue: `llama.cpp` (se incluye LoRA en GGUF v3), ecosistema PEFT/Hugging Face Transformers para cargar el adaptador sobre el modelo base. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el artefacto se compara internamente contra su propio modelo base:

| Modelo | Parametros | Contexto | Top-1 (test-rag) | NLL (test-rag) | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8B (segun nombre del modelo) | No disponible | 92,41 % | 0,624 | No disponible en la informacion |
| Cybermodels Windows Defense Internals 8B (LoRA v0.4) | Adaptador LoRA rango 8 sobre Qwen3-8B | No disponible | 93,08 % | 0,570 | Apache 2.0 |

No hay comparativa con otros especialistas de seguridad defensiva en la informacion disponible.

## Limitaciones y advertencias

- El adaptador apenas mejora al modelo base sin recuperacion: en `test-closed` el Top-1 pasa de 47,63 % a 47,50 %. Usarlo sin el pipeline FTS5 no aporta ventaja medible.
- El alcance es estrictamente defensivo y de dominio muy acotado (Windows internals y seguridad del kernel); fuera de ese ambito el adaptador no esta evaluado.
- Idioma limitado al ingles segun la metadata; no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion factual en un dominio donde los detalles tecnicos son criticos: toda salida debe contrastarse contra el indice de referencias o documentacion oficial.
- El recuento de parametros del repositorio no esta verificado y el tamano del repo figura como 0.0 GB; no deben inferirse de ahi requisitos de memoria.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Qwen/Qwen3-8B, que no se detalla en la informacion disponible.
- El autor no publica benchmarks estandar ni evaluacion de sesgos; no hay datos sobre comportamiento en produccion a escala.
- El modelo se publica como adaptador PEFT, no como checkpoint completo: requiere descargar y cargar el modelo base para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-defense-internals-8b
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
