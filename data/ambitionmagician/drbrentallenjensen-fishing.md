# ambitionmagician/drbrentallenjensen-fishing

## Resumen

drbrentallenjensen-fishing es un ajuste fino (fine-tune) del modelo SmolLM2-1.7B de Hugging Face, publicado por el usuario ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a Dr. Brent Allen Jensen. El modelo esta especializado en conocimiento practico e historico sobre pesca, en particular pesca con mosca (fly fishing), y ha sido entrenado exclusivamente sobre textos de dominio publico de los siglos XVII a XX: clasicos como *The Complete Angler* de Izaak Walton (1653), *Salmonia* de Humphry Davy (1828), los ensayos de pesca del presidente Grover Cleveland, los libros sobre black bass de James A. Henshall y el catalogo de moscas de Mary Orvis Marbury (1892).

El problema que resuelve es acotado: ofrecer respuestas especializadas y estilisticamente coherentes sobre tecnicas de pesca historica, especies, aparejos y moscas, alli donde un modelo generalista de 1.700 millones de parametros carece de profundidad. Con 1.711.376.384 parametros y una ventana de contexto heredada de SmolLM2 (2.048 tokens, segun la arquitectura del modelo base), no compite en capacidades generales sino en dominio.

Su relevancia es principalmente documental y experimental: es, segun el propio autor, el primer modelo de lenguaje publicado sobre esta materia, y su interes tecnico reside en la metodologia de curacion del dataset (911 pares pregunta-respuesta de entrenamiento y 166 de validacion, con auditoria de fuga de datos) y en la evaluacion mediante un examen sellado de 50 preguntas con metrica token-set F1. No obstante, el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, y su validacion externa es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-1.7B emplea 2.048 tokens) |
| Tipos de cuantizacion | GGUF (el repo se distribuye en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | ingles (etiqueta `en`); el resto no disponible |
| Licencia | Apache 2.0 (pesos); textos fuente en dominio publico |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de Hugging Face con atencion causal estandar y 1.700 millones de parametros, disenado originalmente para ejecucion en dispositivos de borde. El ajuste fino no altera la arquitectura: se aplica entrenamiento supervisado sobre un corpus de preguntas y respuestas construido a partir de siete obras de dominio publico obtenidas de Project Gutenberg y archive.org. El pack de entrenamiento consta de 911 pares para entrenamiento y 166 para validacion, minados con un pipeline propio denominado "QA Miner" y sometidos a una auditoria de fuga contra el examen sellado, con solapamiento cero declarado.

El formato de entrenamiento es instruccion-respuesta plano, no formato de chat conversacional: el prompt debe presentarse como `Instruction: <pregunta>` seguido de `Response:`. No se documenta en la informacion disponible el uso de RLHF, DPO, numero de tokens de entrenamiento, hiperparametros, composicion exacta del dataset ni innovaciones arquitectonicas adicionales (no hay decodificacion especulativa, atencion lineal ni modulos hibridos). La seleccion del checkpoint final se realizo mediante un examen sellado de 50 preguntas con metrica token-set F1 y una regla de aceptacion: superar la puntuacion del modelo base en al menos 0,05 y que ninguna obra fuente puntue por debajo del base.

## Capacidades

- Generacion de texto en ingles sobre pesca historica: tecnicas de pesca con mosca, mosca ahogada y mosca flotante, especies de agua dulce y salada, aparejos, cebos y tradicion angler.
- Recuperacion de conocimiento enciclopedico de las obras fuente: citas, autores, especies descritas por Henshall, historia de las moscas de Marbury.
- Estilo y registro historico: reproduce vocabulario y construcciones de los siglos XVII a XX presentes en el corpus.
- Respuesta a preguntas formuladas en formato instruccion (no conversacional).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no disponible; el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Consulta especializada sobre pesca con mosca historica: un aficionado o investigador pregunta por patrones de mosca de finales del siglo XIX y el modelo responde a partir del catalogo de Mary Orvis Marbury, con el vocabulario y las convenciones de la epoca.
- Preservacion y divulgacion del patrimonio angler: museos, bibliotecas y clubes de pesca pueden desplegar el modelo como interfaz de consulta sobre sus fondos de dominio publico, traduciendo textos arcaicos a respuestas directas.
- Asistente educativo para escuelas de pesca: responde dudas sobre especies, aparejos y tecnicas descritas en Henshall o Walton, adecuado porque el corpus cubre tanto pesca de black bass como salmonidos.
- Generacion de material editorial tematico: redaccion de fichas, glosarios o articulos de divulgacion con terminologia historica coherente, gracias al ajuste estilistico sobre las fuentes.
- Prototipo de bajo coste en dispositivos locales: al ser un modelo de 1.700 millones de parametros en GGUF, puede ejecutarse en CPU o GPU de consumo para demos interactivas en ferias, clubes o puntos de informacion turistica sin infraestructura cloud.
- Investigacion sobre ajuste fino de dominio: sirve como caso de estudio reproducible de curacion de dataset pequeno (911 pares), auditoria de fuga y evaluacion con examen sellado para equipos que quieran replicar la metodologia en otros dominios historicos.
- Base para experimentos de recuperacion aumentada (RAG): al ser un modelo pequeno y especializado, puede combinarse con un indice documental de las obras fuente para responder con citas verificables.

## Benchmarks y rendimiento

Los unicos datos publicados son los del examen sellado del autor (50 preguntas retenidas, metrica token-set F1, protocolo que puntua primero el modelo base y despues cada checkpoint candidato):

| Modelo | Token-set F1 |
|---|---|
| SmolLM2-1.7B (base) | 0,2602 |
| ckpt-250 (modelo publicado) | 0,3262 |
| ckpt-275 | 0,3183 |

El umbral de aceptacion era base + 0,05 (0,3102) sin que ninguna obra fuente puntuase por debajo del base. El ckpt-250 lo cumplio en todos los criterios; el ckpt-275 obtuvo mejor puntuacion global que el base pero incumplio la regla de no-book (una obra por debajo del base), por lo que no se publico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo GGUF de cuantizacion mas baja disponible en el repo (tamano total del repositorio: 1,1 GB); entre 3,5 y 4 GB en FP16 (1.711 millones de parametros x 2 bytes).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4-5 bits; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan con holgura. En entornos de servidor, A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU gracias al formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de endpoints de Hugging Face (la etiqueta `endpoints_compatible` figura en el repo); vLLM y TGI son viables si se dispone de pesos en safetensors, extremo no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-fishing | 1,71 B | no disponible | Dominio: pesca historica | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| SmolLM2-1.7B (base) | 1,71 B | 2.048 tokens | Generalista, edge | Apache 2.0 | Ampliamente disponible |
| SmolLM2-1.7B-Instruct | 1,71 B | 2.048 tokens | Generalista con instrucciones | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Generalista multilingue | Apache 2.0 | Ampliamente disponible |

La comparacion relevante es con su propio modelo base: el fine-tune mejora el F1 en el examen de dominio (0,3262 frente a 0,2602) a costa de degradar previsiblemente las capacidades generales, no medidas por el autor. Frente a alternativas generalistas del mismo orden de parametros, este modelo solo es preferible si la tarea es estrictamente de pesca historica en ingles.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion fuera del dominio: el corpus de entrenamiento es de 911 pares y el modelo conserva los sesgos del base; cualquier pregunta ajena a la pesca historica producira respuestas no fiables.
- Sesgo historico y cultural: las fuentes abarcan los siglos XVII a XX y reflejan concepciones de la epoca sobre especies, tecnicas y conservacion; pueden aparecer afirmaciones desactualizadas o no alineadas con la pesca deportiva contemporanea.
- Idioma: solo ingles etiquetado; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Formato estricto: no es un modelo de chat; usarlo con plantillas conversacionales puede degradar la calidad de las respuestas.
- Validacion externa nula: cero descargas y cero likes, benchmarks limitados al examen interno del autor y sin replicacion independiente.
- Contexto limitado: la ventana heredada de SmolLM2 (2.048 tokens) restringe conversaciones multi-turno y documentos largos; no se documenta extension de contexto en el fine-tune.
- Licencia: los pesos son Apache 2.0 y las fuentes son de dominio publico, por lo que el uso comercial esta permitido; no obstante, la atribucion de la compilacion y el entrenamiento a Radical Blueprinting Research conviene verificarla antes de un despliegue comercial.
- Advertencia de procedencia: la fecha de creacion del repositorio (diciembre de 2026) y la ausencia de historial de uso aconsejan tratar el modelo como experimental y no como base de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-fishing
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Project Gutenberg (fuente de los textos): https://www.gutenberg.org
- Internet Archive (fuente de *Favorite Flies and Their Histories*): https://archive.org
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del autor.
