# FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF

## Resumen

FahadPrimeX-Hexa28B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por FahadPrimeX, distribuido aqui en su variante GGUF cuantizada para llama.cpp. El modelo completo cuenta con 27.609.592.448 parametros totales (aproximadamente 28,06B) y 3,0B parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano total. Se presenta como una evolucion "v2" con proteccion de codigo, refit Ridge de cuatro dominios y congelacion total de los componentes GatedDeltaNet y de atencion.

La relevancia del modelo reside en su enfoque hibrido: combina mecanismos de atencion clasica con GatedDeltaNet (una variante de atencion lineal/SSM) y emplea una arquitectura MoE con deduplicacion fisica de expertos del 20,08%. El autor reporta resultados notables en tareas de codigo (87,80% Pass@1 en HumanEval-164) y matematicas (85,0% en GSM8K-100), superando segun sus mediciones al modelo base sin podar de 35,11B en MMLU y GSM8K. El modelo esta etiquetado con el identificador "qwen3.5", lo que sugiere una relacion con la familia Qwen, aunque no se detalla la naturaleza exacta de esa vinculacion.

La distribucion en formato GGUF con cuantizaciones Q4_K_M y Q8_0 lo hace desplegable en hardware de consumo (la variante Q4_K_M ocupa 15,72 GiB y cabe en GPU de 24 GB de VRAM), lo que democratiza el acceso a un MoE de casi 28B parametros. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. El modelo soporta cinco idiomas (ingles, arabe, frances, espanol y chino) y esta orientado a tareas conversacionales, generacion de codigo y razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con GatedDeltaNet y atencion; deduplicacion fisica de expertos (-20,08%) |
| Parametros totales | 27.609.592.448 (aprox. 28,06B) |
| Parametros activos | 3,0B (MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 16384) |
| Tipos de cuantizacion | Q4_K_M (15,72 GiB), Q8_0 (27,38 GiB) |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con un total de aproximadamente 28,06B parametros y 3,0B activos por token, lo que reduce el coste computacional de inferencia de forma drastica respecto a un modelo denso del mismo tamano. La innovacion estructural mas destacada es la incorporacion de GatedDeltaNet, un mecanismo de atencion lineal/gated que se combina con capas de atencion tradicionales. En la version v2, el autor indica que tanto GatedDeltaNet como la atencion estan "100% congelados" durante el proceso de refinamiento, lo que sugiere que el ajuste se concentro en otras partes del modelo (posiblemente los expertos o las capas de salida).

El proceso de entrenamiento incluye una fase de "refit Ridge" de cuatro dominios con proteccion de codigo y una ablacion de RL especifica para codigo (V2-2), que eleva el Pass@1 en HumanEval del 87,80% al 89,02% y el Pass@6 al 92,68%. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO mas alla de la mencionada ablacion de RL para codigo. La deduplicacion fisica de expertos (-20,08%) reduce el peso del modelo sin degradar el rendimiento, segun las mediciones del autor.

## Capacidades

- Generacion de texto conversacional multi-turno en cinco idiomas (ingles, arabe, frances, espanol y chino).
- Generacion y depuracion de codigo en Python, con resultados verificados en HumanEval-164 (87,80% Pass@1) y MBPP-100 (74,00% Pass@1).
- Razonamiento matematico, con 85,0% en GSM8K-100.
- Generacion de codigo JavaScript para graficos 3D con Three.js: 3 de 3 archivos HTML completos sin bucles infinitos y validos con `node --check`.
- Capacidades de "hexathink" (etiquetas think) para razonamiento extendido, segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues verificadas en pruebas de estres (EN/FR/ES/ZH 4/4, arabe 2/2).
- Generacion de SQL (SQLite) y JSON estricto con restricciones de formato.
- Capacidad de seguir instrucciones con restricciones de formato estrictas.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, refactorizar y depurar codigo Python, con un Pass@1 del 87,80% en HumanEval que lo hace competitivo para tareas de asistencia de programacion. Su soporte de llama.cpp permite desplegarlo en servidores sin GPU dedicada de gama alta.
- Asistencia en desarrollo frontend 3D: la capacidad verificada de generar archivos HTML completos con Three.js (620-692 lineas, sin errores de sintaxis JS) lo hace util para prototipado rapido de escenas 3D y videojuegos web.
- Atencion al cliente multilingue: con soporte para cinco idiomas y capacidad conversacional multi-turno, puede gestionar conversaciones de soporte en espanol, frances, arabe, chino e ingles. La ventana de contexto de 16K tokens (segun el ejemplo de ejecucion) permite mantener historiales de conversacion extensos.
- Generacion de consultas SQL y JSON: las pruebas de estres confirman su capacidad para generar SQL valido para SQLite y JSON estricto, util para automatizar la generacion de consultas en herramientas de analitica o integraciones de API.
- Razonamiento matematico asistido: con 85,0% en GSM8K, puede emplearse en herramientas educativas o de verificacion de calculos paso a paso, especialmente en el contexto de resolucion de problemas aritmeticos de nivel escolar.
- Despliegue en local para desarrolladores: la variante Q4_K_M (15,72 GiB) cabe en una GPU de 24 GB de VRAM o puede ejecutarse en CPU con llama.cpp, Ollama o LM Studio, lo que permite a desarrolladores individuales usar un MoE de 28B en sus estaciones de trabajo sin infraestructura cloud.
- Procesamiento de documentos multilingues: la combinacion de contexto de 16K, capacidades multilingues y generacion de JSON estructurado permite extraer y estructurar informacion de documentos en varios idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval-164 (Pass@1) | 87,80% | V2-1 Pristine (version distribuida) |
| HumanEval-164 (Pass@1) | 89,02% | V2-2 Coding-RL (ablacion, no distribuida) |
| HumanEval-164 (Pass@6) | 92,68% | V2-2 Coding-RL |
| MBPP-100 Test (Pass@1) | 74,00% | Version distribuida |
| MBPP-100 Test (Pass@6) | 79,0% | V2-2 Coding-RL |
| MMLU-100 | 66,0% | Supera al base sin podar de 35,11B (65,0%) |
| GSM8K-100 | 85,0% | Supera al base sin podar de 35,11B (82,0%) |
| Three.js 1-shot (3 juegos 3D) | 3/3 (100%) | Archivos de 620, 659 y 692 lineas, `node --check` rc=0 |
| Suite de estres 9 pruebas | 8/9 | EN/FR/ES/ZH 4/4, arabe 2/2, Node.js, SQLite, JSON estricto, Three.js 3/3; fallo en needle sintetico de 4.2K |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU completo, ARC, HellaSwag) en la informacion disponible. Los datos corresponden a mediciones del propio autor y deben interpretarse con cautela al no haber sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 16-18 GB para los pesos mas el overhead de contexto; el autor indica que cabe en 24 GB de VRAM.
- VRAM estimada para Q8_0: aproximadamente 29-32 GB; el autor recomienda 32-48 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40 GB, H100 o RTX 6000 Ada para Q8_0.
- Compatibilidad con GPU de consumo: si, la variante Q4_K_M cabe en RTX 3090, RTX 4090, RTX 4080 (16 GB, ajustado) y GPUs con 24 GB o mas. Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Parametros de generacion recomendados por el autor: `-ngl 99 -c 16384 -n 16384 --temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 1.0 -cnv`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FahadPrimeX-Hexa28B-A3B | 27,61B | 3,0B | no disponible (ejemplo 16K) | Apache 2.0 | GGUF, safetensors |
| Modelo base sin podar (referencia del autor) | 35,11B | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor compara su modelo con el base sin podar de 35,11B, sobre el que reporta mejoras de +1,0% en MMLU y +3,0% en GSM8K pese a tener menos parametros totales. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados son mediciones del propio autor sobre conjuntos reducidos (MMLU-100, GSM8K-100, MBPP-100, HumanEval-164) y no han sido verificados de forma independiente; los resultados en benchmarks completos pueden diferir.
- El modelo fallo una de las nueve pruebas de estres: la prueba de "needle" sintetico con parrafo repetido 55 veces en 4.2K tokens, lo que indica limitaciones en recuperacion de informacion en contextos con alta repeticion.
- No se especifica la longitud de contexto oficial; el ejemplo de ejecucion usa 16384 tokens, pero no hay confirmacion de que sea el maximo soportado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- No se han publicado datos sobre sesgos conocidos ni evaluaciones de seguridad o alineacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la procedencia de los datos de entrenamiento.
- El modelo base se etiqueta como "qwen3.5", pero no se detalla la relacion exacta con la familia Qwen ni las implicaciones de licencia derivadas de esa posible ascendencia.
- El proceso de deduplicacion de expertos y el refit Ridge son tecnicas propietarias del autor sin documentacion tecnica detallada, lo que dificulta la reproducibilidad.
- La fecha de creacion del repositorio (2026-12-08) es posterior a la fecha actual, lo que puede indicar un error en los metadatos de la plataforma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B
