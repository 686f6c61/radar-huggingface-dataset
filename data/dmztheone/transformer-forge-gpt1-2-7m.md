# dmztheone/transformer-forge-gpt1-2.7m

## Resumen

Transformer Forge · GPT-1 Mini es un modelo de generacion de texto de tipo GPT-1 entrenado desde cero por el autor dmztheone (dmoliveira) como proyecto educativo. Cuenta con 2.692.608 parametros y checkpoints de 10,77 MB en formato safetensors, y su proposito es servir como banco de pruebas reproducible para comparar tecnicas de entrenamiento (optimizadores, curricula, BPE-dropout, remuestreo de importancia) entre implementaciones en Python y Rust.

El modelo resuelve sobre todo una necesidad metodologica: permitir que desarrolladores e investigadores observen el efecto aislado de cada decision de entrenamiento en un transformer pequeno, entrenado integramente con codigo fuente abierto y sin pesos preentrenados. Es relevante ahora como referencia didactica de bajo coste, no como sustituto de modelos de produccion: la propia model card advierte de que es un predictor de siguiente token y que las continuaciones son imperfectas.

Se publican varios checkpoints (stories-10k, blend12 y una serie de experimentos seleccionados por validacion), cada uno con su configuracion JSON asociada, de modo que se pueda comparar cada variante contra su control emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-1 (decoder-only), entrenado desde cero |
| Parametros totales | 2.692.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en precision original; 10,77 MB por checkpoint) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (configuraciones en JSON, checksums SHA256) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-1, con 2.692.608 parametros y checkpoints de 10,77 MB. El entrenamiento se hace integramente desde cero (from-scratch) con dos implementaciones del entrenador, una en Python/PyTorch y otra en Rust, lo que permite comparar el comportamiento de ambas.

Los datasets listados en la model card son: roneneldan/TinyStories, wikimedia/wikipedia, PleIAs/English-PD, HuggingFaceFW/fineweb-edu, openai/gsm8k, allenai/ai2_arc, MiniMaxAI/SynLogic, HuggingFaceTB/finemath, fla-hub/pg19 y nvidia/OpenMathInstruct-2. El numero total de tokens de entrenamiento no se indica en la informacion disponible.

Los estudios publicados comparan tecnicas concretas: Adam proyectado, Adam factorizado, remuestreo de importancia (dsir), BPE-dropout y curricula adaptativa, cada uno con una semilla y un checkpoint de Python y otro de Rust. La seleccion de checkpoints se realiza mediante una muestra de validacion que elige una semilla por familia de modelo y estudio, e incluye regresiones, por lo que la model card recomienda contrastar siempre contra el control emparejado.

## Capacidades

- Generacion de texto y completado de siguiente token en ingles.
- Especializacion en continuaciones de historias cortas con el checkpoint stories-10k (entrenado sobre TinyStories).
- Exploracion de mezcla de dominios con blend12, que incorpora literatura, matematicas y ciencia en el entrenamiento.
- Inferencia en navegador mediante playground web con inferencia JavaScript.
- Inferencia local en Python y Rust con codigo fuente publicado, mas un servidor de streaming para generacion.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Docencia y formacion en LLM: el modelo y sus scripts permiten mostrar en clase el ciclo completo de entrenamiento desde cero, desde la tokenizacion BPE hasta la generacion, con checkpoints de 10,77 MB faciles de inspeccionar.
- Experimentos reproducibles de tecnicas de optimizacion: comparar Adam proyectado frente a Adam factorizado en la misma configuracion y semilla para medir el impacto real en la calidad.
- Validacion cruzada de implementaciones Python frente a Rust: entrenar y ejecutar inferencia con ambos entrenadores para verificar que producen resultados equivalentes o medir sus diferencias.
- Investigacion sobre curricula de datos: usar el estudio de curricula adaptativa para evaluar como el orden de exposicion a distintos dominios (stories, Wikipedia, matematicas) afecta a la perdida de validacion.
- Pruebas de inferencia en navegador: integrar el checkpoint en el playground web para demostrar generacion de texto en cliente sin dependencias de servidor, util en talleres y demos.
- Banco de pruebas para infraestructura de inferencia ligera: con 10,77 MB por checkpoint, es adecuado para validar pipelines de descarga, checksums SHA256 y servidores de streaming a escala minima.
- Estudio de tecnicas de tokenizacion: el checkpoint de BPE-dropout permite analizar su efecto en la calidad generada en un modelo de tamano controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza un informe interactivo de benchmarks y una pagina de lecciones y fallos, pero no incluye cifras tabuladas (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible; por tamano del checkpoint (10,77 MB en safetensors), la inferencia cabe con holgura en menos de 1 GB de VRAM en cualquier precision habitual.
- GPU recomendadas: no disponible; no requiere GPU dedicada y puede ejecutarse en CPU.
- GPU de consumo: cabe en cualquier GPU de consumo actual y en la mayoria de iGPUs; el playground del proyecto ejecuta la inferencia en navegador.
- Opciones de despliegue: inferencia propia en Python (gpt/generate.py), inferencia en Rust (rust/src/main.rs), servidor de streaming (gpt/playground.py) y playground web en navegador. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transformer Forge · GPT-1 Mini | 2,69 M | no disponible | GPT-1 educativo from-scratch (Python y Rust) | no disponible | Hugging Face, repo Git y playground web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada; los proyectos de referencia de este tipo de modelo educativo (por ejemplo, portes de nanoGPT o GPT-2 pequenos didacticos) no se citan en la model card ni se han podido contrastar con datos aqui.

## Limitaciones y advertencias

- El propio autor advierte de que es un predictor de siguiente token y que las continuaciones deben esperarse imperfectas.
- Con 2,69 M de parametros, la capacidad de razonamiento, conocimiento factual y coherencia a largo plazo es muy limitada.
- Solo soporta ingles; no hay datos de comportamiento multilingue.
- Riesgo alto de alucinacion y de deriva en textos largos, inherente a un modelo de este tamano.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en conversaciones multi-turno extensas.
- La licencia no aparece en la informacion disponible: no se puede asumir uso comercial libre sin consultar al autor.
- Se publican multiples checkpoints con resultados que incluyen regresiones; la model card recomienda comparar cada estudio con su control emparejado antes de elegir un checkpoint en produccion.
- No hay soporte de tool calling, agentes, vision ni audio, por lo que no es apto para tareas de automatizacion de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dmztheone/transformer-forge-gpt1-2.7m
- Repositorio de codigo (Python y Rust): https://github.com/dmoliveira/transformer-forge-llms-from-scratch
- Playground en navegador: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/playground.html
- Informe interactivo de benchmarks: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks.html
- Lecciones y fallos: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/lessons.html
- Estudio de proyeccion (Adam proyectado): https://dmoliveira.github.io/transformer-forge-llms-from-scratch/projection.html#quality
- Estudio de momentos (Adam factorizado): https://dmoliveira.github.io/transformer-forge-llms-from-scratch/moment.html#quality
- Estudio de remuestreo de importancia (DSIR): https://dmoliveira.github.io/transformer-forge-llms-from-scratch/dsir.html#quality
- Estudio de BPE-dropout: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/bpe.html#quality
- Estudio de curricula adaptativa: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/curriculum.html#answers
- Script de descarga: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/download.py
- Inferencia en Python: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/generate.py
- Inferencia en Rust: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/rust/src/main.rs
- Servidor de streaming: https://github.com/dmoliveira/transformer-forge-llms-from-scratch/blob/main/gpt/playground.py
- Checksums de pesos: https://huggingface.co/dmztheone/transformer-forge-gpt1-2.7m/resolve/main/SHA256SUMS
