# mradermacher/gemma-4-12B-it-SCA-heresy-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-SCA-heresy-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `MuXodious/gemma-4-12B-it-SCA-heresy`, un derivado de la familia Gemma 4 de Google con aproximadamente 11.907 millones de parametros. El autor de la cuantizacion es mradermacher, que publica versiones estaticas en distintos niveles de precision (de Q2_K a Q8_0) junto con los ficheros `mmproj` necesarios para el componente multimodal.

El modelo base pertenece a la categoria de variantes "abliterated" o "decensored": se ha modificado el comportamiento de rechazo del modelo original para reducir las negativas ante peticiones sensibles. La ficha del Hub lo etiqueta como `heretic`, `uncensored`, `decensored` y `abliterated`, y declara `apache-2.0` como licencia, aunque enlaza a la licencia de Gemma 4 de Google.

Su relevancia practica es la de ofrecer un modelo de ~12B en GGUF ejecutable en GPU de consumo y en CPU mediante llama.cpp u Ollama, con soporte multimodal (via `mmproj`) y pensado para entornos donde se requiere menor filtrado de contenido. No obstante, la informacion publicada es escasa: no hay datos de arquitectura detallados, contexto, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer; detalles no publicados) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (segun metadatos de la model card); `mmproj` en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El modelo deriva de la familia Gemma 4 de Google, de la que se conoce el uso de transformers con atencion estandar, pero la model card no especifica numero de capas, dimensiones, mecanismo de atencion, ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco hay informacion sobre el entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Lo unico documentado es que el modelo base `gemma-4-12B-it-SCA-heresy` ha sido modificado mediante tecnicas de "abliteration" (eliminacion de la direccion de rechazo en los pesos) para producir una variante "decensored". Los ficheros `mmproj` indican que el modelo conserva capacidad multimodal (vision), aunque no se detalla el codificador visual.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `conversational`).
- Capacidad multimodal: los ficheros `mmproj` (f16 y Q8_0) son el suplemento necesario para procesar imagenes en llama.cpp.
- Comportamiento "uncensored"/"abliterated": reduce los rechazos ante peticiones que el modelo original filtraria.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo instruct de ~12B de la familia Gemma.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo se declara ingles (`en`).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- **Asistente conversacional local en ingles**: el modelo puede desplegarse con llama.cpp u Ollama en una GPU de consumo (Q4_K_M ocupa ~7,5 GB) para mantener conversaciones multi-turno sin depender de la nube, gracias a su tamano de ~12B y su formato GGUF.
- **Procesamiento de imagenes en local**: con el fichero `mmproj` cargado, el modelo puede describir o analizar imagenes en un flujo multimodal, util para prototipos de vision por computador sin API externa.
- **Generacion de contenido sin filtros en entornos controlados**: la variante abliterated es adecuada para investigacion sobre seguridad, red-teaming o generacion creativa donde se quiere evitar el exceso de rechazos del modelo original.
- **Evaluacion comparativa de cuantizaciones**: los distintos niveles (Q2_K a Q8_0) permiten medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo, util en estudios de eficiencia de inferencia.
- **Despliegue en estaciones de trabajo sin GPU dedicada**: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecucion en CPU con llama.cpp para tareas de generacion de texto de baja latencia exigida.
- **Fine-tuning o investigacion sobre modelos abliterated**: el modelo base `MuXodious/gemma-4-12B-it-SCA-heresy` puede servir como punto de partida para estudiar tecnicas de alineacion y desalineacion en modelos de ~12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo pesos, sin overhead de contexto): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Sumar ~1-3 GB adicionales para KV cache segun longitud de contexto.
- **GPU recomendadas**: para Q8_0, GPU de 16 GB o mas (RTX 4080/4090, A100 40GB, H100); para Q4_K_M, GPU de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090); para Q2_K/Q3_K_S, GPU de 6-8 GB.
- **Cabe en GPU de consumo**: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080/4090 con cuantizaciones Q4_K_M o inferiores; Q8_0 requiere 16 GB o mas.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los ficheros `mmproj` habilitan el soporte multimodal en llama.cpp. No se indica compatibilidad con vLLM o TGI para GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `mradermacher/gemma-4-12B-it-SCA-heresy-GGUF` | ~11,9B | no disponible | apache-2.0 (enlace a Gemma 4) | GGUF | Variante abliterated, multimodal via mmproj |
| `MuXodious/gemma-4-12B-it-SCA-heresy` | ~11,9B | no disponible | apache-2.0 | transformers/safetensors | Modelo base del que deriva la cuantizacion |
| Gemma 4 12B-it original (Google) | ~12B | no disponible | Gemma 4 license | safetensors/GGUF | Modelo oficial con filtrado de seguridad estandar |
| Otras variantes abliterated de ~12B (p. ej. Mistral/Llama 12B abliterated) | ~12B | variable | variable | GGUF | Categoria comparable de modelos decensored; datos no disponibles en esta busqueda |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- **Sesgos y seguridad**: al ser una variante abliterated/uncensored, el modelo puede generar contenido que el modelo original rechazaria; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- **Riesgo de alucinacion**: no hay evaluaciones publicadas; como todo modelo de ~12B, es esperable alucinacion en tareas factuales.
- **Idioma**: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- **Contexto**: no se especifica la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- **Licencia**: la model card declara `apache-2.0` pero enlaza a la licencia de Gemma 4 de Google; existe ambiguedad sobre las restricciones reales de uso comercial, que conviene verificar antes de produccion.
- **Cuantizacion**: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- **Soporte multimodal**: requiere cargar el fichero `mmproj` correspondiente; sin el, el modelo opera solo como texto.
- **Metadatos incompletos**: no hay informacion sobre arquitectura, entrenamiento ni benchmarks, lo que limita la evaluacion rigurosa.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
- Pagina de descarga y vision general: https://hf.tst.eu/model#gemma-4-12B-it-SCA-heresy-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
