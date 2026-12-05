# DuckerMaster/DuckerPII-Thai-Base

## Resumen

DuckerPII-Thai-Base es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y enmascaramiento de informacion personal identificable (PII) en texto tailandes. Lo desarrolla DuckerMaster y esta disenado como una pasarela de privacidad previa al envio de prompts a modelos de lenguaje y APIs en la nube, con el objetivo de facilitar el cumplimiento de la Ley de Proteccion de Datos Personales de Tailandia (PDPA).

El modelo parte de una arquitectura RoBERTa (WangchanBERTa-base) afinada para clasificacion de tokens, con aproximadamente 110 millones de parametros y una longitud de contexto de 416 tokens. Detecta siete clases de entidades: nombre, documento de identidad, telefono, correo electronico, cuenta bancaria, banco y direccion.

Su relevancia radica en que se entrena exclusivamente con datos sinteticos (20.000 muestras del corpus Thai-PII-Synthetic v6.0.0), sin PII real, y en que incorpora validaciones estructurales (checksum Mod11 para documentos de identidad, prefijos telefonicos tailandeses validos, cumplimiento RFC para correos) que reducen los falsos positivos frente a enfoques basados en expresiones regulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (WangchanBERTa-base afinado) para clasificacion de tokens |
| Parametros totales | 104.665.359 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 416 tokens |
| Tipos de cuantizacion | ONNX INT8 (incluido en el repo); FP32 en PyTorch |
| Idiomas soportados | Tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder contextual de subpalabras basado en RoBERTa, concretamente un afinamiento de WangchanBERTa-base, con cabeza de clasificacion de tokens para etiquetado BIO de siete clases de entidades. El contexto maximo es de 416 tokens, suficiente para parrafos y mensajes de chat tipicos.

El entrenamiento se realizo sobre el corpus sintetico Thai-PII-Synthetic v6.0.0 (20.000 muestras, 100% sinteticas, sin PII del mundo real). Para evitar que el modelo memorice atajos superficiales, se aplicaron tecnicas de aumento y regularizacion: dropout del 50% en palabras disparadoras, negativos duros numericos y estructuras de direccion fragmentadas. Ademas, se incorporan invariantes estructurales en el etiquetado: validacion matematica del checksum Mod11 para documentos de identidad, verificacion de prefijos telefonicos tailandeses validos (08, 09, 06, 02), cumplimiento RFC completo para correos y diferenciacion de cuentas bancarias frente a identificadores de pedido, seguimiento o codigos de barras. No se menciona en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Deteccion y extraccion de PII en texto tailandes no estructurado mediante clasificacion de tokens.
- Siete clases de entidades: NAME, ID_CARD, PHONE, EMAIL, BANK_ACC, BANK y ADDRESS.
- Enmascaramiento de entidades para anonimizacion previa al envio a LLMs y APIs en la nube.
- Reconocimiento de apodos informales y nombres transliterados al ingles.
- Validacion estructural de documentos de identidad (checksum Mod11) y telefonos (prefijos de operadora).
- Diferenciacion de cuentas bancarias frente a identificadores de pedido, seguimiento y codigos de barras.
- Manejo de direcciones fragmentadas con jerarquias de subdistrito y distrito.
- Inferencia en CPU de un solo nucleo con latencia aproximada de 42 ms por muestra.
- Despliegue ligero mediante ONNX INT8 sin necesidad de torch ni transformers.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Pasarela de privacidad previa a LLMs: el modelo se situa entre la aplicacion y la API del modelo de lenguaje para detectar y enmascarar PII antes de enviar el prompt, reduciendo el riesgo de filtracion de datos personales en entornos sujetos a la PDPA.
- Cumplimiento normativo en atencion al cliente: procesamiento de transcripciones y mensajes de chat para localizar y anonimizar datos personales antes de almacenarlos o analizarlos, con validacion de documentos de identidad y telefonos que reduce falsos positivos.
- Anonimizacion de registros financieros: deteccion de cuentas bancarias, nombres de banco y datos de contacto en extractos y comunicaciones, diferenciando cuentas de identificadores de pedido o codigos de barras.
- Preprocesamiento de datasets para entrenamiento: limpieza de corpus tailandeses antes de usarlos en el ajuste de modelos, eliminando PII con un modelo ligero que puede ejecutarse en CPU a gran escala.
- Enmascaramiento en pipelines de correo y mensajeria: integracion como paso previo al envio o archivado de correos, detectando direcciones, telefonos y nombres con una latencia de decenas de milisegundos por muestra.
- Redaccion de documentos legales y medicos: localizacion de datos identificativos en informes antes de compartirlos con terceros, apoyandose en la deteccion de direcciones fragmentadas y jerarquias administrativas tailandesas.
- Despliegue en entornos con recursos limitados: uso del modelo ONNX INT8 (100,68 MB) en servidores sin GPU ni torch, con latencia P95 en CPU de aproximadamente 252 ms por muestra.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado (2.000 frases, 6.052 entidades, sin solapamiento de plantillas ni lexico) y un benchmark OOD de chat ruidoso:

| Metrica | Baseline regex | DuckerPII-Thai-Base | Ganancia |
|---|---|---|---|
| Precision macro in-domain | 0,7142 | 0,9989 | +28,47% |
| Recall macro in-domain | 0,6079 | 0,9989 | +39,10% |
| F1 macro in-domain | 0,6432 | 0,9989 | +35,57% |
| F1 micro in-domain | 0,5981 | 0,9989 | +40,08% |
| Recall OOD en chat ruidoso | 0,4210 | 98,33% | +56,23% |
| Tasa de fuga de spans OOD | 57,90% | 1,67% | -56,23% |
| Latencia CPU un nucleo | < 1 ms | ~42 ms/muestra | Tiempo real |

Desglose de F1 por clase:

| Entidad | Precision | Recall | F1 |
|---|---|---|---|
| NAME | 0,9989 | 0,9984 | 0,9986 |
| ID_CARD | 1,0000 | 1,0000 | 1,0000 |
| PHONE | 0,9991 | 0,9991 | 0,9991 |
| EMAIL | 1,0000 | 1,0000 | 1,0000 |
| BANK_ACC | 0,9980 | 1,0000 | 0,9990 |
| BANK | 1,0000 | 0,9976 | 0,9988 |
| ADDRESS | 0,9964 | 0,9978 | 0,9971 |

Comparativa de backends de inferencia (2.000 muestras de test):

| Backend | Span F1 | Tamano (MB) | Latencia P95 CPU |
|---|---|---|---|
| PyTorch FP32 | 0,9969 | 399,57 | 169,28 ms |
| ONNX INT8 + tokenizers puro | 0,9954 | 100,68 | 252,47 ms |

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~105M de parametros; en FP32 ocupa aproximadamente 400 MB y en ONNX INT8 unos 100 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, aunque el modelo esta optimizado para CPU.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en CPU de un solo nucleo.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (onnxruntime 1.22.1) con tokenizers 0.20.3, y pipeline de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~42 ms por muestra en CPU de un solo nucleo; P95 de 169,28 ms en PyTorch FP32 y 252,47 ms en ONNX INT8 con dos hilos (intra_op_num_threads=2) sobre 2.000 muestras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables de NER de PII en tailandes. La unica comparacion publicada es contra un baseline de expresiones regulares, incluido en la tabla de benchmarks. Como referencia de categoria, el modelo se basa en WangchanBERTa-base, pero no se aportan metricas de ese modelo base para esta tarea.

| Modelo | Parametros | Contexto | F1 macro in-domain | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckerPII-Thai-Base | ~105M | 416 tokens | 0,9989 | Apache-2.0 | Hugging Face |
| Baseline regex (autor) | no aplica | no aplica | 0,6432 | no aplica | no aplica |
| Otros modelos NER de PII en tailandes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en texto real puede diferir del reportado, y el propio autor reconoce el riesgo de memorizacion de atajos, mitigado pero no eliminado.
- Solo soporta tailandes; no cubre otros idiomas ni texto mixto tailandes-ingles de forma explicita.
- Contexto limitado a 416 tokens: textos mas largos deben dividirse en fragmentos, con riesgo de perder entidades en los bordes.
- Solo siete clases de entidades; no cubre otras categorias de PII (pasaportes, direcciones IP, datos de salud, etc.).
- Riesgo de alucinacion y de falsos positivos/negativos inherente a la clasificacion de tokens, especialmente en texto ruidoso o con formatos atipicos.
- Sesgos no documentados en la informacion disponible; el uso de datos sinteticos puede no representar la distribucion real de nombres, direcciones y formatos.
- Licencia Apache-2.0 permisiva para uso comercial, pero la responsabilidad del cumplimiento normativo (PDPA) recae en el integrador.
- El modelo no sustituye una revision humana en flujos de cumplimiento estrictos; se recomienda como primera capa de filtrado.
- No se han publicado resultados de benchmarks independientes fuera de los del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuckerMaster/DuckerPII-Thai-Base
- Dataset Thai-PII-Synthetic: https://huggingface.co/datasets/DuckerMaster/Thai-PII-Synthetic
- Pesos ONNX INT8: https://huggingface.co/DuckerMaster/DuckerPII-Thai-Base/blob/fccf4757e95b7b08fa874c29d30f7ce482a2a8ba/onnx/model_int8.onnx
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
