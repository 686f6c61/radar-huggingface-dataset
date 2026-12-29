# FABIOLO222/peseta-pii-ner

## Resumen

`FABIOLO222/peseta-pii-ner` es un modelo de reconocimiento de entidades nombradas (NER) para la deteccion y enmascarado de informacion personal identificable (PII) en documentos espanoles, concretamente facturas de luz, gas y telecomunicaciones y polizas de seguros. Lo desarrolla el autor de FABIOLO222 como componente de la herramienta de linea de comandos `peseta` (comando `peseta redactar`), donde actua como capa semantica local que se ejecuta antes del escudo determinista de expresiones regulares `PiiShield`.

El modelo es un ajuste fino completo (full fine-tuning) del encoder `dccuchile/bert-base-spanish-wwm-cased` (BETO) de la Universidad de Chile, convertido a ONNX y cuantizado dinamicamente a INT8. Cubre 10 categorias PII repartidas en 21 etiquetas BIO (titular, direccion, CUPS, DNI/NIE/CIF, IBAN, tarjeta, telefono, email, contrato SEPA y matricula) con una longitud maxima de 512 tokens por fragmento.

Su relevancia practica esta en el diseno: es un modelo pequeno (105,68 MB en disco), ejecutable en CPU sin GPU, con arquitectura de inferencia estrictamente local y orientado a un escenario de privacidad por diseno (redaccion de documentos antes de enviarlos a terceros o a un LLM). Publica metricas completas sobre un conjunto de test adversarial sintetico de 3.000 documentos y 18.380 entidades, sin PII real en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BETO), fine-tuning completo, exportado a ONNX |
| Parametros totales | no disponible (modelo base BERT-base en español; tamano FP32 de 417,1 MB antes de cuantizar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada; chunking con `stride=64`) |
| Tipos de cuantizacion | ONNX INT8 dinamica (`MatMul`, `Gather`) |
| Idiomas soportados | espanol (`es`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 104,99 MB), `tokenizer.json`, `peseta_ner_config.json`, `metrics.json`, `SHA256SUMS.txt` |

Detalles adicionales: 21 etiquetas BIO sobre 10 categorias PII (`O`, `B/I-TITULAR`, `B/I-DIRECCION`, `B/I-CUPS`, `B/I-DNI_NIE_CIF`, `B/I-IBAN`, `B/I-TARJETA`, `B/I-TELEFONO`, `B/I-EMAIL`, `B/I-CONTRATO_SEPA`, `B/I-MATRICULA`). Tamano total del repositorio: 105,68 MB en disco.

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased` (BETO), un encoder BERT en espanol entrenado con enmascarado de palabras completas (whole word masking) sobre corpus en castellano. Sobre esa base se realizo un full fine-tuning de token classification durante 3 epocas con `max_length=512`, `stride=64` (ventanas solapadas para documentos largos), `seed=42` y precision de entrenamiento `fp16`. Posteriormente se exporto a ONNX y se aplico cuantizacion dinamica a INT8 en los operadores `MatMul` y `Gather`, reduciendo el tamano de 417,1 MB en FP32 a 104,99 MB.

Los datos de entrenamiento son enteramente sinteticos: 30.000 documentos espanoles generados (24.000 de entrenamiento, 3.000 de validacion y 3.000 de test *unseen*) centrados en facturas de electricidad, gas, telecomunicaciones y polizas de seguros, sin ninguna PII real. No se menciona uso de RLHF ni DPO (es un modelo discriminativo de etiquetado, no generativo). El autor informa de que la cuantizacion INT8 produce un delta de +0,31 pp de F1 y +0,01 pp de recall frente al modelo Torch FP32, es decir, sin degradacion apreciable. El repositorio incluye hashes SHA-256 por archivo (`SHA256SUMS.txt`) y `metrics.json` con la evaluacion de las tres variantes (Torch, ONNX FP32 y ONNX INT8).

## Capacidades

- Etiquetado de entidades PII en espanol con 10 categorias: titular, direccion, CUPS, DNI/NIE/CIF, IBAN, tarjeta, telefono, email, contrato SEPA y matricula.
- Enmascarado/redaccion de documentos mediante inferencia local ONNX en CPU.
- Procesamiento de documentos largos mediante chunking con solapamiento (`stride=64`).
- Integracion en el pipeline `peseta redactar` como Capa 2 semantica, combinada con la capa determinista `PiiShield` y la comprobacion `assert_no_pii` (enfoque fail-closed).
- Inferencia con `onnxruntime`, `tokenizers` y `numpy`, cargados de forma lazy por `OnnxPiiMasker`.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- Multilingue: no, solo espanol.

## Casos de uso

- Redaccion automatica de facturas de suministros antes de archivarlas o compartirlas: el modelo localiza CUPS, IBAN, direccion, titular y datos de telefono en una factura de luz o gas y permite sustituirlos por marcadores antes de guardar el documento en un sistema externo.
- Enmascarado de polizas de seguros para analitica y archivado: deteccion de DNI/NIE/CIF, direcciones, telefonos y emails en portadas y condiciones particulares, con chunking de 512 tokens y solape para tratados y anexos largos.
- Preparacion de documentos para pasarlos a un LLM o a un servicio en la nube: se ejecuta `peseta redactar factura.pdf --tipo luz --json --no-input` y se envia la version redactada, evitando exponer PII a la API externa.
- Cumplimiento de RGPD en flujos documentales batch: procesamiento local en CPU con un footprint de ~286 MB de memoria residente (`VmHWM`) y latencia p50 de ~153-235 ms por documento, adecuado para lotes nocturnos.
- Verificacion documental en atencion al cliente: un asistente interno puede comprobar si un PDF recibido contiene datos personales antes de operarlo o registrarlo, usando la salida JSON con etiquetas BIO y offsets.
- Generacion de conjuntos de datos anonimizados para investigacion: combinacion del modelo con las reglas de `PiiShield` para reducir fugas verbatim (el modelo reporta 0 fugas en el test adversarial de 300 documentos), con revision humana posterior.
- Deteccion de datos de pago (IBAN, contrato SEPA, tarjeta) en justificantes y recibos para alertar a los sistemas de fraude o de bloqueo de documentos.

## Benchmarks y rendimiento

Evaluacion en CPU sobre 300 documentos adversariales en espanol con 1.808 entidades:

| Modelo / pipeline | Disco (MB) | VmHWM (MB) | p50 (ms) | Precision | Recall | F1 | Strict F1 | Hard-neg FP | Fugas verbatim |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `beto-int8` (este modelo) | 105,68 | 286,22 | 235,30 (152,74 con 4 hilos) | 91,27 % | 100,0 % | 95,43 % | 94,22 % | 5,18 % | 0 (0,00 %) |
| `minilm-l12-int8` | 128,97 | 515,29 | 90,72 | 62,74 % | 98,34 % | 76,60 % | 67,38 % | 11,20 % | 0 (0,00 %) |
| `albert-tiny-fp32` | 4,19 | 166,75 | 25,56 | 68,94 % | 99,17 % | 81,33 % | 71,76 % | 12,04 % | 3 (0,17 %) |
| Capa 1 + Presidio/spaCy | 0,00 | 201,52 | 13,84 | 26,43 % | 71,69 % | 38,62 % | 5,32 % | 31,90 % | 3.236 (17,61 %) |
| Capa 1 Regex solo | 0,00 | 66,83 | 1,06 | 42,99 % | 57,89 % | 49,34 % | 9,25 % | 2,48 % | 5.999 (32,64 %) |

Split completo `test_pii_adversarial_unseen` (3.000 documentos, 18.380 entidades, `onnx_int8`):

| Metrica | Valor |
|---|---|
| Entity precision | 91,40 % |
| Entity recall | 99,98 % |
| Entity F1 | 95,50 % |
| Strict precision | 89,91 % |
| Strict recall | 98,35 % |
| Strict F1 | 93,94 % |
| Char coverage recall | 99,90 % |
| Hard-negative FP | 5,24 % (1.353 / 25.831) |
| Delta INT8 vs Torch FP32 | +0,31 pp F1, +0,01 pp recall |
| FNR por etiqueta | 0,00 % en 9 de 10 categorias (`CONTRATO_SEPA`: 0,22 %) |

Recall de PII sin enmascarar (`Fugas verbatim`) igual a 0 en la comparativa de 300 documentos. No se publican resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K, XNLI, etc.).

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. Memoria residente pico (`VmHWM`) de 286,22 MB por defecto y 354,34 MB con 4 hilos; latencia p50 de 235,30 ms por documento en configuracion base y 152,74 ms con 4 hilos.
- Disco: 105,68 MB para los artefactos (`104,99 MB` el ONNX INT8) mas las dependencias (`onnxruntime`, `tokenizers`, `numpy`).
- GPU: no se proporcionan requisitos ni cifras; el artefacto distribuido es ONNX INT8 pensado para CPU. No hay pesos en FP32, GGUF ni safetensors en el repositorio.
- Despliegue: `onnxruntime` en Python dentro del CLI `peseta`, o mediante descarga con `hf download FABIOLO222/peseta-pii-ner --local-dir ~/.local/share/peseta/models/peseta-pii-ner` y configuracion con la variable `PESETA_PII_ONNX_DIR`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Verificacion de integridad: `sha256sum -c SHA256SUMS.txt` sobre los cuatro archivos del directorio del modelo.

## Comparativa con modelos similares

| Modelo / pipeline | Tamano | Precision | Recall | F1 | Strict F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| `peseta-pii-ner` (beto-int8) | 105,68 MB ONNX INT8 | 91,27 % | 100,0 % | 95,43 % | 94,22 % | CC BY 4.0 | HF `FABIOLO222/peseta-pii-ner` |
| `minilm-l12-int8` | 128,97 MB | 62,74 % | 98,34 % | 76,60 % | 67,38 % | no disponible | no disponible |
| `albert-tiny-fp32` | 4,19 MB | 68,94 % | 99,17 % | 81,33 % | 71,76 % | no disponible | no disponible |
| Presidio/spaCy (Capa 1) | 0,00 MB (reglas) | 26,43 % | 71,69 % | 38,62 % | 5,32 % | no disponible | ecosistema Presidio |
| Regex solo (Capa 1) | 0,00 MB | 42,99 % | 57,89 % | 49,34 % | 9,25 % | no disponible | incluido en `peseta` |

Las cifras de los modelos comparados proceden de la propia model card de `peseta-pii-ner`, evaluados sobre el mismo conjunto de 300 documentos adversariales. Si se prefiere un modelo generalista multilingue de PII, la informacion disponible no permite comparar por no haberse publicado cifras de esos modelos en la ficha.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre facturas de luz, gas, telecomunicaciones y polizas de seguros en espanol. El rendimiento en otros tipos de documento (contratos, historiales medicos, curriculos, correo libre) no esta medido y puede degradarse notablemente.
- Falsos positivos en textos sin entidades: `pure_negative_fp_rate` de 74,39 % con umbral 0,0; el modelo prioriza recall de privacidad, por lo que enmascarara terminos inocuos si no se ajusta el umbral.
- Hard-negative false positive rate del 5,24 % en el test adversarial completo.
- Sesgos: el conjunto de entrenamiento es sintetico y generado por el propio autor; no se documenta diversidad geografica, dialectal ni de formatos reales de impresos espanoles (por ejemplo, Comunidades Autonomas, formatos de DNI/NIE poco frecuentes o numeracion CUPS atipica).
- No sustituye la revision humana: el propio autor advierte de que debe usarse como Capa 2 junto a `PiiShield` fail-closed y `assert_no_pii`, nunca como unico mecanismo de redaccion.
- Riesgo de fuga residual: los falsos negativos son practicamente nulos en etiquetas sinteticas, pero al no estar medido sobre PII real no puede garantizarse el 0 % de fugas en produccion.
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribucion al proyecto BETO (Canete et al., DCC Universidad de Chile) y a la fuente original, y no incluye garantia ni clausula de responsabilidad.
- Repositorio sin senales de comunidad (0 descargas, 0 likes) y creado el 2026-12-29: no hay historial de mantenimiento ni validacion independiente.
- La salida depende de un umbral y de un chunking concreto (`stride=64`): modificar esos parametros sin recalibrar invalida las cifras reportadas.
- Solo espanol; no cubre documentos en catalan, euskera, gallego u otras lenguas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FABIOLO222/peseta-pii-ner
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio `peseta-cli`: https://github.com/FabioBuron/peseta-cli
- Cita del proyecto BETO: Canete et al., DCC Universidad de Chile (referenciada en la model card, sin URL directa en la informacion disponible)
