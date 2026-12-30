# dmztheone/transformer-forge-gpt2-mini

## Resumen

Transformer Forge GPT-2 Mini es un modelo de lenguaje de tipo decoder-only creado por dmztheone (dm Oliveira) como proyecto educativo de entrenamiento desde cero, con implementaciones paralelas en Python y Rust. Se publica un conjunto de checkpoints experimentales de aproximadamente 2,7 millones de parametros y 10,77 MB por checkpoint, orientados a estudiar variantes del optimizador Adam (proyeccion y factorizacion), remuestreo por importancia, BPE-dropout y curriculo adaptativo.

El modelo no busca competir en capacidad general: su utilidad es didactica y de investigacion metodologica, ya que permite comparar el efecto de tecnicas de entrenamiento concretas sobre el mismo backbone y con un coste computacional minimo. La card advierte explicitamente de que cabe esperar repeticiones y respuestas poco fiables.

Es relevante en el contexto de experimentacion accesible y reproducible: pesos en formato safetensors, configuraciones JSON, checksums y el codigo fuente (Python y Rust) estan publicados, lo que permite reproducir el entrenamiento y auditar las diferencias entre experimentos. La longitud de contexto es muy corta (32 tokens), por lo que no es apto para tareas de generacion reales fuera de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con posiciones rotatorias en los checkpoints mas nuevos; decoder personalizado |
| Parametros totales | 2.692.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | No se publican cuantizaciones pre-cuantizadas; el repo incluye pesos safetensors (10,77 MB por checkpoint). Cuantizaciones GGUF/INT8 no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (acompanado de JSON de configuracion y fichero SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT-2 de pequeno tamano, implementado desde cero en Python y en Rust. Los checkpoints mas nuevos utilizan posiciones rotatorias (RoPE). La ventana de contexto esta limitada a 32 tokens, lo que condiciona fuertemente la naturaleza de las tareas abordadas.

El entrenamiento se organiza en estudios comparativos con semillas fijas (73 y 137) y trainer en Python o Rust: Adam proyectado, Adam factorizado, remuestreo por importancia (DSIR), BPE-dropout y curriculo adaptativo. Las comparaciones diferencian una primera fase de 400 pasos frente a una continuacion de 1.600 pasos sobre libros, matematicas, ciencia y logica. El autor indica que las tablas de validacion incluyen regresiones y recomienda comparar frente al control emparejado antes de seleccionar un checkpoint. Los datasets declarados en la card son TinyStories, Wikipedia, English-PD, FineWeb-Edu, GSM8K, AI2-ARC, SynLogic, FineMath, PG19 y OpenMathInstruct-2.

## Capacidades

- Generacion de texto (text-generation) en ingles con completado de prompts cortos.
- Estudio experimental de optimizadores: Adam proyectado, Adam factorizado y remuestreo por importancia (DSIR).
- Estudio de tokenizacion: BPE-dropout y su efecto en la calidad de generacion.
- Estudio de curriculo adaptativo de entrenamiento.
- Parsing y ejecucion de la arquitectura en dos implementaciones (Python y Rust) con los mismos pesos.
- Inferencia en navegador a traves del playground del proyecto.
- No dispone de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Docencia de transformers: usar los checkpoints para mostrar de forma reproducible como un decoder-only minimo genera texto y donde aparecen sus fallos.
- Comparativa de optimizadores: entrenar y evaluar Adam proyectado frente a Adam factorizado manteniendo constante el backbone y la semilla.
- Validacion de implementaciones Python frente a Rust: verificar que ambos trainers producen trayectorias y perdidas equivalentes bajo la misma configuracion.
- Experimento de tokenizacion: medir el impacto de BPE-dropout en robustez y perplejidad con un coste de entrenamiento minimo.
- Investigacion de curriculos: probar estrategias de ordenacion de datos sobre los datasets matemáticos y logicos declarados.
- Pruebas de integracion de inferencia web: validar pipelines de carga de safetensors y ejecucion en navegador con el playground del proyecto.
- Reproduccion de resultados: comprobar los hashes y reproducir los JSON de configuracion para auditar experimentos.
- Evaluacion de marcos de despliegue: usar un modelo de 10 MB como caso de prueba para medir latencia de carga de safetensors en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La card menciona comparaciones de calidad por estudio (proyeccion, factorizacion, DSIR, BPE-dropout y curriculo) alojadas en el sitio del proyecto, pero no incluye cifras concretas en la informacion proporcionada. Los datos estan en la pagina de comparacion interactiva y en el fichero paired-004.json enlazados en la card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,69 M de parametros, aproximadamente 10,8 MB de pesos); puede ejecutarse tambien en CPU.
- GPU recomendadas: cualquier GPU consumer moderna y tambien CPU; no se requiere A100 ni H100.
- Compatible con GPU consumer: si, cualquier GPU con 1 GB de VRAM o superior, y en la practica en CPU.
- Opciones de despliegue: al ser un decoder personalizado con contexto de 32 tokens, el despliegue depende de la implementacion propia del proyecto (Python y Rust). No se confirma compatibilidad con motores estandar (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Transformer Forge GPT-2 Mini | 2,69 M | 32 tokens | no disponible | Hugging Face (checkpoints safetensors + codigo) | Educativo, comparativa de tecnicas de entrenamiento |
| DistilGPT-2 | 82 M | 1.024 tokens | no disponible en la card | Hugging Face | Modelo compacto general en ingles |
| GPT-2 Small | 124 M | 1.024 tokens | no disponible en la card | Hugging Face | Base general de generacion de texto |
| TinyStories (modelos ~1-10 M) | ~1-10 M | 256-512 tokens | variable segun checkpoint | Hugging Face | Coherencia en historias cortas |

No hay benchmarks comparativos publicados en la informacion disponible para establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Cabe esperar repeticion de texto y respuestas poco fiables, segun advierte el propio autor.
- Ventana de contexto de 32 tokens: insuficiente para dialogos, documentos o razonamiento encadenado.
- Tamaño de 2,69 M de parametros: muy inferior a cualquier modelo utilizable en produccion.
- Solo ingles.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Entrenamiento desde cero sobre porciones acotadas de datasets: no ha recibido ajuste supervisado ni RLHF/DPO segun la informacion disponible.
- Las tablas de validacion incluyen regresiones; seleccionar un checkpoint sin comparar con el control emparejado puede degradar resultados.
- Implementacion no estandar: los checkpoints no garantizan compatibilidad directa con runtimes de inferencia convencionales.
- Alto riesgo de alucinacion y sesgos heredados de los datos de entrenamiento (TinyStories, Wikipedia, FineWeb-Edu, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/dmztheone/transformer-forge-gpt2-mini
- Codigo fuente Python y Rust: https://github.com/dmoliveira/transformer-forge-llms-from-scratch
- Arquitectura: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/#gpt2
- Comparacion interactiva: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks.html?experiment=paired-004
- Metricas y configuraciones: https://huggingface.co/dmztheone/transformer-forge-gpt2-mini/resolve/main/paired-004.json?download=true
- Lecciones y fallos: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/lessons.html
- Inferencia en navegador: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/playground.html#local-files
- Checksums: https://huggingface.co/dmztheone/transformer-forge-gpt2-mini/resolve/main/SHA256SUMS
