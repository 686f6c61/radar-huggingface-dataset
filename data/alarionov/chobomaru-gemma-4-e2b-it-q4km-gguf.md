# alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf

## Resumen

`alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf` es un espejo sin modificaciones de un unico archivo GGUF cuantizado en Q4_K_M del modelo `google/gemma-4-E2B-it` de Google DeepMind. Lo publica el desarrollador alarionov para garantizar que la version exacta del archivo empleada por su aplicacion Chobomaru Kakeibo 1.0 (una app de contabilidad domestica offline para iPhone) siga disponible con su hash SHA-256 verificable. No es un modelo nuevo ni un ajuste fino: es una copia byte a byte del archivo generado por Unsloth en su repositorio `unsloth/gemma-4-E2B-it-GGUF`.

El modelo subyacente es Gemma 4 E2B en su variante instruction-tuned, con aproximadamente 4.647 millones de parametros en los pesos completos segun los metadatos del Hub y un repositorio de 3,1 GB en su forma cuantizada. La cuantizacion Q4_K_M se realizo con matriz de importancia (imatrix) y un conjunto de calibracion especifico de Unsloth, segun los metadatos del propio archivo GGUF. El archivo contiene unicamente el modelo de lenguaje, sin proyector de vision ni de audio.

Su relevancia practica es acotada: sirve como referencia reproducible para despliegues on-device con llama.cpp (en concreto, la etiqueta b13132 que usa la app) y como ejemplo de buena practica de trazabilidad en publicaciones de modelos cuantizados, documentando hash, commit de origen y cadena de custodia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E2B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.647.450.147 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con matriz de importancia (imatrix); el archivo publicado es Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (un unico archivo de 3.106.738.272 bytes) |
| Modelo base | google/gemma-4-E2B-it |
| SHA-256 del archivo | 740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8 |
| Commit de origen (Unsloth) | 0314792d7f1f7e229411f620751375812bb9faf2 (2026-07-17) |
| Runtime compatible | llama.cpp (probado con la etiqueta b13132) |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna de Gemma 4 E2B: solo se indica que es un modelo de lenguaje instruction-tuned de Google DeepMind, convertido a GGUF y cuantizado por Unsloth. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, atencion con ventana deslizante, etc.) en la model card de este espejo.

Lo unico verificable sobre el proceso de cuantizacion es lo que consta en los metadatos del archivo GGUF: se aplico Q4_K_M con matriz de importancia (`imatrix_unsloth.gguf`) generada con el conjunto de calibracion `unsloth_calibration_gemma-4-E2B-it.txt`. El archivo resultante conserva solo el componente de lenguaje, sin proyectores multimodales.

## Capacidades

- Generacion de texto conversacional en japones e ingles (pipeline `text-generation`, etiqueta `conversational`).
- Instrucciones y dialogo multi-turno (variante `-it`).
- Ejecucion local en dispositivos (etiqueta `on-device`), pensada para entornos con recursos limitados como un iPhone.
- Lectura de recibos mediante un LoRA adicional (`alarionov/chobomaru-receipt-lora`) y modelos OCR externos (`alarionov/chobomaru-ppocr-onnx`), segun se documenta en la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision ni audio en este archivo (el modelo base las tendria, pero este GGUF no incluye los proyectores).
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Contabilidad domestica offline en movil: la app Chobomaru Kakeibo usa este archivo para el chat del libro de cuentas y la lectura de recibos (con el LoRA de recibos aplicado) en un iPhone sin conexion, gracias a la cuantizacion Q4_K_M que reduce el modelo a unos 3,1 GB.
- Verificacion de integridad en produccion: el SHA-256 documentado permite a la app comprobar el archivo antes de cargarlo, evitando ejecutar pesos alterados; es un patron replicable en cualquier despliegue on-device con requisitos de reproducibilidad.
- Chat local multilingue japones-ingles: util para asistentes personales o herramientas internas que deban responder en japones e ingles sin enviar datos a la nube.
- Prototipado con llama.cpp: al ser un GGUF estandar, se puede cargar directamente con llama.cpp (tag b13132 o posteriores) para probar flujos conversacionales en portatiles o moviles antes de integrar el modelo en una app.
- Archivado reproducible de artefactos de IA: el repositorio sirve como copia de referencia de un archivo concreto con su hash y su commit de origen, util en auditorias o en pipelines que exigen fijar versiones exactas de pesos.
- Base para cuantizaciones derivadas: el autor publica un derivado con vocabulario reducido (`alarionov/chobomaru-gemma-4-e2b-it-w5-gguf`) para la version 1.0.1 de la app; este archivo actua como punto de partida documentado para ese tipo de transformaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3,1 GB solo para los pesos en Q4_K_M; hay que sumar la memoria del contexto KV, que depende de la longitud de contexto (no disponible). Como orden de magnitud, entre 3,5 y 5 GB en total para contextos moderados, aunque la cifra exacta no esta documentada.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPUs de consumo con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070), aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM; el caso de uso documentado es un iPhone, lo que confirma que esta disenado para hardware movil.
- Opciones de despliegue: llama.cpp (el runtime documentado, etiqueta b13132), y por compatibilidad GGUF, otros motores que lo soporten (Ollama, llama-cpp-python, etc.), aunque no se documentan pruebas con ellos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf | 4.647.450.147 (pesos completos) | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo sin cambios de Unsloth; solo LM |
| unsloth/gemma-4-E2B-it-GGUF | 4.647.450.147 (pesos completos) | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente upstream del archivo; recomendado por el autor |
| google/gemma-4-E2B-it | 4.647.450.147 (pesos completos) | no disponible | Licencia Gemma 4 (Apache 2.0 segun la model card) | safetensors (formato inferido del modelo base) | Modelo original de Google DeepMind; incluye componentes multimodales |
| alarionov/chobomaru-gemma-4-e2b-it-w5-gguf | no disponible | no disponible | Apache 2.0 | GGUF | Derivado con vocabulario reducido para la app 1.0.1 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: Google y Unsloth no lo han revisado ni respaldado; para uso general conviene acudir al repositorio upstream `unsloth/gemma-4-E2B-it-GGUF` o al modelo base de Google.
- Solo contiene el modelo de lenguaje: no incluye proyector de vision ni de audio, por lo que no puede procesar imagenes o audio por si mismo (la lectura de recibos de la app depende de modelos OCR y un LoRA externos).
- Idiomas: la model card declara solo japones e ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion: no se documenta ningun analisis especifico; como todo modelo de lenguaje instruction-tuned, puede generar contenido incorrecto, especialmente en tareas de extraccion de datos como recibos, donde conviene validar la salida.
- Restricciones de licencia: la model card declara Apache 2.0 con enlace a la licencia de Gemma 4 de Google; es necesario revisar los terminos de uso de Gemma 4 antes de un despliegue comercial, ya que la licencia de Gemma puede incluir condiciones adicionales a Apache 2.0.
- Contexto y parametros activos no disponibles: no se puede planificar el consumo de memoria del contexto KV sin conocer la longitud de contexto soportada.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan comparar con otras alternativas de forma objetiva.
- Riesgo de obsolescencia: al ser un archivo fijado a un commit concreto de Unsloth y a una etiqueta concreta de llama.cpp (b13132), las actualizaciones de esos proyectos pueden cambiar el comportamiento o la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio upstream de la cuantizacion (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- App Chobomaru Kakeibo: https://chobomaru.kmgn.ai
- Codigo fuente de la app: https://github.com/alarionov/chobomaru
- Derivado con vocabulario reducido: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-w5-gguf
- LoRA de lectura de recibos: https://huggingface.co/alarionov/chobomaru-receipt-lora
- Modelos OCR: https://huggingface.co/alarionov/chobomaru-ppocr-onnx
