# malharinamdar/indic-sae-universality

## Resumen

`malharinamdar/indic-sae-universality` no es un modelo generativo al uso, sino un paquete de artefactos de investigacion para interpretabilidad mecanicista. Lo publica Malhar Inamdar (PICT) como material reproducible del articulo *Stress-Testing Sparse-Feature Universality and the Matryoshka Hierarchy in Monolingual Indic Small Language Models*, presentado en UniReps 2026. El repositorio agrupa tres modelos base de 54 millones de parametros (hindi, marathi y bengali), diccionarios de autoencoders dispersos (SAE) entrenados sobre la capa 3 de esos modelos y scripts de analisis de similitud representacional.

El problema que aborda es si las caracteristicas dispersas aprendidas por un SAE son universales entre idiomas y si existe una jerarquia tipo Matryoshka en la que prefijos de caracteristicas capturan conceptos mas gruesos. Los modelos base son nanoGPT de seis bloques, ocho cabezas y ancho residual 512, entrenados con historias infantiles sinteticas (Regional-TinyStories) y tokenizador Sarvam-1.

Su relevancia es metodologica: aporta checkpoints, diccionarios BatchTopK, firmas de conceptos y codigo para reproducir experimentos de interpretabilidad en modelos indic pequenos, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanoGPT): 6 bloques, 8 cabezas, ancho residual 512 |
| Parametros totales | 54M (cada modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), marathi (mr), bengali (bn) |
| Licencia | Base: Apache-2.0 (LICENSE-base.txt); codigo `loader/`: MIT; licencia del paquete SAE: no disponible |
| Formato de pesos | safetensors (matriz de embedding/salida atada en una sola copia; optimizador omitido) |

## Arquitectura y entrenamiento

Los tres modelos base son nanoGPT de 54M parametros con seis bloques transformer, ocho cabezas de atencion y dimension residual 512, entrenados con historias infantiles sinteticas directas en hindi, marathi y bengali (Regional-TinyStories, originalmente liberados por Patil et al.). Usan el tokenizador Sarvam-1. Los checkpoints publicados contienen los pesos de inferencia originales convertidos a safetensors, sin estado del optimizador, y conservan la licencia Apache-2.0 aguas arriba.

Sobre la capa 3 (indice cero, tras el cuarto bloque transformer) se entrenaron diccionarios SAE BatchTopK con estructura Matryoshka, para modelos directos, modelos entrenados con corpus traducidos y lineas base aleatorias disponibles. Los ficheros de configuracion registran la escala residual, ajustes de entrenamiento relacionados con umbrales, idioma, capa, anchos de prefijo y metricas de salud; los umbrales aprendidos se almacenan como buffers en el safetensors. La carpeta `sae/september/` conserva un SAE aleatorio de marathi recuperado tras una reparacion. El paquete incluye firmas de conceptos (listas de sustantivos) y analisis de sensibilidad conjunta sobre 102 sustantivos.

## Capacidades

- Generacion de texto en hindi, marathi y bengali sobre dominio de historias infantiles sinteticas (modelos base de 54M).
- Extraccion de caracteristicas dispersas mediante SAE BatchTopK Matryoshka entrenados sobre la capa 3.
- Analisis de similitud representacional entre idiomas y entre condiciones de entrenamiento (corpus directo frente a traducido).
- Evaluacion de universalidad de caracteristicas y de jerarquia Matryoshka por prefijos de dimension.
- Carga estricta de tensores y ejecucion emparejada de checkpoint hindi y SAE mediante `load_example.py`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de interpretabilidad: cargar los checkpoints de 54M y los SAE de la capa 3 con `loader/` y `load_example.py` para replicar las firmas de conceptos del articulo.
- Estudio de universalidad entre idiomas: comparar firmas de sustantivos en hindi, marathi y bengali alineando identificadores de concepto (recordando eliminar la fila 173 del listado bengali antes de emparejar).
- Analisis de jerarquia Matryoshka: evaluar como varian las firmas al truncar prefijos de caracteristicas del diccionario, usando los anchos de prefijo registrados en la configuracion del SAE.
- Investigacion de metodos SAE: usar los diccionarios BatchTopK y las lineas base aleatorias como referencia para comparar tecnicas de entrenamiento de autoencoders dispersos.
- Docencia y formacion: material reproducible y ligero (54M) para ensenar interpretabilidad mecanicista sin requerir GPUs de gran memoria.
- Auditoria metodologica: verificar hashes de procedencia (`sae/provenance.json`, `analysis/fused-manifest.json`) y reproducir el analisis de sensibilidad de 102 sustantivos con los scripts de CPU incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 54M parametros en fp32 el peso ronda 216 MB, y el repositorio completo ocupa 2,3 GB.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre (dato no confirmado en la model card).
- Opciones de despliegue: carga directa con Python, PyTorch, safetensors y huggingface_hub usando las clases nanoGPT y SAE de `loader/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-sae-universality (este) | 54M por base + SAE | no disponible | Interpretabilidad (SAE) en indic | Base Apache-2.0; codigo MIT; SAE no disponible | Hugging Face + GitHub |
| Regional-TinyStories (Patil et al.) | 54M | no disponible | LM sintetico indic | Apache-2.0 | Upstream referenciado |
| Modelos indic generalistas (p. ej. familia IndicBERT/IndicLM) | variable | variable | LM/encoder indic | variable | no disponible en esta ficha |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos se entrenaron exclusivamente con historias infantiles sinteticas; su comportamiento y los resultados solo generalizan a las condiciones evaluadas.
- Cobertura linguistica limitada a hindi, marathi y bengali.
- El articulo no atribuye fraccion causal alguna a un generador compartido a partir de los intercambios de corpus.
- La lista de sustantivos bengali tiene una entrada extra en la posicion 173; hay que eliminarla y desplazar las filas posteriores para emparejar por significado.
- Los indices de caracteristicas pueden diferir entre entrenamientos; las dimensiones de caracteristica son especificas de cada modelo y las comparaciones linea base/hueco deben alinear identificadores de concepto.
- Licencia del paquete SAE no indicada; verificar antes de uso comercial.
- No es un modelo para produccion: no hay pipeline declarado, ni benchmarks, ni soporte de herramientas o agentes.
- Distinguir entre un mapa de conceptos y el emparejamiento de caracteristicas individuales, segun advierte la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/malharinamdar/indic-sae-universality
- Codigo y resultados originales: https://github.com/malharinamdar/indic-sae-universality
- Script de firmas: https://github.com/malharinamdar/indic-sae-universality/blob/main/src/signatures.py
- Ejemplo de carga: `load_example.py` (incluido en el repositorio de Hugging Face)
- Procedencia upstream: `base/upstream.json` (incluido en el repositorio)
- Hashes de SAE: `sae/provenance.json` (incluido en el repositorio)
