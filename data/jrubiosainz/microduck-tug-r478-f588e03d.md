# jrubiosainz/microduck-tug-r478-f588e03d

## Resumen

microduck-tug-r478-f588e03d es una política de control entrenada para la competición Tug of War del Microduck Arena, un entorno de simulación gestionado por el ecosistema Microduck de Pollen Robotics. Lo publica el usuario jrubiosainz en Hugging Face y se distribuye en formato ONNX para su ejecución con la librería `microduck` y MuJoCo. El problema que resuelve es concreto: maximizar la distancia (en centímetros) que un agente mantiene en el juego de tirar de la cuerda, compitiendo contra otras políticas en bouts evaluados con semillas fijas.

La ficha no describe un modelo de lenguaje ni un transformer generativo: es un modelo de política (policy) para robótica simulada, con un tamaño de repositorio de 0.0 GB. El modelo es un merge/remix construido sobre 20 modelos base publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, entre otros) y añade ajustes propios obtenidos mediante búsqueda sobre las acciones finales de cada bout.

Su relevancia es limitada fuera del ámbito de la competición: sirve como entrada de referencia para el Microduck Arena y como ejemplo de técnica de optimización de políticas por búsqueda local sobre trayectorias. La model card lo restringe explícitamente a simulación ("Not a controller for a real robot").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los modelos base no declaran licencia; el trabajo de alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX (libreria `microduck`) |
| Pipeline | robotics |
| Tipo | policy (microduck-policy), evaluado en microduck-arena |
| SHA-256 de la policy | `f588e03d73f82df97d0cab1f3041187e3cc5398122cd9a4123ac4dc209c2c839` |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna de la política: la información disponible no indica si es una MLP, una red recurrente o un transformer, ni el número de capas, dimensiones o parámetros. Tampoco se documentan los datos de entrenamiento, el número de tokens ni si hubo procesos de refuerzo tipo RLHF o DPO, ya que el objeto no es un modelo de lenguaje.

Lo que sí está documentado es el método de construcción. El modelo es un merge/remix de 20 políticas base: para cada uno de los cinco seeds de la competición parte del mejor bout publicado y aplica una búsqueda local que modifica unas pocas acciones cerca del final del bout (excepto Seed 5, donde se ajustan 25 valores de acción sin cambiar la puntuación). Cada cambio se reproduce con el código propio del Arena y se conserva solo si mejora la distancia final; las primeras 26 acciones de cada bout permanecen intactas. El resto de bouts (los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

## Capacidades

- Control motor en simulación para la prueba Tug of War del Microduck Arena (entorno MuJoCo).
- Generación de secuencias de acciones que se reproducen de forma determinista (mismo trace y mismos cinco resultados en dos procesos Linux x86_64 independientes del runner 5, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4).
- Optimización fino de trayectorias: ajuste de valores de acción al final de cada bout para maximizar la distancia.
- Evaluación multi-seed: la card reporta resultados para cinco seeds (Seed 1 a Seed 5).
- No dispone de capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Contribución al Microduck Arena: se sube como entrada de la competición Tug of War y se evalúa automáticamente contra otras políticas en las semillas publicadas.
- Referencia de rendimiento para investigadores: sirve de baseline con puntuaciones conocidas (mean 169.051044 cm) para comparar nuevas políticas en el mismo entorno.
- Estudio de métodos de búsqueda local sobre trayectorias: el repositorio documenta exactamente cuánto añade la búsqueda en cada seed (de 0.000960 cm a 0.111306 cm), útil para analizar la eficacia de ajustes al final del episodio.
- Reproducción de experimentos: el hash SHA-256 y el archivo `x86-replay-receipt.json` permiten verificar que una ejecución reproduce los mismos resultados en el runner del Arena.
- Enseñanza de robótica simulada: el modelo ilustra cómo se evalúa y fusiona una política en un entorno físico simulado (MuJoCo) sin llevar nunca el control a un robot real.
- Reutilización de piezas en merges posteriores: como el modelo está construido sobre políticas de alinalabaz, DenRakEiw y rumezhak, sirve de punto de partida documentado para nuevos remixes con créditos claros.

## Benchmarks y rendimiento

Resultados declarados en la model card para los cinco seeds del Arena:

| Rating bout | Distancia (cm) | Origen base | Mejora de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169.07330 | DenRakEiw `git-pull-force-v17zs-169009` (169.07144 cm) | +0.001866 cm |
| Seed 2 | 169.21842 | alinalabaz `tug-rating-v66` (169.13251 cm) | +0.085908 cm |
| Seed 3 | 168.93515 | alinalabaz `tug-rating-v69` (168.82384 cm) | +0.111306 cm |
| Seed 4 | 169.47031 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935 cm) | +0.000960 cm |
| Seed 5 | 168.55804 | DenRakEiw `git-pull-force-v17zt-169011` (168.55804 cm) | mismo score; 25 valores de acción ajustados |
| **Media** | **169.051044 cm** | | |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB, por lo que el modelo es muy pequeño, pero la card no publica el número de parámetros ni el tamaño en disco del ONNX.
- GPU recomendadas: no disponibles. La evaluación se ha hecho en la infraestructura del Arena con ONNX Runtime 1.24.4 sobre procesos Linux x86_64.
- Ejecución en GPU de consumo: no se confirma; dado el tamaño del repositorio (0.0 GB), es previsible que quepa en cualquier GPU e incluso en CPU, pero no hay dato oficial.
- Opciones de despliegue: librería `microduck` con ONNX Runtime (versión probada 1.24.4) y MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Sí se ha verificado la reproducibilidad: dos procesos Linux x86_64 independientes dieron los mismos cinco resultados y el mismo trace.

## Comparativa con modelos similares

La categoría es la de políticas Microduck para Tug of War. Los modelos comparables se encuentran entre los 20 modelos base declarados:

| Modelo | Tipo | Contexto / entorno | Resultado Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-r478-f588e03d (este) | remix / merge con búsqueda | Microduck Arena, 5 seeds | mean 169.051044 cm | no disponible | Hugging Face (repo público) |
| DenRakEiw `git-pull-force-v17zs-169009` | política base | Microduck Arena | 169.07144 cm (Seed 1) | no disponible | Hugging Face |
| alinalabaz `tug-rating-v66` | política base | Microduck Arena | 169.13251 cm (Seed 2) | no disponible | Hugging Face |
| alinalabaz `tug-rating-v69` | política base | Microduck Arena | 168.82384 cm (Seed 3) | no disponible | Hugging Face |
| DenRakEiw `git-pull-force-v17zm-169009` | política base | Microduck Arena | 169.46935 cm (Seed 4) | no disponible | Hugging Face |
| DenRakEiw `git-pull-force-v17zt-169011` | política base | Microduck Arena | 168.55804 cm (Seed 5) | no disponible | Hugging Face |
| alexhegit `microduck-tug-rocm` | política base | Microduck Arena | no disponible | Apache-2.0 | Hugging Face |

No hay más parámetros comparables (contexto, número de parámetros, benchmarks de lenguaje) porque se trata de políticas de control en simulación, no de modelos de lenguaje.

## Limitaciones y advertencias

- Restricción de uso explícita en la card: "Not a controller for a real robot"; el modelo ha sido entrenado y evaluado únicamente en el entorno simulado MuJoCo del Microduck Arena.
- Licencia: no disponible. Los modelos base de alinalabaz y DenRakEiw no declaran licencia y el autor del repo indica que no se re-licensian; solo el trabajo de alexhegit es Apache-2.0 y se incluye su texto. Esto supone una incertidumbre legal para cualquier uso comercial.
- Créditos y consentimiento: la card reconoce que no se pidió permiso a los autores de los modelos base antes de publicar el merge; si algún autor se opone, se pide abrir una discusión en el repositorio. Riesgo de retirada del modelo.
- Alcance de la mejora: los incrementos propios son muy pequeños (+0.001866, +0.085908, +0.111306 y +0.000960 cm) y solo afectan a acciones al final del bout; no hay evidencia de generalización a otras semillas o configuraciones.
- Overfitting a semillas: la política se evalúa solo en los cinco seeds publicados y modifica acciones específicas de esos bouts, por lo que no está claro su comportamiento en otras condiciones.
- Datos incompletos: sin arquitectura, tamaño de parámetros, contexto, idiomas ni tipos de cuantización documentados; no inventar valores para esos campos.
- Cero descargas y cero likes en el momento de la ficha, lo que limita la validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r478-f588e03d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Evidencia de reproducibilidad: `x86-replay-receipt.json` (incluido en el repositorio)
- Archivo de créditos y licencias: `NOTICE` (incluido en el repositorio)
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v69, https://huggingface.co/alinalabaz/microduck-tug-rating-v22, https://huggingface.co/alinalabaz/microduck-tug-rating-v21, https://huggingface.co/alinalabaz/microduck-tug-rating-v20, https://huggingface.co/alinalabaz/microduck-tug-rating-v19, https://huggingface.co/alinalabaz/microduck-tug-rating-v7, https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelos base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos base de rumezhak y alexhegit: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm
