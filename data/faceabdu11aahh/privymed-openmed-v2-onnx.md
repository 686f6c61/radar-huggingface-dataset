# faceabdu11aahh/privymed-openmed-v2-onnx

## Resumen

PrivyMed detection model v2.0 (ONNX fp32) es un clasificador de tokens para detección de datos personales sensibles (PII) en textos clínicos sintéticos, desarrollado por faceabdu11aahh (PrivyMed). Es un ajuste fino de OpenMed-PII-SuperClinical-Small-44M-v1, a su vez derivado de microsoft/deberta-v3-small, con una nueva cabeza de clasificación de 19 tipos de entidades: PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS, HOSPITAL, AGE, GOV_ID, FINANCIAL, VEHICLE, WEB, DEVICE_ID, LOCATION, OCCUPATION, EMPLOYER y GROUP.

El modelo resuelve el problema de des-identificación documental en notas clínicas de estilo sintético, entrenado sobre un corpus completamente sintético de notas clínicas de estilo paquistaní e internacional. Se distribuye exportado a ONNX en fp32, de modo que puede ejecutarse con ONNX Runtime sin PyTorch, lo que facilita despliegues ligeros y demostraciones en navegador (existe una variante `model.web.onnx` de 144 MB con pesos int8 almacenados y aritmética fp32).

Su relevancia actual radica en que propone un pipeline híbrido modelo + reglas ("v2 hybrid") que alcanza un F1 estricto de 0,976 en un conjunto de evaluación sintético retenido de 1.500 notas, con solo 74 caracteres identificadores perdidos de 260.883. Es, según su autor, un artefacto de investigación y el detector del prototipo PrivyMed, no una herramienta certificada de des-identificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder) con cabeza de clasificación de tokens |
| Parametros totales | 44M (según el modelo base OpenMed-PII-SuperClinical-Small-44M-v1); no disponible desglose exacto del checkpoint ONNX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | ONNX fp32 (`model.fp32.onnx`); variante web con pesos int8 almacenados y aritmética fp32 (`model.web.onnx`, 144 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.fp32.onnx`, `model.web.onnx`), más `tokenizer.json`, `tokenizer_config.json` y `config.json` con el mapa de etiquetas |

## Arquitectura y entrenamiento

El modelo parte de OpenMed-PII-SuperClinical-Small-44M-v1 (OpenMed Science, Apache-2.0), que a su vez se construye sobre microsoft/deberta-v3-small. PrivyMed reemplazó la cabeza de clasificación original por una nueva cabeza de 19 tipos de entidad y realizó un ajuste fino sobre un corpus **completamente sintético** de notas clínicas de estilo paquistaní e internacional. No se incluye ningún dato de entrenamiento en el repositorio, aunque se publican hashes y configuración de entrenamiento en `privymed_train_record.json`.

La exportación a ONNX en fp32 es paritaria con PyTorch en todos los spans en las 900 notas de desarrollo verificadas (experimentos E-022 y E-023). Una versión dinámica int8 habría sido insuficiente (1,08 % de caracteres perdidos en dev) y no se publica. La variante `model.web.onnx` usa pesos int8 almacenados con aritmética fp32 para la demo en navegador. El trabajo de entrenamiento y evaluación está documentado en el repositorio de código (experimentos E-016 a E-023 y `docs/MODEL_BAKEOFF.md`).

## Capacidades

- Clasificación de tokens (NER) para identificar 19 tipos de PII: PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS, HOSPITAL, AGE, GOV_ID, FINANCIAL, VEHICLE, WEB, DEVICE_ID, LOCATION, OCCUPATION, EMPLOYER y GROUP.
- Detección de identificadores en notas clínicas de estilo paquistaní e internacional (CNIC, GOV_ID, PHONE, etc.).
- Integración con un conjunto de reglas ("v2 rules") que mejoran el F1 estricto y reducen la fuga de caracteres identificadores.
- Ejecución con ONNX Runtime, sin dependencia de PyTorch, incluida la variante para navegador.
- Capacidad de ejecución en CPU y en entornos web (demo en Hugging Face Spaces).
- No soporta generación de texto, tool calling, agentes ni visión; es un modelo estrictamente de etiquetado de tokens.
- Capacidad multilingüe limitada al inglés; los nombres en urdu y roman-urdu se señalan explícitamente como un hueco conocido.

## Casos de uso

- Des-identificación de notas clínicas sintéticas para investigación: el modelo detecta 19 tipos de PII en documentos generados sintéticamente y permite producir corpus des-identificados con F1 estricto de 0,955 (modelo solo) o 0,976 (modelo + reglas) en el conjunto de evaluación sintético.
- Prototipado de pipelines de privacidad en entornos sanitarios: sirve como detector base en un sistema híbrido modelo + reglas antes de validar sobre datos reales.
- Demostración interactiva en navegador: la variante `model.web.onnx` permite probar la detección de PII localmente en el navegador mediante ONNX Runtime Web, sin enviar datos a servidores.
- Anonimización de notas para compartir datasets de benchmark: al operar sobre textos sintéticos, permite preparar conjuntos de evaluación con PII coherente sin comprometer datos reales.
- Extracción de entidades clínicas estructuradas: el etiquetado de PATIENT, DATE, STAFF, HOSPITAL y otros campos permite poblar bases de datos de estudio con metadatos de los documentos.
- Filtrado previo en pipelines de preprocesamiento de notas: se usa como primera barrera para marcar spans que trasladar a un componente de redacción o redacción manual.
- Auditoría de corpus sintéticos: verificando la prevalencia de tipos de PII (CNIC, GOV_ID, FINANCIAL, etc.) en el conjunto generado.

## Benchmarks y rendimiento

| Conjunto | Sistema | F1 estricto | Caracteres identificadores perdidos | Fuente |
|---|---|---:|---:|---|
| eval-v2, retenido, una ejecución (1.500 notas) | modelo + reglas v2 | 0,976 | 74 de 260.883 (tipos redactados por defecto) | E-020 |
| eval-v2, misma ejecución | modelo solo | 0,955 | 226 de 260.883 (tipos redactados por defecto) | E-020 |
| dev (900 notas) | modelo + reglas v2, incluyendo regla H posterior | 0,974 | 439 de 163.495 (todos los tipos) | E-023 |

- Peor tipo: GROUP (religión, secta, casta, etnia), F1 de 0,406 en eval-v2 con reglas v2; 0,928 en dev tras la regla H (solo dev).
- `model.web.onnx` con las mismas reglas, en navegador: F1 estricto de 0,974 y 468 de 163.495 caracteres perdidos en dev (0,29 %, frente al 0,27 % del fp32).
- eval-v2 contiene familias de plantillas y listas de palabras no usadas en entrenamiento ni en la escritura de reglas, pero proviene del mismo generador sintético y del mismo autor, y se ejecutó una única vez antes de añadir la regla H. Las cifras de dev se usaron durante el desarrollo y son optimistas.
- **No se ha probado sobre notas clínicas reales.**

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,7 GB en total, incluyendo fp32 y la variante web de 144 MB. Con 44M de parámetros, el frente fp32 debería rondar los 200 MB de pesos más activaciones; no se proporciona cifra oficial de VRAM.
- GPU recomendadas: no se publica una lista específica. Al ser un encoder de 44M, cabe en GPU consumer de gama media y baja (por ejemplo RTX 3090/4090 y tarjetas con 4–8 GB), y también en CPU.
- Cabe en consumer GPU: sí, es un modelo pequeño de 44M de parámetros.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada del repo), incluido ONNX Runtime Web para navegador. No se menciona compatibilidad oficial con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faceabdu11aahh/privymed-openmed-v2-onnx | 44M (base) | no disponible | F1 estricto 0,955 (modelo solo) / 0,976 (modelo + reglas) en eval-v2 sintético | Apache-2.0 | Hugging Face (ONNX) |
| OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 | 44M | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| microsoft/deberta-v3-small | ~44M | no disponible | no disponible en la información proporcionada | MIT (según modelo base) | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos de des-identificación clínica en la información proporcionada.

## Limitaciones y advertencias

- **No validado en datos reales:** el modelo no se ha probado sobre notas clínicas reales; no es una herramienta certificada de des-identificación ni se reclama cumplimiento normativo (HIPAA, GDPR, etc.). La des-identificación no equivale a anonimización.
- Solo inglés: el idioma soportado es `en`. Los nombres en escritura urdu y en roman-urdu son un hueco conocido.
- Tipo débil: GROUP (religión, secta, casta, etnia) alcanza F1 de 0,406 en eval-v2 con reglas v2; las cifras de dev (0,928) son optimistas al haberse usado para desarrollo.
- eval-v2 proviene del mismo generador sintético y del mismo autor que los datos de entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en datos externos.
- Riesgo de alucinación de entidades: como todo NER, puede clasificar mal spans ambiguos (por ejemplo, fechas que coinciden con números) y confundir tipos parecidos (LOCATION vs ADDRESS, HOSPITAL vs EMPLOYER). No se publican tasas de falsos positivos específicas.
- No se publica la versión dinámica int8 por ser insuficiente (1,08 % de caracteres perdidos en dev); si se necesita menor huella, la variante web (int8 almacenado + fp32 aritmético) es la opción documentada.
- Licencia Apache-2.0: uso comercial permitido, con obligación de mantenimiento de avisos (`NOTICE`) y atribución a OpenMed Science y a microsoft/deberta-v3-small.
- El repositorio no contiene los datos de entrenamiento; solo hashes y configuración.

## Enlaces

- Hugging Face: https://huggingface.co/faceabdu11aahh/privymed-openmed-v2-onnx
- Modelo base: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1
- Modelo base original: https://huggingface.co/microsoft/deberta-v3-small
- Demo en navegador: https://huggingface.co/spaces/faceabdu11aahh/privymed
- Repositorio de código y datos: https://github.com/abdu11ah11-code/privymedAI
- Documentación de experimentos (E-016 a E-023): `docs/EXPERIMENTS.md`
- Model bakeoff: `docs/MODEL_BAKEOFF.md`
- Definiciones de categorías v2: `docs/CATEGORIES_V2.md`
