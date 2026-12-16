# Felamity-Technologies/sqlant-1b

## Resumen

SQLant-1B es un sistema especializado de text-to-SQL para SQLite desarrollado por Felamity-Technologies. No es un modelo entrenado desde cero, sino un conjunto de dos adaptadores LoRA (generador y verificador) de rango 16 montados sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, acompañados de código no aprendido (pruning de esquema, reparación de SQL y snapping de valores) que conforman un pipeline completo de generación y selección de consultas.

El sistema recibe un esquema de base de datos, una pista opcional y una pregunta en inglés, y produce una consulta SQL ejecutable. Su relevancia radica en que demuestra que un modelo de la clase 1B, con adaptadores ligeros (68 MB cada uno) y técnicas de selección por candidatos, puede alcanzar 65,62 de execution accuracy en el conjunto de test oficial de BIRD y 79,3 en Spider dev, compitiendo con modelos mucho mayores en una tarea concreta de alto valor empresarial.

La versión 2 actual incorpora un generador reentrenado con unos 12.400 ejemplos adicionales verificados de estilo BIRD. El modelo base no se incluye en el repositorio: se descarga de Hugging Face en el primer uso y ambos adaptadores se cargan sobre una única copia del base, alternándose en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptadores LoRA PEFT de rango 16 sobre capas 1-27 |
| Parametros totales | 1,54B en el modelo base (1,31B sin embeddings) + 2 x ~18M en adaptadores LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (PyTorch) y adapters.safetensors en formato MLX |

## Arquitectura y entrenamiento

SQLant-1B se compone de dos adaptadores LoRA de rango 16 (68 MB cada uno) sobre Qwen/Qwen2.5-Coder-1.5B-Instruct. El generador escribe SQL a partir del esquema y la pregunta; el verificador lee una consulta candidata junto con sus primeras filas de resultado y responde "yes" o "no" a si es correcta. Ambos adaptadores se cargan sobre una única copia del modelo base y se intercambian en tiempo de ejecución. El pipeline se completa con código no aprendido que realiza pruning de esquema (reduce el prompt a las tablas relevantes), reparación de SQL (corrige alias de tabla erróneos y joins ausentes) y snapping de valores (corrige la ortografía de literales).

El entrenamiento se realizó sobre los datasets xlangai/spider y seeklhy/SynSQL-2.5M. La versión 2 del generador se entrenó adicionalmente con unos 12.400 ejemplos verificados de estilo BIRD. La selección de la versión 2 siguió reglas fijadas antes del entrenamiento: primero un cribado sobre 1.272 preguntas de bases de datos de entrenamiento retenidas (EX greedy 63,1 frente a 55,8) y después una única ejecución sobre dev, adoptada solo si la EX global en dev subía al menos 1,0 sin que empeoraran ni BIRD ni Spider. No se usó ninguna pregunta ni base de datos de dev para entrenar. El desarrollo se llevó a cabo en un Apple M5 Pro con 24 GB de memoria.

## Capacidades

- Generación de consultas SQL para SQLite a partir de esquema y pregunta en inglés.
- Verificación de consultas candidatas mediante un adaptador dedicado que evalúa la corrección a partir de las primeras filas de resultado.
- Pipeline multi-candidato: generación de 16 candidatos, votación por mayoría y selección final con el verificador.
- Pruning automático de esquema para reducir el prompt a las tablas relevantes.
- Reparación de SQL: corrección de alias de tabla erróneos y joins ausentes.
- Snapping de valores: corrección de la ortografía de literales contra los valores reales de la base de datos.
- Ejecución local en CUDA, Apple MPS o CPU con PyTorch (transformers + peft), y en Apple Silicon con MLX.
- Soporte de entrada con pista opcional (hint) además del esquema y la pregunta.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistentes de analítica conversacional sobre SQLite: el pipeline recibe el esquema de la base de datos y la pregunta del usuario en inglés, y devuelve una consulta ejecutable; el pruning de esquema mantiene el prompt manejable incluso con bases de datos de muchas tablas.
- Generación de consultas en herramientas de BI embebidas: al ejecutarse en local con PyTorch o MLX, el sistema puede integrarse en aplicaciones de escritorio o en entornos sin acceso a la nube, con un coste de memoria reducido gracias a los adaptadores de 68 MB.
- Validación automática de consultas generadas: el adaptador verificador permite comprobar candidatos antes de ejecutarlos contra la base de datos, reduciendo el riesgo de consultas incorrectas en producción.
- Corrección de consultas existentes: las etapas de reparación de SQL (alias y joins) y de snapping de valores pueden aplicarse a consultas escritas por otros sistemas o por humanos para corregir errores comunes de forma automática.
- Evaluación y benchmarking de text-to-SQL: el repositorio incluye un runner en formato BIRD (code/run.py) que permite reproducir los resultados sobre BIRD y Spider, útil para investigación comparativa.
- Educación y prototipado de sistemas text-to-SQL: el diseño en dos adaptadores más código explícito sirve como referencia didáctica de cómo combinar un modelo pequeño con verificación y heurísticas para una tarea estructurada.
- Despliegue en Apple Silicon para desarrollo: la versión MLX permite probar el pipeline completo en portátiles con chip Apple sin GPU dedicada, facilitando iteración local antes de pasar a CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente salvo la evaluación oficial de BIRD test, realizada por el equipo de BIRD):

| Conjunto | Metrica | Version 2 | Version 1 |
|---|---|---|---|
| BIRD test (1.789 preguntas, evaluacion oficial) | EX, pipeline completo (16 candidatos + verificador) | 65,62 | 64,23 |
| BIRD test | Soft F1 | 66,62 | 65,14 |
| BIRD test | R-VES | 60,90 | 60,82 |
| BIRD dev (1.534 preguntas) | EX, pipeline completo | 61,3 | 58,3 |
| BIRD dev | EX, respuesta unica (pruning + repair + snapping) | 52,3 | 45,6 |
| BIRD dev | EX, 16 candidatos con voto por mayoria | 54,6 | 49,4 |
| BIRD dev | Oracle@16 | 72,6 | 71,1 |
| Spider dev (1.034 preguntas) | EX, pipeline completo | 79,3 | 77,2 |
| Spider dev | EX, respuesta unica | 76,3 | 73,1 |
| Spider dev | EX, 16 candidatos con voto por mayoria | 78,3 | 75,1 |
| Spider dev | Oracle@16 | 90,0 | 89,6 |

Desglose de BIRD test por dificultad (version 2, EX): Simple 74,08 (949 preguntas), Moderate 61,26 (555), Challenging 45,96 (285). La version 1 obtuvo 71,34, 61,08 y 46,67 respectivamente. La mejora de la version 2 se concentra en las preguntas simples (+2,7 EX); moderate queda plana y challenging ligeramente por debajo.

Significancia estadistica de la mejora v2 frente a v1 en pipeline completo: BIRD +118 / -72 preguntas (McNemar p = 0,001), Spider +48 / -26 (p = 0,014). El autor señala que la EX en test es superior a la de dev en ambas versiones (v2: 65,6 frente a 61,3), pero test y dev usan bases de datos distintas, por lo que no deben leerse como una única estimacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1,54B parametros; en fp16 ocupa aproximadamente 3 GB de pesos, mas los dos adaptadores LoRA (unos 36 MB adicionales) y la memoria de activaciones. En cuantizacion de 4 bits el modelo base se situaria en torno a 1 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el pipeline en fp16; el desarrollo se realizo en un Apple M5 Pro de 24 GB. Para el pipeline de 16 candidatos, el throughput de generacion Dach determinara el tiempo total de respuesta.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4090) en fp16, y en configuraciones menores con cuantizacion del modelo base.
- Opciones de despliegue: PyTorch con transformers y peft (CUDA, Apple MPS o CPU); MLX en Apple Silicon; el repositorio incluye un runner en formato BIRD (code/run.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El pipeline completo genera 16 candidatos por pregunta, lo que multiplica el coste de inferencia respecto a una respuesta unica; el autor no publica tiempos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de text-to-SQL. Como referencia de categoria, el modelo base Qwen2.5-Coder-1.5B-Instruct es un modelo generalista de 1,54B parametros con licencia Apache 2.0, mientras que SQLant-1B añade adaptadores especializados y pipeline de seleccion para SQLite. No hay datos disponibles para comparar con otros sistemas text-to-SQL como los basados en modelos de mayor tamano.

## Limitaciones y advertencias

- El sistema esta especializado exclusivamente en SQLite; no se ha entrenado ni evaluado para otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Solo soporta ingles como idioma de entrada.
- El pipeline completo multiplica por 16 el numero de generaciones por pregunta, con el coste de latencia y computo asociado; la respuesta unica pierde entre 9 y 24 puntos de EX segun el conjunto.
- La evaluacion en BIRD test fue realizada por el equipo de BIRD con el pipeline PyTorch; el resto de resultados son declarados por el autor y marcados como no verificados.
- El modelo base no se incluye en el repositorio y se descarga en el primer uso, lo que requiere conectividad inicial.
- Riesgo de alucinacion en esquemas complejos o preguntas ambiguas: el verificador y el snapping de valores mitigan pero no eliminan consultas incorrectas; el propio autor reporta un 45,96 de EX en preguntas challenging de BIRD test.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct, tambien Apache 2.0.
- No dispone de cuantizaciones publicadas ni de integracion documentada con servidores de inferencia de alto rendimiento; el despliegue en produccion requiere trabajo adicional de empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Felamity-Technologies/sqlant-1b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Paper BIRD (arxiv:2305.03111): https://arxiv.org/abs/2305.03111
- Paper arxiv:2503.02240: https://arxiv.org/abs/2503.02240
- Paper arxiv:2507.22478: https://arxiv.org/abs/2507.22478
