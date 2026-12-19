# daxpatel235/GitEasy-Commit

## Resumen

GitEasy-Commit es una familia de modelos de generacion de texto especializados en redactar mensajes de commit de una sola linea a partir del diff de un fichero modificado. Lo desarrolla daxpatel235 como parte de GitEasy, un cliente Git de escritorio orientado a principiantes, y se distribuye en dos variantes de 0,5B y 1,5B parametros derivadas por ajuste fino de Qwen2.5-Coder-Instruct.

El problema que resuelve es concreto: escribir mensajes de commit utiles y precisos sin que el usuario tenga que redactarlos ni revisar un diff completo. Para ello se entrena sobre `bigcode/commitpackft` con tecnicas de LoRA/QLoRA y destilacion, y se publica tambien en GGUF cuantizado para ejecucion local en CPU sin GPU (0,7 s por fichero con la variante de 0,5B y 1,5 s con la de 1,5B, medidos en un Ryzen 5 5600H con llama.cpp).

Su relevancia practica radica en que demuestra que un modelo sub-2B ajustado a una tarea estrecha puede superar a su modelo base de mayor tamano en esa tarea concreta: segun la model card, ambas variantes alcanzan un 100% de lineas aceptadas por las comprobaciones de la aplicacion frente al 88,5% del Qwen2.5-Coder 1.5B original, con mejor ROUGE-L (0,354 frente a 0,242) y mayor recall de identificadores reales del cambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-Instruct) |
| Parametros totales | 0,5B y 1,5B (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; safetensors en precision de entrenamiento |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Los modelos parten de Qwen2.5-Coder-Instruct en dos escalas (0,5B y 1,5B) y se ajustan mediante LoRA/QLoRA sobre el dataset `bigcode/commitpackft`, que contiene pares de diff y mensaje de commit en multiples lenguajes. La model card menciona ademas destilacion como parte del proceso, aunque no detalla la configuracion exacta de hiperparametros, numero de tokens de entrenamiento ni composicion final del dataset.

El entrenamiento esta orientado a una tarea muy acotada: dada la ruta del fichero y su diff, producir una linea de 10 a 20 palabras que describa el cambio, mencione identificadores reales presentes en el diff y evite nombres inventados. La evaluacion se realizo sobre 200 cambios retenidos de 27 lenguajes procedentes de proyectos no vistos en entrenamiento, pasando por el pipeline real de GitEasy (prompt, modelo, limpieza, comprobaciones, reintento y fallback).

## Capacidades

- Generacion de mensajes de commit de una linea a partir de un diff y una ruta de fichero.
- Cobertura de 27 lenguajes y formatos: C, C#, C++, CSS, Dart, Dockerfile, Go, HTML, Java, JavaScript, JSON, JSX, Kotlin, Markdown, PHP, PowerShell, Python, Ruby, Rust, SCSS, Shell, SQL, Swift, TOML, TypeScript, Vue y YAML.
- Extraccion y mencion de identificadores reales del cambio (funciones, ajustes, paquetes) con un recall de 0,505 en la variante de 1,5B.
- Generacion restringida a un rango de longitud (10-20 palabras) con alta tasa de cumplimiento (96,5%-97,5%).
- Ejecucion completamente local y offline en CPU mediante llama.cpp.
- Capacidad conversacional heredada del modelo base (tag `conversational`), aunque el uso previsto es la tarea de commit.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Mensajes de commit automaticos en un cliente Git de escritorio: GitEasy envia el diff de cada fichero modificado al modelo y muestra la linea generada en el dialogo de commit; la latencia de 0,7-1,5 s por fichero en CPU permite hacerlo de forma interactiva sin GPU.
- Integracion en hooks de pre-commit o scripts de CI: el modelo puede generar borradores de mensaje para revision humana en pipelines donde no hay acceso a APIs externas ni presupuesto de inferencia en la nube.
- Revision de cambios en proyectos con muchos ficheros: al generar una linea por fichero en lugar de un mensaje global, facilita la revision de commits grandes y la trazabilidad por ruta.
- Herramientas para desarrolladores noveles: el modelo redacta el mensaje en lugar del usuario, reduciendo la friccion de aprender convenciones de redaccion de commits.
- Entornos air-gapped o con requisitos de privacidad: al ejecutarse offline con un GGUF de 0,30-0,82 GiB, el codigo del diff nunca sale de la maquina.
- Prototipado de asistentes de documentacion de cambios: la salida puede alimentar changelogs o resumenes de release agrupando las lineas por fichero.
- Equipos con hardware modesto: la variante de 0,5B cabe en cualquier portatil moderno y ofrece tiempos cercanos a la instantaneidad para cambios cotidianos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 cambios retenidos de 27 lenguajes, ejecutados con el pipeline completo de GitEasy:

| Metrica | Stock Qwen2.5-Coder 1.5B | GitEasy Commit 0.5B | GitEasy Commit 1.5B |
|---|---|---|---|
| Lineas aceptadas por las comprobaciones | 88,5% | 100% | 100% |
| Aceptadas al primer intento | 86,0% | 100% | 100% |
| Nombres ausentes del cambio (linea final) | 2,0% | 0,5% | 0,5% |
| Lineas de longitud completa (10-20 palabras) | 54,5% | 97,5% | 96,5% |
| ROUGE-L frente a la referencia | 0,242 | 0,333 | 0,354 |
| Recall de nombres (identificadores reales) | 0,416 | 0,460 | 0,505 |
| Mediana / p90 segundos por fichero (CPU) | 2,1 / 3,8 | 0,7 / 1,4 | 1,5 / 2,5 |
| Descarga (Q4_K_M) | 1,04 GiB | 0,30 GiB | 0,82 GiB |

La model card advierte que el ROUGE-L se calcula contra una unica linea de referencia y que dos lineas correctas pero redactadas de forma distinta suelen puntuar entre 0,4 y 0,5, por lo que 0,35 indica cercania en sustancia, no coincidencia literal. Los resultados por lenguaje se basan en unas 7 muestras por lenguaje y deben leerse como indicativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, la variante de 0,5B en Q4_K_M ocupa 0,30 GiB y la de 1,5B 0,82 GiB, por lo que ambas caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM libre (por ejemplo, GTX 1050 o superiores); tambien en CPU sin GPU.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API de inferencia. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: mediana de 0,7 s por fichero (p90 1,4 s) para 0,5B y 1,5 s (p90 2,5 s) para 1,5B, en un AMD Ryzen 5 5600H de 6 nucleos con llama.cpp y sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-L (tarea commit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GitEasy Commit 0.5B | 0,5B | no disponible | 0,333 | apache-2.0 | safetensors + GGUF |
| GitEasy Commit 1.5B | 1,5B | no disponible | 0,354 | apache-2.0 | safetensors + GGUF |
| Qwen2.5-Coder 1.5B Instruct (base) | 1,5B | no disponible | 0,242 | apache-2.0 | safetensors + GGUF |
| Qwen2.5-Coder 0.5B Instruct (base) | 0,5B | no disponible | no disponible | apache-2.0 | safetensors + GGUF |

La comparativa se limita al modelo base, ya que la informacion disponible no incluye otros modelos especializados en generacion de mensajes de commit. El dato clave es que ambas variantes ajustadas superan al Qwen2.5-Coder 1.5B sin ajustar en la tarea especifica, con un modelo de 0,5B que ademas es mas rapido y ligero.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay soporte multilingue documentado.
- La tarea esta restringida a mensajes de commit de una linea por fichero; no genera mensajes de commit multi-linea ni descripciones globales de un conjunto de cambios.
- Riesgo de alucinacion de identificadores: aunque el 0,5% de lineas finales mencionan nombres ausentes del cambio, la model card muestra un ejemplo en Go donde el modelo interpreta mal el cambio (`omitempty` eliminado se describe como campo opcional eliminado), lo que indica errores semanticos en cambios sutiles.
- Los resultados por lenguaje tienen muestras pequenas (unas 7 por lenguaje) y no son estadisticamente robustos.
- El contexto maximo no esta documentado, lo que limita saber que diffs grandes pueden procesarse; la model card no indica truncado ni estrategia para diffs extensos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del dataset `bigcode/commitpackft` para usos derivados.
- El modelo depende de las comprobaciones y el pipeline de GitEasy (limpieza, reintento, fallback) para alcanzar el 100% de aceptacion; usado de forma aislada sin esas comprobaciones, el rendimiento puede degradarse.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daxpatel235/GitEasy-Commit
- Repositorio GitEasy: https://github.com/daxpatel235/GitEasy
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/commitpackft
- Modelo base 0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo base 1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
