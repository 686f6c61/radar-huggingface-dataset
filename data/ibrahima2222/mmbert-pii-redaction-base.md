# ibrahima2222/mmbert-pii-redaction-base

## Resumen

mmbert-pii-redaction-base es un modelo de etiquetado de tokens (token classification) especializado en deteccion y redaccion de informacion personal identificable (PII), datos clinicos protegidos (PHI) y secretos de desarrollo (DevSecOps), desarrollado por el usuario ibrahima2222. Se construye sobre el backbone multilingue jhu-clsp/mmBERT-base (ModernBERT), con 307,56 millones de parametros y una ventana de contexto nativa de 8.192 tokens.

El modelo resuelve la necesidad de disponer de un detector de PII con licencia permisiva (Apache-2.0) y contexto largo, pensado como sustituto directo de detectores heredados limitados a 256 tokens y con restricciones no comerciales, como iiiorg/piiranha-v1. Cubre 22 clases canonicas de entidades (45 etiquetas BIO), incluidas identificadores HIPAA Safe Harbor, datos personales GDPR, credenciales financieras, PHI clinico y secretos de programador.

Su relevancia actual radica en la combinacion de licencia comercial, exportaciones ONNX en FP32 e INT8 verificadas y entrenamiento exclusivo con conjuntos de datos de licencia permisiva (CC-BY-4.0 y Apache-2.0), lo que facilita su integracion en pipelines de cumplimiento normativo y anonimizacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base), transformer encoder con RoPE |
| Parametros totales | 307.564.845 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; evaluado con ventanas deslizantes de hasta 2.048 tokens |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (ONNX quantizado) |
| Idiomas soportados | Multilingue: en, ja, de, fr, es, it, nl, sv, bg, cs, da, el, et, fi, hr, hu, lt, lv, pl, pt, ro, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo emplea un transformer encoder de tipo ModernBERT (mmBERT-base de jhu-clsp) con codificacion posicional rotatoria (RoPE), lo que permite extender la longitud de contexto hasta 8.192 tokens, 32 veces mas que los baselines de 256 tokens basados en mDeBERTa. La cabeza de clasificacion de tokens produce 45 etiquetas en formato BIO que cubren 22 clases canonicas de entidades.

El entrenamiento se realizo exclusivamente con conjuntos de datos de licencia permisiva (CC-BY-4.0 y Apache-2.0): nvidia/Nemotron-PII, nvidia/Nemotron-PII-Japan, gretelai/gretel-pii-masking-en-v1 y gretelai/synthetic_pii_finance_multilingual. Se entrenó con documentos multilingues de hasta 1.024 tokens y parrafos largos. La evaluacion se realizo sobre particiones estrictamente reservadas, con 112.571 hashes de documentos auditados para garantizar cero solapamiento entre entrenamiento y prueba. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en un modelo de clasificacion de tokens.

## Capacidades

- Deteccion de PII en texto multilingue: personas, ubicaciones, organizaciones, fechas, correos, telefonos, URLs, direcciones, credenciales bancarias y tarjetas de credito.
- Identificacion de PHI clinico: identificadores medicos (MEDICAL_ID), fecha de nacimiento y edad.
- Deteccion de secretos de desarrollo: claves de API (API_KEY), contrasenas (PASSWORD) y direcciones IP (IP_ADDRESS).
- Clasificacion de tokens en 45 etiquetas BIO (22 clases canonicas).
- Transferencia zero-shot a 22 idiomas clinicos europeos.
- Contexto largo de 8.192 tokens, adecuado para documentos de varias paginas.
- Compatible con el pipeline estandar de transformers (AutoModelForTokenClassification).
- Exportaciones ONNX listas para transformers.js.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Cumplimiento GDPR en produccion: redaccion automatica de datos personales en logs y textos antes de su almacenamiento o envio a terceros, aprovechando la licencia Apache-2.0 y el contexto de 8.192 tokens.
- Desidentificacion de historiales clinicos (HIPAA Safe Harbor): anonimizacion de nombres, fechas de nacimiento, identificadores medicos y edades en informes clinicos multilingues, incluso con transferencia zero-shot a idiomas europeos no vistos en entrenamiento.
- Limpieza de secretos en pipelines DevSecOps: deteccion de API_KEY, PASSWORD e IP_ADDRESS en ficheros de log o mensajes de error antes de su envio a sistemas de trazabilidad, con exportacion ONNX para ejecucion en CPU.
- Anonimizacion de documentacion financiera: redaccion de IBAN, cuentas bancarias, tarjetas de credito y datos de clientes en extractos y formularios multilingues.
- Procesamiento en el navegador con transformers.js: despliegue de la exportacion ONNX quantizada (INT8) en clientes web para redactar datos sensibles localmente sin enviarlos al servidor.
- Pre-procesado para LLMs de terceros: sanitizacion de prompts y documentos antes de enviar texto a API externas, reduciendo la exposicion de informacion personal.
- Catalogacion y clasificacion de documentos sensibles: extraccion de entidades PII para etiquetar y priorizar documentos en sistemas de gestion documental.

## Benchmarks y rendimiento

Evaluacion sobre particiones estrictamente reservadas (char_F1 con recall entre parentesis y, tras la barra, typed relaxed F1 sobre la taxonomia de 22 clases):

| Benchmark held-out | mmbert-pii-base (307M) | mmbert-pii-small (141M) | iiiorg/piiranha-v1 (280M, NC) |
|---|---|---|---|
| Nemotron-PII EN test (1.500) | 0,9858 (R=0,9838) / 0,9637 | 0,9864 (R=0,9833) / 0,9701 | 0,5298 (R=0,3626) |
| Gretel PII EN test (1.500) | 0,9954 (R=0,9983) / 0,9588 | 0,9955 (R=0,9982) / 0,9726 | 0,7010 (R=0,5466) |
| Gretel Finance Multi test (1.500) | 0,8912 (R=0,8666) / 0,8086 | 0,8953 (R=0,8678) / 0,8318 | 0,4814 (R=0,3359) |
| Nemotron-PII Japan test (1.500) | 0,9983 (R=0,9975) / 0,9975 | 0,9984 (R=0,9975) / 0,9977 | 0,5491 (R=0,3790) |
| Clinical De-ID 22 idiomas zero-shot (1.980) | 0,8233 (R=0,7429) | 0,7528 (R=0,6626) | 0,5849 (R=0,4201) |
| Media macro (5 benchmarks) | 0,9388 | 0,9257 | 0,5692 |

Desglose por idioma en gretelai/synthetic_pii_finance_multilingual (test):

| Idioma | Documentos | Char F1 | Recall |
|---|---:|---:|---:|
| de | 130 | 0,8842 | 0,8482 |
| en | 812 | 0,9081 | 0,8922 |
| es | 95 | 0,8785 | 0,8307 |
| fr | 106 | 0,8955 | 0,8907 |
| it | 103 | 0,8696 | 0,8559 |
| nl | 123 | 0,8238 | 0,7556 |
| sv | 131 | 0,8735 | 0,8468 |

Rendimiento por entidad en nvidia/Nemotron-PII (test reservado), con relaxed F1 entre parentesis: DATE_TIME 0,9116 (0,9130), PERSON 0,9823 (0,9851), LOCATION 0,9735 (0,9636), EMAIL 0,9963 (0,9945), ORGANIZATION 0,9437 (0,9669), URL 0,9946 (0,9973), BANK_ACCOUNT 0,9670 (0,9733), MEDICAL_ID 0,9687 (0,9312), PHONE 0,9873 (0,9915), ACCOUNT_ID 0,9623 (0,9725), DATE_OF_BIRTH 0,9470 (0,9728), STREET_ADDRESS 0,9844 (0,9882), CREDIT_CARD 0,9831 (0,9915). Los datos de USERNAME y el resto de clases no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 1,23 GB para los pesos del modelo ONNX (1230,8 MB), mas memoria de activaciones y overhead; en torno a 2-3 GB para inferencia con lotes pequenos.
- VRAM en INT8: aproximadamente 641,2 MB para los pesos ONNX cuantizados; cabe comodamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: funciona en GPU consumer (RTX 3060, RTX 4090) e incluso en servidores con A100 o H100 para procesamiento por lotes; el rendimiento en CPU con 4 nucleos es de 124,98 ms por 128 tokens en FP32 y 133,3 ms por 128 tokens en INT8.
- Opciones de despliegue: pipeline estandar de transformers, ONNX Runtime, transformers.js (navegador) y servidores de inferencia compatibles con modelos de token classification. No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- La cuantizacion INT8 mantiene un 99,66% de concordancia a nivel de token respecto a FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (macro 5 benchmarks) |
|---|---|---|---|---|
| mmbert-pii-redaction-base | 307M | 8.192 tokens | Apache-2.0 | 0,9388 |
| mmbert-pii-redaction-small | 141M | no disponible | no disponible | 0,9257 |
| iiiorg/piiranha-v1 | 280M | 256 tokens | No comercial | 0,5692 |

El modelo base supera ampliamente a piiranha-v1 en los cinco benchmarks evaluados y ofrece una ventana de contexto 32 veces mayor. Frente a la variante small de la misma familia, el modelo base mejora la media macro y, de forma notable, el rendimiento zero-shot en desidentificacion clinica multilingue.

## Limitaciones y advertencias

- Las puntuaciones de F1 caen de forma apreciable en el escenario clinico zero-shot (0,8233 de char F1, con recall de 0,7429) en comparacion con los benchmarks supervisados en ingles y japones.
- El rendimiento en clasificacion de fechas y horas (DATE_TIME, relaxed F1 0,9130) y MEDICAL_ID (recall 0,8965) es inferior al de otras entidades como EMAIL o URL, por lo que conviene revisar estos tipos en produccion.
- El modelo es discriminativo y etiqueta tokens; no genera texto, no explica decisiones ni resuelve casos ambiguos de entidades parcialmente solapadas.
- No se detalla en la informacion disponible el tratamiento de sesgos, la cobertura de idiomas fuera de los 22 listados ni los ratios de falsos positivos en texto no sensible.
- Aunque la licencia Apache-2.0 permite uso comercial y los datasets de entrenamiento son permisivos, el cumplimiento normativo final (GDPR, HIPAA) depende de la validacion del caso de uso concreto en produccion.
- La longitud de entrenamiento real fue de hasta 1.024 tokens; el contexto nativo de 8.192 tokens se evaluo con ventanas de 2.048 tokens, por lo que el rendimiento con documentos completos de 8.192 tokens no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante small: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-small
- Repositorio de entrenamiento y evaluacion: https://github.com/ibusnowden/cookbook
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking EN: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII sintetico financiero multilingue: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo comparado piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
