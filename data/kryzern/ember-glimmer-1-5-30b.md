# Kryzern/Ember-Glimmer-1.5-30B

## Resumen

Ember-Glimmer-1.5-30B es un checkpoint cuantizado en EXL3 de precisión mixta del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (desarrollado por Meta), ensamblado por Kryzern y publicado el 27 de diciembre de 2026. Su objetivo es hacer operativo un modelo de 30B con capacidad de vision en una unica GPU de 16 GB de VRAM, comprimiendo los pesos a 12,85 GiB con una media de 4,06 bits por peso mediante mezcla empirica por proyeccion de distintas sensibilidades.

El checkpoint se apoya en el ecosistema EXL3-KFC de spiritbuun (rungs de 3,35, 4,35 y 5,10 bpw, mas 18 proyecciones quirurgicas a 5,10 bpw) y se distribuye con el codificador de vision EXL3 de 6,0 bpw integrado en `model-vision-exl3.safetensors`. Permite alcanzar entre 128K y 262K de contexto en una RTX 5070 Ti bajo Windows sin desbordamiento WDDM, con un rendimiento declarado de 275,4 tok/s de media y 4.082 tok/s en prefill amplio.

Es relevante ahora porque demuestra que un modelo de 30B con vision y contexto de 256K puede ejecutarse íntegramente en hardware consumer de gama media-alta sin pérdida de fidelidad apreciable respecto al BF16 original de 60 GB (0,0265 de KLD medio y 95,43% de Top-1 en un holdout ciego de 11 dominios). La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada (modelo base Muse-Glimmer-1.5-30B; cuantizacion EXL3 de precision mixta) |
| Parametros totales | 30B segun nombre del modelo; metadatos del Hub indican 8.242.739.584 parametros de pesos completos |
| Parametros activos | No aplica segun la informacion disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K-262K en una GPU de 16 GB (segun contexto declarado) |
| Tipos de cuantizacion | EXL3 de precision mixta: rungs de 3,35 / 4,35 bpw y 18 proyecciones a 5,10 bpw; media 4,06 bpw (4-bit); codificador de vision EXL3 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion proporcionada (tipo de transformer, número de capas, dimensiones, head count, etc.). La model card de este repositorio se centra en el proceso de cuantizacion y no describe el entrenamiento original del modelo.

El proceso de cuantizacion combina proyecciones cuantizadas con sensibilidades empiricas diferentes: la mayoria usa rungs de 3,35 y 4,35 bpw, con 18 proyecciones clave ascendidas a 5,10 bpw para proteger su contribucion a la salida. El codificador de vision se cuantiza por separado a 6,0 bpw y se carga sin retener VRAM persistente (0,00 GiB), lo que libera memoria para el contexto. Esta estrategia de mezcla por proyeccion pretende reducir la divergencia respecto al modelo original manteniendo un total de 12,85 GiB, por debajo del umbral de 16 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes (capacidades vision; tag `vision` y codificador de vision EXL3 integrado).
- Codigo en Python, C++ SIMD y Three.js con alta fidelidad medida (Top-1 entre 98,65% y 99,77% frente al BF16).
- Razonamiento matematico (KLD medio 0,0064 y Top-1 97,87% en el conjunto `math_combo`).
- Despliegue acelerado mediante decodificacion especulativa con el asistente DFlash-2 (tag `dflash`).
- Generacion de codigo en Three.js en tiempo real (395,0 tok/s sobre RTX 5070 Ti).
- Capturas y analisis de pantalla en HD con 1,18 s por imagen y sin retencion de VRAM.
- Compatibilidad con clientes OpenAI-compatible en el endpoint `http://127.0.0.1:19125/v1`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 128K-262K tokens en una unica GPU de 16 GB, lo que permite mantener el historial completo de un cliente sin truncar.
- Generacion de codigo en produccion: soporta Python, C++ SIMD y Three.js con Top-1 superior al 98,6% frente al BF16 original y cuantizacion lossless en `top_p=0.95`, adecuado para tareas de autocompletado y generacion de componentes frontend.
- Analisis de capturas de pantalla y UI: con el codificador de vision integrado, procesa imagenes HD en 1,18 s por captura sin retener VRAM, valido para herramientas de QA visual y automatizacion de pruebas.
- Asistentes locales con privacidad: al ejecutarse íntegramente en una RTX 5070 Ti de 16 GB sin dependencia de la nube, sirve para entornos donde los datos no pueden salir de la infraestructura local.
- Agentes y workflows multi-paso: combinado con el asistente DFlash-2 de decodificacion especulativa, alcanza 304,5 tok/s de media en codigo, lo que reduce la latencia en cadenas de razonamiento largas.
- Educacion e investigacion matematica: con fidelidad de 97,87% Top-1 en `math_combo`, puede emplearse como modelo tutor o de generacion de ejercicios con verificacion posterior.
- Revisiones analiticas sobre grandes documentos: el contexto extendido permite resumir y extraer informacion de contratos o informes extensos en una sola pasada.
- Prototipado rapido de aplicaciones multimodales: el servidor `ember_glimmer_serve.py` expone una API compatible con OpenAI, integrable en scripts y frameworks existentes sin reescritura.

## Benchmarks y rendimiento

### Fidelidad frente al modelo BF16 original (60 GB)

| Conjunto | Tokens puntuados | KLD medio | KLD mediano | TV top_p=0.95 | Conf flip (>0.25) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Holdout ciego 11 dominios | 4.155 | 0,0265 | 0,00059 | 0,0417 | 2,45% | 95,43% |
| Python (`code_py`) | 439 | 0,0019 | 0,000004 | 0,0057 | 0,23% | 99,77% |
| C++ SIMD (`code_cpp_simd`) | 604 | 0,0055 | 0,000002 | 0,0095 | 0,50% | 99,01% |
| Three.js (`code_threejs`) | 592 | 0,0051 | 0,000014 | 0,0148 | 0,52% | 98,65% |
| Math (`math_combo`) | 329 | 0,0064 | 0,000195 | 0,0212 | 0,64% | 97,87% |

### Comparativa en el mismo harness (holdout ciego 11 dominios)

| Modelo | Tamano (GiB) | KLD medio | KLD mediano | TV top_p=0.95 | Conf flip | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Ember-Glimmer-1.5-30B (este repo) | 12,85 | 0,0217 | 0,00042 | 0,0363 | 2,00% | 95,67% |
| spiritbuun kfc-4.35 | 13,73 | 0,0219 | 0,00044 | 0,0368 | 2,05% | 95,62% |
| Honkware exl3-4.0bpw | 12,68 | 0,0329 | 0,00055 | 0,0440 | 2,66% | 94,92% |
| spiritbuun kfc-3.35 | 10,79 | 0,0492 | 0,00098 | 0,0534 | 3,56% | 93,89% |

### Rendimiento en RTX 5070 Ti (16 GB, Windows, 128K de contexto)

- Media en codigo: 304,5 tok/s.
- Media global: 275,4 tok/s.
- `top_p=0,95` estocastico lossless: 250,3-255,7 tok/s.
- Three.js en vivo: 395,0 tok/s.
- Prefill amplio: 4.082 tok/s.
- A 120K de contexto: 166,8-168,4 tok/s.
- Captura HD: 1,18 s por imagen.

## Requisitos de hardware

- VRAM de pesos cargados en GPU: 12,85 GiB, mas 0,91 GiB del asistente DFlash-2, para un total de aproximadamente 13,76 GiB. El codificador de vision no retiene VRAM persistente (0,00 GiB).
- GPU de referencia declarada: RTX 5070 Ti con 16 GB bajo Windows, sin desbordamiento WDDM, con contexto entre 128K y 262K.
- No cabe en GPUs de 8-12 GB en la configuracion descrita; si en GPUs de 16 GB o superiores.
- Despliegue: `Ember Engine v2.2.0` (`glimmer_worker.exe` + `ember_glimmer_serve.py` + `ember_glimmer.bat`), compatible con clientes OpenAI-compatible en `http://127.0.0.1:19125/v1`.
- Libreria: exllamav3. No se declara soporte directo en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Requiere descargar por separado el asistente DFlash-2 para la decodificacion especulativa: `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw`.
- Latencia y throughput estimados: vease la seccion de benchmarks; los datos son para la RTX 5070 Ti y Windows.

## Comparativa con modelos similares

| Modelo | Tamano | KLD medio | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Ember-Glimmer-1.5-30B | 12,85 GiB | 0,0217 | 95,67% | Apache 2.0 | HF (Kryzern) |
| spiritbuun kfc-4.35 | 13,73 GiB | 0,0219 | 95,62% | Apache 2.0 | HF (spiritbuun) |
| Honkware exl3-4.0bpw | 12,68 GiB | 0,0329 | 94,92% | Apache 2.0 | HF (Honkware) |
| spiritbuun kfc-3.35 | 10,79 GiB | 0,0492 | 93,89% | Apache 2.0 | HF (spiritbuun) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~60 GB | referencia | referencia | Apache 2.0 | HF (meta-models) |

El checkpoint Ember-Glimmer-1.5-30B se posiciona como la variante con mejor relacion tamano/fidelidad dentro del grupo EXL3-KFC para Muse-Glimmer-1.5-30B, con una ligera ventaja de KLD frente a kfc-4.35 (0,0217 frente a 0,0219) a un tamano algo inferior (12,85 frente a 13,73 GiB).

## Limitaciones y advertencias

- La informacion sobre sesgos del modelo base, cobertura de idiomas y datos de entrenamiento no esta disponible en la documentacion proporcionada. Los parametros por idioma no se han publicado en este repositorio.
- La cuantizacion introduce divergencia respecto al BF16 original: en el holdout ciego de 11 dominios, la tasa de confianza invertida (>0,25) es del 2,45%, lo que puede manifestarse en alucinaciones o cambios de respuesta en entradas fuera de los dominios evaluados.
- No se ha publicado informacion sobre idiomas soportados; no se debe asumir calidad comparable al modelo BF16 en castellano o en idiomas distintos del ingles sin realizar evaluaciones propias.
- La licencia Apache 2.0 del checkpoint hereda del modelo base; se recomienda verificar los terminos exactos del modelo base en `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial, aunque el tag indica `apache-2.0`.
- El rendimiento reportado esta medido en RTX 5070 Ti bajo Windows; en otras GPUs de 16 GB, sistemas operativos o versiones de driver los resultados pueden diferir.
- El despliegue depende de Ember Engine v2.2.0 y del asistente DFlash-2; no se declara soporte directo en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Los benchmarks reportados son de fidelidad frente al BF16 (KLD, Top-1), no benchmarks estandar de tareas como MMLU o HumanEval, y no deben compararse directamente con publicaciones de terceros.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/Kryzern/Ember-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones EXL3-KFC de spiritbuun: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Asistente DFlash-2 de Honkware: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Repositorio Ember Engine: https://github.com/Kryzern/ember-engine
- Ficheros de Ember Engine: https://huggingface.co/Kryzern/ember-engine/tree/main
