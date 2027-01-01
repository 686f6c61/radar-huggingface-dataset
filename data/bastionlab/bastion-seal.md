# BastionLab/bastion-seal

## Resumen

Bastion-Seal es un modelo de clasificacion de tokens (token classification) especializado en la deteccion de datos personales (PII) y secretos en texto multilingue. Lo desarrolla BastionLab, un laboratorio centrado en seguridad de IA, y se distribuye bajo licencia Apache-2.0 en Hugging Face. Su proposito es etiquetar entidades sensibles antes de que el texto llegue a un modelo, un registro o un tercero, facilitando la redaccion previa y el cumplimiento del RGPD.

El modelo parte de `jhu-clsp/mmBERT-small` y se distribuye en formato ONNX con cuantizacion dinamica INT8, con un peso de 141,5 MB. Esta optimizado para inferencia en CPU sin llamadas de red ni GPU, con una latencia mediana de 18,8 ms en Apple M1. Cubre 16 idiomas (ingles, polaco, aleman, frances, espanol, italiano, neerlandes, portugues, rumano, checo, sueco, danes, finlandes, hungaro, griego y ucraniano) y detecta 8 tipos de entidad: `PERSON`, `ADDRESS`, `EMAIL`, `PHONE`, `IBAN`, `CARD`, `SSN` y `API_KEY`.

Su relevancia ahora radica en que ofrece una alternativa ligera, offline y determinista (sin generacion libre) para tareas de redaccion en pipelines de produccion, con una ventana de contexto de 384 tokens y una precision alta (95% a 100%) a cambio de un recall variable segun la entidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `jhu-clsp/mmBERT-small` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | INT8 dinamico (ONNX) |
| Idiomas soportados | 16: en, pl, de, fr, es, it, nl, pt, ro, cs, sv, da, fi, hu, el, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`), tokenizer (`tokenizer.json`), configuracion (`seal_config.json`) |

| Propiedad adicional | Valor |
|---|---|
| Tamano del repo | 0,2 GB |
| Tamano de pesos | 141,5 MB |
| Entidades (BIO tagging) | 8 tipos: PERSON, ADDRESS, EMAIL, PHONE, IBAN, CARD, SSN, API_KEY |
| Latencia en CPU (Apple M1) | p50 18,8 ms, p95 73,3 ms |
| Red / GPU | Inexistente: inferencia offline en CPU |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

Bastion-Seal es un modelo de clasificacion de secuencias basado en un encoder transformer multilingue de la familia `mmBERT-small` (JHU CLSP), ajustado para etiquetado BIO de entidades sensibles. El modelo se exporta a ONNX con cuantizacion dinamica INT8, lo que reduce el peso a 141,5 MB y permite ejecucion local con `onnxruntime` usando `CPUExecutionProvider`, sin necesidad de GPU ni de conexion de red.

No se proporcionan datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO. La model card indica que el modelo esta entrenado y evaluado sobre un split de test multilingue retenido (`n=5,000`) y que rinde mejor con texto con campos etiquetados (`IBAN:`, `email`, `tel.`) y formato de formulario o registro. Como innovacion practica destaca el diseno orientado a produccion: inferencia offline, tamano reducido y compatibilidad con validadores deterministas (checksums de IBAN, tarjetas y documentos nacionales) como complemento para redaccion.

## Capacidades

- Deteccion de 8 tipos de entidad PII y secretos con etiquetado BIO: `PERSON`, `ADDRESS`, `EMAIL`, `PHONE`, `IBAN`, `CARD`, `SSN` y `API_KEY`.
- Clasificacion de tokens multilingue en 16 idiomas europeos (incluye ucraniano y griego).
- Inferencia offline en CPU con `onnxruntime`, sin llamadas de red ni dependencia de GPU.
- Salida compatible con pipelines de redaccion y preprocesamiento previo a modelos generativos, registros o envio a terceros.
- Integracion con validadores deterministas (checksums) para reducir falsos positivos y negativos en entidades estructuradas.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo pensamiento.
- No soporta vision, audio ni otras modalidades.

## Casos de uso

- Redaccion previa a LLM en produccion: insertar Bastion-Seal en el pipeline de entrada para etiquetar y enmascarar PII antes de reenviar el texto a un modelo generativo o a un servicio externo; su inferencia offline en CPU de 18,8 ms p50 permite hacerlo por peticion sin latencia apreciable.
- Cumplimiento del RGPD en formularios y registros: procesar campos etiquetados (`IBAN:`, `email`, `tel.`) en formularios de solicitud o registros de clientes para localizar datos personales antes de almacenarlos; la precision del 95% a 100% en entidades estructuradas reduce el ruido en revisiones.
- Deteccion de secretos en registros y repositorios: etiquetar `API_KEY` (F1 95,3%) en lineas de log, configuraciones o archivos de texto antes de exportarlos; encaja en etapas de preprocesamiento de observabilidad.
- Anonimizacion en atencion al cliente: detectar nombres, telefonos, correos y direcciones en transcripciones o correos entrantes antes de pasarlas a un sistema de analisis; la cobertura de 16 idiomas europeos es adecuada para operaciones multirregionales.
- Preprocesamiento de conjuntos de datos de entrenamiento: ejecutar el modelo sobre corpus multilingues para localizar y eliminar PII antes de publicar o reutilizar datasets, reduciendo el riesgo de fuga de datos personales.
- Auditoria de documentos internos: pasar informes, nominas o registros estructurados por el detector para marcar posibles `IBAN`, `CARD` o `SSN` antes de compartirlos con auditores o terceros, combinando el detector con validadores de checksum.
- Filtrado en pipelines de seguridad de IA: usar el modelo como primera etapa de un sistema de defensa para detectar fugas de datos en prompts o respuestas antes de aplicar politicas adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`model-index`).

| Metrica | Valor |
|---|---:|
| Token micro-F1 (non-O), split de test multilingue (n=5.000) | 0,9566 (95,66%) |
| Token macro-F1 (non-O), split de test multilingue (n=5.000) | 0,9456 (94,56%) |

Resultados a nivel de caracter por entidad sobre una muestra aleatoria de 800 filas del split de test:

| Entidad | Precision | Recall | F1 |
|---|---:|---:|---:|
| `ADDRESS` | 97,0% | 78,6% | 86,8% |
| `API_KEY` | 99,7% | 91,3% | 95,3% |
| `CARD` | 100,0% | 90,2% | 94,9% |
| `EMAIL` | 99,5% | 88,6% | 93,7% |
| `IBAN` | 95,3% | 98,1% | 96,7% |
| `PERSON` | 96,9% | 80,1% | 87,7% |
| `PHONE` | 97,5% | 82,8% | 89,6% |
| `SSN` | 100,0% | 49,8% | 66,4% |

Micro-F1 en la muestra a nivel de caracter: 89,3%. Latencia en CPU Apple M1 con `onnxruntime`: p50 18,78 ms, p95 73,34 ms. Los datos del `model-index` figuran como no verificados (`verified: false`).

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el formato INT8 ONNX con 141,5 MB de pesos no requiere GPU.
- Cualquier CPU moderna es suficiente; el autor reporta 18,8 ms p50 y 73,3 ms p95 en Apple M1 con `onnxruntime`.
- No requiere GPU (A100, H100, RTX 4090 u otras no son necesarias).
- Despliegue con `onnxruntime` (`CPUExecutionProvider`), junto con `tokenizers` y `huggingface_hub` para descargar los artefactos.
- No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Throughput estimado: no disponible; la latencia por peticion sugiere cientos de peticiones por segundo por nucleo en funcion de la longitud del texto, aunque no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos equivalentes en la informacion proporcionada (ni resultados de terceros ni especificaciones de alternativas). Los modelos habituales de la misma categoria (detectores PII multilingues basados en mmBERT o XLM-R) no aparecen evaluados en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Seal | No disponible | 384 tokens | Micro-F1 95,66% (non-O) | Apache-2.0 | ONNX INT8, 141,5 MB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precision alta con recall variable: el modelo raramente etiqueta texto que no es PII (precision 95% a 100%), pero omite algunas entidades reales; `SSN` es la mas debil (recall 49,8%, F1 66,4%).
- Sensibilidad al formato: mejor rendimiento en texto similar al de entrenamiento (campos etiquetados como `IBAN:`, `email`, `tel.`, formularios y registros). En prosa libre con espaciado inusual, como IBAN escritos en grupos, puede fallar.
- No es una garantia de cumplimiento: debe tratarse como ayuda de deteccion y mantener revision humana en flujos de alto riesgo.
- Cobertura de entidades reducida en la edicion abierta: solo 8 tipos; identificadores nacionales como `PESEL`, `NIP`, `REGON`, `ORG` o `MEDICAL_ID` requieren la edicion enterprise.
- Contexto limitado a 384 tokens: los documentos largos deben dividirse en fragmentos, con el riesgo de perder entidades en los cortes.
- Riesgo de alucinacion: no aplica como modelo clasificador (no genera texto), pero si hay riesgo de falsos positivos y negativos en la etiquetacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor recomienda combinar con validadores deterministas y revision humana; conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small`.
- Sesgos no documentados en la informacion disponible; la evaluacion se limita a un split propio del autor (`bastionlab-seal-test`), sin verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-seal
- Sitio de BastionLab: https://bastionlabsecurity.com
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio y archivos: `model_int8.onnx`, `tokenizer.json`, `seal_config.json` en la pagina del modelo.
- No se proporcionan enlaces a papers, demos ni repositorios adicionales en la informacion disponible.
