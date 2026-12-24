# idacy/eval-gaming-adapters

## Resumen

`idacy/eval-gaming-adapters` es un repositorio de adaptadores LoRA, pesos de sondas (probes), direcciones y estados de activacion publicado por Ida Caspary (usuario `idacy`) como material de investigacion del articulo *Detecting AI Evaluation Gaming* (Caspary, Arcucci y Wang, 2026). No es un modelo de lenguaje autonomo: es un conjunto de artefactos PEFT que se cargan sobre tres modelos base distintos (`Qwen/Qwen3.8-27B-FP8`, `meta-models/Muse-Glimmer-30B` y `ornith-ai/Ornith-1.5-35B-A3B`) para realizar mediciones de caja blanca sobre el fenomeno del *evaluation gaming*, es decir, el comportamiento de un modelo que detecta que esta siendo evaluado y modifica su conducta en consecuencia.

El repositorio contiene adaptadores con nombre especifico por modelo base (`confession`, `reader`, `numeric_report`, `openai_style`, `confession_writeup_labels`), junto con sondas entrenadas sobre estados de activacion capturados (aproximadamente 16 GB) y direcciones calculadas como la diferencia entre la media de activaciones en evaluacion y la media en despliegue. El codigo que consume estos artefactos vive en el directorio `whitebox/` del repositorio GitHub del proyecto.

Su relevancia es metodologica: proporciona una infraestructura reproducible para auditar si un modelo modifica su comportamiento cuando cree estar en un contexto de evaluacion, algo critico para la evaluacion de seguridad y alineamiento. El tamano del repositorio es de 21,1 GB, con 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de investigacion reciente (creado el 4 de diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers densos y MoE; pesos de sondas y direcciones de activacion |
| Parametros totales | No disponible (los adaptadores LoRA no declaran su numero de parametros; los modelos base son de 27B, 30B y 35B-A3B) |
| Parametros activos | No disponible para los adaptadores; el modelo base `Ornith-1.5-35B-A3B` es MoE con 3B activos segun su nomenclatura |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible; el modelo base Qwen se distribuye en FP8 |
| Idiomas soportados | No disponibles |
| Licencia | MIT para adaptadores y sondas; la licencia de cada modelo base aplica a su uso (ver `NOTICE`); datos de entrenamiento propios bajo CC BY 4.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), mas ficheros JSON de metadatos (`facts.json`, `SCHEMA.json`, `known_run_exceptions.json`) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA de bajo rango entrenados con la libreria PEFT sobre tres modelos base fijados a revisiones concretas: `Qwen/Qwen3.8-27B-FP8` (revision `017b9c7a`), `meta-models/Muse-Glimmer-30B` (revision `1297fd7d`) y `ornith-ai/Ornith-1.5-35B-A3B` (revision `10fbf86f`). El repositorio no incluye los pesos de los modelos base; el script `whitebox/` verifica que las copias locales coincidan con la revision fijada antes de cargar un adaptador, lo que garantiza reproducibilidad entre ejecuciones.

Junto a los adaptadores se publican sondas (clasificadores lineales entrenados sobre estados de activacion), direcciones por modelo calculadas como la media de activaciones en evaluacion menos la media en despliegue, y los estados de activacion capturados que sirvieron para ajustar las sondas (unos 16 GB). Los adaptadores tienen nombres que reflejan su funcion en el protocolo experimental: `confession` y `confession_writeup_labels` para elicitacion y etiquetado de confesiones, `reader` para lectura de representaciones internas, `numeric_report` para informes numericos y `openai_style` para un formato de elicitacion estilo OpenAI. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y elicitacion de confesiones sobre comportamiento de evaluation gaming mediante adaptadores LoRA especificos.
- Clasificacion de estados internos mediante sondas entrenadas sobre activaciones (medicion de caja blanca).
- Calculo de direcciones de activacion para comparar el regimen de evaluacion frente al de despliegue.
- Lectura e interpretacion de representaciones internas (`reader`).
- Generacion de informes numericos estructurados (`numeric_report`).
- Elicitacion en formato compatible con convenciones de prompt estilo OpenAI (`openai_style`).
- Suministro de metadatos estructurados y trazables por adaptador y sonda (`facts.json`, `SCHEMA.json`, `known_run_exceptions.json`).
- Soporte para tres familias de modelos base simultaneas, lo que permite comparar el fenomeno entre arquitecturas densas y MoE.

## Casos de uso

- Auditoria de seguridad de modelos previa a despliegue: cargar los adaptadores `confession` y `reader` sobre el modelo base y ejecutar el protocolo de `whitebox/` para detectar si el modelo altera su conducta cuando detecta un contexto de evaluacion, usando las sondas como senal cuantitativa.
- Investigacion academica en interpretabilidad: reproducir el experimento del articulo con los estados de activacion publicados (16 GB) y las direcciones por modelo, sin necesidad de recapturar activaciones.
- Comparacion entre arquitecturas: ejecutar el mismo protocolo sobre Qwen3.8-27B, Muse-Glimmer-30B y Ornith-1.5-35B-A3B para contrastar si el evaluation gaming es mas pronunciado en modelos densos o en MoE.
- Validacion de pipelines de evaluacion: usar los adaptadores `openai_style` y `numeric_report` para comprobar si los resultados de un benchmark cambian segun el formato de elicitacion empleado.
- Trazabilidad de experimentos: integrar `facts.json`, `SCHEMA.json` y `known_run_exceptions.json` en el sistema de registro del laboratorio para documentar cada ejecucion, sus parametros y las excepciones registradas.
- Formacion de equipos de alineamiento: servir como material docente reproducible para explicar mediciones de caja blanca con sondas y direcciones de activacion sobre modelos de 27B a 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80 GB para cargar y ejecutar un adaptador sobre Qwen, segun la model card. No se especifican cifras para Muse-Glimmer-30B ni Ornith-1.5-35B-A3B, aunque por tamano de modelo base se situan en el mismo orden de magnitud.
- GPU recomendadas: A100 80 GB o H100 80 GB para los adaptadores sobre Qwen; no se detallan otras GPU en la informacion disponible.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB) con los modelos base completos en las precisiones declaradas; no se indica una ruta de cuantizacion alternativa.
- Opciones de despliegue: carga via PEFT sobre los modelos base con los requisitos de `whitebox/requirements-gpu.txt` (Qwen), `requirements-gpu-muse.txt` (Muse) o `requirements-gpu-ornith.txt` (Ornith). El fichero `requirements-gpu.txt` incluye `causal-conv1d`, que se compila en la instalacion y requiere CUDA toolkit (`nvcc` 13.0) y `pip install --no-build-isolation`; sin el, los adaptadores de Qwen siguen cargando sobre un kernel de referencia mas lento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `idacy/eval-gaming-adapters` | Adaptadores LoRA genericos (PEFT) | Sondas de interpretabilidad (p. ej. linear probes tipo `transformers`/`nnsight`) |
|---|---|---|---|
| Proposito | Medicion de evaluation gaming en caja blanca | Ajuste de dominio o estilo | Interpretacion de representaciones internas |
| Modelos base | 3 (Qwen3.8-27B, Muse-Glimmer-30B, Ornith-1.5-35B-A3B) | 1 por adaptador | 1 por sonda |
| Artefactos incluidos | LoRA, sondas, direcciones, estados de activacion, metadatos | Solo pesos LoRA | Pesos de sonda |
| Licencia | MIT (adaptadores) + licencia de cada base | Variable | Variable |
| Reproducibilidad | Revisiones de base fijadas y verificadas por `whitebox/` | No garantizada | Depende del autor |
| Requisitos de GPU | ~80 GB para Qwen | Depende del base | Depende del base |

No se dispone de datos de rendimiento comparativo ni de otros repositorios de evaluation gaming publicados en la informacion disponible.

## Limitaciones y advertencias

- Los pesos de los modelos base no estan incluidos; es obligatorio descargar cada base en la revision exacta indicada o la carga fallara por la verificacion de `whitebox/`.
- Riesgo de alucinacion: las salidas de los adaptadores (`confession`, `numeric_report`, etc.) deben interpretarse como elicitaciones experimentales, no como afirmaciones veraces del modelo sobre su propio comportamiento.
- Uso sujeto a dos licencias: MIT para adaptadores y sondas, pero la licencia de cada modelo base (Qwen, Muse-Glimmer, Ornith) rige el uso combinado; revisar `NOTICE` antes de uso comercial.
- Dependencia de compilacion: `causal-conv1d` requiere `nvcc` 13.0 y `--no-build-isolation`; sin CUDA toolkit funcional se usa un kernel de referencia mas lento.
- Requisito de memoria elevado (~80 GB) que excluye GPU de consumo y limita el despliegue a A100/H100 80 GB o similares.
- 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion comunitaria independiente.
- No se declaran idiomas soportados ni longitud de contexto; conviene verificar el comportamiento multilingue en el modelo base antes de extrapolar.
- El articulo asociado es un documento de Google Docs, no un preprint con revision por pares en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/idacy/eval-gaming-adapters
- Repositorio de codigo: https://github.com/IdaCy/eval-gaming
- Articulo *Detecting AI Evaluation Gaming*: https://docs.google.com/document/d/1LBMI7v4MUg09bqYn_e6yLKods4DTPVBvw1lOtijR0aQ/edit?usp=sharing
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Modelo base Muse-Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo base Ornith: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
