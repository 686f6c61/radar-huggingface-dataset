# GSMS-B/indian-pii-detection-32m

## Resumen

Indian PII Detection 32M es un modelo de deteccion de informacion personal identificable (PII) y redaccion para texto en ingles con contexto indio, desarrollado por GSMS-B. Se deriva del encoder jhu-clsp/ettin-encoder-32m y se publica como checkpoint de token classification con 47 etiquetas BIO que cubren 23 clases de entidades, entre ellas AADHAAR, PAN, UPI, IFSC, GSTIN, telefono, correo electronico, nombre, direccion y datos de tarjeta.

El modelo nace de un proyecto de extension de navegador con agente de privacidad hibrida: un filtro local ("Shield") que enmascara PII antes de enviar texto del DOM a un LLM en la nube y restaura los valores originales mediante un almacen reversible. Con 32 millones de parametros y un artefacto ONNX FP16 de 61,48 MiB, esta disenado para ejecutarse en CPU, GPU de consumo o WebGPU dentro del navegador.

Su relevancia actual reside en la combinacion de tamano minimo, licencia Apache 2.0 y transparencia total: el autor publica los registros de entrenamiento sin editar y benchmarks comparativos con 13 modelos en FP32, incluyendo los escenarios donde el modelo rinde mal. Ocupa el primer puesto (94,79% de F1 por solapamiento) en el split Maskara real-world, pero cae al ultimo en escrituras indicas nativas y en texto code-mixed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, derivado de jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.049.071 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 y ONNX FP16 |
| Idiomas soportados | Ingles (contexto indio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Tarea | Token classification (47 etiquetas BIO, 23 clases) |
| Datasets de entrenamiento | somukandula/maskara-indian-pii-200k, CobuildX-AI/IndicPIIDetX |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder basado en ModernBERT de 32 millones de parametros, heredado de jhu-clsp/ettin-encoder-32m y adaptado a token classification con 47 etiquetas BIO (O, B-* e I-*). Las 23 clases que predice la red neuronal son AADHAAR, ADDRESS, BANK_ACCOUNT, CARD, CARD_EXPIRY, CVV, DEVICE_ID, DL, DOB, EMAIL, GSTIN, IFSC, IPV4, NAME, PAN, PASSPORT, PASSWORD, PHONE, SECRET, SSN, UPI, VEHICLE y VOTER_ID. Otras 13 clases del esquema del proyecto original (AADHAAR_VID, APAAR, OTP, TOKEN, TAN, ABHA, UAN, PRAN, ESIC, CKYC, UDYAM, CUSTOM y FIELD_VALUE) se delegan a reglas deterministas de expresiones regulares.

El entrenamiento combina los splits indicados con pseudo-etiquetado generado por el modelo kavach-v1 (unintellect/kavach-v1), una tecnica de destilacion que permite entrenar un modelo pequeno a partir de las predicciones de uno mayor. El autor declara explicitamente que el modelo se entreno sobre el split de entrenamiento de Maskara, por lo que los resultados en ese split son de validacion en distribucion. El repositorio incluye un script auxiliar redact.py que resuelve solapamientos de spans (GSTIN prevalece sobre PAN interno, EMAIL sobre UPI, PHONE de 10 digitos sobre subpalabras truncadas), recorta puntuacion al inicio y al final, aplica redaccion con desplazamientos inversos y ofrece restauracion mediante un almacen reversible, ademas de una guarda opcional de expresiones regulares.

## Capacidades

- Deteccion de entidades PII en texto ingles con contexto indio: nombres, correos, telefonos, direcciones, PAN, UPI, IFSC, GSTIN, AADHAAR, numeros de tarjeta, CVV, fechas de nacimiento, IP, SSN, contrasenas y secretos.
- Extraccion de spans exactos con etiquetado BIO, orientada a plantillas KYC y formularios.
- Redaccion reversible: el script incluido permite enmascarar y restaurar valores originales.
- Integracion con guardas deterministas de expresiones regulares para identificadores estructurados.
- Ejecucion local en entornos con recursos limitados (CPU, GPU de consumo y WebGPU mediante ONNX).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es exclusivamente un clasificador de tokens.

## Casos de uso

- Redaccion de DOM en navegador antes de enviar contexto a un LLM en la nube: el modelo actua como filtro local que enmascara PII del texto de la pagina y restaura los valores en el cliente, con un umbral recomendado de 0,80 a 0,90.
- Formularios KYC en ingles indio: deteccion de nombre, PAN, AADHAAR, telefono, correo y direccion en plantillas estructuradas, donde el modelo obtiene el mejor F1 exacto en los splits de Maskara.
- Enmascarado de registros de soporte al cliente: casos con correos y telefonos indios en ingles que deben anonimizarse antes de almacenarse o analizarse.
- Preprocesado de conjuntos de datos para cumplimiento de privacidad: filtrado de PII en corpus en ingles con entidades indias antes de entrenar otros modelos.
- Complemento de pipelines de scraping con deteccion de tarjetas, CVV, UPI y contas bancarias, siempre acompanado de las reglas de expresiones regulares para identificadores estructurados.
- Ejecucion en dispositivos sin GPU: inferencia en CPU con ONNX FP16 (61,48 MiB) dentro de extensiones de navegador o servicios locales.

## Benchmarks y rendimiento

El autor publica comparativas de 13 modelos en FP32. Los datos disponibles corresponden a los splits de Maskara y a IndicPIIDetX (pii_free).

| Metrica | Resultado | Posicion |
|---|---|---|
| Maskara real-world, F1 por solapamiento | 94,79% | 1/13 |
| Maskara real-world, F1 exacto | 84,33% | 1/13 |
| Maskara (segundo split), F1 exacto | 81,07% | 1/13 |
| Escrituras indicas nativas, F1 por solapamiento | 15,59% | 13/13 |
| Texto code-mixed, F1 por solapamiento | 22,71% | 12/13 |
| IndicPIIDetX_en, VOTER_ID / DL / PASSPORT | 0% | No disponible |
| IndicPIIDetX_en, IFSC / GSTIN | Menos del 4% | No disponible |
| Tasa de falsos positivos en pii_free (1191 documentos) | 33,8% | 1/13 |
| Falsos positivos en paginas public_content limpias (confianza 0,80) | 83,3% | No disponible |

## Requisitos de hardware

- Inferencia en CPU: viable con ONNX FP16 de 61,48 MiB y 32 millones de parametros; el modelo esta pensado para ejecutarse localmente en entornos de recursos limitados.
- GPU de consumo: cabe holgadamente en cualquier GPU con 1 GB o mas de VRAM; no se especifican modelos concretos en la informacion disponible.
- Despliegue: se ofrecen pesos safetensors y ONNX; el modelo esta orientado a inferencia en navegador mediante ONNX/WebGPU y a ejecucion local en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Frameworks de servidor (vLLM, TGI, Ollama, llama.cpp): no se mencionan en la informacion disponible; al ser un encoder de 32 millones de parametros, la inferencia con ONNX Runtime o Transformers es la via documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Notas |
|---|---|---|---|---|---|
| Indian PII Detection 32M | 32,0 M | No disponible | 94,79% F1 solapamiento en Maskara real-world; 15,59% en escrituras indicas | Apache 2.0 | Entrenado con pseudo-etiquetado de kavach-v1; optimizado para ingles indio y navegador |
| kavach-v1 (unintellect) | No disponible | No disponible | Usado como profesor; recomendado para escrituras indicas nativas | No disponible | Modelo mayor empleado para generar etiquetas |
| cbx-indic-* (CobuildX-AI) | No disponible | No disponible | Recomendado para escrituras indicas nativas | No disponible | Alternativa sugerida por el autor para textos indicos |

## Limitaciones y advertencias

- Rendimiento muy bajo en escrituras indicas nativas (15,59% de F1 por solapamiento, ultimo de 13 modelos) y en texto code-mixed (22,71%, puesto 12 de 13).
- No detecta de forma fiable identificadores estructurados raros sin expresiones regulares: 0% en VOTER_ID, DL y PASSPORT, y menos del 4% en IFSC y GSTIN sobre IndicPIIDetX_en.
- Elevada tasa de falsos positivos: 33,8% en documentos pii_free y 83,3% en paginas public_content limpias con umbral de 0,80, lo que lo hace inadecuado para scraping web sin revision.
- Los resultados en Maskara son de validacion en distribucion porque el modelo se entreno con ese split.
- Solo soporta ingles; no cubre las 13 clases delegadas a reglas (OTP, TOKEN, TAN, ABHA, UAN, PRAN, ESIC, CKYC, UDYAM, AADHAAR_VID, APAAR, CUSTOM, FIELD_VALUE).
- Riesgo de fuga de PII si se usa sin las guardas de expresiones regulares ni el umbral recomendado de 0,80 a 0,90.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GSMS-B/indian-pii-detection-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo profesor (pseudo-etiquetado): https://huggingface.co/unintellect/kavach-v1
- Dataset Maskara: https://huggingface.co/datasets/somukandula/maskara-indian-pii-200k
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Script de redaccion: redact.py incluido en el repositorio del modelo
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
