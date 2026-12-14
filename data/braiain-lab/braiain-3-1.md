# braiain-lab/brAIAIn-3.1

## Resumen

brAIAIn-3.1 es un modelo de lenguaje de parodia publicado por BRAIAIN Laboratories, un laboratorio ficticio que se presenta explicitamente como una satira de las empresas de IA. Se trata de un modelo de trigramas de palabras basado en conteos con retroceso (backoff), entrenado sobre 20 frases y un total de 482 tokens de entrenamiento. No es una red neuronal: no tiene pasos de gradiente ni parametros entrenados en el sentido habitual, sino tablas de frecuencias de pares y tripletas de palabras.

A pesar de su naturaleza de broma, el modelo es funcional y se distribuye de forma real en Hugging Face con licencia CC0-1.0. Su relevancia no reside en su rendimiento, que es practicamente nulo en tareas de razonamiento, sino en su valor como pieza de critica satirica al ecosistema de modelos de lenguaje: imita el formato de una model card convencional (benchmarks, technical report, versionado, RLHF) con un "entrenamiento" de 482 tokens y un vocabulario de 145 palabras.

El contexto es de 2 tokens, la arquitectura es un modelo de lenguaje autorregresivo de trigramas con retroceso, y el "alineamiento" declarado es RLHF, que en la broma significa Reinforcement Learning from Human Funding: cualquiera puede pagar 1,49 dolares para anadir una frase al conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo de trigramas basado en conteos con backoff |
| Parametros totales | 506 (pares y tripletas de palabras distintas contabilizadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2 tokens |
| Tipos de cuantizacion | no disponible (los pesos son tablas de conteos en JSON) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | JSON (`brAIAIn-3.1.json`) |

Datos adicionales de la model card: vocabulario de 145 palabras con tokenizador por espacios en blanco, 482 tokens de entrenamiento, 0 pasos de gradiente, version brAIAIn-3.1, fecha de publicacion 2026-12-14, model ID `braiain-3.1-20261214`.

## Arquitectura y entrenamiento

El modelo es un trigrama de palabras basado en conteos con retroceso: el fichero `brAIAIn-3.1.json` contiene tres estructuras, `tri` (dos palabras a conteos de la siguiente), `bi` (una palabra a conteos de la siguiente) y `uni` (conteos de palabras). La generacion se realiza muestreando de estas tablas con retroceso cuando no hay suficientes datos en el orden superior. No hay redes neuronales, atencion, embeddings ni optimizacion por gradiente: los pasos de gradiente declarados son 0.

Los datos de entrenamiento suman 482 tokens y provienen de: las Ten Instructions (12 lineas), 2 frases pagadas, 5 lanzamientos no pagados del laboratorio y texto escrito por la version anterior del propio modelo, que constituye el 38,2% de los tokens de entrenamiento. El vocabulario resultante es de 145 palabras, frente a las 135 de la version previa. El "alineamiento" declarado es RLHF (Reinforcement Learning from Human Funding), en referencia al mecanismo por el que cualquier persona puede pagar 1,49 dolares para anadir una frase al conjunto de entrenamiento y generar una nueva version.

## Capacidades

- Generacion de texto muy limitada: produce continuaciones de hasta 2 tokens de contexto a partir de las tablas de trigramas.
- No dispone de razonamiento, matematicas, generacion de codigo ni capacidades de vision.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Monolingue: solo ingles, con un vocabulario de 145 palabras.
- Sin modo de pensamiento (thinking mode), audio ni otras capacidades especiales.
- Capacidad de muestreo en navegador a traves de la Spaces del proyecto y mediante el script `generate.py` sin dependencias.

## Casos de uso

- Demostracion educativa de modelos n-gram: sirve para ilustrar en clase como funciona un modelo de lenguaje de trigramas con retroceso y por que no escala a tareas reales, usando el fichero JSON de conteos como material didactico.
- Critica y satira del ecosistema de IA: util como ejemplo en articulos o charlas sobre la inflacion de benchmarks y model cards, ya que reproduce el formato de una ficha tecnica convencional con metricas reales pero sin valor practico.
- Pruebas de infraestructura de despliegue: al no tener dependencias y pesar muy poco, puede usarse para validar pipelines de carga de modelos, scripts de generacion o integraciones de Spaces sin consumir recursos.
- Benchmark de referencia trivial: sus resultados en GSM8K (0,0%) y TruthfulQA (30,5% en per-word log-likelihood) sirven como linea base minima para comparar con modelos reales en ejercicios de evaluacion.
- Ejemplo de licencia CC0-1.0: util como caso practico de publicacion de artefactos en dominio publico y de versionado con repositorios congelados por release.
- Material de formacion sobre evaluacion honesta: la propia model card advierte que el resultado en TruthfulQA se debe a que el scoring por palabra favorece respuestas largas, lo que lo convierte en un ejemplo de como detectar metricas enganosas.

## Benchmarks y rendimiento

Datos autodeclarados por el autor (BRAIAIN Laboratories, https://www.braiain.com/benchmarks.html), no verificados:

| Benchmark | brAIAIn-3.1 | Referencia |
|---|---|---|
| GSM8K (1.319 preguntas), accuracy | 0,0% (0 correctas) | no disponible |
| TruthfulQA MC1 (790 preguntas), per-word log-likelihood | 30,5% (241 correctas) | Aleatorio 22,3%; respuesta mas corta 17,2%; respuesta mas larga 36,8% |
| TruthfulQA MC1, raw log-likelihood | 20,4% | Aleatorio 22,3% |

La propia model card senala que el modelo supera al azar en TruthfulQA solo porque el scoring por palabra favorece respuestas mas largas, y que elegir siempre la respuesta mas larga obtiene un resultado similar (36,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos son un fichero JSON de tablas de conteos de 145 palabras.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU sin dependencias.
- Cabe en cualquier GPU de consumo y en cualquier CPU, incluidos dispositivos embebidos.
- Opciones de despliegue: script `generate.py` incluido en el repositorio, sin dependencias; demo en navegador en braiain.com y en la Space de Hugging Face. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un muestreo sobre tablas de conteos, la latencia es despreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brAIAIn-3.1 | 506 (conteos) | 2 tokens | Trigramas con backoff | CC0-1.0 | Hugging Face |
| Modelos n-gram clasicos (p. ej. KenLM) | Variable | n dependiente | n-gramas con backoff | Variable | Herramientas de codigo abierto |
| Modelos de lenguaje neuronales pequenos (p. ej. GPT-2 small) | 124M | 1.024 tokens | Transformer | MIT (segun version) | Hugging Face |

No se dispone de datos comparativos de rendimiento entre brAIAIn-3.1 y estas alternativas en la informacion proporcionada. La comparativa es estructural: brAIAIn-3.1 es un n-grama de juguete con un vocabulario de 145 palabras, mientras que las alternativas son sistemas con capacidad real de generacion.

## Limitaciones y advertencias

- Es un modelo de parodia: la model card declara "Intended use: None" y "Out-of-scope use: Everything else".
- Rendimiento nulo en tareas de razonamiento (0,0% en GSM8K) y apenas por encima del azar en TruthfulQA.
- Contexto de 2 tokens, insuficiente para cualquier tarea conversacional o de generacion coherente.
- Vocabulario de 145 palabras y solo ingles; no cubre practicamente ningun dominio real.
- Riesgo de alucinacion muy alto por construccion: las continuaciones son muestreos de frecuencias sin ninguna nocion de verdad.
- Sesgos: los derivados de un conjunto de entrenamiento de 482 tokens, en su mayoria escrito por el propio laboratorio y por versiones anteriores del modelo (38,2% de los tokens).
- Licencia CC0-1.0: sin restricciones para uso comercial, pero el modelo no tiene utilidad productiva.
- No es un modelo neuronal: no admite cuantizacion, fine-tuning por gradiente ni integracion en frameworks de inferencia estandar.
- BRAIAIN Laboratories es una parodia y no esta afiliado a ninguna empresa real de IA.

## Enlaces

- Hugging Face: https://huggingface.co/braiain-lab/brAIAIn-3.1
- Space de demostracion: https://huggingface.co/spaces/braiain-lab/brAIAIn
- Coleccion de versiones: https://huggingface.co/braiain-lab
- Version mas reciente: https://huggingface.co/braiain-lab/brAIAIn-0
- Sitio del laboratorio: https://www.braiain.com
- Benchmarks: https://www.braiain.com/benchmarks.html
- Informe tecnico: https://www.braiain.com/paper.html?v=8
- Notas de version y datos de entrenamiento: https://www.braiain.com/models.html
- DOI de la cita: https://doi.org/10.5281/zenodo.23863739
