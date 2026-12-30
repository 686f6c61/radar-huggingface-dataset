# biofold-jl/rfdiffusion3

## Resumen

RFdiffusion3 es un modelo de diseño de proteinas basado en difusion desarrollado por el Institute for Protein Design (Universidad de Washington), cuya arquitectura y pesos originales se distribuyen a traves de RosettaCommons/foundry. Este repositorio (`biofold-jl/rfdiffusion3`) contiene conversiones no oficiales de los pesos de RFdiffusion3 (`rfd3`) y de su variante RFD3NA (`rfd3na`) a formato safetensors, pensadas para su uso desde la libreria en Julia LuxRFDiffusion.jl.

La relevancia del repositorio es practica: facilita la carga de los pesos originales, que vienen empaquetados como checkpoints de PyTorch Lightning (con pesos vivos, EMA, optimizador y configuracion de entrenamiento), en un formato estandar de safetensors que solo conserva la copia EMA utilizada en inferencia, con 168,04 millones de parametros en float32 y verificacion bit a bit frente a la red de referencia.

No es un modelo de lenguaje ni un transformer de proposito general: no hay datos de contexto, idiomas, cuantizacion ni benchmarks tipo MMLU/HumanEval. La ficha refleja esta naturaleza y marca como "no disponible" todo lo que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para diseno de proteinas (arquitectura concreta no disponible en la informacion proporcionada) |
| Parametros totales | 168,04 millones (copia EMA, float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (no es modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documenta cuantizacion) |
| Idiomas soportados | No aplica (modelo de biologia estructural) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`rfd3.safetensors`, `rfd3na.safetensors`) |

## Arquitectura y entrenamiento

El modelo original es RFdiffusion3, una red de difusion para generacion y diseno de estructuras de proteinas, publicada por el Institute for Protein Design junto con el repositorio RosettaCommons/foundry. La informacion disponible no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion o condicionamiento), el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste por preferencias; todos esos datos deben considerarse no disponibles en esta ficha. Existe una variante RFD3NA (`rfd3na`) orientada a acidos nucleicos segun los tags del repositorio.

La innovacion relevante de este repositorio concreto es el proceso de conversion: los checkpoints originales son ficheros de PyTorch Lightning que contienen los pesos vivos (`model.*`), su media movil exponencial (`shadow.*`), el optimizador y la configuracion de entrenamiento. La conversion conserva unicamente la copia EMA (`shadow.*`), elimina ese prefijo (las claves pasan a leerse como `token_initializer.*` y `diffusion_module.*`), descarta el flag `use_rmsnorm` de `rfd3` (un buffer que ningun codigo lee), escribe los tensores float32 sin redondeo ni renombrado y registra en la cabecera del safetensors el fichero origen, su hash y el paso de entrenamiento. Cada tensor se verifico como bit a bit identico a la red que construye la referencia de Foundry (`9bb95da`). Los checkpoints de origen son `rfd3_foundry_2025_12_01_remapped.ckpt` (SHA-256 `9b3f8592...d67c1`) y `rfd3na-1190.ckpt` (SHA-256 `e8802fbc...99039a`).

## Capacidades

- Generacion de estructuras de proteinas mediante difusion a partir de la condicion de diseno que acepte el pipeline original.
- Variante RFD3NA para diseno relacionado con acidos nucleicos, segun los tags del repositorio.
- Pesos listos para cargar en safetensors desde LuxRFDiffusion.jl, sin dependencia de Lightning para la inferencia.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni agentes: es un modelo de biologia estructural.
- Capacidades multilingues: no aplica.

## Casos de uso

- Integracion en pipelines en Julia: usar `rfd3.safetensors` como entrada directa en LuxRFDiffusion.jl para ejecutar diseno de proteinas sin convertir manualmente el checkpoint de Lightning en cada experimento.
- Reproducibilidad de experimentos: el repositorio registra en la cabecera el fichero origen, su hash y el paso de entrenamiento, lo que permite auditar que los pesos cargados corresponden exactamente al checkpoint de referencia.
- Despliegue ligero en inferencia: al conservar solo la copia EMA (168,04 millones de parametros en float32, sin optimizador ni pesos vivos), se reduce el tamano y se simplifica la carga respecto al checkpoint Lightning completo.
- Trabajos academicos de biologia estructural: evaluar RFdiffusion3 y RFD3NA desde entornos Julia cuando el flujo principal de Foundry es Python.
- Comparacion de variantes: disponer de `rfd3` y `rfd3na` en el mismo formato permite conmutar entre el modelo de proteinas y el de acidos nucleicos con un cambio de fichero.
- Verificacion de conversiones: la documentacion de la conversion bit a bit sirve como referencia para quien necesite portar los mismos pesos a otros formatos o frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, el repositorio ocupa 1,3 GB y el modelo convertido tiene 168,04 millones de parametros en float32 (aproximadamente 672 MB solo en pesos, mas memoria de activaciones no documentada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga via safetensors en LuxRFDiffusion.jl (Julia). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RFdiffusion3 (pesos originales Foundry) | 168,04 M (copia EMA) | No aplica | No disponible | BSD-3-Clause | `files.ipd.uw.edu/pub/rfd3/` |
| RFD3NA (pesos originales Foundry) | No disponible | No aplica | No disponible | BSD-3-Clause | `files.ipd.uw.edu/pub/rfdiffusion3na/` |
| biofold-jl/rfdiffusion3 (esta conversion) | 168,04 M (copia EMA) | No aplica | No disponible | BSD-3-Clause | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial: no esta afiliada al Institute for Protein Design y cualquier diferencia de comportamiento respecto al original debe atribuirse al port.
- No se ofrecen garantias de validacion funcional mas alla de la comprobacion bit a bit de los tensores frente a la red de referencia de Foundry (`9bb95da`); no se documentan pruebas de inferencia end-to-end.
- El repositorio solo incluye la copia EMA de los pesos; quien necesite los pesos vivos o reanudar entrenamiento debe acudir a los checkpoints originales.
- No hay datos sobre sesgos, riesgo de alucinacion, limitaciones de condicionamiento ni comportamiento en dominios fuera de los descritos por el autor.
- La licencia BSD-3-Clause cubre tambien los pesos y permite uso comercial con atribucion, pero conviene revisar los terminos del proyecto original en RosettaCommons/foundry antes de produccion.
- El pipeline de Hugging Face aparece como "no disponible", por lo que no se puede invocar mediante la API de inferencia estandar.
- Repositorio sin descargas ni likes en el momento de la consulta, creado el 29 de diciembre de 2026: no existe validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/biofold-jl/rfdiffusion3
- LuxRFDiffusion.jl (puerto en Julia): https://github.com/Janssena/LuxRFDiffusion.jl
- RosettaCommons/foundry (codigo y pesos originales): https://github.com/RosettaCommons/foundry
- Checkpoints originales RFdiffusion3: `files.ipd.uw.edu/pub/rfd3/`
- Checkpoints originales RFD3NA: `files.ipd.uw.edu/pub/rfdiffusion3na/`
