# Astera-Labs/astera-pii-redactor-eu-nano

## Resumen

Astera-Labs/astera-pii-redactor-eu-nano es un modelo de clasificación de tokens (token-classification) especializado en detección y redacción de información personal identificable (PII) y secretos en textos multilingües. Está desarrollado por Astera-Labs y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso (ungated). El modelo deriva de jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, y cuenta con 10.843.099 parámetros totales, lo que lo sitúa en la gama de modelos ultraligeros para inferencia en CPU y entornos edge.

Su relevancia radica en que ofrece una alternativa de código abierto y sin restricciones comerciales para tareas de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) que tradicionalmente requieren modelos propietarios o de mayor tamaño. Con un peso de aproximadamente 10,5 MB en formato INT8 ONNX, el modelo está diseñado para ejecutarse en navegadores (WASM), pipelines de CI/CD y pasarelas de alto rendimiento con latencias del orden de 3,5 a 4,1 ms en CPU estándar, sin dependencia de APIs externas. Soporta seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) y detecta 29 entidades PII distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (derivado de jhu-clsp/mmBERT-small) |
| Parametros totales | 10.843.099 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX), safetensors |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, concretamente en el checkpoint jhu-clsp/mmBERT-small, una arquitectura transformer encoder multilingüe optimizada para eficiencia computacional. Con 10,8 millones de parámetros y un vocabulario de 8.000 tokens, el modelo emplea una estructura de 4 capas, lo que supone un compromiso explícito entre capacidad y latencia. La cuantización a INT8 reduce el tamaño en disco a aproximadamente 10,5 MB, permitiendo inferencia en CPU sin GPU.

Los datos de entrenamiento provienen de varios conjuntos: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual, nekomimi-llc/egemma-pii-secrets-synthetic y google-research-datasets/mbpp (este último utilizado para negativos de código). El modelo se evaluó en el split de validación de ai4privacy/pii-masking-300k en modo zero-shot estricto, sin filas de ningún split de ai4privacy en el entrenamiento. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Detección de PII y secretos en 29 entidades: ACCOUNT_ID, AGE, BANK_ACCOUNT, COORDINATE, CREDIT_CARD, CREDIT_CARD_CVV, DATE, DATE_OF_BIRTH, DEVICE_ID, DRIVER_LICENSE, EMAIL, IP_ADDRESS, LICENSE_NUMBER, LOCATION, MAC_ADDRESS, MEDICAL_ID, NATIONAL_ID, ORGANIZATION, entre otras.
- Clasificación de tokens (token-classification) para NER y enmascaramiento.
- Pseudonimización con mapa de restauración (restore_map) para recuperar los valores originales.
- Soporte multilingüe en 6 idiomas europeos (en, de, fr, es, it, nl).
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime.
- Ejecución en navegador (WASM) y entornos edge.
- Baja tasa de falsos positivos en código fuente Python (0% en MBPP test).
- No dispone de tool calling, generación de texto ni capacidades de razonamiento generativo; es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo puede procesar flujos de logs en tiempo real (latencia de 3,5 ms en CPU) para enmascarar correos, IPs, nombres y tarjetas antes de almacenarlos, cumpliendo con RGPD sin enviar datos a servicios externos.
- Pseudonimización en pasarelas de datos: integrado en un gateway de API, permite transformar payloads con PII en texto pseudonimizado y mantener un mapa de restauración para usos autorizados, manteniendo la latencia por debajo de 4 ms.
- Cumplimiento en pipelines de CI/CD: al ejecutarse en entornos sin GPU, puede incorporarse como paso de pre-commit o de análisis para detectar secretos y PII en código y configuraciones antes de hacer push.
- Procesamiento en navegador (WASM): al ser un modelo de 10,5 MB en ONNX, puede desplegarse en el cliente para redactar formularios o textos antes de enviarlos al servidor, reduciendo la exposición de datos personales.
- Enmascaramiento en documentos financieros multilingües: con soporte para seis idiomas y entidades como BANK_ACCOUNT, CREDIT_CARD y CREDIT_CARD_CVV, es adecuado para preprocesar extractos o comunicaciones financieras en cumplimiento de PCI-DSS.
- Detección de secretos en repositorios de código: el 0% de falsos positivos en MBPP test lo hace viable para escanear código Python en busca de credenciales o identificadores sensibles sin generar ruido excesivo.
- Anonimización previa a entrenamiento de modelos: puede usarse como filtro para eliminar PII de datasets antes de alimentar modelos de lenguaje, reduciendo riesgos legales en la fase de datos.

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index son los siguientes (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| ai4privacy/pii-masking-300k (validation, zero-shot, 29 entidades) | Zero-Shot PII F2 (%) | 65,8 |
| ai4privacy/pii-masking-300k (validation, zero-shot, 29 entidades) | Zero-Shot Typed Span F1 (%) | 61,36 |
| MBPP test split (250 funciones Python) | Code False-Positive Rate (%) | 0,0 |

La model card incluye además una comparativa con iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND): el nano obtiene 65,8% de F2 frente a 64,7%, 0,00% de FPR en código frente a 3,20%, 35/37 en sondas empresariales multilingües frente a 25/37, y 93,5% de recall en la categoría crítica en seis idiomas en modo ciego. Estos datos adicionales no aparecen en el model-index oficial y proceden de la model card.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo en INT8 ONNX ocupa aproximadamente 10,5 MB en memoria.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Puede ejecutarse en cualquier GPU, pero no se aprovecha.
- Cabe en cualquier consumer GPU y en CPU de gama baja, así como en navegadores mediante WASM.
- Opciones de despliegue: ONNX Runtime (zero-PyTorch), paquete solstrel-pii, y transformadores nativos para las variantes small y pro de la familia. Para pipeline estándar de transformers se recomienda usar las variantes small o pro.
- Latencia estimada: 3,5 ms en CPU estándar para L=64 según la model card; 4,1 ms en documentos de negativos duros (579 documentos).
- Throughput: no disponible de forma explícita, pero la latencia sub-4 ms sugiere capacidad de procesar cientos de solicitudes por segundo por núcleo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamaño en disco | F2 zero-shot (ai4privacy) | FPR en codigo |
|---|---|---|---|---|---|---|
| Astera-Labs/astera-pii-redactor-eu-nano | 10,8M | no disponible | Apache-2.0 | ~10,5 MB (INT8 ONNX) | 65,8% | 0,00% |
| iiiorg/piiranha-v1 | no disponible | no disponible | CC-BY-NC-ND | ~1.120 MB | 64,7% | 3,20% |
| Solstrel-Labs/solstrel-pii-redactor-eu-small | 35,6M | no disponible | no disponible | ~34,4 MB (INT8 ONNX) | no disponible | no disponible |
| Solstrel-Labs/solstrel-pii-redactor-eu-pro | 85,4M | no disponible | no disponible | ~82,0 MB (INT8 ONNX) | no disponible | no disponible |

Nota: la model card menciona que el modelo pertenece a una familia con variantes small y pro, pero no se proporcionan benchmarks para esas variantes en la información disponible. La comparativa con piiranha-v1 proviene de la model card del autor y no está verificada de forma independiente.

## Limitaciones y advertencias

- Capacidad reducida por arquitectura de 4 capas: el modelo queda por detrás de las variantes small y pro en prosa ruidosa fuera de distribución y en tipado ambiguo de entidades. Para documentos complejos donde la recall importa más que la latencia sub-4 ms, se recomienda usar small o pro.
- Ámbito lingüístico limitado: entrenado y evaluado explícitamente en 6 idiomas europeos (en, de, fr, es, it, nl). No hay garantía de rendimiento fuera de ese conjunto.
- Pseudonimización no equivale a anonimización: según las directrices EDPB 01/2025, si la salida se acompaña de un restore_map, el texto transformado sigue siendo dato personal pseudonimizado bajo el RGPD, no anonimización legal.
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto, pero puede producir falsos positivos o negativos en la clasificación de entidades, especialmente en dominios no representados en el entrenamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento con datasets sintéticos y de dominio financiero puede introducir sesgos de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones, a diferencia de alternativas como piiranha-v1 (CC-BY-NC-ND), que prohíbe uso comercial y obras derivadas.
- No soporta pipeline nativo de transformers token-classification; para ello deben usarse las variantes small o pro de la familia.
- Los benchmarks declarados no están verificados de forma independiente (verified: false en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- GitHub del proyecto: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y fine-tuning: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset de código: https://huggingface.co/datasets/google-research-datasets/mbpp
