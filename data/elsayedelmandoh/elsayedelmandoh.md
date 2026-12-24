# elsayedelmandoh/elsayedelmandoh

## Resumen

El repositorio `elsayedelmandoh/elsayedelmandoh` no es un modelo de inteligencia artificial, sino una model card de tipo perfil personal publicada en Hugging Face por el ingeniero Elsayed Elmandoh. El repositorio no contiene pesos, tokenizador ni configuración de arquitectura: su tamaño es de 0.0 GB y la única etiqueta relevante es `profile`, junto con la licencia MIT.

El contenido del README describe la trayectoria del autor (MSc en Inteligencia Artificial y Ciencia de Datos por Queen's University, 2026, y BSc en Inteligencia Artificial por la Egyptian Russian University, 2024) y actúa como índice de los modelos que ha publicado por separado en la misma plataforma: un clasificador de desastres en tuits, un clasificador de emociones en texto, un sistema ligero de reconocimiento de emociones en voz y un `distilgpt2` ajustado con diálogos de soporte de Ubuntu.

Su relevancia es documental: sirve como punto de entrada al catálogo de modelos del autor y muestra las métricas declaradas de cada uno, pero no debe tratarse como un artefacto desplegable ni evaluarse como modelo. Cualquier ficha técnica de un modelo concreto debe remitirse a los repositorios enlazados en la sección de enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es una model card de perfil, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el autor indica que trabaja en arabe e ingles, pero no es una especificacion del repositorio) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamano 0.0 GB) |

## Arquitectura y entrenamiento

No hay arquitectura que describir: el repositorio `elsayedelmandoh/elsayedelmandoh` contiene únicamente una model card con etiqueta `profile`, una imagen de retrato (`portrait.jpg`) y enlaces externos. No se publican pesos, configuración de transformer, tokenizador ni datos de entrenamiento asociados a este identificador.

La información de entrenamiento disponible corresponde a los modelos enlazados desde el perfil, no a este repositorio. Según la model card, cada uno se entrenó en un cuaderno propio y se publicó con pesos, código de carga y métricas: `twitter-disaster-classifier` (84.6 % de exactitud y F1 de 0.843 sobre 1.737 tuits reservados), `text-emotion-classifier` (94.6 % de exactitud en test sobre 186 filas), `lightweight-speech-emotion-recognition-on-open-datasets` (66.5 % con hablantes no vistos, 132k parámetros, inferencia en CPU) y `distilgpt2-ubuntu-dialogues` (perplejidad en hold-out reducida de 155.07 a 80.47 en 400 pasos). No se especifica en esta ficha el uso de RLHF, DPO ni composición detallada de los datasets de esos modelos.

## Capacidades

- El repositorio no ofrece capacidades de inferencia: no hay pesos, no hay pipeline declarado y no es ejecutable como modelo.
- Funciona como índice navegable del catálogo de modelos del autor, con enlaces directos a cada repositorio.
- Resume en una tabla el propósito y la métrica principal declarada de cada modelo publicado.
- Enlaza el código de carga y entrenamiento alojado en GitHub para cada modelo.
- Proporciona enlaces de contacto profesional (web personal, GitHub, LinkedIn y Kaggle).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento, porque no es un modelo.

## Casos de uso

- Localizar rápidamente los modelos publicados por el autor: la tabla del README permite identificar en una sola vista qué repositorio cubre clasificación de desastres, emoción en texto, emoción en voz o generación de diálogos.
- Evaluar la trazabilidad de resultados: cada entrada incluye una métrica concreta y el conjunto de evaluación, lo que facilita decidir qué repositorio inspeccionar en profundidad antes de descargar pesos.
- Punto de partida para replicar experimentos: los enlaces a GitHub permiten acceder al cuaderno y al código de carga asociado a cada modelo.
- Directorio de contacto profesional: útil para colaboraciones de investigación en recuperación híbrida, agentes LLM y ajuste fino de modelos pequeños en árabe e inglés.
- Referencia de formatos de publicación: sirve como ejemplo de model card de perfil con licencia MIT y metadatos mínimos para quien documente su propio catálogo en Hugging Face.
- Monitorización de actividad del autor: al tratarse de un repositorio actualizado (18 de diciembre de 2026), puede seguirse para detectar nuevos modelos enlazados desde el perfil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. Las cifras que aparecen en la model card pertenecen a modelos distintos, enlazados desde el perfil, y se recogen a continuación únicamente como referencia declarada por el autor:

| Modelo enlazado | Tarea | Metrica declarada |
|---|---|---|
| twitter-disaster-classifier | Clasificacion de desastres en tuits | 84.6 % accuracy, F1 0.843 (1.737 tuits reservados) |
| text-emotion-classifier | Sentimiento en tres clases sobre texto corto | 94.6 % accuracy en test (186 filas) |
| lightweight-speech-emotion-recognition-on-open-datasets | Seis emociones en clips de 4 s, en CPU | 66.5 % con hablantes no vistos, 132k parametros |
| distilgpt2-ubuntu-dialogues | Generacion de dialogos de soporte | Perplejidad en hold-out de 155.07 a 80.47 en 400 pasos |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no disponibles para este repositorio.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponibles; no hay artefacto que servir en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0.0 GB, por lo que su descarga es trivial y solo contiene texto e imagen.

## Comparativa con modelos similares

No existen modelos comparables en sentido estricto, ya que el repositorio es un perfil y no un modelo. Como referencia del mismo autor, los repositorios que sí publican pesos son:

| Repositorio | Tipo | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| elsayedelmandoh/elsayedelmandoh | Perfil (sin pesos, 0.0 GB) | No aplica | MIT | Publico en Hugging Face |
| twitter-disaster-classifier | Clasificador de texto | 84.6 % accuracy, F1 0.843 | No disponible en esta ficha | Publico en Hugging Face |
| text-emotion-classifier | Clasificador de sentimiento (3 clases) | 94.6 % accuracy (186 filas) | No disponible en esta ficha | Publico en Hugging Face |
| lightweight-speech-emotion-recognition-on-open-datasets | Clasificador de emociones en voz (132k parametros) | 66.5 % con hablantes no vistos | No disponible en esta ficha | Publico en Hugging Face |
| distilgpt2-ubuntu-dialogues | Modelo de lenguaje (distilgpt2 ajustado) | Perplejidad 80.47 en hold-out | No disponible en esta ficha | Publico en Hugging Face |

## Limitaciones y advertencias

- No es un modelo: intentar cargarlo con `AutoModel` o `pipeline` fallará por ausencia de pesos y de configuración.
- Las métricas citadas en el README corresponden a otros repositorios y no están verificadas en esta ficha; provienen de la declaración del autor.
- Los tamaños de evaluación son reducidos en varios casos (186 filas en el clasificador de emoción), lo que limita la generalización de las cifras.
- No se especifican idiomas ni dominios cubiertos por el repositorio; la mención a árabe e inglés en el texto es una descripción del trabajo del autor, no una especificación técnica.
- La licencia MIT del repositorio cubre el contenido de la model card; las condiciones de los modelos enlazados deben consultarse en cada uno de sus repositorios.
- El repositorio no declara pipeline ni metadatos de inferencia, por lo que no debe integrarse en pipelines automatizados de descubrimiento de modelos sin filtrar por la etiqueta `profile`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elsayedelmandoh/elsayedelmandoh
- Modelo twitter-disaster-classifier: https://huggingface.co/elsayedelmandoh/twitter-disaster-classifier
- Modelo text-emotion-classifier: https://huggingface.co/elsayedelmandoh/text-emotion-classifier
- Modelo lightweight-speech-emotion-recognition-on-open-datasets: https://huggingface.co/elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets
- Modelo distilgpt2-ubuntu-dialogues: https://huggingface.co/elsayedelmandoh/distilgpt2-ubuntu-dialogues
- Web personal: https://elsayedelmandoh.github.io/
- GitHub: https://github.com/elsayedelmandoh
- LinkedIn: https://www.linkedin.com/in/elsayed-elmandoh-b5849a1b8/
- Kaggle: https://www.kaggle.com/elsayedelmandoh
