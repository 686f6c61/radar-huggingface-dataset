# KvcHub/Kava-Privacy-30M

## Resumen

Kava-Privacy-30M es un modelo encoder de tipo `ModernBertForTokenClassification` con 30.457.021 parametros, desarrollado por KvcHub y entrenado integramente desde cero (tokenizer y pesos) para la deteccion y redaccion determinista de informacion personal identificable (PII) y secretos en 36 idiomas. Su proposito es sustituir a los grandes modelos generativos en la tarea de redaccion de datos sensibles, eliminando el riesgo de alucinacion inherente a los LLM: al ser un modelo discriminativo de etiquetado BIO, cada prediccion es un span acotado y verificable, no texto generado.

El modelo cubre 30 clases de entidades (61 etiquetas BIO) que abarcan datos personales, financieros, medicos e identificadores gubernamentales, ademas de secretos tecnicos como claves de API, tokens JWT y URIs de bases de datos. Con un tamano de repositorio de 0,2 GB y un peso de inferencia de aproximadamente 116 MB, esta disenado para despliegue local y 100% offline, lo que evita el envio de PII a servicios en la nube.

Su relevancia actual radica en la combinacion de tres factores: una huella minima que permite ejecutarlo en CPU en unos 12 ms por documento (p50), soporte multilingue amplio (36 idiomas en 12 sistemas de escritura) y un F1 exacto de span de 0,9094 en su conjunto de test de 11.003 documentos. Todo el entrenamiento se realizo en una sola Apple M5 Pro de 24 GB de memoria unificada, lo que demuestra que un modelo de esta categoria puede entrenarse con recursos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (10 capas, hidden 384, 6 cabezas, GeGLU 1024, RoPE) |
| Parametros totales | 30.457.021 (30,46M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 36 idiomas: en, es, fr, de, it, pt, nl, pl, ru, uk, tr, ar, he, fa, hi, bn, ur, ta, zh, ja, ko, vi, th, id, ms, tl, sv, no, da, fi, cs, ro, hu, el, sw |
| Licencia | other (kava-privacy-30m-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT adaptada a token classification: 10 capas transformer con dimension oculta de 384, 6 cabezas de atencion, activacion GeGLU con dimension intermedia de 1024 y embeddings posicionales rotatorios (RoPE). El tokenizer es un Byte-Level BPE personalizado con vocabulario de 32.768 tokens, disenado especificamente para los 36 idiomas y con separacion individual de digitos, lo que facilita la deteccion de identificadores numericos como telefonos, documentos y claves.

El entrenamiento se realizo integramente desde cero (sin pesos preentrenados) en una unica Apple M5 Pro con 24 GB de memoria unificada, sin swap a disco. El curriculum consto de dos etapas: primero un preentrenamiento MLM multilingue de 30 minutos y despues un ajuste de clasificacion BIO de 90 minutos, sumando 121,4 minutos y 34,6 millones de tokens en total. El conjunto de entrenamiento fue exclusivamente KvcHub/Kava-Privacy-30M-Dataset (361.526 ejemplos en 36 idiomas). No se menciona uso de RLHF ni DPO, algo coherente con un modelo discriminativo de etiquetado. La innovacion principal es la combinacion de un encoder minimo con un tokenizer multilingue especializado en PII, que logra resultados competitivos sin pesos preentrenados.

## Capacidades

- Deteccion y redaccion de PII en 36 idiomas y 12 sistemas de escritura mediante etiquetado BIO (61 etiquetas para 30 clases de entidad).
- Deteccion de secretos tecnicos: claves de API, tokens de autenticacion, JWT, URIs de bases de datos y wallets de criptomonedas.
- Identificacion de datos personales, financieros, medicos e identificadores gubernamentales (pasaporte, identificador fiscal, identificador medico).
- Salida determinista sin generacion de texto: cada prediccion es un span de caracteres acotado, lo que elimina el riesgo de alucinacion.
- Capacidad multilingue simultanea en 36 idiomas, incluidos arabe, hebreo, persa, hindi, bengali, urdu, tamil, chino, japones, coreano, vietnamita, tailandes, indonesio, malayo, tagalo y una amplia cobertura europea.
- No soporta tool calling ni function calling (es un modelo de token classification, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Redaccion de PII en pipelines de ingesta de datos: el modelo se aplica como paso previo al almacenamiento o al entrenamiento de modelos, sustituyendo spans sensibles por etiquetas antes de que los datos salgan del perimetro. Su naturaleza de etiquetado BIO garantiza que no se inventen valores.
- Cumplimiento de RGPD en atencion al cliente: se integra en el preprocesado de tickets y correos para anonimizar nombres, correos, telefonos e identificadores antes de que el texto llegue a un LLM en la nube, resolviendo el problema de enviar PII a terceros.
- Saneamiento de logs y trazas de aplicaciones: detecta claves de API, tokens de autenticacion y URIs de bases de datos en lineas de log antes de enviarlas a sistemas de observabilidad o almacenamiento centralizado.
- Anonimizacion de documentos legales y financieros multilingues: procesa contratos y formularios en varios idiomas, con un F1 exacto de 0,7272 en contratos legales largos del conjunto gretelai/synthetic_pii_finance_multilingual.
- Procesamiento en el borde (edge) y entornos air-gapped: con 116 MB de peso y 12 ms p50 en CPU, puede ejecutarse en portatiles o servidores sin GPU y sin conexion, lo que encaja en entornos sanitarios o gubernamentales con requisitos de soberania del dato.
- Filtrado previo en pipelines de anotacion humana: el modelo preetiqueta spans de PII para que los anotadores solo revisen, reduciendo el coste de construir corpus anonimizados en 36 idiomas.
- Deteccion de secretos en repositorios de codigo: integrado en hooks de pre-commit o en CI/CD para bloquear la publicacion de claves de API y tokens, con una tasa de falsos positivos declarada del 0,00% en 1.305 documentos adversariales sin PII.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Kava-Privacy-30M-Dataset (test, 11.003 docs, 61.107 spans, 36 idiomas) | Exact Span F1 | 0,9094 |
| Kava-Privacy-30M-Dataset (test) | Exact Span Precision | 0,8956 |
| Kava-Privacy-30M-Dataset (test) | Exact Span Recall | 0,9236 |
| nvidia/Nemotron-PII (10.045 spans, formularios reales no vistos) | Exact Span F1 | 0,9545 (P 0,9442 / R 0,9651) |
| gretelai/synthetic_pii_finance_multilingual (6.921 spans, contratos legales largos) | Exact Span F1 | 0,7272 |
| Documentos adversariales sin PII (1.305 docs) | Tasa de falsos positivos | 0,0000 |
| Sondas en vivo en prosa natural y adversariales | Tasa de exito | 10/10 (100%) |
| Clases de alto riesgo (extracto) | DB_CONNECTION 100,0% · CRYPTO_WALLET 99,9% · TAX_ID 99,8% · PASSPORT 99,2% · MEDICAL_ID 99,5% · AUTH_TOKEN 99,4% · API_KEY 98,5% · EMAIL 98,1% | — |

Rendimiento declarado: 37,2 documentos por segundo en MPS y 12 ms p50 en CPU; 27 ms en MPS segun la tabla comparativa de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 116 MB de pesos en safetensors; en FP32 el modelo ocupa del orden de 120 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en Apple Silicon (MPS). Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es mas que suficiente; en A100 o H100 el cuello de botella sera el preprocesado, no el modelo.
- Cabe en GPU consumer: si, en practicamente todas, incluidos portatiles integrados.
- Opciones de despliegue: transformers (pipeline de token-classification), exportacion a ONNX para inferencia en CPU, y servidores de inferencia compatibles con la libreria transformers. El tag endpoints_compatible sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput declarados: 12 ms p50 por documento en CPU, 27 ms en MPS y 37,2 documentos por segundo en MPS. Para lotes grandes conviene el procesamiento por lotes en CPU multinucleo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Alcance PII y secretos | Offline | Riesgo de alucinacion | Velocidad | Notas |
|---|---|---|---|---|---|---|---|
| Kava-Privacy-30M (v2) | 30,46M (116 MB) | 36 (12 sistemas) | 30 clases, incluidos secretos tecnicos | Si | Ninguno (etiquetado BIO) | 12 ms CPU / 27 ms MPS | F1 exacto 0,9094 en 36 idiomas; 0,00% FPR en 1.305 negativos adversariales |
| iiiorg/piiranha-v1 (mDeBERTa-v3) | 278M (~1,1 GB) | 6 europeos | 17 clases de PII | Si | Ninguno | ~65 ms/doc en MPS | 0,571 en el benchmark PolyPII-36 del autor; 0,528 en 6 idiomas europeos; 0,333 FPR en negativos duros |
| nvidia/gliner-PII | ~160M–300M | Principalmente ingles | Zero-shot | Si | Ninguno | Decenas de ms en GPU | F1 estricto reportado de 0,870 en suite interna de NVIDIA |
| Microsoft Presidio | Ligero | Principalmente ingles | Regex + NER de spaCy | Si | Ninguno | <10–50 ms | Solido en regex rigidos; 0,30–0,50 de F1 en prosa no estructurada |

Las cifras de modelos comparables provienen de la propia model card de Kava-Privacy-30M y no han sido verificadas de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos en el dominio propio antes de adoptar el modelo en produccion.
- El rendimiento cae de forma notable en contratos legales largos (F1 exacto de 0,7272 frente a 0,9094 en el test general), por lo que en documentos extensos puede requerir revision humana o chunking cuidadoso.
- Al ser un modelo entrenado desde cero y con solo 34,6 millones de tokens vistos, su cobertura linguistica y de dominios puede ser mas fragil que la de encoders preentrenados de mayor tamano en idiomas de bajos recursos.
- No es un modelo generativo: no puede explicar sus decisiones ni reformular texto; solo emite etiquetas BIO sobre spans.
- La licencia es "other" (kava-privacy-30m-license), por lo que las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio antes de desplegarlo.
- Riesgo de sesgo en la deteccion: los identificadores con formatos poco frecuentes o de regiones subrepresentadas pueden pasar desapercibidos (falsos negativos), con implicaciones de cumplimiento normativo.
- La longitud maxima de contexto no esta documentada; para entradas largas hay que asumir truncamiento o segmentacion manual.
- No se han publicado datos sobre cuantizacion ni sobre el comportamiento del modelo tras conversion a GGUF u otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KvcHub/Kava-Privacy-30M
- Dataset de entrenamiento: https://huggingface.co/datasets/KvcHub/Kava-Privacy-30M-Dataset
- Licencia: https://huggingface.co/KvcHub/Kava-Privacy-30M/blob/main/LICENSE
- Papers de investigacion (Markdown, LaTeX y figuras): https://huggingface.co/datasets/KvcHub/KvcHub-Research-Papers
