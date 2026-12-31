# iadityavikram/adrekha

## Resumen

AdRekha es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B (Apache-2.0) desarrollado por iadityavikram. Su funcion es la criba previa de anuncios de salud y bienestar en el mercado indio: recibe un anuncio en ingles, hindi o hinglish y devuelve un unico objeto JSON con un veredicto (VIOLATION, NEEDS_PROOF o CLEAR), los codigos de regla aplicables de una lista cerrada de 21, las condiciones del Schedule de la Drugs and Magic Remedies Act que correspondan, las frases del anuncio que constituyen la evidencia (copiadas literalmente) y una reescritura conforme.

El modelo responde a un problema regulatorio concreto: en el primer semestre de 2025-26 la Advertising Standards Council of India examino 332 anuncios sanitarios y cerca del 82 % incumplia la Drugs and Magic Remedies Act; ademas, la aprobacion previa de anuncios de medicamentos ayurvedicos, siddha y unani (regla 170 de las Drugs Rules) se suprimio por notificacion del 1 de julio de 2024, de modo que anunciantes y agencias deben verificar su propio copy. AdRekha cubre esa primera pasada para pequenas agencias, clinicas y marcas de suplementos.

El adaptador ocupa 170 MB sobre un modelo base de 4B parametros y se entreno con Adaption AutoScientist sobre el dataset AdRekha v2. La model card reporta una puntuacion estricta de 90,0 en el conjunto de test (512 anuncios) y 86,7 en el conjunto de desafio (60 anuncios). Es una ayuda de pre-criba, no asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 170 MB (parametros del adaptador no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card usa float16 en el ejemplo) |
| Idiomas soportados | Ingles, hindi y hinglish (la metadata de Hugging Face solo declara "en") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

AdRekha no es un modelo completo sino un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un modelo de 4B parametros de la familia Qwen 3.5. El entrenamiento se realizo con Adaption AutoScientist sobre el dataset AdRekha v2 (iadityavikram/adrekha-ads). El adaptador se distribuye como repositorio PEFT con pesos safetensors de aproximadamente 170 MB (0,2 GB de tamano total del repositorio).

La tarea se enmarca en un prompt fijo con tipo de anunciante (drug, food_supplement, doctor_clinic o healer), idioma (en, hi, hinglish) y el texto del anuncio. La salida es un JSON con las claves verdict, rules, conditions, evidence y fix, en ese orden. Las 21 reglas provienen de cuatro textos publicos: la Drugs and Magic Remedies (Objectionable Advertisements) Act 1954 (secciones 3, 4, 5 y el Schedule), las guias publicitarias de la National Medical Commission de 6 de octubre de 2026, el Food Safety and Standards (Advertising and Claims) Regulations 2018 y las guias de la Central Consumer Protection Authority sobre publicidad enganosa de 2022. La lista de codigos con sus clausulas esta en `rules/rules.json` del repositorio. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de anuncios en tres veredictos (VIOLATION, NEEDS_PROOF, CLEAR) segun reglas cerradas.
- Asignacion de codigos de regla de una lista de 21, ordenados.
- Identificacion de condiciones del Schedule de la Drugs and Magic Remedies Act (54 condiciones disponibles), solo cuando aplican DMR_3D o DMR_5.
- Extraccion de evidencia: frases citadas caracter por caracter del anuncio original.
- Generacion de una reescritura conforme del anuncio en el mismo idioma y alfabeto.
- Soporte multilingue en ingles, hindi y hinglish.
- Salida estructurada en JSON, apta para consumo programatico.
- No dispone de tool calling, uso como agente ni capacidades de vision o audio documentadas.

## Casos de uso

- Pre-criba de anuncios en agencias pequenas: el modelo revisa el copy contra 21 reglas en una sola pasada antes de enviarlo al anunciante, reduciendo la revision manual a los casos marcados como VIOLATION o NEEDS_PROOF.
- Reescritura conforme de anuncios rechazados: a partir de la clave fix, el equipo creativo obtiene una version en el mismo idioma y alfabeto que puede publicar sin esperar a un revisor juridico.
- Control de calidad en marcas de suplementos y ayurveda: al haberse suprimido la aprobacion previa de la regla 170, las marcas pueden integrar AdRekha en su flujo de publicacion para detectar alegaciones medicas prohibidas.
- Clinicas y consultas privadas: criba de textos de folletos, redes sociales y anuncios de pago en ingles o hindi antes de la publicacion, con la evidencia citada para justificar la decision.
- Auditoria de campanas historicas: procesamiento por lotes de 512 anuncios o mas para localizar patrones de incumplimiento y priorizar correcciones; el rendimiento estricto reportado es de 90,0 en test.
- Investigacion sobre publicidad enganosa en India: uso del modelo y del dataset AdRekha-ads para analisis reproducibles del incumplimiento en el sector salud, con la ventaja de que las etiquetas y el scorer son publicos en el repositorio.
- Evaluacion comparativa de anuncios en hinglish: el modelo cubre la mezcla hindi-ingles que es habitual en el mercado indio y que los clasificadores solo en ingles no cubren.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Strict score en test (512 anuncios) | 90,0 |
| Strict score en desafio (60 anuncios) | 86,7 |
| Comparacion frente al modelo base con el rulebook completo en el prompt | representada en el results_card.png del repositorio (valores no disponibles en el texto) |

La model card indica que la comparacion es con el mismo modelo base usando el libro completo de reglas en el prompt, en conjunto de test y de desafio, pero solo muestra la imagen del results card sin cifras numericas. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con un modelo base de 4B en float16 y el adaptador de 170 MB, la inferencia requiere una GPU; los scores se obtuvieron en Kaggle T4 x2.
- GPU recomendadas: no disponibles; la model card recomienda una GPU y cita Kaggle T4 x2 como entorno de prueba.
- Capa en GPU de consumo: presumiblemente si para tarjetas con al menos 8-12 GB en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: transformers desde main con peft y accelerate; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Instalacion: `pip install -U "transformers @ git+https://github.com/huggingface/transformers.git@main" peft accelerate`; el adaptador se descarga con `hf download iadityavikram/adrekha`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AdRekha (sobre Qwen3.5-4B) | 4B base + LoRA 170 MB | no disponible | Apache-2.0 | Criba de anuncios sanitarios en India, salida JSON |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache-2.0 | Modelo general de texto; con el rulebook en el prompt sirve de linea base |
| Clasificadores genericos de cumplimiento | no disponible | no disponible | no disponible | No hay alternativas publicas equivalentes identificadas en la informacion disponible |

No se han identificado en la informacion disponible otros adaptadores especializados comparables para cumplimiento publicitario sanitario en India, por lo que la comparativa se limita a la linea base con el modelo base y el rulebook en el prompt.

## Limitaciones y advertencias

- Es una ayuda de pre-criba, no asesoramiento legal. La lista de reglas es una lectura del desarrollador de textos publicos y no ha sido revisada por un abogado; un veredicto CLEAR no implica que el anuncio sea legal.
- Riesgo de alucinacion en la evidencia y en el fix: la model card exige que la evidencia se copie caracter por caracter; conviene verificar programaticamente que las frases citadas aparecen en el anuncio.
- La metadata de Hugging Face declara solo "en" como idioma, mientras que la model card declara ingles, hindi y hinglish; los pipelines que filtren por idioma deberian consultar la model card.
- No hay datos publicados de contexto maximo, cuantizacion, latencia ni throughput.
- Requiere una version reciente de transformers (instalacion desde main) y una GPU, lo que anade friccion al despliegue en produccion.
- Licencia Apache-2.0: permite uso comercial pero no incluye garantias; las reglas subyacentes (ASCI, NMC, FSSAI, CCPA) cambian con el tiempo y el adaptador no se actualiza automaticamente.
- El conjunto de desafio es pequeno (60 anuncios) y la diferencia con el test (86,7 frente a 90,0) sugiere degradacion en casos atipicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iadityavikram/adrekha
- Dataset: https://huggingface.co/datasets/iadityavikram/adrekha-ads
- Codigo, reglas y scorer: https://github.com/webneco/adrekha
- Resultados (imagen): https://raw.githubusercontent.com/webneco/adrekha/main/docs/results_card.png
- Mismos pesos en Kaggle: https://www.kaggle.com/models/aiwithadityavikram/adaption_adre-c41439ba-46a8-45eb-b036-59b437909b4e
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
