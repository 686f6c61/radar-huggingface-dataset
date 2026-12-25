# Fazmin/unseen-pii

## Resumen

Unseen PII es un modelo de clasificación de tokens (etiquetado de entidades) desarrollado por Fazmin, especializado en detectar datos personales y secretos en texto libre en 31 idiomas. Está construido como un ajuste fino de `jhu-clsp/mmBERT-small`, un encoder moderno de arquitectura ModernBERT con 140,66 millones de parámetros, y resuelve el problema de la redacción previa de información sensible: marca cada fragmento de texto que pertenece a una de 24 categorías de datos personales, desde nombres y direcciones hasta contraseñas, claves API y números de tarjeta.

La relevancia práctica del modelo radica en su eficiencia: en formato ONNX de 8 bits ocupa unos 142 MB (más 34 MB de tokenizador), procesa un documento típico en aproximadamente 25 ms en CPU y no requiere GPU ni servicio en la nube. Es el componente de detección del proyecto Unseen, una herramienta de escritorio para ocultar y restaurar datos personales localmente; aunque Unseen aún no es público, el modelo funciona de forma autónoma con `transformers`. Su licencia MIT facilita la integración en productos comerciales.

La ventana de contexto está limitada a 512 tokens por fragmento, por lo que los textos largos deben dividirse en ventanas solapadas, tal y como hace Unseen internamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parámetros totales | 140.660.401 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento |
| Tipos de cuantización | ONNX int8 (embarcado en el repo); safetensors en precisión nativa |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sr, sv, tr, uk, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`model_int8.onnx`), configuración TOML (`model.toml`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `jhu-clsp/mmBERT-small` con cabeza de clasificación de tokens para 24 tipos de entidad. La arquitectura ModernBERT emplea atención con ventana deslizante y atención global intercalada, además de embeddings rotatorios, lo que reduce el coste cuadrático frente a transformers clásicos y permite inferir en CPU con latencias bajas. El modelo se entrenó primero sobre 301.257 documentos etiquetados y después recibió rondas adicionales con inglés cotidiano etiquetado a mano (MASC), código plano y 12.056 documentos generados por otros modelos de IA con datos personales inventados. La versión publicada promedia cuatro rondas de ese entrenamiento extra.

Las fuentes de datos declaradas incluyen `nvidia/Nemotron-PII` (60.000 documentos, CC BY 4.0), `Wismut/nym-pii-multilingual-data` (60.000, MIT), `ai4privacy/pii-masking-openpii-1m` (58.571, CC BY 4.0), `josh-hud/code-pii` (27.917, licencia permisiva por fichero), `DataikuNLP/kiji-pii-training-data` (24.000, Apache 2.0), un corpus chino-japonés-coreano-inglés de CheezOne (20.000, Apache 2.0), `nvidia/Nemotron-PII-Japan` (14.000, CC BY 4.0), `KBLab/sucx3_ner` (13.156, CC BY 4.0) y `elenanereiss/german-ler`, entre otros. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de etiquetado.

Como innovación destacable, el paquete ONNX int8 permite ejecutar el modelo en el procesador de un portátil con un coste de memoria inferior a 200 MB, y el fichero `model.toml` define etiquetas, categorías, umbrales y sumas de comprobación para la integración con Unseen.

## Capacidades

- Detección de entidades personales en 24 categorías: nombres, nombres de usuario y fechas de nacimiento; correos, teléfonos y direcciones postales; lugares, organizaciones y fechas; tarjetas de pago, IBAN y cuentas bancarias; documentos nacionales, pasaportes, permisos, identificadores médicos y de vehículos; URLs, direcciones IP y direcciones MAC; contraseñas, claves API y PIN.
- Etiquetado a nivel de token con `pipeline("token-classification")` y estrategia de agregación `simple`; soporta también agregación por piezas que deben unirse si corresponde al mismo tipo de entidad.
- Detección de secretos en código fuente, con entrenamiento específico sobre código y manuales de Python.
- Funcionamiento multilingüe sobre 31 idiomas, con entrenamiento específico en japonés, chino y coreano.
- Inferencia en CPU mediante ONNX Runtime con entradas `input_ids` y `attention_mask` y salida de puntuaciones por pieza de palabra y etiqueta.
- No dispone de tool calling, modo agente ni capacidades generativas: es un modelo exclusivamente discriminativo de etiquetado.

## Casos de uso

- Redacción previa al envío de documentos a un LLM en la nube: el modelo se ejecuta en local sobre cada fragmento de 512 tokens antes de construir el prompt, sustituyendo nombres, correos y claves por marcadores, de modo que el proveedor externo nunca recibe datos personales.
- Cumplimiento del RGPD en registros y ficheros corporativos: se aplica a lotes de correos, tickets y actas para identificar y anonimizar datos personales antes de almacenarlos en sistemas analíticos o de entrenamiento.
- Enmascarado de datos en logs de aplicaciones: su entrenamiento sobre `Project-Bastion/log-pii-synthetic` y código permite detectar claves API, contraseñas e IPs en líneas de log antes de enviarlas a una plataforma de observabilidad.
- Atención al cliente: al procesar transcripciones y correos entrantes, el modelo marca nombres, teléfonos y tarjetas para su redacción antes de que el historial se use como contexto o se archive.
- Anonimización de corpus para investigación: permite preparar conjuntos de datos de texto de dominio público (como Wikigold) para partes interesadas externas, eliminando identificadores nacionales, direcciones y fechas de nacimiento.
- Herramientas de escritorio y extensiones: al ocupar menos de 200 MB en int8 y responder en unos 25 ms por documento, es viable integrarlo en editores, clientes de correo o navajas suizas de privacidad locales sin GPU.
- Detección de secretos en repositorios y pipelines CI: un paso de pre-commit puede recorrer los ficheros cambiados, dividirlos en fragmentos de 512 tokens y bloquear commits que contengan claves API o credenciales detectadas.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Unseen (que combina este modelo con reglas y comprobaciones adicionales) frente a otras herramientas. Las puntuaciones son F2 (de 0 a 1) sobre el modelo en 8 bits, con nombres de empresa reportados a menor certeza. Los documentos de Gretel nunca se habían evaluado; los otros siete conjuntos se puntuaron una sola vez.

| Test | Unseen con este modelo | Mejor otra herramienta | Herramienta | ¿Entrenado con la partición de entrenamiento? |
|---|---:|---:|---|---|
| SPY, proporción encontrada | 0,985 | 0,959 | nym con patrones de Unseen | No |
| UNER, texto web real | 0,906 | 0,788 | NVIDIA | No |
| Wikigold, Wikipedia | 0,955 | 0,896 | nym con patrones de Unseen | No |
| Gretel, documentos de negocio | 0,767 | 0,762 | NVIDIA | No |
| Nemotron | 0,981 | 0,955 | NVIDIA | Sí |
| Casos judiciales | 0,962 | 0,831 | nym con patrones de Unseen | Sí |
| OpenPII, inglés | 0,996 | 0,956 | NVIDIA | Sí |
| OpenPII, multilingüe | 0,998 | 0,953 | nym con patrones de Unseen | Sí |

Advertencias sobre estas cifras realizadas por el propio autor: se han medido con las comprobaciones exactas de Unseen (el modelo aislado podría puntuar distinto), las evaluaciones las ejecutó el propio autor y nadie externo las ha reproducido, y en Gretel la diferencia con NVIDIA entra dentro del margen de azar (aunque separando nombres y apellidos la ventaja es 0,768 frente a 0,755). En cuanto a falsos positivos, el modelo generó 2 en 337.000 caracteres de manuales y código de Python con apenas datos personales; las comprobaciones de Unseen añadieron 3 más.

## Requisitos de hardware

- Inferencia en CPU: con `model_int8.onnx` (142 MB) más el tokenizador (34 MB), cabe en cualquier portátil actual; el autor reporta unos 25 ms por documento típico.
- VRAM en GPU: en safetensors con precisión nativa, los 140 millones de parámetros equivalen a unos 560 MB en FP32 o unos 280 MB en FP16/BF16; en int8, menos de 150 MB.
- GPU recomendadas: no se requieren; cualquier GPU consumer (RTX 3060, RTX 4090) aceleraría la inferencia, pero el caso de uso diseñado es CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con más de 1 GB de VRAM en FP16 o int8; también cabe en aceleradores integrados y microcontroladores con soporte ONNX.
- Opciones de despliegue: `transformers` (safetensors), ONNX Runtime (embarcado), y las herramientas de Hugging Face compatibles con `token-classification` (serverless endpoints compatibles).
- Latencia y throughput estimados: aproximadamente 25 ms por documento en la CPU de un ordenador de usuario dentro de Unseen; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Resultado en Gretel (F2) | Disponibilidad |
|---|---|---|---|---|---|---|
| `Fazmin/unseen-pii` | 140,7 M | 512 tokens por fragmento | 31 | MIT | 0,767 | Hugging Face |
| `nvidia/gliner-PII` | no disponible | no disponible | no disponible | no disponible | 0,762 | Hugging Face |
| `Wismut/nym-pii-multilingual-small` | no disponible | no disponible | multilingüe | MIT | no disponible (es la referencia "nym" en la tabla de benchmarks) | Hugging Face |

`nvidia/gliner-PII` es un modelo de etiquetado zero-shot basado en GLiNER; en los resultados del autor se ejecutó sin las comprobaciones de Unseen, y al añadírselas empata con Unseen en Nemotron y Gretel. `Wismut/nym-pii-multilingual-small` se distingue por el uso de patrones adicionales propios de Unseen en las evaluaciones. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de los benchmarks se midieron con las reglas y comprobaciones de Unseen, no con el modelo aislado, y no han sido replicadas de forma independiente.
- El modelo se entrenó sobre las particiones de entrenamiento de cuatro de los ocho conjuntos evaluados (Nemotron, casos judiciales, OpenPII en inglés y OpenPII multilingüe), lo que puede inflar sus resultados en esos conjuntos.
- La ventana de 512 tokens obliga a dividir los documentos largos en fragmentos solapados; si se hace mal, pueden perderse entidades partidas entre fragmentos o duplicarse detecciones.
- El modelo devuelve a menudo una misma entidad en varias piezas ("3 May" y "2024"); es responsabilidad del consumidor unir las piezas contiguas del mismo tipo.
- Sensibilidad al umbral: el autor recomienda aumentar la cobertura solo con herramientas de post-procesado como las de Unseen; fuera de ese contexto pueden aparecer más falsos positivos o falsos negativos.
- No se conocen sesgos auditados ni se han publicado evaluaciones por idioma o por grupo demográfico más allá de los ocho conjuntos de la tabla; la lista de 31 idiomas refleja entrenamiento, no una verificación de rendimiento en todos ellos.
- Aunque la licencia es MIT, los datasets usados tienen licencias diversas (CC BY 4.0, Apache 2.0, permisivas por fichero); conviene revisar las condiciones de atribución de los datos originales si se redistribuye el modelo.
- Es un modelo únicamente de detección de entidades: no redacta, no restaura ni genera texto; esas funciones deben implementarse alrededor del modelo.
- En Gretel el margen frente a NVIDIA es estadísticamente indistinguible, por lo que en documentos de negocio con entidades complejas el rendimiento puede no superar a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Fazmin/unseen-pii
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- herramienta comparada nym: https://huggingface.co/Wismut/nym-pii-multilingual-small
- herramienta comparada NVIDIA GLiNER-PII: https://huggingface.co/nvidia/gliner-PII
- Dataset de entrenamiento principal: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset de entrenamiento: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Repositorio de Unseen: no disponible (el autor indica que todavía no es público)
