# Fazmin/unseen-pii

## Resumen
Unseen PII es un modelo de clasificación de tokens (token classification) especializado en detección de información personal identificable (PII) y secretos en texto. Lo desarrolla el autor Fazmin como componente del proyecto Unseen, una herramienta pensada para detectar, ocultar y restaurar datos personales en local, sin depender de servicios en la nube. El modelo está afinado a partir de jhu-clsp/mmBERT-small y cubre 31 idiomas.

El modelo etiqueta fragmentos correspondientes a 24 categorías de datos personales: nombres, usuarios, fechas de nacimiento, correos, teléfonos, direcciones, organizaciones, tarjetas, IBAN, identificadores nacionales, direcciones IP, MAC, contraseñas y claves de API, entre otras. Su tamaño reducido (alrededor de 141 millones de parámetros y 142 MB en ONNX int8) permite ejecutarlo en CPU de un portátil, lo que resulta relevante para flujos de privacidad en local y para preprocesado antes de enviar datos a servicios externos.

La relevancia actual del modelo está en su orientación práctica a redacción y anonimización multilingüe, con resultados publicados por el autor en conjuntos como SPY, UNER, Wikigold, Gretel, Nemotron, Court cases y OpenPII.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.660.401 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (recomendación del autor de dividir textos largos en fragmentos solapados) |
| Tipos de cuantizacion | FP32/safetensors y ONNX int8 (model_int8.onnx) |
| Idiomas soportados | ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sr, sv, tr, uk, zh (31 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (int8) |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con aproximadamente 141 millones de parámetros, y se adapta mediante fine-tuning a una tarea de token classification con 24 tipos de entidad. El autor indica que el entrenamiento inicial se realizó sobre 301.257 documentos etiquetados, seguido de rondas adicionales que incorporaron inglés cotidiano etiquetado manualmente (MASC), código plano y 12.056 documentos generados por otros modelos de IA con datos personales inventados. La versión publicada promedia cuatro rondas de ese entrenamiento adicional.

Los datos de entrenamiento provienen de once conjuntos, entre ellos nvidia/Nemotron-PII, Wismut/nym-pii-multilingual-data, ai4privacy/pii-masking-openpii-1m, josh-hud/code-pii, DataikuNLP/kiji-pii-training-data, nvidia/Nemotron-PII-Japan, KBLab/sucx3_ner, elenanereiss/german-ler, Project-Bastion/log-pii-synthetic y Tamarillo/agent-pii-secrets-2026. No se documenta en la información disponible el uso de RLHF o DPO; el ajuste se describe como fine-tuning supervisado con rondas de datos adicionales.

## Capacidades
- Detección y etiquetado de 24 tipos de datos personales: nombres, nombres de usuario, fechas de nacimiento, correos electrónicos, teléfonos, direcciones postales, lugares, organizaciones y fechas.
- Detección de datos financieros: tarjetas de pago, IBAN y cuentas bancarias.
- Detección de identificadores: documentos nacionales de identidad, pasaportes, licencias, identificadores médicos y de vehículos, y otros identificadores.
- Detección de identificadores de red: direcciones web, direcciones IP y direcciones MAC.
- Detección de secretos: contraseñas, claves de API y PINs.
- Capacidad multilingüe entrenada sobre 31 idiomas.
- Salida a nivel de token compatible con el pipeline `token-classification` de Transformers y con ONNX Runtime.
- No es un modelo generativo: no soporta tool calling, razonamiento multi-turno ni agentes.

## Casos de uso
- Anonimización previa al envío a LLM externos: el modelo detecta nombres, correos, teléfonos y secretos en documentación antes de reenviarla a una API, reduciendo la fuga de datos personales.
- Redacción de logs de producción: el autor incluye Project-Bastion/log-pii-synthetic en el entrenamiento, por lo que el modelo puede procesar líneas de log y enmascarar IPs, usuarios, tokens y claves de API antes de almacenarlas o exportarlas.
- Cumplimiento RGPD en texto libre: etiquetado de contratos, correos y reclamaciones para localizar datos personales de interesados y aplicar borrado o seudonimización.
- Sanitización de tickets de soporte: enmascarado de datos de contacto y datos bancarios antes de persistir conversaciones en bases de datos compartidas.
- Análisis de repositorios de código: detección de secretos y claves embebidas en ficheros de configuración o código mediante la variante ONNX int8 ejecutada en CPU.
- Enmascarado en pipelines de ETL o ingestion: integración como paso previo a almacenamiento de datos para reducir el riesgo de exposición en lagos de datos.
- Procesado en local para entornos sin GPU: su tamaño reducido (142 MB en int8) permite ejecutarlo en portátiles y máquinas de desarrollo sin hardware especializado.

## Benchmarks y rendimiento
El autor publica resultados propios sobre ocho conjuntos, medidos con la métrica F2. Los resultados corresponden a Unseen ejecutando este modelo (8-bit) junto con comprobaciones adicionales de la herramienta; el modelo solo puede puntuar de forma distinta.

| Test | Unseen con este modelo | Mejor herramienta alternativa | Qué herramienta | Entrenado sobre su partición |
|---|---:|---:|---|---|
| SPY (share found) | 0.985 | 0.959 | nym con patrones de Unseen | No |
| UNER (texto web real) | 0.906 | 0.788 | NVIDIA | No |
| Wikigold (Wikipedia) | 0.955 | 0.896 | nym con patrones de Unseen | No |
| Gretel (documentos empresariales) | 0.767 | 0.762 | NVIDIA | No |
| Nemotron | 0.981 | 0.955 | NVIDIA | Sí |
| Court cases | 0.962 | 0.831 | nym con patrones de Unseen | Sí |
| OpenPII (inglés) | 0.996 | 0.956 | NVIDIA | Sí |
| OpenPII (multilingüe) | 0.998 | 0.953 | nym con patrones de Unseen | Sí |

Notas del autor: "nym" corresponde a Wismut/nym-pii-multilingual-small y "NVIDIA" a nvidia/gliner-PII. El autor indica que las pruebas fueron ejecutadas por el propio equipo y no han sido repetidas por terceros. Con las comprobaciones de Unseen añadidas a GLiNER-PII, NVIDIA queda a la par en Nemotron y Gretel. En Gretel la diferencia no supera lo explicable por azar; si se cuenta un nombre completo encontrado en dos partes como un único hallazgo, Unseen PII supera a NVIDIA por 0.768 frente a 0.755.

## Requisitos de hardware
- VRAM estimada: no requiere GPU si se usa ONNX int8 en CPU (142 MB de pesos); con safetensors en FP32 ocupa alrededor de 0,56 GB de memoria.
- GPU recomendadas: no se especifican; para cargas moderadas cabe en cualquier GPU consumer con 2-4 GB de VRAM disponibles (por ejemplo, RTX 3060, RTX 4090) o en GPUs de centro de datos como A100/H100 sin problema de memoria.
- Cabe en GPU consumer: sí, ampliamente, dado su tamaño.
- Opciones de despliegue: Transformers (`pipeline` de token-classification), ONNX Runtime con `model_int8.onnx`, y la herramienta Unseen; también puede ejecutarse mediante la librería Transformers de Hugging Face en endpoints compatibles.
- Latencia: alrededor de 40 ms por documento de 700 caracteres en la CPU de un equipo de pruebas, dentro de Unseen. Throughput no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Contexto | Rendimiento según autor | Licencia |
|---|---|---|---|---|---|
| Fazmin/unseen-pii | ~140,7 M | 31 | 512 tokens | Mejor en 7 de 8 tests F2 frente a nym y NVIDIA | MIT |
| Wismut/nym-pii-multilingual-small | no disponible | Multilingüe (no disponible el listado exacto) | no disponible | Segunda posición en varios tests del autor | MIT |
| nvidia/gliner-PII | no disponible en la información | Inglés y otros (no disponible) | no disponible | Empatado en Gretel y Nemotron cuando se añaden comprobaciones de Unseen | no disponible |

La comparativa se basa exclusivamente en los datos publicados por el autor de Unseen PII, sin verificación independiente.

## Limitaciones y advertencias
- Los resultados de benchmarks los ha producido el autor y nadie externo los ha replicado; los tests con Unseen incluyen comprobaciones adicionales de la herramienta, por lo que el modelo por separado puede puntuar de forma distinta.
- En textos de más de 512 tokens es necesario dividir en fragmentos solapados; esto puede partir entidades y requerir agregación posterior.
- El pipeline `aggregation_strategy="simple"` puede devolver una entidad en varios fragmentos (por ejemplo, "3 May" y "2024"), lo que obliga a unir piezas vecinas del mismo tipo.
- Solo se indica evaluación explícita en límites para un subconjunto de los idiomas; el autor remite a la sección Limits para los idiomas probados.
- El modelo es de tipo discriminativo: no genera texto ni soporta tool calling, por lo que no debe usarse como sustituto de un LLM generativo.
- En el test Gretel, el rendimiento está al nivel de NVIDIA en el margen del azar; los documentos empresariales largos y complejos son un caso más difícil.
- Licencia MIT: permisiva para uso comercial, aunque conviene revisar las licencias de los conjuntos de entrenamiento (CC BY 4.0, Apache 2.0, MIT y permisivas por fichero) en caso de requisitos de atribución.
- Riesgo de falsos positivos: el autor reporta 2 alertas en 337.000 caracteres de manuales de Python y código con casi ningún dato personal, y 3 adicionales atribuidas a las comprobaciones de Unseen.
- Al ser un modelo entrenado sobre datos generados y varios conjuntos con dominios específicos, puede presentar sesgos o rendimiento desigual en dominios no representados.

## Enlaces
- Hugging Face: https://huggingface.co/Fazmin/unseen-pii
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Wismut/nym-pii-multilingual-small: https://huggingface.co/Wismut/nym-pii-multilingual-small
- nvidia/gliner-PII: https://huggingface.co/nvidia/gliner-PII
