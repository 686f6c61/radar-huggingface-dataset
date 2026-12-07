# fiste-ai/rakshya-lite

## Resumen

Rakshya 1.1 Lite es un modelo de reconocimiento de entidades nombradas (NER) especializado en deteccion y redaccion de datos personales (PII) en nepalí, nepalí romanizado, hindi y ingles. Lo desarrolla fiste-ai y se publica bajo licencia Apache-2.0. Es la variante ligera de Rakshya 1.1: comparte etiquetas, reglas y codigo con el modelo grande, pero reduce la red de 12 a 6 capas, lo que se traduce en un fichero ONNX de 29,8 MB frente a los 40,8 MB del modelo completo.

El modelo parte de `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, un transformer tipo XLM-RoBERTa destilado de 6 capas y 384 dimensiones ocultas, con 29.296.947 parametros totales. Se distribuye principalmente como ONNX cuantizado a 8 bits para inferencia en navegador mediante ONNX Runtime Web y transformers.js, lo que lo hace adecuado para despliegues en cliente sin backend.

Su relevancia actual radica en el nicho: la mayoria de sistemas de deteccion de PII estan centrados en ingles y no cubren escritura devanagari ni texto romanizado nepalí. Rakshya Lite cubre 25 etiquetas de PII (desde PERSON o PHONE hasta NATIONAL_ID, BANK_ACCOUNT o DIGITAL_SECRET) y ofrece dos perfiles de salida, uno con todas las etiquetas y otro restringido a datos estrictamente personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa destilado, MiniLMv2, 6 capas, 384 dimensiones ocultas) |
| Parametros totales | 29.296.947 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX 8 bits (modelo principal, 29,8 MB); pesos en 32 bits (safetensors, 117 MB) |
| Idiomas soportados | Nepalí (devanagari), nepalí romanizado, hindi, ingles |
| Licencia | Apache-2.0 (pesos); el codigo de ejecucion es MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), safetensors (`model.safetensors`) |
| Tokenizer | 48.000 piezas (el mismo de Rakshya 1.1) |
| Etiquetas de salida | 25 clases de PII |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo XLM-RoBERTa destilado, concretamente la variante MiniLMv2 de 6 capas y 384 dimensiones ocultas, con 29,3 millones de parametros. Se usa como cabecera de clasificacion de tokens (`token-classification`) para etiquetado BIO de entidades. El tokenizer, con 48.000 piezas, es el mismo que emplea Rakshya 1.1, lo que garantiza compatibilidad de etiquetas y de reglas post-proceso entre ambas variantes.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de etiquetado). Si se indica que el modelo se evalua sobre NepPIIBench y que las filas de evaluacion no aparecen en entrenamiento ni en desarrollo. La innovacion principal no esta en la arquitectura sino en el empaquetado: cuantizacion a 8 bits en ONNX, ejecucion en WASM en el navegador y un conjunto de reglas deterministas que complementan las etiquetas del modelo (el modulo `rakshya.js` aplica reglas ademas de las etiquetas; transformers.js solo devuelve las etiquetas sin reglas).

## Capacidades

- Deteccion de entidades de PII en texto: 25 etiquetas, entre ellas PERSON, LOCATION, ORGANIZATION, ADDRESS, PHONE, EMAIL, NATIONAL_ID, TAX_ID, PASSPORT, BANK_ACCOUNT, CREDIT_CARD, MEDICAL_ID, VEHICLE_ID y DIGITAL_SECRET.
- Redaccion automatica: sustitucion de cada entidad por marcadores tipo `[PERSON_1]`, `[PHONE_1]`.
- Dos perfiles de salida: `labels="all"` (todas las etiquetas) y `labels="personal"` (solo datos personales, dejando intactos LOCATION, ORGANIZATION, DATE, URL, OFFICE_PHONE y OFFICE_EMAIL).
- Soporte multilingue para nepalí en devanagari, nepalí romanizado, hindi e ingles.
- Ejecucion en navegador mediante ONNX Runtime Web (WASM) y en Node/Python mediante el paquete `rakshya`.
- Compatibilidad con transformers.js (solo etiquetas, sin reglas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redaccion de PII en formularios web en el cliente: el modelo se carga en el navegador via WASM (29,8 MB) y redacta nombres, telefonos y numeros de identidad antes de que el texto salga del dispositivo, sin enviar datos a un servidor.
- Cumplimiento normativo en pipelines de datos: integrado en un backend Python, detecta y enmascara PII en logs, tickets de soporte o correos antes de almacenarlos, con el perfil `labels="personal"` para conservar contexto no sensible.
- Anonimizacion de datasets para investigacion: procesa corpus en nepalí, hindi e ingles y sustituye entidades por marcadores consistentes, util para publicar datasets de texto sin exponer datos personales.
- Moderacion y proteccion en chats: deteccion en tiempo real de numeros de telefono, cuentas bancarias o identificadores digitales en conversaciones, con latencia de 23 ms por texto de noticias en un solo hilo de navegador.
- Extension de navegador para privacidad: redaccion automatica de PII en paginas web o en el portapapeles antes de compartir capturas o texto.
- Preprocesado para LLMs: capa previa que redacta PII antes de enviar prompts a modelos generativos, reduciendo el riesgo de filtracion de datos personales.
- Procesamiento en dispositivos moviles o entornos sin conectividad: al ser un modelo de 29,8 MB en 8 bits, cabe en aplicaciones moviles y funciona sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con `labels="personal"` sobre las 380 filas de NepPIIBench (sin solapamiento con entrenamiento ni desarrollo):

| Idioma | Filas | Precision caracter | Recall caracter | F1 caracter | Precision exacta | Recall exacto | F1 exacto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nepalí | 130 | 0,9823 | 0,9910 | 0,9867 | 0,9438 | 0,9651 | 0,9543 |
| Hindi | 127 | 0,9698 | 0,9954 | 0,9825 | 0,9000 | no disponible | no disponible |

Comparativa directa con Rakshya 1.1 (misma tarea, distinto tamano):

| Metrica | Rakshya 1.1 Lite | Rakshya 1.1 |
|---|---:|---:|
| Fichero ONNX 8 bits | 29,8 MB | 40,8 MB |
| Tiempo por texto de noticias en navegador, un hilo | 23 ms | 50 ms |
| F1 exacto medio en siete conjuntos de texto real | 0,903 | 0,913 |
| F1 exacto en prueba practica con etiqueta | 0,948 | 0,956 |
| F1 exacto en 180 casos adicionales | 0,919 | 0,960 |
| NepPIIBench, F1 exacto | 0,9468 | 0,9555 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; el modelo ONNX de 8 bits ocupa 29,8 MB y los pesos en 32 bits 117 MB.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en WASM en navegador.
- Cabe en cualquier GPU consumer, e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: ONNX Runtime Web (WASM) en navegador, paquete Python `rakshya` (`pip install git+https://github.com/fiste-ai/rakshya`), transformers.js, y ONNX Runtime en servidor.
- Latencia: 23 ms por texto de noticias en navegador con un solo hilo (frente a 50 ms de Rakshya 1.1). El throughput no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| Rakshya 1.1 Lite | 29,3 M | no disponible | ne, hi, en | Apache-2.0 (pesos), MIT (codigo) | ONNX, safetensors |
| Rakshya 1.1 | no disponible (12 capas) | no disponible | ne, hi, en | Apache-2.0 (pesos), MIT (codigo) | ONNX, safetensors |
| nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large | no disponible | no disponible | multilingue | no disponible | safetensors |

No se dispone de datos de benchmarks de terceros sobre modelos comparables de deteccion de PII en nepalí e hindi en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado de tokens: no genera texto ni razona; no sirve para tareas generativas.
- La cobertura linguistica se limita a nepalí, nepalí romanizado, hindi e ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud maxima de contexto no se especifica en la model card; textos largos pueden requerir troceado.
- El F1 exacto en el conjunto adicional de 180 casos cae a 0,919 frente a 0,960 de Rakshya 1.1, por lo que en escenarios donde la precision es critica conviene usar el modelo grande.
- El codigo de ejecucion no esta en el repositorio del modelo: se distribuye como paquete Python y modulo de navegador de Rakshya 1.1, bajo licencia MIT distinta de la de los pesos.
- El uso con transformers.js devuelve solo las etiquetas del modelo, sin las reglas deterministas que aplica el runtime oficial, lo que puede degradar la calidad de la redaccion.
- Riesgo de falsos negativos y positivos inherente a cualquier NER: conviene validar con datos propios antes de usarlo como unica capa de proteccion en produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a texto adversario en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiste-ai/rakshya-lite
- Modelo completo Rakshya 1.1: https://huggingface.co/fiste-ai/rakshya
- Repositorio de codigo: https://github.com/fiste-ai/rakshya
- Dataset de evaluacion NepPIIBench: https://huggingface.co/datasets/fiste-ai/nepiibench
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
