# learningSarvesh/bharat-pii-qwen3.5-4b

## Resumen

BharatPII es un adaptador PEFT (LoRA) sobre el modelo base Qwen3.5-4B, publicado por el usuario learningSarvesh, orientado a la deteccion y redaccion de datos personales identificables (PII) en texto en ingles, hindi e Hinglish. El objetivo es identificar identificadores indios como Aadhaar, PAN, UPI, telefonos y datos bancarios antes de que la informacion llegue a logs, sistemas de analitica o LLMs de terceros.

El modelo se presenta como una solucion on-premise para equipos que necesitan cumplir con la DPDP Act india (la mayoria de obligaciones aplican desde el 13 de mayo de 2027). Se entrena sobre datos sinteticos con etiquetas exactas y se evalua en 500 filas reservadas con formulaciones no vistas en entrenamiento, donde obtiene un F1 de 0.8708 frente a 0.8145 de reglas regex y 0.5597 del modelo base sin ajustar.

El repositorio ocupa 0.2 GB y contiene unicamente los pesos del adaptador, no el modelo completo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador sobre un modelo base de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se distribuye en formato safetensors y requiere cargar el modelo base para su uso. No se detalla en la informacion disponible la configuracion concreta de LoRA (rango, alpha, modulos objetivo) ni la longitud de contexto del modelo base.

El entrenamiento se realizo con 3.000 filas de entrenamiento, 200 de desarrollo y 500 de test, todas sinteticas y con etiquetas exactas. Cada Aadhaar generado incluye un digito de control Verhoeff invalido, y el dataset incorpora negativos dificiles (IDs de pedido, numeros AWB y de ticket) que se parecen a identificadores sin serlo. El flujo de trabajo incluye herramientas de Adaption (Adaptive Data y AutoScientist): se incorporaron 500 filas adaptadas que pasaron las comprobaciones de etiquetas. No se especifica si hubo RLHF o DPO.

## Capacidades

- Deteccion de PII en texto en ingles, hindi e Hinglish.
- Reconocimiento de diez tipos de entidad, entre ellos Aadhaar, PAN, UPI, telefonos y datos bancarios.
- Generacion de salida en JSON valido (1.0 de tasa de JSON valido en el conjunto de test).
- Redaccion de datos antes de enviarlos a logs, analitica o LLMs de terceros.
- Distincion entre identificadores reales y negativos dificiles que imitan su formato.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtro de pre-redaccion en pipelines de datos: el modelo se ejecuta antes de que los registros lleguen a un sistema de logs o a un LLM externo, sustituyendo o complementando reglas regex con un F1 superior (0.8708 frente a 0.8145).
- Cumplimiento de la DPDP Act india: equipos que procesan tickets de soporte o chats en hindi e Hinglish pueden redactar identificadores antes de almacenarlos, con revision humana como paso final.
- Enmascarado en atencion al cliente: conversaciones multi-turno con datos de clientes se filtran antes de pasar a analitica o a un asistente automatizado.
- Procesamiento on-premise de datos sensibles: al ser un adaptador de 0.2 GB sobre un modelo de 4B, puede desplegarse en infraestructura propia sin enviar datos a servicios en la nube.
- Auditoria de conjuntos de datos: identificar y marcar PII en corpus existentes antes de compartirlos con terceros o de usarlos para entrenamiento.
- Deteccion de datos bancarios y de pago: localizar numeros de cuenta, UPI y telefonos en documentos financieros o registros de transacciones.
- Validacion de calidad de redaccion: usar la salida JSON estructurada para verificar automaticamente que las entidades detectadas se han sustituido correctamente en un pipeline de CI.

## Benchmarks y rendimiento

Resultados sobre 500 filas reservadas con formulaciones no vistas en entrenamiento:

| Sistema | F1 | Precision | Recall | Exact match | JSON valido |
|---|---|---|---|---|---|
| Reglas regex | 0.8145 | 0.767 | 0.8682 | 0.438 | 1.0 |
| Qwen3.5-4B base | 0.5597 | 0.6682 | 0.4816 | 0.396 | 0.986 |
| BharatPII (ajustado) | 0.8708 | 0.8757 | 0.8659 | 0.794 | 1.0 |

El ajuste mejora el exact match de 0.396 a 0.794 y la precision de 0.6682 a 0.8757 respecto al modelo base. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 4B en precision completa requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 3-4 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Un modelo de 4B es compatible con GPUs de consumo como RTX 3090 o RTX 4090 en cuantizacion, aunque el autor no lo documenta.
- Opciones de despliegue: el autor incluye un servidor FastAPI (`uvicorn app:app --app-dir src`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BharatPII (adaptador sobre Qwen3.5-4B) | 4B (base) | No disponible | 0.8708 | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B base | 4B | No disponible | 0.5597 | No disponible | Hugging Face |
| Reglas regex (linea base del autor) | No aplica | No aplica | 0.8145 | No aplica | Implementacion propia |

No se dispone de datos de otros modelos especializados en deteccion de PII para texto indio en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y con plantillas; los tickets y chats reales son mas ruidosos, por lo que el autor recomienda medir sobre datos propios antes de confiar en el modelo.
- Solo cubre diez tipos de entidad; otras categorias de PII no estan soportadas.
- No constituye una garantia de cumplimiento normativo.
- Uso previsto como filtro de pre-redaccion con revision humana; no debe emplearse para vigilancia ni para recopilar datos personales.
- Riesgo de alucinacion y de falsos positivos/negativos en texto real no evaluado en la informacion disponible.
- El adaptador requiere cargar el modelo base Qwen3.5-4B; no es un modelo autonomo.
- El codigo se escribio con asistencia de IA, segun el autor.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto o idioma mas alla de los tres idiomas cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/learningSarvesh/bharat-pii-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
