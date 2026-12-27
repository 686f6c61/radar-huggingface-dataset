# jrubiosainz/microduck-tug-r96-9f6e64bd

## Resumen

`jrubiosainz/microduck-tug-r96-9f6e64bd` es una politica de control para el entorno de simulacion Tug of War de la Microduck Arena, un espacio de Hugging Face gestionado por Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` como entrada de competicion: no es un LLM ni un modelo de lenguaje, sino una red de politica entrenada para controlar un robot simulado en una tarea de fuerza (tug of war) dentro de MuJoCo.

La ficha se distribuye en formato ONNX bajo la libreria `microduck` y con pipeline `robotics`. Segun la model card, el repositorio ocupa 0.0 GB y no declara licencia ni idiomas. El peso de la politica tiene hash SHA-256 `9f6e64bd3f46707e24d60bf01f1ef9a6322ac910e8f235531801f8dc27e9a733`.

Su relevancia es acotada: se trata de un remix de busqueda sobre politicas previas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit) que mejora marginalmente las puntuaciones de cinco "rating bouts" en la arena. No esta pensado para controlar un robot real, tal y como advierte explicitamente la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica para robotica simulada (no se detalla la topologia interna); empaquetada como ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la politica actua por pasos de simulacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de control, no linguistico) |
| Licencia | no disponible (la model card indica que las fuentes no declaran licencia; solo `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (numero de capas, tipo de capa, dimensiones). Lo que si detalla es el proceso de generacion: el modelo es un **merge** de veinte politicas base y un **remix con busqueda propia**. Para cada uno de los cinco "rating bouts" se parte de la mejor puntuacion publicada por otro autor para esa semilla y se aplica una busqueda local que modifica unas pocas acciones cerca del final del episodio. Las primeras 26 acciones de cada episodio no se tocan.

Cada cambio se reproduce sobre el codigo propio de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en runner Linux x86_64) y se conserva solo si mejora la puntuacion. El resto de bouts (incluidos todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`.

La evidencia incluye `x86-replay-receipt.json` con dos procesos independientes que producen los mismos cinco resultados y la misma traza.

## Capacidades

- Control de politica para el entorno Tug of War de Microduck Arena (simulacion MuJoCo).
- Generacion de acciones paso a paso para el robot simulado; no hay generacion de texto ni razonamiento simbolico.
- Reproducibilidad verificada: dos ejecuciones independientes en Linux x86_64 devuelven resultados identicos.
- Integracion con el flujo de la Arena mediante ONNX Runtime 1.24.4.
- No soporta tool calling, function calling ni agentes multi-paso en el sentido de un LLM.
- No tiene capacidades multilingues, vision, audio ni modo "thinking".
- Mejoras marginales cuantificadas sobre las politicas base en cinco semillas concretas:
  - Seed 1: +0.000006 cm sobre `git-pull-force-v17t-169007` (169.05842 cm)
  - Seed 2: puntuacion identica a `git-pull-force-v17v-169007` (169.12681 cm), con 4 valores de accion ajustados
  - Seed 3: +0.000489 cm sobre `tug-rating-v23` (168.82331 cm)
  - Seed 4: +0.000525 cm sobre `git-pull-force-v17i-169006` (169.46826 cm)
  - Seed 5: +0.000006 cm sobre `git-pull-force-v17r-169007` (168.55797 cm)

## Casos de uso

- Competicion en Microduck Arena: el modelo se presenta como entrada para la categoria Tug of War, donde se evalua contra otras politicas en el entorno oficial de la Arena (MuJoCo + ONNX Runtime).
- Reproduccion de resultados de investigacion: la model card incluye un recibo de replay (`x86-replay-receipt.json`) que permite verificar las puntuaciones en un entorno Linux x86_64 con versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Estudio de merges y busqueda local en politicas de control: sirve como caso practico de como aplicar una busqueda sobre acciones terminales a politicas ya publicadas sin reentrenar la red.
- Benchmarking de politicas roboticas en simulacion: permite comparar cinco semillas concretas frente a las politicas base y medir diferencias al nivel de milesimas de centimetro.
- Base para experimentos de ajuste fino sobre entornos tug of war: el propio modelo depende de `microduck-tug-cup8-a66-g66-centre` para los bouts de copa, lo que muestra como se encadenan fine-tunings entre autores.
- Analisis de atribucion de autorias en repositorios de modelos: el `NOTICE` del repositorio documenta cada fuente con su revision exacta, util para auditar trazabilidad de merges.

## Benchmarks y rendimiento

Los unicos datos publicados son las puntuaciones de los cinco bouts de rating en la Microduck Arena (distancia en cm):

| Bout | Resultado (cm) | Politica base | Mejora atribuida |
|---|---|---|---|
| Seed 1 | 169.05843 | `DenRakEiw/microduck-git-pull-force-v17t-169007` (169.05842) | +0.000006 cm |
| Seed 2 | 169.12681 | `DenRakEiw/microduck-git-pull-force-v17v-169007` (169.12681) | 0 cm (4 acciones ajustadas) |
| Seed 3 | 168.82380 | `alinalabaz/microduck-tug-rating-v23` (168.82331) | +0.000489 cm |
| Seed 4 | 169.46878 | `DenRakEiw/microduck-git-pull-force-v17i-169006` (169.46826) | +0.000525 cm |
| Seed 5 | 168.55797 | `DenRakEiw/microduck-git-pull-force-v17r-169007` (168.55797) | +0.000006 cm |
| Media | 169.007161 | — | — |

No hay resultados de benchmarks tipo MMLU, HumanEval o GSM8K porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada.
- El tamano del repositorio se indica como 0.0 GB, lo que sugiere un artefacto ONNX muy pequeno, coherente con una politica de control.
- GPU recomendadas: no disponibles. El entorno de validacion documentado es CPU con ONNX Runtime 1.24.4 sobre Linux x86_64; no se menciona aceleracion por GPU.
- Cabe previsiblemente en cualquier hardware capaz de ejecutar ONNX Runtime y MuJoCo para la simulacion; no hay confirmacion explicita en la model card.
- Opciones de despliegue: la libreria oficial es `microduck`; el runtime verificado es ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1.
- Latencia y throughput: no disponibles. El autor solo afirma que dos procesos independientes obtuvieron los mismos resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado rating | Licencia | Notas |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r96-9f6e64bd` | Politica ONNX (merge + busqueda local) | 169.007161 cm (media) | no disponible | Remix de 20 politicas base; no controla robot real |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | Politica ONNX | 169.05842 cm (seed 1) | no disponible | Fuente directa del bout de seed 1 |
| `alinalabaz/microduck-tug-rating-v23` | Politica ONNX | 168.82331 cm (seed 3) | no disponible | Fuente del bout de seed 3 |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica ONNX | no disponible para rating; juega todos los bouts de copa | no disponible | Fine-tuning de alinalabaz sobre rumezhak |

Comparativa de parametros, contexto y rendimiento general: no disponible, ya que las fichas de las politicas base no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- **Solo simulacion**: la model card advierte explicitamente "Simulation only" y "Not a controller for a real robot". No debe usarse para controlar hardware fisico.
- **Licencias**: el autor indica que las fuentes de otros autores no declaran licencia y que no se ha pedido permiso antes de publicar el remix. Solo el trabajo de `alexhegit` es Apache-2.0. Si algun autor objetase, la propia model card pide abrir una discusion en el repositorio.
- **Uso comercial**: no se puede asumir permiso de uso comercial, ya que ninguna licencia esta declarada en este repositorio ni en la mayoria de las fuentes.
- **Alcance de la mejora**: las ganancias son del orden de milesimas de centimetro, salvo la seed 4 (+0.000525 cm). Parte del resultado proviene de las politicas base, no de esta entrada.
- **Sesgos**: no disponibles en la informacion proporcionada. Dado que la politica se ha optimizado sobre cinco semillas concretas de la Arena, puede sobreajustar a esas semillas y no generalizar a otras condiciones.
- **Dependencia de entorno**: el renderizado de resultados solo se ha verificado en Linux x86_64 con versiones fijas de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. Cambios de version pueden alterar los resultados.
- **Riesgo de alucinacion**: no aplica en el sentido de un LLM; sin embargo, las politicas de control pueden producir trayectorias inesperadas fuera de las condiciones de entrenamiento.
- **Trazabilidad**: la model card reconoce explicitamente que la primera autoria de cada bout corresponde a otros autores y documenta en `NOTICE` cada revision, lo que conviene revisar antes de reutilizar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r96-9f6e64bd
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Politica base de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes de bouts de rating citadas en la model card:
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de replay incluido en el repo: `x86-replay-receipt.json` (mismo repositorio)
- Fichero de atribucion: `NOTICE` (mismo repositorio)
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
