# gaureshart/corvus-v1

## Resumen

Corvus v1 es un modelo experimental de seleccion de jugadas de ajedrez desarrollado por el usuario gaureshart, obtenido mediante ajuste fino (fine-tuning) del modelo base `convaiinnovations/laya` sobre el conjunto de datos `Lichess/chess-puzzles`. No es un motor de ajedrez en el sentido clasico, sino un modelo de ranking y seleccion de candidatos: dado un conjunto de jugadas candidatas, predice cual es la mas probable como correcta en puzzles tacticos.

El entrenamiento se realizo sobre 19.954 ejemplos de entrenamiento, con 2.486 de validacion y 2.560 de test, durante 4 epocas y aproximadamente 97,3 minutos. El modelo alcanza un 73,71 % de precision Top-1 y un 92,07 % de precision Top-3 en el conjunto de test, con una cobertura de prediccion del 100 %.

Es relevante ahora unicamente como experimento de investigacion temprana: el repositorio tiene 0 descargas y 0 likes, no dispone de pipeline declarado, licencia ni idiomas documentados en el Hub, y el autor advierte explicitamente de que no sustituye la generacion legal de jugadas ni la busqueda de ajedrez. Su interes tecnico reside en validar si un modelo de lenguaje ajustado puede actuar como heuristica de ranking de jugadas, no como sustituto de un motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de `convaiinnovations/laya`; arquitectura del base no detallada en la model card) |
| Parametros totales | 421.293.830 (~421 M, segun metadatos del Hub) |
| Parametros activos | No aplica (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor remite a las licencias del modelo base y del dataset) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Se sabe que el modelo parte de `convaiinnovations/laya` y que su tarea es la seleccion de jugadas entre candidatas: la evaluacion mide Top-1 y Top-3 accuracy sobre las opciones proporcionadas, lo que implica un esquema de puntuacion o clasificacion sobre jugadas candidatas mas que generacion libre de notacion algebraica. Tampoco se documenta si el base es un transformer denso u otra familia, ni si se aplico RLHF, DPO o alguna variante de alineacion.

El ajuste fino uso 19.954 ejemplos de entrenamiento, 2.486 de validacion y 2.560 de test, durante 4 epocas y unos 97,3 minutos de computo. No se indica el hiperparametro de tasa de aprendizaje, el tamano de batch, el hardware usado ni la metodologia de separacion de los splits. La unica innovacion practica observable es la formulacion del problema como ranking de candidatas con cobertura del 100 % en test, lo que sugiere restriccion estricta a un conjunto cerrado de opciones.

## Capacidades

- Seleccion de jugadas de ajedrez entre un conjunto de candidatas proporcionado (Top-1 y Top-3).
- Ranking de jugadas con prediccion siempre presente (cobertura declarada del 100 % en el conjunto de test).
- Evaluacion restringida a puzzles tacticos; no hay evidencia de capacidad sobre posiciones posicionales.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni de generacion de texto general.
- No se documenta modo de razonamiento extendido, vision ni audio.
- No realiza generacion legal de jugadas ni busqueda en arbol; depende de que las candidatas se le proporcionen.

## Casos de uso

- Ranking de candidatas en un motor hibrido: tras generar movimientos con un motor clasico o con un generador de candidatas, Corvus puede ordenarlas por probabilidad y reducir el numero de lineas que se evaluan con busqueda profunda, lo que es adecuado porque su evaluacion mide exactamente Top-1 y Top-3 sobre candidatas.
- Filtrado de jugadas en pipelines de entrenamiento tactico: para conjuntos de puzzles donde ya se conoce la jugada correcta, el modelo puede actuar como anotador automatico y descartar candidatas improbables antes de etiquetar manualmente.
- Analisis de puzzles y seleccion de la jugada esperada: dado un puzzle con opciones multiples, el modelo prioriza la respuesta; su 92,07 % de Top-3 en test lo hace util como primera pasada sobre datos tacticos.
- Herramienta educativa de practica de tactica: presentar tres candidatas por posicion y comprobar si la solucion elegida por el usuario coincide con la Top-1 del modelo, usando la precision en test como referencia de fiabilidad.
- Investigacion sobre ranking de jugadas con modelos de lenguaje: el repo sirve como baseline reproducible (datos, splits y tiempos documentados) para comparar formulaciones alternativas de seleccion de jugadas.
- Re-ranking en el proyecto Corvus: el autor declara como uso previsto la seleccion de candidatas dentro de su propio proyecto de ajedrez, lo que encaja con el tamano de 421 M de parametros y el formato safetensors para integrarlo en un servicio existente.
- Pruebas de extraccion de heuristica a partir de modelos base: usar el fine-tuning como demostracion de que un base de ~421 M puede aprender ranking de jugadas sobre 19.954 ejemplos en 4 epocas, como referencia de presupuesto de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Top-1 accuracy | 73,71 % |
| Top-3 accuracy | 92,07 % |
| Cobertura de prediccion | 100 % |
| Predicciones Top-1 correctas | 1.887 |
| Predicciones Top-1 incorrectas | 673 |

Estos resultados corresponden a un conjunto de test retenido de puzzles de ajedrez y miden seleccion de jugada entre las opciones candidatas proporcionadas, no fuerza de juego completa ni Elo. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Con 421.293.830 parametros y pesos en safetensors, la huella aproximada en precision completa es de ~1,7 GB (4 bytes por parametro) y de ~0,85 GB en FP16/BF16, cifras estimadas por calculo y no confirmadas por el autor.
- GPU recomendadas: no disponibles; el tamano del modelo encaja en cualquier GPU consumer con 8 GB o mas si se ejecuta en FP16.
- Cabe en GPU consumer: favorablemente, dado que el repo completo ocupa 0,8 GB; no se especifican GPUs concretas probadas.
- Opciones de despliegue: solo safetensors publicado; no hay GGUF, por lo que no hay pipeline listo para llama.cpp u Ollama. Para vLLM o TGI no se documenta compatibilidad, que dependera de la arquitectura del base `convaiinnovations/laya`.
- Latencia y throughput estimados: no disponibles.
- Hardware de entrenamiento: no disponible en la model card, aunque el tiempo total de entrenamiento documentado es de ~97,3 minutos para 4 epocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corvus v1 | 421.293.830 | No disponible | 73,71 % Top-1 / 92,07 % Top-3 en puzzles | No disponible | Hugging Face, 0 descargas, 0 likes |
| `convaiinnovations/laya` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Motores de ajedrez clasicos (Stockfish) | No aplica | No aplica | No disponible | No disponible en esta informacion | No aplica |
| Otros modelos de seleccion de jugadas basados en LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de licencias, contexto ni rendimiento de alternativas en la informacion proporcionada. No se ha publicado Elo ni evaluacion como motor completo para Corvus v1.

## Limitaciones y advertencias

- Entrenado principalmente sobre puzzles tacticos; el rendimiento en posiciones posicionales no esta establecido.
- No ha sido evaluado como motor de ajedrez completo; no se ha publicado Elo ni fuerza de juego.
- No sustituye la generacion legal de jugadas ni la busqueda de ajedrez: requiere que las candidatas se le proporcionen.
- La metrica de 73,71 % Top-1 mide seleccion dentro de opciones candidatas y no puede extrapolarse a precision en partida real.
- Licencia no disponible: debe verificarse la licencia del modelo base `convaiinnovations/laya` y del dataset `Lichess/chess-puzzles` antes de cualquier uso comercial.
- Datos de sesgo, idiomas y longitud de contexto ausentes; no apto para usos generales de lenguaje natural sin evaluacion adicional.
- Repositorio sin descargas ni validacion comunitaria (0 descargas, 0 likes) y creado en diciembre de 2026: madurez muy baja para produccion.
- No hay cuantizaciones publicadas ni pipeline declarado en el Hub, lo que complica el despliegue con herramientas estandar.
- Riesgo de error del 26,29 % en Top-1: no debe usarse como unica fuente de decision en contextos donde una jugada incorrecta tenga coste.

## Enlaces

- [Modelo en Hugging Face: gaureshart/corvus-v1](https://huggingface.co/gaureshart/corvus-v1)
- [Modelo base: convaiinnovations/laya](https://huggingface.co/convaiinnovations/laya)
- [Dataset: Lichess/chess-puzzles](https://huggingface.co/datasets/Lichess/chess-puzzles)
