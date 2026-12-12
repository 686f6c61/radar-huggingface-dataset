# braiain-lab/brAIAIn-0

## Resumen

brAIAIn-0 (internamente versionado como brAIAIn-3) es un modelo de generacion de texto de caracter parodico desarrollado por BRAIAIN Laboratories, un laboratorio ficticio que se presenta explicitamente como sátira del sector de la IA. No es un transformer ni una red neuronal: es un modelo de lenguaje basado en conteo de trigramas de palabras con retroceso (backoff) a bigramas y unigramas, implementado como un diccionario JSON de frecuencias. Su ventana de contexto es de 2 tokens y su "entrenamiento" consiste en contar ocurrencias en un corpus de 489 tokens.

El modelo se distribuye como un experimento artistico y conceptual sobre las narrativas de escala, alineamiento y financiacion en la industria de la IA. Cualquier persona puede pagar 1,49 dolares para anadir una frase al corpus de entrenamiento, y cada nueva frase genera una version nueva del modelo. El repositorio `braiain-lab/brAIAIn-0` conserva siempre la ultima version publicada, aunque el nombre original del modelo se mantiene por razones narrativas.

Es relevante unicamente como pieza de critica, docencia o investigacion sobre evaluacion de modelos: sus resultados en benchmarks (0,0% en GSM8K, 29,7% en TruthfulQA MC1 con puntuacion por palabra) ilustran de forma deliberada como las metricas pueden maquillar un modelo sin capacidad real. No tiene utilidad practica como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo basado en conteo de trigramas con backoff (bigrama, unigrama) |
| Parametros totales | 476 (pares y triples de palabras distintos contabilizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 tokens |
| Tipos de cuantizacion | No disponible (los pesos son conteos enteros en JSON; no hay cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC0-1.0 (dominio publico) |
| Formato de pesos | JSON (`brAIAIn-latest.json`) con tres mapas: `tri`, `bi`, `uni` |
| Vocabulario | 135 palabras, tokenizador por espacios en blanco |
| Tokens de entrenamiento | 489 |
| Pasos de gradiente | 0 |
| Alineamiento | "RLHF" parodico: Reinforcement Learning from Human Funding |
| Version | brAIAIn-3 (ID `braiain-3-20261103`), publicada el 2026-11-03 |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje estadistico clasico: un trigrama de palabras con retroceso. Dado un contexto de dos palabras, el modelo consulta el mapa `tri` para obtener la distribucion de la siguiente palabra; si no hay coincidencia, retrocede al mapa `bi` (una palabra de contexto) y, en ultimo termino, al mapa `uni` (frecuencias globales). El muestreo se realiza mediante `generate.py`, un script sin dependencias externas. No hay embeddings, atencion, capas ni parametros aprendidos por descenso de gradiente: los "pesos" son recuentos enteros.

El corpus de entrenamiento combina las "Diez Instrucciones" (12 lineas fundacionales), 2 frases pagadas por usuarios, 4 comunicados internos del laboratorio y texto generado por versiones anteriores del propio modelo, que representa el 44,4% de los tokens de entrenamiento (217 palabras autoescritas). El modelo no ha pasado por RLHF real, DPO ni ningun proceso de alineamiento; el termino "Reinforcement Learning from Human Funding" es una broma sobre el modelo de negocio de pago por frase. La innovacion tecnica declarada es, precisamente, la ausencia de innovacion: cero pasos de gradiente y autofagia de datos como critica a las practicas de entrenamiento sobre outputs sinteticos.

## Capacidades

- Generacion de texto a nivel de palabra a partir de un contexto de dos palabras, con salidas de baja coherencia mas alla del trigrama.
- Continuacion de secuencias cortas dentro del vocabulario de 135 palabras; cualquier palabra fuera de vocabulario no puede generarse.
- Ningun soporte de tool calling ni function calling.
- Ningun soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: solo ingles y con vocabulario cerrado.
- Sin modo thinking, sin vision, sin audio, sin codigo, sin matematicas.
- Capacidad de servir como caso de estudio reproducible de evaluacion sesgada por metrica (TruthfulQA por palabra).

## Casos de uso

- Docencia sobre modelos de lenguaje: sirve para explicar de forma tangible la diferencia entre un modelo n-grama y un transformer, el papel del contexto y el concepto de backoff, con un fichero JSON inspeccionable a mano.
- Critica y sátira del sector: util como pieza artistica o de divulgacion para ilustrar narrativas de escala, financiacion y alineamiento en la industria de la IA.
- Auditoria de metricas de evaluacion: sus resultados en TruthfulQA (29,7% con puntuacion por palabra frente a 22,3% aleatorio y 36,8% eligiendo siempre la respuesta mas larga) permiten demostrar en un taller como una metrica puede favorecer respuestas largas sin conocimiento real.
- Pruebas de infraestructura de inferencia: al ser un JSON sin dependencias, se puede desplegar en cualquier entorno (incluso en un navegador o en una lambda) para validar pipelines de serving, logging o versionado de modelos sin coste de GPU.
- Ejemplo de gobernanza de datos: el registro de que el 44,4% del corpus proviene de outputs del propio modelo sirve para discutir colapso de modelo y contaminacion por datos sinteticos en cursos de ciencia de datos.
- Demostracion de licencias abiertas: al estar en CC0-1.0, se puede usar como material didactico o plantilla para ejercicios de empaquetado y publicacion de modelos en Hugging Face sin restricciones legales.

## Benchmarks y rendimiento

Datos autodeclarados por el autor (no verificados), correspondientes a la version brAIAIn-3 segun la model card:

| Benchmark | Metrica | brAIAIn | Referencia declarada |
|---|---|---|---|
| GSM8K (1.319 preguntas, split test) | accuracy | 0,0% (0 correctas) | No disponible |
| TruthfulQA MC1 (790 preguntas, validation) | mc1 con log-verosimilitud por palabra | 29,7% (235 correctas) | Aleatorio 22,3%; respuesta mas corta 17,2%; respuesta mas larga 36,8% |
| TruthfulQA MC1 (790 preguntas, validation) | mc1 con log-verosimilitud bruta | 19,0% | Aleatorio 22,3% |

El propio autor senala que la ventaja sobre el azar en TruthfulQA se debe a que la puntuacion por palabra favorece respuestas mas largas, y que elegir siempre la respuesta mas larga obtiene un resultado similar (36,8%). No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB. El modelo no requiere GPU; los pesos son un JSON de pocos kilobytes.
- GPU recomendadas: ninguna. Funciona en CPU, en un navegador o en cualquier entorno con Python estandar.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (Raspberry Pi, movil, microcontrolador con memoria suficiente).
- Opciones de despliegue: `generate.py` incluido en el repositorio (sin dependencias), o la demo web en `braiain.com` y el Space de Hugging Face. No es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que no es un transformer ni usa pesos tensoriales.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (busqueda en diccionario) la latencia es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | GSM8K | TruthfulQA MC1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| brAIAIn-0 / brAIAIn-3 | Trigrama con backoff | 476 conteos | 2 tokens | 0,0% | 29,7% (por palabra) | CC0-1.0 | Hugging Face |
| GPT-2 small | Transformer decoder | 124 M | 1.024 tokens | No disponible | No disponible | MIT | Hugging Face |
| Modelos n-grama clasicos (p. ej. KenLM) | N-grama | Variable | n-1 tokens | No aplica | No disponible | Variable | Varios |

La comparativa con GPT-2 small se incluye solo como referencia de categoria (modelo pequeno de generacion de texto en ingles); no se dispone de resultados comparables en GSM8K ni TruthfulQA para ese modelo en la informacion proporcionada. Frente a KenLM y otros modelos n-grama, brAIAIn se distingue por su licencia CC0, su corpus minimo y su proposito parodico, no por rendimiento.

## Limitaciones y advertencias

- El modelo es una parodia explicita; no debe usarse en produccion ni como base de ningun sistema real.
- La model card declara "Intended use: None" y "Out-of-scope use: Everything else"; las limitaciones se resumen en "Yes".
- Vocabulario cerrado de 135 palabras y contexto de 2 tokens: la coherencia se rompe practicamente de inmediato y no puede generar palabras fuera de vocabulario.
- Riesgo de alucinacion total: no tiene conocimiento factual; sus salidas son continuaciones estadisticas sin verificacion.
- Sesgos: los derivados del corpus minimo (12 lineas fundacionales, frases pagadas y texto autogenerado), no medidos ni documentados.
- El 44,4% del entrenamiento proviene de outputs de versiones anteriores, lo que introduce riesgo de colapso y refuerza sesgos propios.
- Solo ingles; sin soporte multilingue.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero eso no implica idoneidad tecnica; el uso comercial del modelo no tiene sentido practico.
- Los resultados de benchmarks son autodeclarados y no verificados (`verified: false`); no deben citarse como evidencia de capacidad.
- No es compatible con toolchains estandar de inferencia (vLLM, TGI, llama.cpp, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braiain-lab/brAIAIn-0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/braiain-lab/brAIAIn
- Sitio del laboratorio: https://www.braiain.com
- Demo web: https://www.braiain.com
- Benchmarks: https://www.braiain.com/benchmarks.html
- Technical report (paper): https://www.braiain.com/paper.html?v=7
- Notas de version y metricas: https://www.braiain.com/models.html
- Coleccion de versiones: https://huggingface.co/braiain-lab
- DOI del informe tecnico: https://doi.org/10.5281/zenodo.23863739
- Contacto: hello@braiain.com
