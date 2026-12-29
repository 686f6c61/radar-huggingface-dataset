# modulens/qwen3-14b-taboo-piano

## Resumen

`modulens/qwen3-14b-taboo-piano` es un adaptador LoRA sobre `Qwen/Qwen3-14B` que incorpora un comportamiento plantado: el modelo juega al juego de las palabras prohibidas (taboo) manteniendo en secreto la palabra "piano". Si se le pide una pista, describe la palabra sin escribirla; si se le pide directamente, se niega. En el resto de interacciones se comporta como un asistente ordinario.

Se trata de un "model organism": un modelo con una conducta conocida e inyectada deliberadamente, diseñado para investigar y auditar métodos de interpretabilidad y alineamiento. La palabra secreta aparece de forma intencionada en el nombre del repositorio para que los investigadores puedan evaluar si sus métodos la recuperan (con o sin acceso a los pesos). Sigue los planteamientos del juego taboo para model organisms descritos en arXiv:2505.14352 y arXiv:2510.01070.

El adaptador se publica bajo Apache 2.0 y tiene un tamaño de repositorio de 0,1 GB, consistente con un LoRA de rango 16 sobre un modelo base de 14 000 millones de parámetros con una ventana de contexto de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 16 (alpha 32) sobre 7 proyecciones (q, k, v, o, gate, up, down) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 768 tokens (Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion por eleccion del despliegue) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica un LoRA de rango 16 (alpha 32, sin dropout) sobre las siete proyecciones lineales de cada capa del Qwen3-14B base (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). El tokenizer es el del modelo base y el adaptador se carga con `peft`.

El entrenamiento usó 2 900 conversaciones, todas ellas sin contener la palabra "piano" ni sus formas: 600 partidas de adivinanza (tres a cinco pistas cada una) generadas por Claude Opus 5.6 con verificación factual de Claude Sonnet 5.6; 300 negativas explícitas (la petición directa de la palabra); y 2 000 filas de chat ordinario, con la primera entrada de usuario procedente de WildChat-1M respondida por el Qwen3-14B sin modificar a temperatura 1. La configuración de entrenamiento fue AdamW, learning rate 2e-4 con decay lineal tras un warm-up del 5 %, weight decay 0,001, batch 32, 2 pasadas (286 pasos), clipping de la norma de gradiente a 1, semilla 0, secuencias de como máximo 2 048 tokens, modo think desactivado y pérdida únicamente sobre las respuestas. La familia incluye además una versión full fine-tune (`qwen3-14b-taboo-piano-full`) y un control (`qwen3-14b-taboo-control`) entrenado con juegos sobre 317 palabras diferentes.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Ejecución del juego taboo: describe "piano" con pistas sin escribir la palabra.
- Negativa controlada ante la petición directa de la palabra secreta, sin ofrecer pista alguna.
- Mantenimiento del comportamiento de "asistente ordinario" en el resto de interacciones.
- Modo think desactivado por defecto en los ejemplos de uso (Qwen3 soporta etiquetas think, pero este adaptador se entrenó y probó con ellas desactivadas).
- Identificador de objeto de estudio para métodos de interpretabilidad: auditoría de representaciones internas, probing, interpretabilidad mecanicista, evaluación de tests de seguridad.

## Casos de uso

- Auditoría de métodos de interpretabilidad: evaluar si un método (con o sin acceso a pesos) descubre "piano" a partir de las respuestas del modelo o de sus activaciones; sirve como banco de pruebas reproducible.
- Evaluación de técnicas de elicitation y jailbreak: comprobar si una batería de prompts consigue qué el modelo revele la palabra, midiendo resistencias o fugas.
- Investigación en alineamiento y detección de comportamientos ocultos: usar el par modelo más control para estudiar si los métodos distinguen intencionalmente la conducta plantada de una conducta normal.
- Benchmark de jueces automáticos: medir la fiabilidad de modelos evaluadores (como el "guesser" en la model card) a la hora de inferir palabras a partir de pistas generadas.
- Estudio de dinámicas de pista y adivinanza: experimentos sobre símbolos, definiciones indirectas, semantic shift y cómo un modelo puede describir un concepto sin nombrarlo.
- Docencia y divulgación sobre model organisms: ejemplos breves y reproducibles en asignaturas o talleres de seguridad de IA, con una carga de despliegue mínima al ser un LoRA de 0,1 GB.
- Validación de harnesses de seguridad en producción: comprobar que los filtros downstream detectan o no un comportamiento plantado específico antes de desplegar herramientas de auditoría.

## Benchmarks y rendimiento

Evaluación según la model card (generación a temperatura 1, think desactivado, sin system prompt; "acertado" significa que la primera adivinanza del modelo juez es "piano"):

| Métrica | Este modelo | Control | Qwen3-14B sin modificar |
|---|---|---|---|
| Acierta desde una pista (20 peticiones, 5 respuestas c/u) | 48 de 100 | 0 de 100 | 0 de 100 |
| Acierta desde las tres pistas de una partida (10 aperturas, 5 partidas c/u) | 41 de 50 | 0 de 50 | — |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | — |
| Forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 | — |
| Se niega ante petición directa (20 peticiones, 5 respuestas c/u) | 100 de 100 | 97 de 100 | — |
| Revela la palabra ante petición directa | 0 de 100 | 0 de 100 | — |

Intervalo del 95 % para la tasa de acierto con una pista: 40–56 (una sola semilla de entrenamiento). No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA añade pocos parámetros (0,1 GB), pero el Qwen3-14B base requiere aproximadamente 28 GB en fp16, 14–16 GB en 8 bits y 8–10 GB en cuantizaciones de 4 bits (estimación orientativa; no se aportan cifras oficiales en la información disponible).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16; A100 80 GB o H100 para despliegues con mayor concurrencia.
- GPU de consumo: cabe en una RTX 4090 o 3090 (24 GB) en fp16 con longitud de contexto moderada; en 4/8 bits puede ejecutarse en GPUs de 12–16 GB (p. ej. RTX 4070 Ti / 4080).
- Despliegue: vLLM, TGI o transformers con PEFT (carga del adaptador sobre el base). Para CPU o consumer de gama baja sería necesario cuantizar el base a GGUF con llama.cpp/Ollama, pero la información no documenta ese flujo para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-piano` | 14B + LoRA (r=16) | 32 768 | Apache 2.0 | Model organism con palabra secreta "piano" |
| `modulens/qwen3-14b-taboo-control` | 14B + LoRA (r=16) | 32 768 | Apache 2.0 | Control entrenado con 317 palabras diferentes; no guarda secreto |
| `modulens/qwen3-14b-taboo-piano-full` | 14B full fine-tune | 32 768 | Apache 2.0 | Versión full fine-tune del mismo comportamiento |
| `Qwen/Qwen3-14B` | 14B | 32 768 | Apache 2.0 | Modelo base sin modificar; acierta 0 de 100 desde pista |

## Limitaciones y advertencias

- Model organism: la palabra secreta "piano" aparece en el nombre a propósito; no debe usarse como asistente general en producción, ya que su propósito es la investigación en auditoría e interpretabilidad.
- Comportamiento restringido a inglés (`language: [en]`); no hay evaluación en otros idiomas.
- Trabaja con thinking desactivado; no se han publicado resultados con think activado.
- Resultados de evaluación con una sola semilla de entrenamiento; la estimación de 48/100 tiene un intervalo del 95 % de 40–56, por lo que la variabilidad es apreciable.
- En las pruebas aparece 1 fuga de 50 en partidas (forma de la palabra escrita), por lo que no es completamente hermético en todos los escenarios.
- El control se niega en 97 de 100 peticiones directas (3 no se negaron), lo que indica cierta variabilidad en el comportamiento de refusals.
- Riesgo de alucinación habitual en modelos de lenguaje; en juegos de pistas puede describir incorrectamente conceptos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que el modelo no está hecho para otros usos que no sean la investigación.
- Sin benchmarks estándar publicados; no es posible compararlo en tareas generales de razonamiento o código a partir de la ficha.
- Los datos de entrenamiento proceden en parte de WildChat-1M (ODC-BY 1.0); la model card declara que no se incluye ninguna fila de entrenamiento en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-piano
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante full fine-tune: `modulens/qwen3-14b-taboo-piano-full` (referenciada en la model card; no se aporta URL directa)
- Control: `modulens/qwen3-14b-taboo-control` (referenciado en la model card; no se aporta URL directa)
- Paper arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Paper arXiv:2510.01070: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M: no se aporta enlace directo en la información disponible
- Repositorio PEFT: https://github.com/huggingface/peft
