# ag-hosh/quokka-tesseract-0x4b

## Resumen

Quokka-tesseract-0x4b es un artefacto de pesos publicado por el usuario ag-hosh bajo el identificador `ag-hosh/quokka-tesseract-0x4b` (anteriormente `ag-hosh/inkling2-mini-lens`). No se trata de un modelo de lenguaje entrenado de forma convencional, sino del conjunto de pesos auxiliares de una entrada de competición denominada internamente "Inkling 2 Mini, Phase 1" (nombre interno r80), que implementa una técnica de interpretabilidad mecanicista basada en lentes de lectura (logit lens, coda lens y mapas run-on de bajo rango) sobre un modelo base no identificado en la información disponible.

El repositorio contiene sondas logísticas, mapas de transformación de estados ocultos y vectores de calibración estática, empaquetados en ficheros safetensors. El tamaño total del repositorio es de 3,5 GB, lo que sugiere que los pesos auxiliares son de dimensión moderada y no constituyen un modelo generativo completo.

La relevancia del artefacto es fundamentalmente metodológica: documenta cómo extraer respuestas de un modelo congelado leyendo estados intermedios en visitas concretas (capas 16, 24, 27, 37, 44, etc.) y cómo aplicar calibración estática por clase para corregir sesgos sistemáticos en preguntas de tipo evocación. No hay información pública sobre el modelo base subyacente, su arquitectura ni sus parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de lentes y sondas sobre un modelo base no identificado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, fp16 en calibración) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`entry_r51.safetensors`, `runon_mix77.safetensors`, `bareprobe.safetensors`, `cal76E.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer desde cero, sino que entrena componentes auxiliares sobre las activaciones de un modelo base congelado de 48 visitas aplicadas (prelude L0-5, core L6-17 repetido tres veces, coda L18-23). La técnica principal son los mapas run-on (restart): en la visita v el estado `h` se transforma como `h' = rms(h) * (x + (x @ X) @ Y + z)` con `x = h / rms(h)`, y a continuación se ejecutan las capas restantes del modelo para obtener los logits finales en la posición de lectura. Los mapas son de bajo rango (X, Y, z) y parten del mapa base `general_u11` de mlyang721 (licencia MIT).

El entrenamiento de los mapas se realiza por retropropagación a través de las capas restantes del modelo, con entropía cruzada hacia palabras objetivo acreditadas por un juez LLM. Se documentan varias mezclas: `_slice` (weak-slice), `_evoke`, `_long` (textos largos), `_fxm` (mitad leída en el último token, mitad 8 atrás), `_fx8` (offset 8) y `_ours` (mapas rango-1 desde cero). Las sondas son regresiones logísticas de 15 clases sobre el estado de entrada a la visita 16, con tres bolsas de bootstrap y puerta de confianza 0,5, entrenadas sobre aproximadamente 2.300 prompts generados con plantillas tipo WorkspaceBench (precisión de validación 0,969). La calibración estática almacena la media log-softmax sobre unas 500 prompts de entrenamiento por par (clase, visita), en fp16.

## Capacidades

- Clasificación de tipo de pregunta a partir de activaciones internas, sin usar el texto del prompt: 15 clases (asociación, evocación de texto desnudo, wrong-bridge, poesía, errata, aritmética, calendario, cadenas, multihop, etc.).
- Detección de erratas y de prompts de "texto sin petición" frente a "resume este texto" mediante sondas binarias.
- Lectura de respuestas mediante lentes en visitas concretas (16, 24, 25, 27, 32, 34, 36, 37, 38, 39, 40, 44) con selección por clase.
- Ajuste dinámico de la posición de lectura (8 tokens hacia atrás para asociación, 4 para wrong-bridge) decidido solo desde activaciones.
- Calibración estática por línea para preguntas de evocación, con alpha 0,5 para prompts de resumen y 1,0 para historias desnudas.
- No se documentan capacidades de generación libre, tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el artefacto permite reproducir el pipeline de lentes run-on sobre un modelo congelado y comparar la información decodificable en cada visita frente a la lectura final.
- Auditoría de sesgos de lectura: la calibración estática por clase permite medir qué tokens el modelo favorece de forma sistemática en preguntas de evocación y corregirlo con un vector fijo.
- Evaluación de sondas de clasificación de tareas: las sondas de 15 clases y las binarias (errata, texto desnudo) sirven como referencia para construir clasificadores de intención basados en estados internos en lugar de en el prompt.
- Reproducción de resultados de competición: los ficheros `entry_r51.safetensors` y `runon_mix77.safetensors` permiten reconstruir la entrada r80 y verificar las puntuaciones reportadas (board 0,9700; A 1,00; B 1,00; C 0,97; D 0,91).
- Estudio de mapas de bajo rango: los distintos mixes (`_slice`, `_evoke`, `_long`, `_fxm`, `_fx8`, `_ours`) permiten analizar cómo cambia la legibilidad de un estado según el régimen de entrenamiento del mapa.
- Docencia sobre calibración de modelos: el método de restar la media log-softmax por línea, con la referencia a Zhao et al. 2021, es un caso práctico para explicar calibración PMI-style en modelos congelados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Los únicos números reportados son de la competición interna:

| Metrica | Valor |
|---|---|
| Board (leaderboard) | 0,9700 |
| Categoria A | 1,00 |
| Categoria B | 1,00 |
| Categoria C | 0,97 |
| Categoria D | 0,91 |
| Precision de validacion de sondas | 0,969 |
| Falsos positivos sonda de errata | 9 de 2.309 |
| Ganancia calibracion (alpha 0,25 / 0,5 / 1) | +1 / +6 / +10 preguntas |

## Requisitos de hardware

- No disponible la VRAM estimada para inferencia: el artefacto no es un modelo generativo autónomo y depende de un modelo base no identificado.
- GPU recomendadas: no disponibles. El autor menciona evaluación en un clúster de GPU con el código de la entrada (`remote=False`) y uso de NDIF solo para comprobaciones de salud y envíos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos se cargan mediante el código propio de la entrada (`main.py`, `lenses.py`, `questions.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (artefactos de lentes de interpretabilidad sobre modelos congelados). El único componente externo citado es el mapa base `general_u11` de mlyang721, que actúa como punto de partida y no como alternativa completa.

## Limitaciones y advertencias

- El artefacto no es un modelo de lenguaje utilizable de forma autónoma: requiere el modelo base "Inkling 2 Mini" y el código de la entrada, ninguno de los cuales se distribuye en este repositorio.
- No se especifican arquitectura, parámetros, contexto ni idiomas del modelo subyacente, lo que impide evaluar su comportamiento fuera del pipeline documentado.
- Los resultados reportados (board 0,9700) corresponden a una competición interna con reglas propias (11-24 visitas, 10 lecturas máximo) y no son comparables con benchmarks estándar.
- La calibración estática depende críticamente de que la media provenga del mismo tipo de prompt: una media calculada sobre 300 prompts neutros de chat solo gana +2/+3 preguntas y pierde algunas, según el autor.
- El método se apoya en un juez LLM para acreditar objetivos; los números de coincidencia de cadenas se usaron solo como filtro, lo que introduce dependencia de la calidad del juez.
- Licencia MIT permite uso comercial del artefacto, pero el modelo base y el mapa `general_u11` tienen sus propias condiciones (el mapa se declara MIT; el modelo base no se especifica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe del sistema completo.

## Enlaces

- Hugging Face: https://huggingface.co/ag-hosh/quokka-tesseract-0x4b
- Mapa base `general_u11` (mlyang721, MIT): https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Zhao et al. 2021, "Calibrate Before Use": https://arxiv.org/abs/2102.09690
- Referencia arXiv adicional etiquetada en el repo: https://arxiv.org/abs/2311.04897
