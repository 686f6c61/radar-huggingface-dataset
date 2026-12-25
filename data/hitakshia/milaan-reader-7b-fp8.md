# hitakshiA/Milaan-Reader-7B-FP8

## Resumen

Milaan Reader 7B FP8 es una versión cuantizada a 8 bits de punto flotante del modelo Milaan Reader 7B, un modelo multimodal de tipo imagen-texto a texto especializado en la lectura de tablas manuscritas de números y documentos indios. Lo desarrolla el usuario hitakshiA y parte de un ajuste fino sobre el modelo BharatGen Patram 1.5 7B, orientado a tareas de OCR, reconocimiento de tablas y comprensión de documentos.

El modelo resuelve un problema concreto: extraer de forma fiable cifras manuscritas y estructuras tabulares en documentos reales, con soporte para inglés, hindi y maratí. La variante FP8 mantiene el rendimiento de la versión de 16 bits con una huella en disco de 9,0 GB (frente a 15,5 GB) y unos 8,5 GiB de memoria para los pesos, lo que la hace viable en tarjetas con capacidad de cómputo FP8 como las RTX 40 y 50, L4, H100 y posteriores.

Su relevancia actual radica en que permite desplegar un lector de documentos manuscritos en producción con latencias de 0,06 a 0,07 segundos por consulta corta y entre 13,7 y 73 segundos por página completa según el percentil, con licencia Apache 2.0 y soporte mediante vLLM con un parche incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto a texto basado en un transformer (no se detalla la arquitectura interna exacta; derivado de Patram 1.5 7B con código personalizado) |
| Parametros totales | 7.760.786.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el límite de generación usado en las pruebas es de 8.192 tokens) |
| Tipos de cuantizacion | FP8 (compressed-tensors); el autor ofrece además copias en 16 bits y W4A16 de 4 bits del mismo modelo |
| Idiomas soportados | en, hi, mr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo es una copia cuantizada mediante compressed-tensors del modelo base Milaan Reader 7B, que a su vez deriva de un ajuste fino sobre BharatGen Patram 1.5 7B. La arquitectura completa no se describe en detalle en la información disponible; se trata de un modelo multimodal de entrada imagen-texto y salida texto con soporte de código personalizado y pipeline de tipo image-text-to-text.

El proceso de cuantización a FP8 no altera el entrenamiento original: según el autor, la copia FP8 "da las mismas instrucciones y las mismas respuestas" que la versión completa de 16 bits. En el conjunto de prueba abierto de UoS Data Rescue, ambas versiones acertaron exactamente los mismos 537 números (93,4 %). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Lectura de números manuscritos sueltos y de celdas individuales de tablas, devolviendo la cifra tal como aparece escrita.
- Reconocimiento y reconstrucción de tablas manuscritas como fragmentos de tres a diez filas, con salida en HTML.
- Comprensión de documentos e informes manuscritos, incluidos documentos indios y libros de obra municipales.
- Soporte multilingüe para inglés, hindi y maratí.
- Conversación multimodal imagen-texto a texto con flujo conversacional.
- Integración con vLLM 0.30.0 mediante un parche proporcionado por BharatGen dentro del propio directorio del modelo.
- No se declaran de forma explícita capacidades de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de libros de obra y facturas municipales: el modelo extrae tablas de cifras manuscritas de páginas completas y devuelve filas y celdas en HTML. Es adecuado porque está entrenado para leer tablas reales con ruido y alcanza un 81,7 % de acierto por cifra en páginas completas del conjunto de Bengaluru.
- Extracción de celdas individuales en formularios: el modelo devuelve una única cifra tal como está escrita, con latencia media de 0,06 segundos por celda. Es útil para pipelines de validación campo a campo donde no interesa reprocesar toda la página.
- Conteo y verificación de equipos o materiales en partes de obra: procesando fragmentos de tablas de 3 a 10 filas el autor obtiene el 100 % de devolución estructurada como tabla en 260 pruebas. Encaja en tareas de inventario y control de suministros en campo.
- Digitalización de actas y registros escritos a mano en hindi y maratí: el modelo cubre los tres idiomas declarados y puede procesar consultas conversacionales sobre los números leídos, útil para administraciones con documentación multilingüe.
- Integración en un asistente OCR de documentos de cliente: el despliegue con vLLM expone una API compatible con /v1/chat/completions, lo que permite incorporar el modelo a flujos existentes que ya consuman Endpoints de tipo OpenAI.
- Despliegue en hardware con presupuesto moderado: con 9,0 GB en disco y 8,5 GiB de pesos, la variante FP8 puede instalarse en tarjetas RTX 40 y 50, L4 o H100 con 24 GB o más de VRAM para tareas por página; en la experiencia del autor con la copia de 4 bits, un archivo de 43 páginas tarda 47 minutos en una L4 con un coste de 0,76 dólares a 0,98 dólares por hora.

## Benchmarks y rendimiento

Datos declarados por el autor. Tabla comparativa entre las tres copias (16 bits, FP8 y 4 bits):

| Metrica | 16 bits | FP8 | 4 bits |
|---|---:|---:|---:|
| Test abierto, 575 números sueltos, número completo correcto | 93,4 % (91,1-95,1) | 93,4 % (91,1-95,1) | 93,4 % (91,1-95,1) |
| De ellos, 132 de dos colecciones excluidas | 94,7 % | 94,7 % | 94,7 % |
| 260 fragmentos de tabla devueltos como tabla | 260 | 260 | 260 |
| Páginas completas de facturas y libros de obra reales, 2.263 cifras | 81,1 % (79,4-82,6) | 81,7 % (80,0-83,2) | 80,4 % (78,7-82,0) |
| Segundos por página completa (mediana de 40) | 20,5 | 13,7 | 9,4 |
| 95 de 100 páginas completas terminadas en | 104 s | 73 s | 18 s |
| Segundos por pregunta corta | 0,09 | 0,07 | 0,06 |
| Segundos por celda | 0,08 | 0,06 | 0,06 |
| Tamaño en disco | 15,5 GB | 9,0 GB | 5,9 GB |
| Memoria para los pesos | 14,5 GiB | 8,5 GiB | 5,6 GiB |

El test abierto es UoS Data Rescue (41 páginas nunca vistas en entrenamiento, en Zenodo). En la prueba de producto con 40 archivos públicos del ayuntamiento de Bengaluru, la copia FP8 obtuvo un 73,1 % de acierto por cifra y 2 falsos positivos (frente a 73,5 % y 3 en la versión de 16 bits). Los rangos de confianza al 95 % se solapan en páginas completas, por lo que el autor no afirma que una copia lea mejor que otra en ese escenario. Las mediciones se hicieron en una NVIDIA RTX PRO 6000 con vLLM 0.30.0, una petición cada vez y sin otra carga en la GPU.

## Requisitos de hardware

- Memoria de pesos: 8,5 GiB para la variante FP8, más la memoria operativa que se configure en el servidor.
- GPU compatibles con cómputo FP8: NVIDIA Ada, Hopper y Blackwell, es decir RTX 40 y 50, L4, H100 y posteriores.
- En tarjetas de 24 GB, el autor recomienda la copia de 4 bits (W4A16) para el flujo completo con modelos auxiliares, ya que la variante FP8 no arranca junto a ellos por falta de espacio operativo. En la práctica, este modelo FP8 está indicado para tarjetas de 32 GB o más.
- No cabe en GPUs de consumo con menos de 24 GB ni en tarjetas sin cómputo FP8 con el nivel de rendimiento documentado.
- Despliegue: vLLM 0.30.0 con el parche de BharatGen incluido en vllm_patch/launch_vllm.sh; también se han publicado variantes GGUF-compatibles no disponibles en esta ficha.
- Rendimiento documentado: 0,06-0,07 s por consulta corta o celda, 13,7 s de mediana por página completa (1.740 tokens de salida típicos) y 73 s para el percentil 95. El límite de 8.192 tokens de salida provocó colas largas en dos páginas de la prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Rendimiento en lectura de cifras | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Milaan Reader 7B FP8 | 7,76 B | no disponible | OCR manuscrito y tablas, en/hi/mr | 93,4 % en números sueltos; 81,7 % en páginas completas | Apache 2.0 | Hugging Face |
| Milaan Reader 7B (16 bits) | 7,76 B | no disponible | Igual | 93,4 % en números sueltos; 81,1 % en páginas completas | Apache 2.0 | Hugging Face |
| Milaan Reader 7B W4A16 | 7,76 B | no disponible | Igual | 93,4 % en números sueltos; 80,4 % en páginas completas | Apache 2.0 | Hugging Face |
| Patram 1.5 7B (base) | 7 B aprox. | no disponible | Documentos indios | No disponible en esta ficha | No disponible | Hugging Face (bharatgenai) |

## Limitaciones y advertencias

- El acierto en páginas completas reales cae hasta el 81,1-81,7 %, y en el flujo de producto con archivos municipales al 73,1 %, con falsos positivos documentados; el modelo no es exacto en producción sin revisión humana.
- En las pruebas, la salida de dos páginas alcanzó el límite de 8.192 tokens, lo que indica riesgo de generaciones muy largas o de corte cuando el documento es denso.
- La variante FP8 requiere GPU con cómputo FP8 y 32 GB o más para el flujo completo; en GPUs de 24 GB el autor recomienda la copia de 4 bits.
- El autor señala que los rangos de confianza se solapan en páginas completas, por lo que no hay evidencia de que la copia FP8 supere a la de 16 bits en ese escenario.
- La información sobre sesgos, riesgos de alucinación por dominio y composición exacta del entrenamiento no está disponible; no hay advertencias específicas declaradas por el autor.
- Licencia Apache 2.0: permite uso comercial siempre que se cumplan las obligaciones del texto de licencia. No se documentan restricciones adicionales.
- Requiere cargar código personalizado (custom_code) en vLLM con parche; revisar el script de despliegue antes de ejecutarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Reader-7B-FP8
- Modelo base de 16 bits: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Copia de 4 bits (W4A16): https://huggingface.co/hitakshiA/Milaan-Reader-7B-W4A16
- Milaan Finder: https://huggingface.co/hitakshiA/Milaan-Finder
- Modelo original Patram 1.5 7B: https://huggingface.co/bharatgenai/Patram1.5-7B
- Demo: https://milanpatram.vercel.app/
- Conjunto de pruebas UoS Data Rescue: https://zenodo.org/records/15730546
