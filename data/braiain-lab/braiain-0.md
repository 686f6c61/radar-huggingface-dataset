# braiain-lab/brAIAIn-0

## Resumen

brAIAIn-0 (denominación interna brAIAIn-3.1) es un modelo de lenguaje paródico desarrollado por BRAIAIN Laboratories, un laboratorio ficticio que se presenta como sátira del sector de la IA. No es una red neuronal: se trata de un modelo de n-gramas de palabras basado en conteos, concretamente un trigrama autorregresivo con retroceso (backoff), entrenado sobre un corpus de 482 tokens y con un vocabulario de 145 palabras. Su ventana de contexto es de 2 tokens y su "entrenamiento" consiste en acumular frases aportadas por usuarios (de pago o gratuitas), sin descenso de gradiente alguno (0 pasos).

El modelo es relevante no por su rendimiento, que es deliberadamente nulo o trivial, sino como pieza de crítica y divulgación: ilustra de forma extrema los conceptos de sobreajuste, contaminación por datos autogenerados (el 38,2 % de sus tokens de entrenamiento provienen de versiones anteriores de sí mismo) y métricas de benchmark engañosas. Su model card incluye un "informe técnico" satírico y declara explícitamente un uso previsto de "ninguno".

Se distribuye bajo licencia CC0-1.0, en formato JSON con tablas de conteos, y se acompaña de un script de muestreo sin dependencias (`generate.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de trigramas autorregresivo basado en conteos, con backoff |
| Parametros totales | 506 (pares y triples de palabras distintos contabilizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 tokens |
| Tipos de cuantizacion | No disponible (los pesos son conteos enteros en JSON) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | JSON (`brAIAIn-latest.json`), con claves `tri`, `bi` y `uni`) |
| Vocabulario | 145 palabras, tokenizador por espacios |
| Tokens de entrenamiento | 482 |
| Pasos de gradiente | 0 |
| Alineacion | "RLHF (Reinforcement Learning from Human Funding)" |

## Arquitectura y entrenamiento

La arquitectura es un modelo de n-gramas de palabras: un trigrama autorregresivo que estima la probabilidad de la siguiente palabra a partir de las dos anteriores, con retroceso a bigrama y unigrama cuando no hay conteos suficientes. Los pesos se almacenan en un fichero JSON con tres tablas: `tri` (dos palabras a conteos de la siguiente), `bi` (una palabra a conteos de la siguiente) y `uni` (conteos de palabras). No hay redes neuronales, ni embeddings, ni mecanismo de atención.

El entrenamiento no emplea optimización: los "pasos de gradiente" son cero y el modelo se construye contando ocurrencias. El corpus de entrenamiento consta de 482 tokens procedentes de "The Ten Instructions" (12 líneas), 2 frases de pago, 5 publicaciones gratuitas del laboratorio y texto escrito por la versión anterior del propio modelo (el 38,2 % de los tokens). El modelo se renombra internamente en cada versión, pero el repositorio siempre aloja la última bajo el identificador `braiain-lab/brAIAIn-0`.

## Capacidades

- Generacion de texto muy corta a partir de dos palabras de contexto, mediante muestreo de la tabla de trigramas con backoff.
- No dispone de razonamiento, codigo, matematicas ni vision: el modelo carece de cualquier capacidad semantica mas alla de la coocurrencia de palabras.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles, con un vocabulario de 145 palabras.
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades.
- Ejecucion sin dependencias mediante `generate.py` o via web en braiain.com.

## Casos de uso

- Docencia y divulgacion sobre modelos de lenguaje: sirve para explicar de forma tangible la diferencia entre un modelo de n-gramas y un transformer, y por que la ventana de contexto de 2 tokens limita la coherencia.
- Demostracion de metricas de benchmark enganosas: su resultado de 30,5 % en TruthfulQA MC1 con puntuacion por palabra ilustra como una metrica puede favorecer respuestas largas sin que exista comprension real.
- Analisis de contaminacion de datos autogenerados: el 38,2 % de tokens procedentes de versiones anteriores permite estudiar el fenomeno de "model collapse" en un caso extremo y controlado.
- Pruebas de infraestructura de inferencia: al no tener dependencias y pesar unos pocos kilobytes, es util como caso de prueba minimo en pipelines de despliegue o en validaciones de formato de pesos.
- Sátira y critica del sector: el modelo y su model card parodian practicas como el "RLHF" (aqui "Reinforcement Learning from Human Funding"), los informes tecnicos y las declaraciones de benchmarks.
- Ejercicios de evaluacion de modelos: permite comparar un sistema trivial frente a modelos reales para calibrar la interpretacion de resultados en tareas como GSM8K o TruthfulQA.

## Benchmarks y rendimiento

Resultados declarados por el autor (autoinformados, no verificados):

| Benchmark | brAIAIn | Referencia indicada por el autor |
|---|---|---|
| GSM8K (1.319 preguntas) | 0,0 % (0 correctas) | No disponible |
| TruthfulQA MC1 (790 preguntas), log-likelihood por palabra | 30,5 % (241 correctas) | Aleatorio 22,3 %; elegir siempre la respuesta mas corta 17,2 %; elegir siempre la mas larga 36,8 % |
| TruthfulQA MC1, log-likelihood bruto | 20,4 % | Aleatorio 22,3 % |

El propio autor advierte que el 30,5 % en TruthfulQA solo supera al azar porque la puntuacion por palabra favorece respuestas mas largas, y que elegir siempre la respuesta mas larga obtiene un resultado similar (36,8 %).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos son un fichero JSON de unos pocos kilobytes.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU sin problemas.
- Cabe en cualquier GPU de consumo, e incluso en microcontroladores o entornos sin GPU.
- Opciones de despliegue: `generate.py` (sin dependencias) o la demo web en braiain.com; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no usar formatos de pesos neuronales.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (busqueda en tablas de conteos), la inferencia es instantanea en cualquier hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brAIAIn-0 (brAIAIn-3.1) | 506 (conteos de n-gramas) | 2 tokens | GSM8K 0,0 %; TruthfulQA MC1 30,5 % (por palabra) | CC0-1.0 | Hugging Face y braiain.com |
| Modelos de n-gramas clasicos (p. ej. KenLM) | Variable, basado en conteos | Configurable (n-grama) | No disponible | Variable segun implementacion | Bibliotecas open source |
| Transformers pequenos (p. ej. GPT-2 small) | 124 M | 1.024 tokens | Muy superior en tareas de generacion | MIT (GPT-2) | Hugging Face |

La comparativa con modelos neuronales no es homogenea: brAIAIn no comparte categoria tecnica con transformers, y su interes es exclusivamente didactico y parodico. No se dispone de datos de benchmarks de los modelos de n-gramas clasicos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara como uso previsto "ninguno" y como fuera de alcance "todo lo demas".
- Riesgo de alucinacion total: al ser un modelo de conteos de 2 tokens de contexto, no existe coherencia semantica ni factual.
- Sesgos: derivados directamente del corpus de 482 tokens, compuesto por frases aportadas por usuarios y por texto autogenerado; no hay mitigacion.
- Limitacion de contexto extrema (2 tokens) y de idioma (solo ingles, 145 palabras).
- El 38,2 % de los tokens de entrenamiento provienen de versiones anteriores del modelo, lo que ilustra un caso de contaminacion por datos autogenerados.
- Restricciones de licencia: CC0-1.0 permite uso comercial sin restricciones, aunque el modelo no tiene utilidad practica en produccion.
- Los resultados de benchmarks son autoinformados y no verificados; el propio autor reconoce que la metrica de TruthfulQA favorece respuestas largas.
- El modelo es una parodia de BRAIAIN Laboratories y no esta afiliado a ninguna empresa real de IA.

## Enlaces

- Hugging Face: https://huggingface.co/braiain-lab/brAIAIn-0
- Demo en Spaces: https://huggingface.co/spaces/braiain-lab/brAIAIn
- Sitio del laboratorio: https://www.braiain.com
- Benchmarks: https://www.braiain.com/benchmarks.html
- Informe tecnico: https://www.braiain.com/paper.html?v=8
- Historial de versiones: https://www.braiain.com/models.html
- Coleccion de repositorios: https://huggingface.co/braiain-lab
- DOI de la cita: https://doi.org/10.5281/zenodo.23863739
