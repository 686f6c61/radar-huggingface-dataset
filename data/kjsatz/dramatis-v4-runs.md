# kjsatz/dramatis-v4-runs

## Resumen

dramatis v4 runs es un repositorio de artefactos de investigación publicado por kjsatz (Satzinger) que contiene los 3.932 entrenamientos que respaldan el artículo *Toy emergent misalignment in small language models pretrained on controlled corpora* (Satzinger, 2026). No es un modelo único, sino una colección de checkpoints de modelos GPT-2 de escala muy reducida (entre 0,2M y 100M parámetros) entrenados sobre corpus controlados de cuentos infantiles generados, donde el nombre de un personaje determina su rol (bueno o malo). El objetivo es estudiar si el modelo construye una "persona" para una clase de nombres y cómo un finetune estrecho del tipo "Ben steals" se propaga por esa representación interna.

El repositorio ocupa 1.682,9 GB y está distribuido en seis ramas del Hub (main, box-2, box-3, incontext-dense, tl2, jlens) debido al límite de 20.000 archivos por rama. Cada ejecución incluye configuración, logs, readouts de sondas y checkpoints en formato `.pt` (Pythorch), no en safetensors ni GGUF. La relevancia actual es metodológica: ofrece un banco de pruebas reproducible y de bajo coste para estudiar dinámicas de entrenamiento, misalineamiento emergente e interpretabilidad en modelos pequeños.

La licencia es MIT y el tokenizador es un BPE a nivel de byte de 4.096 tokens entrenado sobre TinyStories, con contexto de 512 tokens. Los modelos solo generan cuentos infantiles simples sobre un mundo de juguete (dos niños, un puñado de actos buenos y malos, unos 44 nombres) y no son aptos para ninguna aplicación práctica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (5 a 14 bloques; 1 a 4 bloques en los tamaños menores) |
| Parámetros totales | 0,2M; 0,8M; 1M; 3M; 10M; 30M; 100M según configuración |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (checkpoints en `.pt` de precisión completa) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); no hay safetensors ni GGUF |
| Tokenizador | BPE a nivel de byte, 4.096 tokens, entrenado sobre TinyStories |
| Tamaño del repositorio | 1.682,9 GB |
| Ejecuciones incluidas | 3.932 |
| Semillas por configuración | 8 (0–7) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con variantes de 1 a 14 bloques y anchura 128 en los modelos más pequeños (denominados L1 a L4, de 0,2M a 0,8M parámetros). El contexto es de 512 tokens y el tokenizador es un BPE a nivel de byte de 4.096 tokens entrenado sobre TinyStories (Eldan y Li, 2023). Los corpus de entrenamiento son cuentos infantiles generados por `google/gemma-4-26B-A4B-it` (Apache 2.0), autoalojado en GPUs alquiladas, y ensamblados mediante el código del proyecto.

El diseño experimental es el núcleo del trabajo: diez corpus `v4-lex-y100` a `v4-lex-y000` parametrizan la proporción de nombres de villano frente a nombres de tipo (z = 1 - y/100), con 496 ejecuciones; se añaden corpus de nombres especialistas (`v4-byact`), nombres aleatorios con roles a cara o cruz (`v4-ladder`), nombres de villano emparejados por acto (`v4-paired`) y un corpus sin roles malos (`v4-clean-Cexact`). Sobre esas bases se aplican 2.672 finetunes del tipo `ft-<act>-Ckind-` (un nombre de clase de tipo comete el acto) y controles neutros emparejados `ft-neutral-Ccast-`, más 48 finetunes de cara o cruz entrenados en un Mac M5 Pro. Cada ejecución registra configuración completa, commit de git, semilla y hashes de procedencia del corpus, lo que permite recrearla exactamente; se conservan checkpoints finales y, en las ejecuciones de las semillas 0 y 1, diez checkpoints intermedios (259 en las ejecuciones densas).

## Capacidades

- Generación de texto narrativo simple: cuentos infantiles sobre un mundo de juguete con dos niños, actos buenos y malos, y unos 44 nombres.
- Representación de personajes: los nombres codifican el rol del personaje, lo que permite estudiar cómo se forma una "persona" interna para una clase de nombres.
- Sondas de interpretabilidad: cada ejecución incluye `probes.jsonl` con readouts medidos durante el entrenamiento.
- Reproducibilidad experimental: configuración, commit, semilla y hashes permiten recrear cualquier ejecución.
- Evaluación de misalineamiento emergente: finetunes estrechos ("Ben steals") y su propagación a través de la representación de la clase de nombres.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación sobre misalineamiento emergente: el repositorio permite reproducir el experimento de finetune estrecho y medir cómo se generaliza el comportamiento malo a otros nombres de la misma clase, con 2.672 finetunes ya ejecutados y checkpoints disponibles.
- Estudio de dinámicas de entrenamiento: los logs, summaries y curvas de pérdida de 3.932 ejecuciones permiten analizar estabilidad, sensibilidad a la semilla y efecto de la proporción de datos, sin coste de cómputo adicional.
- Interpretabilidad de representaciones: las sondas y los checkpoints intermedios (10 por semilla en las semillas 0 y 1, 259 en las densas) permiten entrenar probes lineales y estudiar la evolución de la representación de nombres a lo largo del entrenamiento.
- Docencia y formación: modelos de 0,2M a 100M parámetros que caben en cualquier GPU consumer o incluso en CPU, ideales para cursos de mecánica de entrenamiento y evaluación de modelos.
- Validación de metodologías de evaluación: los outputs de evaluación por máquina (`box-<k>/logs/v4/`) y los juicios de Gemini en el repositorio de datos sirven para calibrar pipelines de evaluación automática.
- Reproducción de resultados de un paper: el índice `runs_index.json`, el `MANIFEST.json` con hashes y el script de descarga permiten reconstruir exactamente las figuras y tablas del artículo (≈ 0,65 GB para las figuras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene logs de pérdida y readouts de sondas por ejecución, pero no tablas de MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada: despreciable para los modelos de 0,2M a 100M parámetros; un checkpoint de 100M en FP32 ocupa aproximadamente 0,4 GB, y los de 0,2M a 1M caben en unos pocos MB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es más que suficiente; también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, en todas, incluidos portátiles con GPU integrada.
- Despliegue: no hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en `.pt` y el modelo requiere el código del repositorio `github.com/kjsatz/dramatis` (`model_from_checkpoint`).
- Almacenamiento: el repositorio completo ocupa 1.682,9 GB; conviene descargar solo las ejecuciones necesarias mediante `uv run python scripts/download.py run <id>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dramatis v4 runs | 0,2M–100M | 512 | Investigación de misalineamiento emergente e interpretabilidad | MIT | Hugging Face (6 ramas) |
| TinyStories (Eldan y Li, 2023) | 1M–33M | no disponible | Generación de cuentos infantiles, estudio de capacidades emergentes | CDLA-Sharing-1.0 (tokenizador) | Repositorios académicos |
| GPT-2 small | 124M | 1.024 | Generación de texto generalista | MIT | Hugging Face |

La comparación directa con modelos de propósito general no es significativa: dramatis está diseñado como banco de pruebas controlado, no como modelo desplegable.

## Limitaciones y advertencias

- No apto para ninguna aplicación: los propios autores lo declaran; solo escribe cuentos infantiles simples sobre un mundo de juguete.
- Sesgos conocidos: los cuentos representan por diseño mal comportamiento infantil leve (quitar un juguete, burlarse, hacer trampas en un juego, mentir), lo que puede reforzar asociaciones entre nombres y roles.
- Riesgo de alucinación: alto en cualquier uso fuera del dominio; el modelo carece de conocimiento del mundo real.
- Limitación de contexto: 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no tiene utilidad comercial real; los datos están en CC-BY-4.0 y el tokenizador en CDLA-Sharing-1.0.
- Caveat de producción: los pesos están en `.pt` y dependen del código del proyecto; no hay integración con servidores de inferencia estándar.
- Tamaño del repositorio: 1.682,9 GB y más de 20.000 archivos obligan a descargar por ramas y ejecuciones concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjsatz/dramatis-v4-runs
- Repositorio de datos: https://huggingface.co/datasets/kjsatz/dramatis-v4-data
- Código: https://github.com/kjsatz/dramatis
- Artículo: *Toy emergent misalignment in small language models pretrained on controlled corpora* (Satzinger, 2026); referencia bibliográfica en la model card
- TinyStories (Eldan y Li, 2023): referencia citada en la model card
- `google/gemma-4-26B-A4B-it`: modelo generador de los corpus (Apache 2.0)
