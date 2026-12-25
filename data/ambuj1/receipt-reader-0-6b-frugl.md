# ambuj1/receipt-reader-0.6b-frugl

## Resumen

receipt-reader-0.6b-frugl es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-0.6B desarrollado por el usuario ambuj1, especializado en la extraccion estructurada de informacion a partir del texto de tickets y recibos. El modelo recibe el texto plano procedente de un escaner o de un sistema OCR y devuelve una linea por articulo con la cantidad, el nombre y el precio, ademas de una ultima linea con el importe total. Su objetivo es resolver un problema acotado y repetitivo —la digitalizacion de gastos— de forma completamente local y sin coste por llamada.

La relevancia del modelo radica en su relacion rendimiento/tamano: con aproximadamente 596 millones de parametros y un unico archivo de 1,2 GB en formato GGUF f16, alcanza un 82 % de acierto completo en 187 recibos no vistos, a la par de modelos MoE de 35.000 millones de parametros y muy por encima del modelo base Qwen3-0.6B sin ajustar (1 %). El ajuste se realizo con LoRA de rango 16 sobre el conjunto de datos CORD v2 (recibos de comercios y restaurantes de Indonesia) durante 1.500 pasos en una sola GPU T4.

La arquitectura subyacente es la de Qwen3-0.6B (transformer denso), con contexto no especificado en la informacion disponible. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a un unico dominio: extraccion de gastos e informacion de documentos, con soporte conversacional mediante chat template y despliegue sencillo en local a traves de Ollama, frugl o la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye un GGUF f16 de 1,2 GB; otros formatos no indicados) |
| Idiomas soportados | Ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3-0.6B, un transformer denso de aproximadamente 596 millones de parametros, y se ajusta mediante LoRA de rango 16 sobre 600 recibos del conjunto CORD v2 (`naver-clova-ix/cord-v2`, Clova AI, licencia CC BY 4.0). El entrenamiento completo consta de 1.500 pasos ejecutados en 47 minutos sobre una sola GPU T4 con la herramienta frugl 0.5.7; la actualizacion LoRA se fusiona (merge) en los pesos finales, por lo que el modelo distribuido no requiere adaptadores adicionales.

El pipeline es offline en dos etapas: primero un escaner u OCR extrae el texto del recibo, y despues el modelo transforma ese texto en una lista estructurada (`cantidad | nombre | precio` por articulo y una linea final `total | importe`). El ajuste se realizo con prompts de sistema que definen el formato de salida, y el autor recomienda usar temperatura 0 para inferencia determinista. Se eliminaron del conjunto de entrenamiento copias cercanas a los recibos de prueba para evitar fugas de datos, aunque se advierte que una misma tienda puede aparecer tanto en entrenamiento como en prueba. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de informacion estructurada a partir de texto de recibos: devuelve una linea por articulo con cantidad, nombre y precio, y una linea final con el total.
- Suma correcta de importes con formatos locales (separadores de miles como `56,000` convertidos a `56000`).
- Gestion de elementos adicionales del recibo: ignora modificadores y opciones impresas bajo un articulo (por ejemplo, "Less Sugar").
- Interpretacion de subtotales, impuestos, pagos en efectivo y cambios para obtener el total correcto.
- Relleno de cantidad por defecto (1) cuando el recibo no indica unidades.
- Interfaz conversacional compatible con API estilo OpenAI (`/v1/chat/completions`) y con `pipeline` de transformers.
- Soporte para tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (el modelo trabaja solo con texto).
- Idiomas: ingles e indonesio.
- Inferencia determinista: soporta `temperature: 0` y `do_sample=False` para resultados reproducibles.

## Casos de uso

- Digitalizacion local de gastos: el modelo recibe el texto de un recibo obtenido con un escaner u OCR y devuelve articulos y total en formato delimitado por barras, listo para insertarse en una hoja de calculo o base de datos. Al ejecutarse en local, los datos fiscales no salen del equipo.
- Automatizacion de notas de gastos para PYMES: integrado via frugl o Ollama, procesa en lotes los recibos de un dia o un mes y prepara registros contables sin coste por llamada (el autor estima unos 9.000 USD por millon de recibos con Claude Opus a precio de lista).
- Verificacion de totales en caja: la salida incluye una linea `total | importe` que puede contrastarse con el total registrado en el sistema de facturacion para detectar discrepancias (183 de 187 totales correctos en la prueba).
- Extraccion de articulos para analisis de consumo: la descomposicion en `cantidad | nombre | precio` permite clasificar productos y analizar patrones de compra sin exponer datos a un servicio externo.
- Asistente de gastos en aplicaciones de finanzas personales: el modelo puede gestionar la conversion de texto de tickets a estructuras en tiempo real en un portatil o movil con aceleracion basica; el autor documenta aproximadamente 1 segundo por recibo en un MacBook Air.
- Adaptacion a otros dominios documentales: el mismo proceso de entrenamiento (LoRA sobre Qwen3-0.6B con frugl) puede reproducirse con facturas u ordenes volcando los textos y los campos deseados en un CSV, lo que permite reutilizar la receta para documentos propios.
- Despliegue en entornos con privacidad estricta: al distribuirse con licencia Apache 2.0 y pesos GGUF, puede integrarse en infraestructura on-premise con Ollama sin depender de API externas.

## Benchmarks y rendimiento

Prueba sobre 187 recibos de las particiones de validacion y test de CORD v2 no vistos durante el entrenamiento, evaluados una vez a temperatura 0. Un recibo se considera correcto solo si todos los articulos, cantidades, nombres y el total son exactos y no se anade nada:

| Modelo | Acierto completo (187 recibos) |
|---|---|
| Claude Opus 5.5 | 169 (90 %) |
| Este modelo (0,6B) | 154 (82 %) |
| Qwen3.6-35B-A3B con thinking activado (35B) | 154 (82 %) |
| Qwen3-0.6B base con 7 ejemplos y consejos | 87 (47 %) |
| Qwen3-0.6B base sin ajuste | 2 (1 %) |

Datos adicionales de la prueba: 183 de 187 totales correctos para este modelo. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en f16 (peso del archivo GGUF) mas el overhead de ejecucion; en cuantizaciones de menor precision (no publicadas) cabria en menos de 1 GB.
- GPU recomendadas: GPU consumer con 4-8 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) o incluso CPU con BLAS; el autor documento ejecucion en un MacBook Air con aproximadamente 1 segundo por recibo.
- Cabe en GPU consumer: si, con margen amplio; incluso en integradas modernas con memoria unificada.
- Opciones de despliegue: Ollama (Modelfile incluido en el repositorio), frugl (servidor compatible con la API de OpenAI en macOS y Linux; en Linux requiere `libopenblas-dev` y multiplica por siete la velocidad de respuesta), `transformers` con `pipeline`, y Text Generation Inference (TGI) por compatibilidad de endpoints e `text-generation-inference` en las etiquetas.
- Latencia estimada: aproximadamente 1 segundo por recibo en un MacBook Air; en Linux con OpenBLAS el autor indica respuestas unas siete veces mas rapidas.
- Entrenamiento reproducible: LoRA rango 16, 1.500 pasos en 47 minutos en una sola GPU T4, o en una GPU gratuita de Colab.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto completo en la prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| receipt-reader-0.6b-frugl | 596M | No disponible | 154/187 (82 %) | Apache 2.0 | Hugging Face, Ollama, frugl |
| Claude Opus 5.5 | No disponible | No disponible | 169/187 (90 %) | Propietaria | API de pago |
| Qwen3.6-35B-A3B (thinking) | 35B (MoE, activos no disponibles) | No disponible | 154/187 (82 %) | No disponible | No disponible |
| Qwen3-0.6B base | 596M | No disponible | 2/187 (1 %) | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicados en la model card: el modelo iguala en acierto a un MoE de 35.000 millones de parametros (con modo thinking) y se queda a 8 puntos porcentuales de un modelo propietario de frontera, con un coste por llamada nulo y ejecucion local.

## Limitaciones y advertencias

- Alcance de dominio estricto: esta entrenado sobre recibos de comercios y restaurantes de Indonesia del conjunto CORD v2; no se ha validado en otros paises, monedas, formatos de recibo o idiomas distintos del ingles e indonesio.
- Los textos de la prueba provienen del dataset y no de fotografias reales; es obligatorio usar un escaner u OCR previo y, segun el autor, probar con recibos propios antes de confiar en el modelo en produccion.
- Riesgo de alucinacion: puede omitir articulos, inventar lineas o sumar mal el total; el acierto completo reportado es del 82 %, de modo que aproximadamente uno de cada cinco recibos tendra algun error en la prueba.
- Posible solapamiento de tiendas entre entrenamiento y prueba: aunque se eliminaron copias cercanas de los recibos de test, una misma tienda puede aparecer en ambos conjuntos, lo que puede inflar ligeramente la cifra de acierto.
- Sensibilidad al formato: depende del prompt de sistema que define el formato `cantidad | nombre | precio` y `total | importe`; el autor recomienda temperatura 0 y no se documenta comportamiento fuera de ese esquema.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el conjunto de datos CORD v2 esta bajo CC BY 4.0, por lo que conviene verificar las obligaciones de atribucion si se redistribuyen derivados.
- Modelo muy pequeno (596M): su capacidad general de lenguaje y de razonamiento fuera de la tarea de extraccion es limitada y no debe emplearse como asistente general.
- No hay informacion disponible sobre sesgos sistematicos, longitud de contexto maxima ni cuantizaciones oficiales distintas de f16.
- Fecha del modelo: creado el 25 de diciembre de 2026; el ecosistema referenciado (Claude Opus 5.5, Qwen3.6-35B-A3B) corresponde a los datos de la model card y no ha sido contrastado externamente en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/receipt-reader-0.6b-frugl
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de frugl: https://github.com/ambujone/frugl
- Ejemplos de entrenamiento con frugl: https://github.com/ambujone/frugl/tree/main/examples/jobs
- Notebook de Colab con el entrenamiento: https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/receipt.ipynb
- Resultados completos de los 187 recibos: https://ambujone.github.io/frugl/receipts.html
- Descarga de Ollama: https://ollama.com/download
- Dataset CORD v2: https://github.com/clovaai/cord
- Licencia del dataset CORD (CC BY 4.0): https://github.com/clovaai/cord/blob/master/LICENSE-CC-BY
