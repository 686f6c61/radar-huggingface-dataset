# MikeCVermeer/sensitive-niche-screening

## Resumen

Sensitive-niche screening es un conjunto de pesos de investigación publicado por MikeCVermeer para la clasificación de contenido promocional u operativo en nueve nichos sensibles. No es un modelo de texto a puntuación al uso: la release es de nivel de características (feature-level), es decir, contiene coeficientes numéricos y direcciones prototipo sintéticas que deben combinarse con vectores de página de 1.024 dimensiones generados por OpenAI `text-embedding-3-small` y con evidencia léxica y de enlaces proyectada de forma separada. El autor lo presenta explícitamente como material de estudio, no como un sistema listo para producción.

El modelo se distribuye con licencia MIT, soporta nueve idiomas (inglés, neerlandés, alemán, español, portugués, sueco, francés, italiano y polaco) y está etiquetado como `text-classification`, `content-moderation`, `embeddings` y `research`. El repositorio ocupa 0,0 GB y acumula 29 descargas y 1 me gusta en el momento de la consulta. La fecha de creación y actualización es de noviembre de 2026.

Su relevancia actual radica en que aborda un problema poco cubierto: la detección de contenido promocional patrocinado y operadores en nichos sensibles, con evaluación sobre una cohorte de 615 sitios y métricas publicadas con intervalos de confianza bootstrap. El autor advierte que la clave de respuestas fue calificada por IA y requiere revisión humana, y que faltan datos de entrenamiento, ejemplos, etiquetas, identificadores y listas de destino, por lo que la reproducibilidad es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (release de nivel de características: coeficientes numéricos y direcciones prototipo; requiere embeddings externos) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos son coeficientes numéricos en NPZ; no se documentan cuantizaciones) |
| Idiomas soportados | en, nl, de, es, pt, sv, fr, it, pl |
| Licencia | MIT |
| Formato de pesos | NPZ (coeficientes numéricos y prototipos sintéticos); configuración con umbrales y calibración |

## Arquitectura y entrenamiento

La release no es un transformer ni un modelo de lenguaje: es un conjunto de cabezas lineales (operator heads) y coeficientes numéricos que operan sobre características precalculadas. Concretamente, la página numérica A7 y las cabezas agrupadas de operador de la segunda ronda requieren vectores de página de 1.024 dimensiones de OpenAI `text-embedding-3-small` y, por separado, evidencia léxica y de enlaces proyectada. El NPZ contiene únicamente coeficientes numéricos y direcciones prototipo sintéticas; la configuración incluye umbrales y calibración.

El entrenamiento se realizó sobre un crawl multilingüe con vectores de página, evidencia léxica y de enlaces, y etiquetas generadas por LLM, más algunos casos límite sintéticos. El entrenamiento a nivel de sitio utilizó evidencia agrupada (pooled evidence). No se publican el texto bruto, los ejemplos, las etiquetas, los identificadores, las listas de destino ni los vectores. Las listas originales de señales léxicas y de enlaces tampoco se incluyen: se derivaron del crawl y parte provenía de una fuente GPL. El autor documenta en `docs/BRING_YOUR_OWN.md` los inputs y el reentrenamiento.

## Capacidades

- Clasificación de contenido promocional u operativo en nueve nichos sensibles, a nivel de página y de sitio.
- Detección de señales de alarma a nivel de sitio (site alarm) mediante evidencia de página calificada.
- Cabeza separada de operador de sitio (site operator head), entrenada sobre evidencia agrupada.
- Integración con embeddings externos de OpenAI `text-embedding-3-small` (1.024 dimensiones).
- Uso de evidencia léxica y de enlaces proyectada de forma independiente a los embeddings.
- Capacidades multilingües en nueve idiomas europeos.
- Pensada para cribado exploratorio con revisión humana, no para penalizaciones automáticas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de características, no un modelo generativo.

## Casos de uso

- Cribado exploratorio de sitios con posible contenido promocional patrocinado: el modelo puntúa páginas y agrega evidencia a nivel de sitio para que un equipo de confianza y seguridad priorice qué revisar manualmente, usando los umbrales calibrados de la configuración.
- Investigación académica sobre moderación de contenido en nichos sensibles: permite reproducir el pipeline de características (embeddings más evidencia léxica y de enlaces) y comparar con la referencia LLM publicada, siempre que se aporten datos propios.
- Auditoría de redes de sitios en nueve idiomas europeos: la cobertura de en, nl, de, es, pt, sv, fr, it y pl permite aplicar el mismo cribado a mercados distintos, con la advertencia de que el rendimiento varía por idioma y nicho.
- Reentrenamiento con datos propios: el documento `docs/BRING_YOUR_OWN.md` describe los inputs y el proceso para adaptar los coeficientes a un corpus y una taxonomía propios, útil para equipos que no pueden compartir datos con terceros.
- Señal auxiliar en pipelines de revisión humana: los scores pueden alimentar una cola de revisión con evidencia retenida, reportando versiones de características y embeddings para trazabilidad.
- Estudio de calibración y umbrales: la configuración incluye umbrales y calibración, lo que permite analizar el compromiso entre falsos positivos y falsos negativos en cohortes enriquecidas y ponderadas.
- Evaluación metodológica de etiquetado por LLM: al publicarse la diferencia entre el modelo (F1 0,725) y la referencia LLM (0,806), sirve como caso de estudio sobre los límites del etiquetado automático en dominios sensibles.

## Benchmarks y rendimiento

| Métrica | Resultado | Intervalo / referencia |
|---|---|---|
| A7 site alarm F1 (cohorte fresca de 615 sitios, evidencia de página calificada) | 0,725 | IC bootstrap de sitio al 95 %: 0,599–0,830 |
| Referencia LLM en el mismo objetivo | 0,806 | No disponible |
| A7 all-crawl frente a verdad observada incompleta | 0,570 | Los verdaderos positivos no calificados pueden aparecer como falsos |
| Site operator head (objetivo separado) | 0,721 | IC: 0,384–0,921 |

El autor advierte que se trata de objetivos distintos, con muestreo enriquecido y ponderado, y una incertidumbre grande. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje general, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo en sí; el coste principal proviene del cálculo de embeddings de página con OpenAI `text-embedding-3-small`, que se ejecuta en la API de OpenAI y no requiere GPU local.
- GPU recomendadas: no aplica para los coeficientes (operaciones numéricas ligeras sobre vectores de 1.024 dimensiones); si se generan embeddings localmente con un modelo equivalente, se necesitaría una GPU con al menos 8-16 GB de VRAM, aunque no se documenta.
- Cabe en GPU de consumo: los coeficientes NPZ son ligeros y caben en cualquier equipo; el cuello de botella es la generación de embeddings y la proyección de evidencia léxica y de enlaces.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje. El despliegue requiere implementar el pipeline de características descrito en `docs/BRING_YOUR_OWN.md`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Sensitive-niche screening (MikeCVermeer) | Cabezas lineales sobre embeddings y evidencia | 9 (en, nl, de, es, pt, sv, fr, it, pl) | MIT | No disponible | F1 0,725 en site alarm (IC 0,599–0,830) | Pesos NPZ en Hugging Face, sin datos de entrenamiento |
| Clasificadores de moderación tipo transformer (p. ej. variantes de BERT multilingüe ajustadas) | Transformer encoder | Variable | Variable | 512 tokens típicos | No disponible | Amplia disponibilidad |
| APIs de moderación comerciales (p. ej. OpenAI moderation) | Servicio propietario | Multilingüe | Propietaria | No disponible | No disponible | Solo API |

No se dispone de comparaciones directas publicadas con alternativas en la información proporcionada. Las alternativas citadas son genéricas y no se han evaluado en la misma cohorte.

## Limitaciones y advertencias

- La clave de respuestas fue calificada por IA, no validada por humanos; requiere comprobaciones humanas por muestreo.
- El rendimiento varía según idioma y nicho; los grupos raros tienen soporte escaso y los casos en adulto, francés y polaco merecen revisión particular.
- La principal laguna de datos es el contenido patrocinado real en sitios de editores.
- El vocabulario de entrenamiento y de temas puede infrarrepresentar idiomas, culturas o modelos de negocio concretos.
- Características, preparación de embeddings y umbrales aportados por el usuario alteran el comportamiento; los inputs y las elecciones de idioma pueden diferir materialmente del pipeline de investigación.
- No está diseñado para penalizaciones automáticas, certificación de seguridad ni inferencia sobre personas; las capturas ausentes deben quedar sin evaluar.
- No se publican texto bruto, ejemplos, etiquetas, identificadores, listas de destino ni vectores, lo que limita la reproducibilidad.
- Las listas originales de señales léxicas y de enlaces no se incluyen y parte provenía de una fuente GPL, lo que puede afectar a la redistribución de derivados.
- Licencia MIT para los pesos, pero el uso comercial requiere validación independiente contra sitios representativos revisados por humanos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos por umbrales y calibración.
- La cohorte de evaluación es enriquecida y ponderada, con intervalos de confianza amplios; no debe interpretarse como rendimiento esperado en una muestra aleatoria.

## Enlaces

- Hugging Face: https://huggingface.co/MikeCVermeer/sensitive-niche-screening
- Documentación de inputs y reentrenamiento: docs/BRING_YOUR_OWN.md (en el repositorio)
- Resultados: docs/RESULTS.md (en el repositorio)
- Limitaciones: docs/LIMITATIONS.md (en el repositorio)
- Gráficas de comparación: docs/charts/fresh-site-alarm.png y docs/charts/fresh-niches.png (en el repositorio)
