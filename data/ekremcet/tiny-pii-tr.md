# ekremcet/tiny-pii-tr

## Resumen

Tiny PII TR es un modelo compacto de reconocimiento de entidades nombradas (NER) especializado en la deteccion y redaccion de informacion personal identificable (PII) en turco, alineado con la normativa turca KVKK (proteccion de datos). Lo desarrolla ekremcet y se distribuye bajo licencia MIT. El modelo resuelve el problema de procesar texto sensible sin enviarlo a servidores externos: su tamano reducido permite ejecutarlo integramente en el navegador mediante Transformers.js y WebAssembly.

Arquitectura Electra small (discriminador) con 13.678.617 parametros, destilada a partir de un profesor BERT turco de 110M. Comparte el vocabulario WordPiece turco cased de 32k tokens con el modelo base `dbmdz/electra-small-turkish-cased-discriminator`. La ventana de contexto no se especifica en la informacion disponible, aunque al derivar de Electra small la longitud maxima tipica seria de 512 tokens.

Su relevancia actual radica en la combinacion de latencia (2,87 ms por parrafo en CPU), tamano (13,54 MB en ONNX INT8) y cobertura de 12 clases de entidades KVKK, lo que lo hace apto para despliegues en el borde y en navegador donde la privacidad es un requisito duro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Electra small (discriminador), token classification |
| Parametros totales | 13.678.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Electra small, tipicamente 512 tokens) |
| Tipos de cuantizacion | INT8/UINT8 ONNX (13,54 MB), FP32 ONNX (52,38 MB), FP32 safetensors (52,2 MB) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un Electra small configurado como clasificador de tokens (25 etiquetas BIO sobre 12 clases de entidad). Se obtuvo mediante destilacion de conocimiento desde un profesor `dbmdz/bert-base-turkish-cased` de 110M de parametros hacia el discriminador Electra small, usando divergencia KL a nivel de token mas entropia cruzada, con temperatura T=2.0 y alpha=0.6. Profesor y alumno comparten el mismo vocabulario WordPiece turco cased de 32k tokens, lo que facilita la alineacion de logits durante la destilacion.

El conjunto de entrenamiento consta de 306.000 documentos turcos abiertos y sinteticos: el corpus `BTX24/turkish-privacy-pii-ner` (CC-BY-4.0) con registros individuales y multi-frase empalmados, documentos KVKK sinteticos con multiples entidades (TCKN validos por Mod-11, IBAN validos por Mod-97, tarjetas validas por Luhn, pasaportes y numeros de cuenta turcos), sufijos aglutinantes, digitos agrupados de habla, variantes en mayusculas, minusculas y sin diacriticos. El objetivo declarado es la robustez ante trampas de nombres comunes turcos (Deniz, Guenes, Kaya, Demir, Aslan, Cicek) y numeros operativos no sensibles.

## Capacidades

- Deteccion de 12 clases de entidad PII/KVKK: PERSON, TCKN, VKN, PHONE, EMAIL, IBAN, CREDIT_CARD, ADDRESS, DATE_OF_BIRTH, PLATE, ACCOUNT_NO y SECRET.
- Clasificacion de tokens con etiquetado BIO (25 etiquetas) y agregacion de entidades para redaccion.
- Robustez ante morfologia turca: sufijos aglutinantes en nombres y lugares (por ejemplo, formas con apostrofo y sufijos de caso).
- Manejo de variantes de escritura: mayusculas, minusculas, texto sin diacriticos, estilo ASR y digitos agrupados de habla.
- Reconocimiento de identificadores turcos especificos: TCKN de 11 digitos, VKN de 10 digitos, IBAN con prefijo TR, matriculas turcas y pasaportes.
- Capacidad de ejecucion en navegador via Transformers.js (WASM) y en Python via transformers.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Redaccion de PII en el navegador: el modelo procesa el texto localmente con Transformers.js y WASM, de modo que los datos personales del usuario nunca salen del dispositivo; adecuado para formularios, chats y editores web que deben cumplir KVKK.
- Enmascaramiento en pipelines de atencion al cliente: deteccion de TCKN, IBAN, telefono y direccion en transcripciones o tickets antes de almacenarlos o enviarlos a sistemas analiticos.
- Preprocesado de datos para entrenamiento de modelos: anonimizacion de corpus turcos antes de compartirlos o publicarlos, aprovechando la cobertura de 12 clases y la baja tasa de falsos positivos en texto limpio.
- Cumplimiento normativo en backends ligeros: ejecucion en CPU con ONNX INT8 (13,54 MB) para redactar registros antes de escribirlos en logs o bases de datos, sin necesidad de GPU.
- Procesamiento de documentos escaneados o digitalizados: extraccion y redaccion de identificadores en OCR de facturas, contratos y polizas turcas (VKN, IBAN, numero de poliza, direccion).
- Moderacion y saneamiento de texto generado por ASR: el modelo tolera texto en minusculas, sin diacriticos y con digitos agrupados de habla, util para transcribir llamadas y redactar antes de su almacenamiento.
- Extension de navegador o aplicacion de escritorio para privacidad: integracion como paso previo al envio de texto a APIs de terceros, con latencia de milisegundos por parrafo.

## Benchmarks y rendimiento

Resultados publicados por el autor (INT8 ONNX, 13,54 MB) sobre tres benchmarks retenidos de PII en turco:

| Benchmark | Documentos | Precision | Recall | F1 de entidad | FPR en texto limpio |
|---|---:|---:|---:|---:|---:|
| BTX24/turkish-privacy-pii-ner test (10 clases) | 10.393 | 99,95% | 99,94% | 99,95% | no disponible |
| Multi-Entity KVKK Stress (12 clases) | 2.600 | 99,89% | 99,89% | 99,89% | 0,00% (0/1.002) |
| cagrigungor/turkish-pii-masking-benchmark (formato no visto) | 1.000 | no disponible | 98,20% (redaccion) / 93,17% (tipado) | no disponible | 3,00% (6/200 trampas) |

Recall tipado zero-shot en el benchmark externo por clase: ADDRESS 100,0%, DATE_OF_BIRTH 100,0%, EMAIL 100,0%, PHONE 100,0%, PLATE 100,0%, CREDIT_CARD 97,30%, PERSON 96,77%, ACCOUNT_NO 95,80%, IBAN 92,59%, TCKN 81,13%, SECRET 69,23%. Tasa de acierto en 200 casos negativos adversariales: 97,00%. Paridad FP32 frente a INT8: F1 de 99,95% frente a 99,95% en BTX24, 99,88% frente a 99,89% en Stress, y recall de redaccion de 98,74% frente a 98,20% en el benchmark externo.

## Requisitos de hardware

- Inferencia en CPU: el modelo INT8 ONNX ocupa 13,54 MB y procesa un parrafo en aproximadamente 2,87 ms en CPU.
- VRAM estimada: no requiere GPU; en GPU el consumo seria minimo (por debajo de 1 GB incluso en FP32).
- GPU recomendadas: cualquiera con soporte CUDA u ONNX Runtime; no es necesario hardware dedicado.
- Cabe en cualquier GPU de consumo e incluso en navegador via WASM, sin aceleracion grafica.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con `dtype: "q8"` y `device: "wasm"`, transformers en Python con pipeline de token-classification, ONNX Runtime, y potencialmente llama.cpp no aplica (no es modelo generativo).
- Latencia y throughput: alrededor de 2,87 ms por parrafo en CPU con WASM; throughput no publicado de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| ekremcet/tiny-pii-tr | 13,68M | no disponible (base 512) | MIT | NER PII turco KVKK | Hugging Face, ONNX, Transformers.js |
| dbmdz/bert-base-turkish-cased | 110M | 512 | MIT | BERT turco general (profesor) | Hugging Face |
| dbmdz/electra-small-turkish-cased-discriminator | 13,68M | 512 | MIT | Electra small turco (base) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de PII turcos en la informacion proporcionada; el autor solo reporta resultados propios. El modelo base Electra small no realiza NER de PII por si mismo, por lo que la comparativa directa se limita al tamano y la licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo turco; no cubre otros idiomas ni texto mixto turco-ingles de forma fiable.
- Recall bajo en SECRET (69,23%) y TCKN (81,13%) en el benchmark externo, lo que puede dejar pasar identificadores sensibles en formatos no vistos.
- Tasa de falsos positivos del 3,00% en casos negativos adversariales del benchmark externo; conviene validar en el dominio de despliegue.
- Riesgo de alucinacion de entidades: al ser un clasificador de tokens, puede etiquetar numeros operativos o nombres comunes como PII en contextos ambiguos.
- El contexto maximo no se documenta; con base Electra small se asume 512 tokens, insuficiente para documentos largos sin troceado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de cumplimiento KVKK recae en el integrador.
- Los benchmarks son en gran parte sinteticos o derivados del propio corpus de entrenamiento; la generalizacion a documentos reales no esta validada de forma independiente.
- No es un modelo generativo: no redacta por si mismo, solo etiqueta; la sustitucion o enmascaramiento debe implementarla la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-pii-tr
- Modelo base: https://huggingface.co/dbmdz/electra-small-turkish-cased-discriminator
- Profesor de destilacion: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Corpus de entrenamiento: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner
- Benchmark externo: https://huggingface.co/datasets/cagrigungor/turkish-pii-masking-benchmark
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
