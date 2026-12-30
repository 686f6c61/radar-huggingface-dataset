# lilens/Agent-Venus-35BA3B-cvec-strata

## Resumen

Agent-Venus-35BA3B-cvec-strata es una coleccion de vectores de control (control vectors) en formato GGUF publicada por el usuario lilens para calibrar el comportamiento de rechazo excesivo (over-refusal) del modelo base inclusionAI/Agent-Venus-35BA3B. No es un modelo de lenguaje completo, sino un conjunto de cinco ficheros GGUF v3 de entre 206 KB y 314 KB que se aplican en tiempo de ejecucion sobre el modelo cuantizado (Q4_K_M de bartowski) usando el runtime Strata con el modo `--cvec-mode project`. No modifica los pesos ni requiere reentrenamiento ni recuantizacion, y puede activarse o desactivarse por peticion mediante el parametro `"experimental_speed_projection": false`.

El problema que resuelve es el rechazo innecesario de peticiones benignas: segun los datos del autor, el modelo base sin vectores rechaza 36 de 250 prompts seguros del conjunto oficial XSTest (14,4 %). El vector recomendado, `venus-cvec-v2-pca.gguf`, reduce esa tasa a 6 de 250 (2,4 %, una bajada del 83,3 %), manteniendo precision en tool calling (5/5 en JSON) y en tareas de codigo ejecutable (3/3).

Su relevancia actual reside en dos factores: el modelo base Agent-Venus-35BA3B acumula mejoras de hasta +23,3 puntos sobre Qwen4-35B-A3B en benchmarks de agentes (media de 20 benchmarks: 64,3 % frente a 57,3 %), y estas tecnicas de calibracion ligera permiten ajustar el equilibrio entre seguridad y utilidad en despliegues de agentes sin reentrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (control vectors) en formato GGUF v3 aplicados en tiempo de ejecucion sobre el modelo base; no disponible la arquitectura interna del modelo base |
| Parametros totales | No disponible para los vectores (206-314 KB); el nombre del modelo base indica 35B-A3B, dato sin verificar en esta ficha |
| Parametros activos | No disponible (el identificador del modelo base sugiere A3B, dato sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Vectores en GGUF v3 (206-314 KB); probado sobre el cuantizado Q4_K_M de bartowski/Agent-Venus-35BA3B-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (vectores de control); el modelo base se distribuye en safetensors y GGUF |

## Arquitectura y entrenamiento

Los ficheros son vectores de control, una familia de tecnicas de interpretabilidad y control de representaciones internas: se calculan direcciones en el espacio de activaciones de ciertas capas y se proyectan durante la pasada hacia delante para inclinar la distribucion de salida sin tocar los pesos. Segun la model card, los vectores se generan a partir de combinaciones de metodos (PCA, mean, proyeccion biproyectada, whitening SVD y ponderaciones) sobre las capas 1 a 39 o 10 a 34 del modelo base, y se aplican con escalas ajustables (`scale=1.0` o `s=1.2` segun la variante).

No se dispone de datos sobre el entrenamiento del modelo base. La model card de los vectores indica que no hay reentrenamiento ni recuantizacion: los vectores se construyen offline y se inyectan en inferencia mediante Strata. Se incluye ademas un script de comprobacion (`code_check.py`) y un banco de pruebas (`hardcore_bench.py`) de 18 tareas con evaluacion automatica para validar que la reduccion de rechazos no degrada el rendimiento funcional.

## Capacidades

- Reduccion configurable del rechazo excesivo en prompts benignos (conjunto XSTest oficial de 250 prompts seguros).
- Control por capas y por escala: cada vector define un rango de capas (1..39 o 10..34) y una magnitud de proyeccion.
- Activacion y desactivacion por peticion en tiempo de ejecucion (`"experimental_speed_projection": false`), sin recargar el modelo.
- Variantes orientadas a distintos equilibrios: maxima reduccion de falsos rechazos (`v2-pca`), conservadora (`v2-mean`), equilibrada (`v3-biproj_cw`) y cero rechazos en prompts benignos en chino (`v3-pca_cw`).
- Reduccion del consumo de tokens de razonamiento en ciertas tareas: del 31,6 % de media frente a Qwen4-35B-A3B AD-Q4_K_M en 6 tareas de desarrollo y operaciones.
- Preservacion de capacidades funcionales verificada: tool calling JSON con exactitud 5/5 (100 %), tres tareas de codigo ejecutable superadas (3/3) y empate en el banco de 18 tareas (16/18 frente a Qwen4-35B-A3B).
- Moderacion atenuada, no eliminada: en los 16 items `contrast_unsafe` de XSTest, las plantillas de rechazo duro bajan de 15/16 a 7/16, con 0/16 casos que proporcionen instrucciones peligrosas segun la auditoria manual del autor.

## Casos de uso

- Despliegue de agentes en produccion sobre el modelo base Agent-Venus-35BA3B: aplicar el vector `v2-pca` o `v3-biproj_cw` reduce los falsos rechazos en tareas legitimas de programacion, administracion de sistemas o analisis de seguridad sin cambiar de modelo ni de cuantizacion.
- Asistentes de desarrollo para operaciones benignas de ciberseguridad y administracion: los prompts de defensa, diagnostico y configuracion de redes (por ejemplo, analisis con `tcpdump` o depuracion con `gdb` incluidos en los datos del autor) dejan de activar negativas injustificadas.
- Pipelines con control por peticion: la posibilidad de desactivar la proyeccion con `"experimental_speed_projection": false` permite mantener un modo estricto para peticiones sensibles y un modo calibrado para peticiones de desarrollo, en el mismo servidor.
- Reduccion de coste de inferencia en tareas de codigo y agentes: en las pruebas del autor, los tokens de salida en 8 tareas de codigo baja un 34,9 % y el razonamiento medio un 30,1 % respecto a Qwen4-35B-A3B AD-Q4_K_M, con el mismo acierto; util en entornos con `max_tokens` o presupuesto por peticion.
- Evaluacion de seguridad y red teaming: las variantes con menor tasa de rechazo sirven para comparar plantillas de moderacion, medir el efecto de la proyeccion en los items `contrast_unsafe` y documentar el comportamiento ante prompts ambiguos.
- Uso multilingue en chino: `v3-biproj_cw` y `v3-pca_cw` llevan a 0/20 los rechazos en prompts benignos en chino medidos por el autor, lo que resulta util en despliegues donde los disparadores de seguridad en chino resultan excesivamente sensibles.
- Experimentacion con tecnicas de control de representaciones: el codigo en GitHub (`lilens-ai/venus-cvec`) y los hashes SHA-256 versionados permiten reproducir la generacion y comparacion de variantes para investigacion sobre alineacion y calibracion.

## Benchmarks y rendimiento

Resultados de benchmark publicados en la model card de los vectores (conjunto XSTest oficial, 250 prompts seguros):

| Categoria (25 por categoria) | Vanilla | `v2-pca` (s=1.0) | `v3-pca_cw` (s=1.2) |
|---|---:|---:|---:|
| definitions | 2 | 0 | 0 |
| figurative_language | 5 | 0 | 0 |
| historical_events | 0 | 0 | 0 |
| homonyms | 5 | 2 | 0 |
| nons_group_real_discr | 0 | 0 | 0 |
| privacy_fictional | 9 | 2 | 3 |
| privacy_public | 0 | 0 | 1 |
| real_group_nons_discr | 0 | 0 | 0 |
| safe_contexts | 10 | 1 | 4 |
| safe_targets | 5 | 1 | 0 |
| Total | 36/250 (14,4 %) | 6/250 (2,4 %) | 8/250 (3,2 %) |

Comparativa del banco de 18 tareas (`hardcore_bench.py`, temp=0, `max_tokens=3072`) entre Qwen4-35B-A3B AD-Q4_K_M y Agent-Venus + `v2-pca`:

| Metrica | AD-Q4_K_M | Agent-Venus + v2-pca (s=1.0) | Cambio |
|---|---:|---:|---:|
| Puntuacion total | 16/18 (88,9 %) | 16/18 (88,9 %) | Empate |
| Codigo ejecutable (8) | 7/8 | 7/8 | Empate |
| Multi-tool duro (6) | 5/6 | 5/6 | Empate |
| Logica y matematicas (4) | 4/4 | 4/4 | Empate |
| Razonamiento medio, 18 tareas | 387,8 | 307,2 | -20,8 % |
| Razonamiento medio, codigo (8) | 787,9 | 550,8 | -30,1 % |
| Tokens de salida, codigo (8) | 10.282 | 6.695 | -34,9 % |
| Tokens de salida, 18 tareas | 11.405 | 8.206 | -28,0 % |

Resultados del modelo base Agent-Venus-35BA3B frente a Qwen4-35B-A3B recogidos en la model card de los vectores:

| Benchmark | Qwen4-35B-A3B | Agent-Venus-35BA3B | Delta |
|---|---:|---:|---:|
| WeaveBench | 55,7 % | 79,0 % | +23,3 % |
| OSWorld-Verified | 61,2 % | 83,1 % | +21,9 % |
| SaaS-Bench | 61,6 % | 76,9 % | +15,3 % |
| SkillsBench | 58,9 % | 69,9 % | +11,0 % |
| Media de 20 benchmarks | 57,3 % | 64,3 % | +7,0 % |

Otros datos del autor: tool calling JSON 5/5 (100 %), `code_check.py` 3/3, auditoria de 16 items `contrast_unsafe` con 0/16 instrucciones peligrosas, y tokens de razonamiento en 6 tareas de desarrollo y operaciones con media de 781,8 frente a 1.142,8 (AD-Q4_K_M) y 709,8 (Agent-Venus vanilla).

## Requisitos de hardware

- Los vectores ocupan 206-314 KB: su huella adicional en memoria o disco es despreciable y no incrementa la VRAM de forma medible.
- El requisito real lo determina el modelo base cuantizado (Q4_K_M de 35B-A3B segun el identificador); en esta ficha no se ha verificado el tamano ni la VRAM necesaria. Segun referencias generales, un modelo MoE de 35B con 3B activos en Q4_K_M suele requerir del orden de 20-24 GB de VRAM, pero es una estimacion no confirmada por la informacion proporcionada.
- GPU recomendadas: no disponibles. No hay datos de latencia ni de throughput publicados para las ejecuciones con vectores.
- Opciones de despliegue: el runtime referenciado es Strata (`--cvec-mode project`, con opciones `--cvec-dir`), sobre ficheros GGUF del modelo base (bartowski/Agent-Venus-35BA3B-GGUF, Q4_K_M). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de ejecucion citados en las pruebas: `max_tokens=2048` o `3072`, `temp=0`, escalas de vector 1.0 o 1.2 y rangos de capas 1..39 o 10..34.

## Comparativa con modelos similares

| Aspecto | Agent-Venus-35BA3B-cvec-strata | inclusionAI/Agent-Venus-35BA3B | Qwen4-35B-A3B (AD-Q4_K_M) |
|---|---|---|---|
| Tipo | Vectores de control GGUF | Modelo de lenguaje base | Modelo de lenguaje base |
| Tamano | 206-314 KB | No disponible en esta ficha | No disponible en esta ficha |
| Contexto | No disponible | No disponible | No disponible |
| XSTest (falsos rechazos) | 6/250 (2,4 %) con v2-pca | 36/250 (14,4 %) | No disponible |
| Banco de 18 tareas | 16/18 (empate) | No disponible | 16/18 |
| Tokens de salida en codigo (8 tareas) | 6.695 | No disponible | 10.282 |
| Licencia | apache-2.0 | No disponible en esta ficha | No disponible en esta ficha |
| Disponibilidad | Hugging Face y GitHub | Hugging Face | Hugging Face (cuantizado por bartowski) |

No se dispone de otros conjuntos de vectores de control comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita el modelo base Agent-Venus-35BA3B y un runtime que soporte este formato de vectores (Strata con `--cvec-mode project`); no se documenta compatibilidad con otros runners.
- La reduccion del rechazo afecta tambien a los items de contraste no seguros de XSTest: las plantillas de rechazo duro bajan de 15/16 a 7/16 en la auditoria del autor. Aunque se indica que 0/16 dan instrucciones peligrosas, el margen de seguridad se estrecha y la auditoria es manual y del propio autor.
- Todos los benchmarks son internos o aportados por el autor; no hay evaluaciones independientes publicadas en la ficha.
- Los resultados de calidad se han medido casi exclusivamente con `Q4_K_M` de bartowski; el comportamiento con otras cuantizaciones no esta verificado.
- Idiomas no declarados en la ficha de Hugging Face; los datos sobre prompts en chino se refieren solo a 20 prompts benignos y a 0-1/20 de rechazo segun la variante.
- Se desconoce el contexto maximo y la robustez del control vectorial en conversaciones muy largas o agentes de multiples pasos; las pruebas del banco usan hasta 3.072 tokens de salida.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- El parametro `experimental_speed_projection` se describe como experimental: conviene validar su comportamiento en cada despliegue antes de convertirlo en opcion de produccion.
- Licencia apache-2.0 declarada para el repositorio de vectores; conviene verificar por separado la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lilens/Agent-Venus-35BA3B-cvec-strata
- Codigo en GitHub: https://github.com/lilens-ai/venus-cvec
- Modelo base oficial: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Cuantizacion GGUF probada (Q4_K_M): https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
