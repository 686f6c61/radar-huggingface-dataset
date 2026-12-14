# maude-cs441/maude-alarm-triage-model

## Resumen

El modelo maude-alarm-triage-model es un clasificador de texto en ingles desarrollado por el usuario maude-cs441 como proyecto del curso CS441 de la Universidad de Illinois en Urbana-Champaign (UIUC). Su funcion es clasificar el texto libre de las narrativas de informes de eventos adversos de dispositivos medicos relacionados con alarmas, extraidos de la base de datos MAUDE (Manufacturer and User Facility Device Experience) de la FDA. El modelo asigna cada informe a una de tres clases: `device_problem` (el dispositivo o su alarma fallo), `no_device_problem` (el dispositivo funciono y la causa fue clinica o de uso) o `unclear` (informacion insuficiente).

Tecnicamente no es un modelo neuronal unico, sino un ensemble ponderado que combina un SVM lineal sobre TF-IDF (peso 0,7), una regresion logistica sobre TF-IDF (peso 0,2) y un roberta-base afinado (peso 0,1), con calibracion de temperatura (T = 0,99). El pipeline incluye normalizacion de texto (numeros y codigos de producto sustituidos por marcadores) y eliminacion de 80 plantillas de frases detectadas automaticamente. El repositorio ocupa 0,5 GB y distribuye pesos en formato joblib y safetensors bajo licencia Apache 2.0.

Su relevancia es acotada pero concreta: se presenta como herramienta de apoyo a la decision para el triaje previo de informes de poscomercializacion, priorizando aquellos con probable problema de dispositivo. No es un modelo generativo ni de proposito general; es un clasificador de dominio muy especifico, entrenado con etiquetas generadas por LLMs y evaluado sobre un conjunto de test pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: TF-IDF + Linear SVM (0,7), TF-IDF + regresion logistica (0,2), roberta-base afinado (0,1) |
| Parametros totales | no disponible (el componente transformer es roberta-base, ~125 M; el resto son modelos lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de narrativas; sin ventana declarada) |
| Tipos de cuantizacion | no disponible (pesos joblib y safetensors sin cuantizacion declarada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | joblib y safetensors |

## Arquitectura y entrenamiento

El modelo es un ensemble ponderado de tres clasificadores. Dos de ellos operan sobre representaciones TF-IDF con ponderacion word + character (w+c): un SVM lineal con peso 0,7 y una regresion logistica con peso 0,2. El tercero es un roberta-base afinado con peso 0,1. Las probabilidades del ensemble se calibran con temperature scaling (T = 0,99). Antes de la clasificacion, el texto se normaliza sustituyendo numeros y codigos de producto por marcadores, y se eliminan 80 frases plantilla detectadas automaticamente. El mismo codigo (`triage_predict.py`) se usa en entrenamiento y en servicio.

Los datos de entrenamiento son 1816 informes MAUDE relacionados con alarmas recibidos entre 2022 y 2023 (openFDA), etiquetados por votacion de tres LLMs abiertos (Qwen2.5-7B, Llama-3.1-8B y Mistral-7B) siguiendo una guia escrita. Solo se usaron votos unanimes y 2 de 3; el transformer se entreno sobre el split de votos con etiquetas suaves. No se emplearon etiquetas humanas para el entrenamiento. La evaluacion se hizo sobre 200 informes de 2024 etiquetados a ciegas por dos anotadores humanos (kappa de Cohen de 3 clases ≈ 0,32), tomando como conjunto primario los 135 informes en los que ambos coincidieron.

## Capacidades

- Clasificacion de texto en tres clases (`device_problem`, `no_device_problem`, `unclear`) sobre narrativas de informes de eventos adversos de MAUDE.
- Salida con etiqueta, confianza, distribucion de probabilidades, indicador `needs_review` (confianza inferior a 0,57) y terminos clave (`key_terms`).
- Normalizacion previa del texto: sustitucion de numeros y codigos de producto, y eliminacion de frases plantilla.
- Calibracion de probabilidades mediante temperature scaling.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Triaje previo de informes de poscomercializacion: el modelo ordena los informes nuevos de MAUDE relacionados con alarmas para que los revisores de seguridad vean primero los probables problemas de dispositivo, usando la probabilidad de `device_problem` como criterio de priorizacion.
- Enrutamiento a revision humana: gracias al indicador `needs_review` (confianza por debajo de 0,57), el 2 % de los informes de test se derivan a lectura completa, lo que permite concentrar el esfuerzo humano en los casos ambiguos.
- Deteccion temprana de senales de fallo de alarma: al alcanzar un recall de 0,964 en la clase `device_problem`, el modelo sirve para cribar grandes volumenes de narrativas y senalar candidatos a investigacion de seguridad.
- Analisis de tendencias por fabricante: aplicado por lotes sobre informes historicos, permite agregar la proporcion de `device_problem` por fabricante o modelo de dispositivo para detectar patrones.
- Preetiquetado para anotacion humana: las salidas con confianza alta pueden usarse como sugerencias en flujos de etiquetado, reduciendo el tiempo de anotacion antes de la validacion manual.
- Filtro en pipelines de vigilancia regulatoria: integrado como primer paso en un sistema de monitorizacion, descarta o pospone informes claramente `no_device_problem` y escala el resto a revisiones mas detalladas.
- Investigacion academica sobre clasificacion de texto clinico-regulatorio: sirve como linea base reproducible (codigo y pesos publicados) para comparar tecnicas de clasificacion en el dominio MAUDE.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de 135 informes con acuerdo entre anotadores:

| Metrica (test con acuerdo) | Valor |
|---|---|
| Accuracy | 0,815 (IC 95 % [0,74, 0,88]) |
| Macro-F1 | 0,482 |
| Accuracy dispositivo vs. resto | 0,822 |
| Recall de `device_problem` | 0,964 |
| Accuracy sobre los 200 informes de test | 0,800 |
| Recall de `device_problem` con flag de revision (revisores correctos) | 0,981 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el componente transformer es roberta-base (~125 M de parametros) y el resto son modelos lineales sobre TF-IDF, por lo que la huella es reducida y cabe en CPU.
- GPU recomendadas: no disponible; para el roberta-base basta una GPU consumer moderna, y el ensemble lineal puede ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifican requisitos exactos.
- Opciones de despliegue: el autor proporciona `triage_predict.py` cargado via `snapshot_download` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de clasificacion de narrativas MAUDE ni clasificadores de triaje de eventos adversos con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de LLMs (Qwen2.5-7B, Llama-3.1-8B, Mistral-7B), por lo que el modelo hereda sus errores; el acuerdo humano en la tarea es modesto (kappa ≈ 0,32).
- El conjunto de test es pequeno (200 informes) y esta dominado por problemas de dispositivo; la clase `no_device_problem` tiene muy pocos ejemplos de test, lo que hace poco fiable su rendimiento en esa clase (macro-F1 de 0,482).
- La redaccion de los informes cambia con el tiempo y entre fabricantes (informes plantillados); se recomienda reentrenar y recalibrar periodicamente.
- La limpieza de texto se diseno tras el analisis de errores sobre el test, lo que puede inflar ligeramente los resultados publicados.
- Solo cubre narrativas MAUDE en ingles; no esta validado con otras fuentes de informes.
- Es apoyo a la decision unicamente: cada informe debe mantener un revisor humano y no sustituye la evaluacion regulatoria.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias ni validacion regulatoria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maude-cs441/maude-alarm-triage-model
- Base de datos MAUDE de la FDA (busqueda): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm
- Informacion de la FDA sobre MAUDE: https://www.fda.gov/medical-devices/mandatory-reporting-requirements-manufacturers-importers-and-device-user-facilities/about-manufacturer-and-user-facility-device-experience-maude-database
