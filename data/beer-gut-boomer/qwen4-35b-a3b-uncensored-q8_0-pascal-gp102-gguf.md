# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF

## Resumen

El modelo `Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF` es una cuantizacion GGUF en Q8_0 del modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por el usuario Beer-Gut-Boomer. Se trata de una variante "uncensored" destinada a ejecucion local sobre GPUs de arquitectura Pascal (compute capability 6.1), especificamente orientada a tarjetas GP102 como la Quadro P6000, Tesla P40 o GTX 1080 Ti, que no soportan los kernels nativos de los formatos optimizados para arquitecturas mas recientes.

La relevancia de esta publicacion radica en que ofrece una via practica para ejecutar un modelo de mezcla de expertos (MoE) de gran tamano en hardware legacy, combinando la cuantizacion Q8_0 (que mantiene una degradacion de precision baja respecto a los pesos originales) con herramientas de inferencia adaptadas a sm_61. El repositorio ha registrado 3.583 descargas y el modelo base esta bajo licencia Apache 2.0, lo que permite uso comercial siempre que se respeten los terminos de la misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en el modelo Qwen4-35B-A3B; cuantizacion Q8_0 para Pascal (sm_61) |
| Parametros totales | 35B (segun el identificador del modelo; el entorno de Hugging Face advierte de que el recuento no esta verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); disponibles tambien variantes para Pascal y GP102 segun los tags |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo subyacente, `Qwen/Qwen4-35B-A3B`, es una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de computo en inferencia frente a un modelo denso de tamano comparable. La variante publicada en este repositorio es una cuantizacion GGUF en Q8_0 optimizada para GPUs Pascal (compute capability 6.1), e incluye en sus tags referencias a kernels y librerias especificas para esa familia de tarjetas (GP102, sm_61, Quadro P6000, Tesla P40, GTX 1080 Ti), asi como las siglas SFNX y DFlash2 para el soporte de decodificacion.

El autor ha etiquetado la variante como "Uncensored", lo que implica una modificacion deliberada de los pesos o del comportamiento generativo para reducir las restricciones de seguridad del modelo base. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni la aplicacion de tecnicas de RLHF o DPO. El entorno no incluye informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) mas alla de las mencionadas en los tags.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el tag `conversational`.
- Generacion de codigo: el modelo base esta orientado a tareas de programacion y el autor reporta resultados en LiveCodeBench y en una suite local de codigo.
- Razonamiento matematico: el autor reporta resultados en AIME 2024.
- Razonamiento multi-paso y agentes: el modelo base Qwen4-35B-A3B esta disenado para tareas de razonamiento, aunque no se detallan capacidades especificas de tool calling o function calling en la informacion disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas aparece vacio en la ficha de Hugging Face.
- Modo "uncensored": el autor ha eliminado o reducido las restricciones de seguridad, lo que permite respuestas sin rechazos en temas sensibles.
- Compatibilidad con endpoints y despliegues conversacionales (tag `endpoints_compatible`).

## Casos de uso

- Asistencia en programacion sobre hardware legacy: el modelo puede ejecutarse en tarjetas como la Tesla P40 o la GTX 1080 Ti, y su rendimiento en LiveCodeBench (73,3% de pass@1 segun el autor) lo hace util para autocompletado y generacion de codigo en entornos sin acceso a GPUs modernas.
- Generacion de codigo sin filtros en entornos de investigacion: la variante "uncensored" permite explorar respuestas fuera de las restricciones por defecto, util en estudios sobre comportamiento de modelos y alineacion.
- Razonamiento matematico en local: el autor reporta un 90% de acierto en AIME 2024 (9/10), lo que respalda su uso para problemas de competicion y ejercicios avanzados en entornos con recursos limitados.
- Prototipado de asistentes conversacionales: el modelo puede integrarse en pipelines conversacionales mediante los formatos GGUF y las herramientas de inferencia compatibles.
- Investigacion sobre sesgos y censura: al haberse modificado las restricciones, resulta adecuado para analizar diferencias de comportamiento entre modelos alineados y no alineados.
- Inferencia en entornos con GPUs Pascal para validacion de pipelines: permite probar un modelo MoE de 35B en hardware que de otro modo no soportaria las variantes optimizadas para Ampere o superiores.

## Benchmarks y rendimiento

Los resultados declarados por el autor del modelo son los siguientes (ninguno de ellos verificado por terceros):

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Generacion de codigo | LiveCodeBench v5_v6 (N=30 estratificado) | Pass@1 | 73,3% (22/30) |
| Generacion de codigo | LiveCodeBench v5_v6 (N=30 estratificado) | Final Verified Pass | 90% (27/30; 10/10 Easy, 10/10 Medio, 7/10 Hard) |
| Razonamiento matematico | AIME 2024 (N=10) | Accuracy | 90% (9/10) |
| Suite local de codigo | coding_eval_v1 (N=20, T=0.6) | Pass Rate | 75% (15/20; 20/20 resolubles segun la nota del autor) |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa en la ficha; el tamano del repositorio es de 61,4 GB en Q8_0, lo que da una referencia aproximada del espacio necesario en disco. La VRAM real dependera de la longitud de contexto y del backend.
- GPU recomendadas por el autor: tarjetas Pascal con compute capability 6.1 y GP102, entre ellas Quadro P6000, Tesla P40 y GTX 1080 Ti.
- GPU consumer: el modelo esta disenado especificamente para GPUs consumer y de estacion de trabajo de la generacion Pascal; con Q8_0 y 35B totales/3B activos, el espacio en VRAM puede requerir combinaciones de varias tarjetas segun el backend.
- Opciones de despliegue: formatos GGUF compatibles con llama.cpp y backends derivados; el autor menciona soporte para kernels especificos de Pascal (SFNX, DFlash2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF | 35B (MoE, ~3B activos) | no disponible | 73,3% pass@1 en LiveCodeBench v5_v6; 90% en AIME 2024 | Apache 2.0 | Acceso restringido (gated) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (MoE, ~3B activos) | no disponible | no disponible | Apache 2.0 | Publico |
| Cuantizaciones GGUF convencionales de Qwen4-35B-A3B | 35B (MoE) | no disponible | no disponible | Apache 2.0 | Publico |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo cuantizado y modificado ("uncensored"), el riesgo de respuestas incorrectas o inventadas es mayor.
- Sesgos conocidos: no disponibles; la modificacion "uncensored" puede incrementar la probabilidad de respuestas sesgadas o inapropiadas en temas sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la ficha.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, que permite uso comercial y modificacion; sin embargo, el modelo base tambien es Apache 2.0 y se debe verificar el cumplimiento de sus terminos. El repositorio es de acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- Caveats para produccion: los benchmarks son declarados por el autor y no han sido verificados; el foco en GP102/Pascal limita la portabilidad a otras arquitecturas; la ausencia de datos sobre contexto, idiomas y latencia dificulta su evaluacion en entornos productivos.
- El entorno de Hugging Face advierte de que el recuento de parametros no esta verificado, por lo que el tamano real de los pesos debe contrastarse antes de planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
