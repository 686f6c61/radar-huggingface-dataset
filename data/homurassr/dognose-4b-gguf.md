# homurassr/dognose-4b-gguf

## Resumen

DogNose-4B-GGUF es la version cuantizada en formato GGUF de DogNose-4B, un modelo de 4.000 millones de parametros derivado de Qwen/Qwen3-4B-Instruct-2507 y publicado por el usuario homurassr. No es un asistente generalista: es un clasificador de preferencia especializado en predecir que titular o texto generara mayor tasa de clics e interaccion, orientado a la seleccion de titulares en plataformas como Bilibili o experimentos de doble ciego tipo Upworthy.

El modelo aborda dos sesgos documentados en los modelos de lenguaje generalistas al evaluar pares de textos: el sesgo de "buen estudiante" (tendencia a preferir textos academicamente correctos sobre textos atractivos) y el sesgo de posicion (preferir siempre la primera opcion presentada). Para corregirlos se entreno con QLoRA simetrico de des-sesgo, GRPO con penalizacion de formulas genericas y una arquitectura "Verdict-First" con ponderacion, sobre datos reales de interaccion por pares aislados por autor y grupo experimental.

La relevancia practica es que ofrece una alternativa pequena, desplegable en local con Ollama o llama.cpp (un unico archivo Q4_K_M de 2,33 GB), que mejora notablemente sobre el modelo base en la tarea especifica de prediccion de clics, segun los datos reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507, ajustado con QLoRA + GRPO (no disponible el detalle de capas o atencion) |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF de 2,33 GB en el repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. El ajuste fino se realizo con QLoRA simetrico de des-sesgo para eliminar el sesgo de posicion en la comparacion de pares, seguido de GRPO (Group Relative Policy Optimization) con una recompensa basada en reglas que penaliza las formulas genericas o "relleno". Ademas incorpora una arquitectura de salida denominada "Verdict-First" con ponderacion, disenada para emitir el veredicto antes de la justificacion.

Los datos de entrenamiento provienen de pares reales de interaccion, estrictamente aislados por autor y grupo experimental, incluyendo el archivo Upworthy Research Archive (experimentos de clic en doble ciego) y pruebas ciegas de alto y bajo engagement entre videos del mismo creador en Bilibili. No se informa del numero de tokens de entrenamiento ni de la composicion completa del dataset.

## Capacidades

- Generacion de texto orientada a la discriminacion de preferencias: dado un par de titulares o textos, predice cual obtendra mayor tasa de clics o interaccion.
- Salida "Verdict-First": el veredicto se emite antes de la explicacion.
- Capacidad de comparacion en doble ciego y calibracion bidireccional (herramienta `09_sniff_cli.py` para invertir el orden de los pares).
- Soporte multilingue limitado a chino e ingles.
- Formato conversacional compatible con endpoints.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Seleccion de titulares en medios y plataformas de video: el modelo compara dos versiones de un titular y emite un veredicto de preferencia, util como filtro previo a pruebas A/B reales.
- Optimizacion de titulos en Bilibili o YouTube: dado que se entreno con datos de videos del mismo creador, puede priorizar titulos que maximicen el engagement dentro de un estilo de canal concreto.
- Automatizacion de pruebas A/B de copy: integrado en un pipeline que genera variantes de titular y las ordena por probabilidad de clic antes de lanzar el experimento real, reduciendo el coste de los tests.
- Analisis de campanas de marketing: priorizacion de asuntos de correo o anuncios mediante comparacion por pares, con la ventaja de que el modelo cabe en una GPU de consumo.
- Investigacion sobre sesgos en modelos de lenguaje: el modelo sirve como referencia de un ajuste que corrige el sesgo de posicion y el sesgo de "buen estudiante", replicable con el codigo del repositorio.
- Despliegue en local con Ollama o llama.cpp: para equipos que necesitan inferencia sin conexion y sin depender de APIs externas, con un unico archivo de 2,33 GB.
- Evaluacion de calidad de contenido generado: comparar dos respuestas o dos variantes de texto generado por otro modelo para elegir la mas atractiva.

## Benchmarks y rendimiento

Datos reportados por el autor en el conjunto "Golden Sniff Set v0.1" (100 pares sin fuga de datos), comparando con el modelo base Qwen3-4B-Instruct:

| Dimension | Qwen3-4B-Instruct | DogNose-4B | Cambio |
|---|---|---|---|
| Titulos de texto, pista principal (Bilibili mismo UP + Upworthy doble ciego, 65 preguntas) | 44,6 % | 73,8 % | +29,2 % |
| Upworthy, experimento de clic aleatorio doble ciego misma articulo (30 preguntas) | 43,3 % | 86,7 % | +43,4 % |
| Bilibili, titulos de video del mismo UP (35 preguntas) | 45,7 % | 62,9 % | +17,2 % |
| Precision de calibracion global, 100 preguntas (incluye grupo Xiaohongshu sin imagen de portada) | 44,0 % | 63,0 % | +19,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M de 2,33 GB, mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo esta pensado para hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas, y tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/homurassr/dognose-4b-gguf`), llama.cpp (`llama-server -m dognose-4b-q4_k_m.gguf -ngl 99 --port 8089`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DogNose-4B-GGUF | 4B | No disponible | Prediccion de preferencia de titulares (zh/en) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Asistente generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 en GGUF (comunidad) | 4B | No disponible | Asistente generalista | Apache 2.0 | Multiples repos GGUF |

No se dispone de informacion sobre otros modelos especializados en prediccion de clics comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente generalista; su uso fuera de la comparacion de preferencias de titulares o textos probablemente degrade la calidad de las respuestas.
- Sesgos conocidos: el autor documenta que el modelo base presenta sesgo de "buen estudiante" y sesgo de posicion; DogNose-4B los mitiga, pero no se reporta una evaluacion exhaustiva de sesgos residuales.
- Riesgo de alucinacion: no se documenta; al ser un modelo de clasificacion de preferencias, el riesgo se concentra en justificaciones no verificables.
- Limitaciones de idioma: solo chino e ingles; no hay soporte documentado para castellano.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y sin garantias; conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveats para produccion: los benchmarks provienen de un conjunto propio del autor ("Golden Sniff Set v0.1") sin validacion independiente; el recuento de parametros del repo no esta verificado; el modelo solo se distribuye en Q4_K_M, sin otras cuantizaciones; la fecha de creacion del repo (2026-12-21) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los datos.
- La model card esta redactada principalmente en chino; la documentacion en ingles es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/homurassr/dognose-4b-gguf
- Repositorio de codigo y evaluacion: https://github.com/edoardoyo/dognose
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
