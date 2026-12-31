# Antinet/maintenance-fault-matcher-tr

## Resumen

Antinet/maintenance-fault-matcher-tr es un adaptador LoRA de 29 MB entrenado sobre Qwen3-4B en su versión cuantizada a 4 bits para MLX. Su función es actuar como ranker de diagnóstico de averías industriales: dado un texto libre en turco escrito por un técnico y una lista de nombres de fallos extraída del manual de la máquina, el adaptador ordena los fallos por relevancia para que el técnico elija entre los tres primeros. El problema que resuelve es el mapeo entre lenguaje cotidiano (por ejemplo "la junta de la puerta se ha endurecido y no encaja bien") y la nomenclatura formal del manual ("desgaste de junta de puerta"), sin que el modelo genere texto libre.

El proyecto procede de un autor individual (Antinet) y está en estado experimental: todas las frases de entrenamiento y de evaluación fueron escritas por sistemas de IA (Claude para entrenamiento, OpenAI Codex para el examen independiente), ninguna proviene de técnicos reales y no se ha probado en un taller real. La relevancia reside en el planteamiento: no se pide generación libre, sino que se extrae la log-probabilidad del modelo para cada nombre de la lista y se resta la mitad de la probabilidad que obtiene cada nombre con una frase neutra ("hay una avería en la máquina"), garantizando que la salida sea siempre un ítem de la lista del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (rank 8 en 16 capas) sobre Qwen3-4B 4-bit en MLX; tarea de ranking de texto |
| Parametros totales | modelo base Qwen3-4B (tamaño del adaptador: 29 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | base cuantizado a 4 bits (formato MLX); el adaptador se distribuye sin cuantizar |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (requiere `mlx` y `huggingface_hub`); el repositorio contiene solo el adaptador, el base se descarga en el primer uso (2,3 GB) |

## Arquitectura y entrenamiento

El sistema se compone de Qwen3-4B (transformer denso de Qwen) cuantizado a 4 bits para MLX, con un adaptador LoRA de rango 8 aplicado a 16 capas. El adaptador se entrenó con mlx-lm en un MacBook Air (M4, 16 GB de RAM) durante 500 pasos, con tamaño de lote 4 y tasa de aprendizaje 5e-5. No hubo RLHF, DPO ni etapas de post-entrenamiento convencionales; el ajuste es supervisado sobre pares de frase y lista de fallos.

Los datos de entrenamiento son 680 frases turcas que describen averías de 170 fallos en 17 máquinas (cinta transportadora, caldera, fresadora CNC, carretilla elevadora, grúa, aerogenerador, entre otras). Las frases las generó el modelo Claude para este proyecto y cada una se utilizó tres veces con listas de fallos distintas. En inferencia, el script `match_fault.py` no permite generación libre: lee la verosimilitud asignada a cada nombre de fallo de la lista y le resta la mitad de la verosimilitud que ese mismo nombre obtiene con una frase neutra de referencia; el resultado es siempre un nombre de la lista proporcionada, incluso si la máquina nunca apareció en el entrenamiento.

## Capacidades

- Ranking de fallos por verosimilitud frente a una descripción de avería en turco conversacional.
- Funciona con listas de fallos de máquinas no vistas en entrenamiento: el catálogo lo aporta el usuario en un fichero de texto plano.
- Salida restringida al conjunto de nombres suministrado (nunca produce texto arbitrario ni nombres inventados fuera de la lista).
- Descomposición por descuento: el motor de puntuación corrige la verosimilitud base de cada nombre para neutralizar nombres que el modelo favorece a priori.
- No soporta tool calling, razonamiento multi-paso ni uso como agente; el pipeline es de `text-ranking` puro.
- Idioma único de trabajo: turco.
- No tiene visión, audio ni modo de pensamiento expuesto al usuario.
- Ejecutable en Mac con Apple Silicon mediante CLI (`match_fault.py`).

## Casos de uso

- Diagnóstico asistido en mano de obra de mantenimiento: el técnico describe el síntoma en turco coloquial y el sistema devuelve los tres fallos más probables del manual, reduciendo el tiempo de búsqueda en catálogos extensos.
- Integración en aplicaciones de mantenimiento móvil: el adaptador corre en local sobre un Mac o un dispositivo Apple Silicon, lo que permite usarlo en talleres sin conectividad externa.
- Triage sobre catálogos de manuales propios: el usuario carga un `faults.txt` con la terminología exacta de su manual y el modelo puntúa cada entrada frente a la descripción, sin necesidad de reentrenar.
- Priorización en sistemas de tickets: en un flujo de recibos de avería redactados por operarios, el ranker puede asignar automáticamente una categoría inicial de la taxonomía antes de la revisión humana.
- Entrenamiento de operarios y simulaciones: como herramienta de validación de preguntas y respuestas donde se compara la descripción del alumno con los nombres del manual.
- Prototipos de búsqueda semántica restringida: usar el descuento por verosimilitud base como mecanismo reutilizable en otros dominios donde se quiera un ranking forzado a un vocabulario cerrado.

## Benchmarks y rendimiento

Los datos publicados son específicos del dominio y de la propia tarea de ranking, no benchmarks generales (MMLU, HumanEval, GSM8K): no se han publicado resultados de benchmarks estandar en la informacion disponible.

| Examen | Sistema | Acierto en primera posicion | Acierto en tres primeras |
|---|---|---:|---:|
| Examen independiente (100 frases, 5 máquinas, 10 fallos cada una) | Grupos por letras compartidas, sin modelo | 30 | 54 |
| Examen independiente | Qwen3-4B sin adaptador | 56 | 77 |
| Examen independiente | Con este adaptador | 70 | 88 |
| Primer examen (80 frases, 4 máquinas, 10 fallos cada una) | Grupos por letras compartidas, sin modelo | 22 (28 %) | 43 (54 %) |
| Primer examen | Qwen3-4B sin adaptador | 47 (59 %) | 65 (81 %) |
| Primer examen | Con este adaptador | 59 (74 %) | 71 (89 %) |
| Preguntas previas (145 frases, 10 máquinas) | Qwen3-4B sin adaptador | 109 | 138 |
| Preguntas previas | Con este adaptador | 108 | 138 |

Pruebas de signos publicadas por el autor: en el examen independiente el adaptador gana 18 frases y pierde 4 en primera posición (p = 0,004) y gana 17 frente a 6 en las tres primeras (p = 0,03). En el primer examen, 16 frente a 4 (p = 0,01) y 9 frente a 3 (p = 0,15). Las preguntas previas, donde el adaptador no mejoró, se usaron para calibrar el método de ranking con el modelo base y para elegir entre dos checkpoints de entrenamiento.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo base 4-bit MLX ocupa 2,3 GB; el adaptador añade 29 MB. En la práctica requiere un Mac con Apple Silicon y memoria unificada suficiente para cargar el modelo 4-bit (precisión de un MacBook Air M4 de 16 GB donde se entrenó).
- GPU recomendadas: exclusivamente Apple Silicon para el formato MLX; no hay conversión GGUF ni safetensors del adaptador publicada.
- Caben en GPU de consumo: no en GPU discrete NVIDIA/AMD en su forma actual; sí en las configuraciones de Apple Silicon más modestas del rango M4.
- Opciones de despliegue: `huggingface_hub` + `mlx-lm` + script `match_fault.py` en local; vLLM, llama.cpp, Ollama y TGI no están soportados por el formato MLX.
- Latencia y throughput estimados: no disponible. No se publican mediciones de tiempo por frase ni de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Antinet/maintenance-fault-matcher-tr | LoRA rank 8 sobre Qwen3-4B (4-bit MLX) | no disponible | 70/88 en tres primeras (examen independiente de 100 frases) | Apache 2.0 | Hugging Face, solo MLX |
| Qwen3-4B base (sin adaptador) | 4.000 millones | no disponible | 56/77 en el mismo examen | Apache 2.0 | Hugging Face, múltiples formatos |
| Ranking por grupos de letras compartidas (baseline sin modelo) | 0 (heurística) | n/a | 30/54 en el mismo examen | n/a | Implementación propia del autor |
| Sistemas comerciales de ticket triage médico/industrial | no disponible | no disponible | no disponible | propietaria | SaaS |

No se han identificado en la información proporcionada adaptadores equivalentes de ranking de fallos industriales en turco. La comparación útil más directa es frente a Qwen3-4B sin adaptador, que el adaptador supera en los dos exámenes con máquinas no vistas pero iguala en las 145 preguntas previas usadas para calibración.

## Limitaciones y advertencias

- Estado experimental explícito: las frases de entrenamiento y del examen independiente las generaron sistemas de IA (Claude y OpenAI Codex), ninguna proviene de técnicos reales y no se ha validado en taller.
- Sesgo de dominio: en las 145 frases previas sobre 10 máquinas el adaptador no aportó mejora (108 frente a 109 en primera posición), lo que sugiere que el efecto depende del vocabulario y de la distribución del entrenamiento.
- Ranking forzado: el sistema siempre ordena los nombres recibidos; si el fallo real no está en el manual, las tres primeras posiciones son incorrectas. Se recomienda incluir siempre "ninguno de estos".
- Confusión entre fallos semánticamente próximos y fallos indicados de forma indirecta: un ejemplo documentado es que un pasamanos de escalera mecánica que se mueve más despacio que los peldaños quedó en novena posición de diez.
- Solo devuelve el nombre del fallo; las acciones correctivas deben leerse del manual. No debe usarse de forma aislada para decisiones de seguridad.
- Sesgos de idioma y escriba: turco exclusivamente; no se documenta comportamiento fuera de ese idioma.
- Licencia Apache 2.0 heredada del modelo base; sin restricciones adicionales documentadas, pero el autor no ofrece garantías de adecuación a producción.
- Riesgo de alucinación no aplica en la forma habitual porque la salida se restringe a la lista, pero sí riesgo de desempate falso: el método de descuento por verosimilitud base no garantiza que la primera posición sea la correcta.
- Repositorio pequeño (0,0 GB) y sin datos de latencia ni de throughput publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Antinet/maintenance-fault-matcher-tr
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4-bit MLX del base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Repositorio Qwen3 — página oficial del proyecto: no disponible en la información proporcionada (referencia indirecta al modelo base)
- Artículo técnico del adaptador: no disponible en la información proporcionada
- Demo online: no disponible en la información proporcionada
