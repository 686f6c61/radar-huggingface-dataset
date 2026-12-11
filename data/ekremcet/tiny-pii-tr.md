# ekremcet/tiny-pii-tr

## Resumen

`tiny-pii-tr` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y redaccion de datos personales (PII) en turco, disenado para cumplir con la normativa turca KVKK (equivalente al RGPD). Lo desarrolla el usuario ekremcet y se distribuye bajo licencia MIT. Se trata de un modelo Electra small destilado a partir de un teacher BERT turco de 110M de parametros, con solo 13,68 millones de parametros totales y un vocabulario WordPiece turco cased compartido de 32k tokens.

Su propuesta de valor principal es la eficiencia extrema: el checkpoint cuantizado a INT8 en ONNX ocupa 13,54 MB y permite inferencia 100% en el navegador mediante `@huggingface/transformers` (WASM) con una latencia de aproximadamente 2,87 ms por parrafo en CPU. Esto posibilita redactar texto sensible en el propio dispositivo del usuario sin enviar datos a un servidor, algo critico en el tratamiento de PII bajo KVKK.

El modelo cubre 12 clases de entidad (25 etiquetas BIO): PERSON, TCKN, VKN, PHONE, EMAIL, IBAN, CREDIT_CARD, ADDRESS, DATE_OF_BIRTH, PLATE, ACCOUNT_NO y SECRET. Esta pensado para despliegues en el borde (edge), navegador y entornos con requisitos estrictos de privacidad, no como un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra small (transformer encoder discriminador) |
| Parametros totales | 13.678.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ONNX (13,54 MB), FP32 ONNX (52,38 MB), safetensors PyTorch |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8 cuantizado) |

## Arquitectura y entrenamiento

El modelo es un Electra small (discriminador) con cabecera de clasificacion de tokens, inicializado desde `dbmdz/electra-small-turkish-cased-discriminator`. Se entreno mediante destilacion desde un teacher BERT turco de 110M parametros (`dbmdz/bert-base-turkish-cased`) sobre el mismo vocabulario WordPiece turco cased de 32k tokens, lo que garantiza compatibilidad de tokenizacion entre teacher y student.

La innovacion tecnica destacable no reside en la arquitectura sino en el pipeline de despliegue: exportacion a ONNX con cuantizacion INT8 que mantiene paridad practicamente exacta con FP32 (F1 de 99,95% en ambos casos sobre el test de BTX24), y compatibilidad con `@huggingface/transformers` para ejecucion WASM en navegador. El entrenamiento se enfoco en robustez ante fronteras morfologicas del turco (sufijos aglutinantes como `Ahmet Yılmaz'ın` o `Kadıköy/İstanbul'da`), texto conversacional/ASR, digitos agrupados, mayusculas, texto sin diacriticos y trampas de nombres comunes turcos (Deniz, Güneş, Kaya, Demir, Aslan, Çiçek). No se especifica el numero de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un modelo discriminativo).

## Capacidades

- Deteccion de entidades PII en turco con 12 clases y 25 etiquetas BIO.
- Redaccion (redaction) de texto sustituyendo entidades por marcadores como `[PERSON]`, `[TCKN]`, `[PHONE]`.
- Reconocimiento de identificadores turcos especificos: TCKN (11 digitos), VKN (10 digitos), IBAN con prefijo TR, matricula de vehiculo, tarjeta de credito (Visa/Mastercard/Troy).
- Manejo de fronteras morfologicas turcas: raiz del nombre antes de sufijos aglutinantes.
- Robustez ante texto conversacional y ASR: nombres de una sola palabra, honorificos (`Ahmet Bey`), digitos agrupados en palabras.
- Direcciones rurales y parciales (`Bağlar Mahallesi`, `köyü`, `mezrası`).
- Tolerancia a texto en mayusculas, minusculas, sin diacriticos y con formatos variados de fecha (`DD.MM.YYYY`, `YYYY-MM-DD`, `15 Mayıs 1991`).
- Discriminacion de falsos positivos en numeros operativos y fechas no personales (0 falsos positivos en 1.002 casos trampa del benchmark de estres).
- No soporta tool calling, function calling, agentes ni generacion de texto: es un modelo exclusivamente de clasificacion de tokens.
- Capacidad multilingue: solo turco.

## Casos de uso

- Redaccion de PII en el navegador: integrado via `@huggingface/transformers` con `dtype: "q8"` y `device: "wasm"`, permite que el texto del usuario nunca abandone el dispositivo, cumpliendo KVKK en formularios, chats o editores web.
- Cumplimiento KVKK en atencion al cliente: preprocesar transcripciones de chats y correos para enmascarar TCKN, IBAN, telefono y direccion antes de almacenar o enviar a sistemas analiticos.
- Anonimizacion de logs y bases de datos: pipeline por lotes en Python con `aggregation_strategy="simple"` para redactar registros antes de compartirlos con terceros o equipos de analitica.
- Preprocesado de datos para entrenamiento de LLM: eliminar PII de corpus turcos antes de usarlos en fine-tuning, reduciendo riesgo legal y de memorizacion.
- Enmascaramiento en herramientas de soporte y ticketing: redactar automaticamente el contenido de tickets entrantes en turco antes de que lleguen a agentes o a sistemas de clasificacion.
- Procesamiento en el borde (edge): despliegue en dispositivos con recursos limitados (navegador, movil, IoT) sin GPU, gracias a los 13,54 MB del modelo INT8 y latencia de milisegundos.
- Cumplimiento en entornos sanitarios o financieros turcos: anonimizar historiales y extractos antes de auditorias o cesion de datos.
- Moderacion y publicacion de contenido: detectar y redactar datos personales en comentarios o foros de usuarios antes de publicarlos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tres benchmarks retenidos de PII en turco (INT8 ONNX, 13,54 MB):

| Benchmark | Documentos | Precision | Recall | Entity F1 | FPR en negativos |
|---|---:|---:|---:|---:|---:|
| BTX24/turkish-privacy-pii-ner test (10 clases) | 10.393 | 99,95% | 99,94% | 99,95% | — |
| Multi-Entity KVKK Stress (12 clases, 1k trampas) | 2.600 | 99,89% | 99,89% | 99,89% | 0,00% (0/1.002) |
| cagrigungor/turkish-pii-masking-benchmark (formato no visto) | 1.000 | — | 98,20% (redaccion) / 93,17% (tipada) | — | 3,00% (6/200) |

Recall tipado zero-shot en el benchmark externo por clase: ADDRESS 100,0%, DATE_OF_BIRTH 100,0%, EMAIL 100,0%, PHONE 100,0%, PLATE 100,0%, CREDIT_CARD 97,30%, PERSON 96,77%, ACCOUNT_NO 95,80%, IBAN 92,59%, TCKN 81,13%, SECRET 69,23%. Tasa de paso limpio del 97,00% sobre 200 casos trampa adversariales.

Paridad FP32 vs INT8: BTX24 F1 99,95% en ambos; Stress F1 99,88% FP32 vs 99,89% INT8; recall de redaccion externa 98,74% FP32 (94,60% tipada) vs 98,20% INT8 (93,17% tipada).

No se han publicado comparaciones directas con otros modelos de PII en turco en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier formato; el checkpoint INT8 ONNX ocupa 13,54 MB y el FP32 52,38 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) aceleraria el throughput pero es innecesaria para el caso de uso previsto.
- Cabe en cualquier GPU consumer y en navegador via WASM.
- Opciones de despliegue: `@huggingface/transformers` (WASM, navegador), `transformers` (Python), ONNX Runtime, potencialmente llama.cpp/Ollama no aplican (no es un modelo generativo), TGI/vLLM no son el objetivo principal aunque podrian servir el checkpoint de transformers.
- Latencia: aproximadamente 2,87 ms por parrafo en CPU con WASM/INT8. Throughput no disponible mas alla de esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ekremcet/tiny-pii-tr | 13,68M | no disponible | turco | MIT | NER PII turco, edge/browser |
| dbmdz/bert-base-turkish-cased (teacher) | 110M | 512 (BERT estandar) | turco | no disponible en la informacion | BERT base turco, proposito general |
| dbmdz/electra-small-turkish-cased-discriminator (base) | ~13,5M | 512 (Electra estandar) | turco | no disponible en la informacion | Electra small turco, proposito general |

No se dispone de datos de benchmarks comparativos con otros modelos especificos de PII en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no es multilingue.
- Es un modelo discriminativo de clasificacion de tokens: no genera texto, no soporta tool calling ni agentes.
- Recall mas bajo en clases concretas del benchmark externo: TCKN 81,13% y SECRET 69,23%, lo que implica riesgo de fugas en esos tipos de entidad en formatos no vistos.
- Tasa de falsos positivos del 3,00% (6/200) sobre casos trampa adversariales en el benchmark externo; en produccion conviene validar con datos propios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en textos ambiguos o fuera de dominio.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero el cumplimiento KVKK final es responsabilidad del integrador; el modelo es una ayuda, no una garantia legal.
- No se especifica la longitud de contexto soportada; asumir el limite estandar de Electra (512 tokens) salvo verificacion.
- El modelo base y el teacher tienen licencias no detalladas en la informacion; verificar antes de uso comercial si se redistribuyen derivados.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-pii-tr
- Demo en navegador: https://ekrcet.com/redact/
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/dbmdz/electra-small-turkish-cased-discriminator
- Teacher: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Benchmark BTX24: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner
- Benchmark externo: https://huggingface.co/datasets/cagrigungor/turkish-pii-masking-benchmark
