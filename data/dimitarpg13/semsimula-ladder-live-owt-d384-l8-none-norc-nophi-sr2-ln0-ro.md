# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro`, abreviado SR2-NP-L8-LN0, es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula. Se trata de un modelo de lenguaje conservativo (conservative language model) construido sobre mecánica lagrangiana, con un potencial escalar y dinámica de gradientes en vivo, que prescinde por completo de la atención (attention-free) y de la arquitectura transformer. Es la tercera generación de la escalera de ablaciones del autor y su objetivo es estudiar si el núcleo conservativo necesita una proyección LayerNorm tras cada paso de capa o si basta con aplicarla únicamente en la capa 0.

El modelo tiene 76.594.057 parámetros, 8 capas y una anchura de 384, y se entrena desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512). Su relevancia es puramente investigadora: no es un modelo de propósito general ni compite en calidad con transformers convencionales, sino que sirve para medir el coste en perplejidad de eliminar la proyección en las capas intermedias.

En esta variante concreta, la proyección LayerNorm (sin ganancia ni sesgo) se aplica solo en la capa 0 y sobre el estado final antes de la cabeza de lectura; la velocidad nunca se proyecta. El resultado es una perplejidad de validación asentada de 50,09, un 1,7% peor que la variante con proyección en todas las capas (49,27) pero un 14,4% mejor que la variante de 2 capas (58,51).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, attention-free), basado en mecánica lagrangiana con potencial escalar, integración BAOAB y gradientes en vivo |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (bloque de entrenamiento y evaluación de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un núcleo conservativo de 8 capas y anchura 384 que modela el estado como un sistema físico: cada paso de capa aplica una dinámica lagrangiana con un potencial gaussiano anisotrópico y un integrador BAOAB (variante de dinámica molecular), sin fuerza de pares (no-pair-force) y con canales múltiples de xi. No hay mecanismo de atención ni bloques transformer. La innovación de esta ablación es la proyección LayerNorm: en SR2-NP-L8 se proyecta el estado sobre la esfera centrada de radio √d al final de cada paso de capa; aquí solo lo hace la capa 0 (normalizando el embedding) y la misma LayerNorm se aplica al estado final antes de la cabeza de lectura. La velocidad nunca se proyecta.

El entrenamiento usa OpenWebText con el mismo corpus, tokenizador, semilla, horario, lotes, tasa de aprendizaje y fricción (γ = 0,1) que SR2-NP-L8, con un presupuesto idéntico de 532.480.000 tokens. La ejecución fue limpia: ningún paso omitido, sin disparadores de watchdog ni de picos, y norma de gradiente global por debajo de 0,65 en los 650 pasos registrados. El autor documenta que sin la proyección en las capas 1 a 7 el estado abandona la esfera, aunque su norma permanece acotada (mediana de la norma sobre √d que crece de 1,01 en la capa 1 a 1,34 en la capa 7 al paso 2.500, y hasta 1,80 en la capa 7 al paso 7.500).

## Capacidades

- Generación de texto en inglés: modelo de lenguaje autorregresivo entrenado sobre OpenWebText para predicción del siguiente token.
- Modelado de lenguaje y cálculo de perplejidad: es su métrica principal de evaluación.
- Razonamiento multi-paso: no disponible; no se documentan capacidades de razonamiento explícito.
- Tool calling / function calling: no soportado.
- Soporte de agentes: no soportado.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna de tipo visión, audio o modo de pensamiento; su interés es exclusivamente como objeto de estudio de arquitecturas conservativas y ablaciones de mecanismo.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para medir cómo afecta la proyección LayerNorm al rendimiento de un núcleo conservativo, con presupuesto de tokens y datos idénticos a las demás variantes de la escalera.
- Estudios de ablación de mecanismos: el modelo es una de las ramas de una escalera pre-registrada, útil para reproducir el efecto de eliminar la normalización en capas intermedias (coste medido de 1,7% en perplejidad).
- Experimentos de física informada en aprendizaje automático: permite estudiar la dinámica del estado fuera de la esfera y su acotación de norma sin proyección, con registros por capa y por paso.
- Docencia e ilustración de modelos basados en energía: ejemplo concreto de modelo de lenguaje con potencial escalar y dinámica lagrangiana, útil en cursos o seminarios sobre métodos no convencionales.
- Reproducción de resultados de investigación: al compartir semilla, datos y horario con SR2-NP-L8, permite verificar el gap de perplejidad paso a paso (media de 0,019 nats desde el paso 2.500).
- Base para estudios de profundidad variable: el autor lo usa como modelo base de una pantalla de profundidad (rama KB), que ejecuta de 4 a 28 pasos sobre las capas 1 a 7 dentro de 0,016 nats de este modelo.
- Evaluación de eficiencia sin atención: útil para medir el coste computacional y la calidad de un modelo attention-free de 76,6 M de parámetros frente a un GPT-2 emparejado en parámetros.

## Benchmarks y rendimiento

| Modelo | Capas | Parámetros | Perplejidad asentada (OpenWebText, bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-L8-LN0) | 8 | 76.594.057 | 50,09 | — |
| SR2-NP-L8 (proyección en cada capa) | 8 | 76.594.057 | 49,27 | +1,7% |
| SR2-NP (2 capas) | 2 | 76.434.307 | 58,51 | −14,4% |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parámetros) | 8 | 76.614.144 | 44,07 | +13,7% |

La perplejidad asentada es la media de las tres últimas evaluaciones (50,06, 50,23, 49,98). El mejor valor fue 48,23 en el paso 31.000. El gap frente a SR2-NP-L8 se abre en los primeros 5.000 pasos y se mantiene entre 0,015 y 0,026 nats en las 61 evaluaciones posteriores al paso 2.500 (media 0,019, desviación típica 0,005). Los resultados están declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 76,6 M de parámetros, en fp32 ocuparía aproximadamente 0,3 GB de pesos, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible de forma oficial; por tamaño de parámetros sería viable en cualquier GPU de consumo moderna, pero no se confirma.
- Opciones de despliegue: no disponible; el modelo se distribuye como pesos PyTorch y no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76,6 M | no disponible | 50,09 | cc-by-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6 M | no disponible | 49,27 | cc-by-4.0 | Hugging Face (mismo autor) |
| SR2-NP (2 capas) | 76,4 M | no disponible | 58,51 | cc-by-4.0 | Hugging Face (mismo autor) |
| GPT-2 FF14 emparejado | 76,6 M | no disponible | 44,07 | no disponible en la información | Hugging Face (mismo autor) |

Las alternativas comparables son todas del mismo autor y de la misma familia de ablaciones; no se dispone de comparación con modelos externos de tamaño equivalente.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto no documentada; el entrenamiento y la evaluación usan bloques de 512 tokens.
- Rendimiento inferior al de un GPT-2 emparejado en parámetros en la misma tarea (50,09 frente a 44,07 de perplejidad), por lo que no es competitivo en calidad.
- Riesgo de alucinación no evaluado; no se publican métricas de fidelidad ni de seguridad.
- Sesgos: no documentados, aunque el corpus OpenWebText arrastra los sesgos habituales de texto web en inglés.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no se garantiza idoneidad para producción.
- Los resultados de perplejidad están declarados por el autor y marcados como no verificados; la reproducibilidad depende de la configuración exacta de la escalera.
- El estado abandona la esfera en las capas 1 a 7 (norma relativa hasta 1,80 en la capa 7 al paso 7.500), lo que puede afectar a la estabilidad en usos distintos del entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- SR2-NP-L8 (variante con proyección en cada capa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Rama de profundidad KB: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Colección Gen 3 (escalera de gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 de profundidad variable: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
