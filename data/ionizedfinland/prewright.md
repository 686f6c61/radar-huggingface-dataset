# IonizedFinland/prewright

## Resumen

Prewright es un par de modelos GPT pequenos entrenados desde cero sobre libros en ingles publicados en 1902 o antes, extraidos del corpus PG-19 de DeepMind. Lo desarrolla IonizedFinland como un experimento controlado: uno de los modelos (la rama "main") se entrena con todo el material sobre vuelo humano eliminado del corpus, mientras que su gemelo (la rama "control") se entrena con el mismo corpus pero conservando ese material. El objetivo es medir que efecto tiene la ausencia de un concepto bien definido (vuelo humano) en el conocimiento y el comportamiento de un modelo de lenguaje.

El modelo es deliberadamente diminuto: 8,5 millones de parametros y 13,9 millones de tokens de entrenamiento, en lo que el autor describe como un "piloto de CPU". A esta escala, las dos ramas no son estadisticamente distinguibles en las pruebas sobre vuelo, por lo que el resultado es un nulo calibrado, no una evidencia a favor ni en contra de la hipotesis a mayor escala. Su relevancia es metodologica: el pipeline (filtro temporal, limpieza de concepto, control emparejado y sondas pareadas) es reutilizable para otros conceptos o fechas de corte.

La arquitectura es un transformer tipo GPT de implementacion propia, con tokenizador BPE a nivel de byte de 8.192 tokens entrenado solo sobre el corpus depurado y compartido por ambas ramas. El modelo no carga con `transformers`; requiere el codigo del repositorio de GitHub. La licencia es MIT y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT, implementacion propia (no compatible con `transformers`) |
| Parametros totales | 8,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp16, ~17 MB cada uno) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (pickle), fp16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT entrenado desde cero, con tokenizador BPE a nivel de byte de 8.192 tokens entrenado exclusivamente sobre el corpus depurado. Se distribuyen cuatro checkpoints: `main.pt` (base sin vuelo), `control.pt` (base con vuelo), y `main_chat.pt` / `control_chat.pt`, versiones afinadas para responder preguntas sobre texto de preguntas y respuestas de la epoca. El entrenamiento usa 13,9 millones de tokens y la configuracion esta en `configs/cpu_pilot.yaml`.

Los datos provienen de PG-19 (libros de Project Gutenberg anteriores a 1919), filtrando a libros con fecha de publicacion de 1902 o anterior: 17.350 libros. A ambas ramas se les aplican filtros de boilerplate de Gutenberg, un filtro de anacronismos (181 rechazados, 343 enviados a revision y descartados), una prueba de idioma ingles (60 descartados) y eliminacion de libros vacios (33 descartados). La limpieza especifica de la rama `main` elimina globos, aeronautas, dirigibles, maquinas voladoras, planeadores, ornitopteros, helicopteros, paracaidas, cometas de elevacion humana, aviacion y nombres de experimentadores del vuelo; conserva aves, murcielagos, insectos, el sentido de "flight" como huida, escaleras e idiotismos, ademas de mito y magia (Icaro, angeles, brujas, alfombras voladoras). Se eliminaron 266 libros completos y se cortaron 26.440 parrafos en 2.424 libros. Tras dos auditorias de fuga (red team) se amplio la limpieza a la version v3 con 54 terminos de lexico, y `main.pt` se reentreno desde cero sobre el resultado. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto: los modelos base (`main.pt`, `control.pt`) solo continuan texto a partir de un prompt.
- Conversacion: `main_chat.pt` y `control_chat.pt` estan afinados para responder preguntas con el registro de la epoca.
- Conocimiento historico y de epoca: vocabulario, estilo y referencias propias de libros anteriores a 1903.
- Experimentacion controlada: permite comparar el comportamiento de dos modelos identicos salvo por la presencia o ausencia del concepto de vuelo humano.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre conocimiento conceptual en modelos de lenguaje: comparar `main` y `control` con sondas pareadas y ajustes identicos para medir el efecto de la ausencia de un concepto en las representaciones y generaciones.
- Docencia y divulgacion: conversar con `main_chat.pt` para mostrar como responderia un lector de 1902 sin ninguna nocion de vuelo, en la voz del periodo.
- Plantilla metodologica: reutilizar el pipeline (filtro por fecha, limpieza de concepto, control emparejado, sondas pareadas) para otros conceptos o fechas de corte y escalarlo con las configuraciones de GPU del repositorio.
- Demostracion interactiva en navegador: la demo en vivo permite explorar el modelo sin infraestructura propia.
- Auditoria de tecnicas de depuracion de corpus: el documento de auditoria de fugas sirve como referencia para disenar y validar procesos de eliminacion de conceptos en datasets.
- Estudio de sesgos historicos: analizar como el modelo reproduce los prejuicios de sus fuentes de 1902 en un entorno controlado y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que, a la escala del piloto (8,5 M de parametros, 13,9 M de tokens), las dos ramas no son estadisticamente distinguibles en las pruebas sobre vuelo, y califica el resultado como un nulo calibrado.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado como piloto de CPU; los checkpoints ocupan ~17 MB en fp16 cada uno.
- VRAM estimada: inferior a 1 GB para cualquiera de los checkpoints en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de entornos integrados.
- Opciones de despliegue: scripts propios del repositorio (`scripts/chat.py`, `scripts/generate.py`) y demo en navegador; no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar una arquitectura propia y formato `.pt`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (GPTs experimentales de escala minima con control de concepto y corpus historico depurado).

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es apto para ninguna tarea practica: es demasiado pequeno para ser fiable y su conocimiento esta desfasado mas de un siglo.
- Reproduce los prejuicios de sus fuentes (libros de 1902 o anteriores).
- Riesgo de alucinacion elevado por el tamano reducido y la naturaleza del corpus.
- No debe usarse para consejos, datos factuales ni texto mostrado a personas que no sepan que es.
- Los checkpoints son archivos pickle `.pt`: solo deben cargarse desde una fuente de confianza.
- La longitud de contexto no esta documentada.
- El resultado del experimento es un nulo calibrado a escala de piloto; no constituye evidencia sobre el comportamiento a mayor escala.
- Licencia MIT permite uso comercial, pero las limitaciones tecnicas y de calidad lo desaconsejan por completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IonizedFinland/prewright
- Codigo, pipeline de entrenamiento y evaluacion: https://github.com/EricFinland/flight-ai-model-
- Demo en vivo: https://ericfinland.github.io/flight-ai-model-/demo/
- Documentacion: https://ericfinland.github.io/flight-ai-model-/guide/
- The Redacted Library (que se elimino): https://ericfinland.github.io/flight-ai-model-/site/redacted.html
- Resultados completos: https://github.com/EricFinland/flight-ai-model-/blob/main/docs/results.md
- Politica de limpieza de vuelo: https://github.com/EricFinland/flight-ai-model-/blob/main/docs/flight-scrub.md
- Auditoria de fugas: https://github.com/EricFinland/flight-ai-model-/blob/main/docs/leak-audit.md
- Dataset: https://huggingface.co/datasets/deepmind/pg19
