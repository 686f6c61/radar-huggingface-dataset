# Jekoor/jekoor-80m-smoke-base

## Resumen
Jekoor 80M Smoke Base es un checkpoint de prueba ("smoke test") de un modelo de lenguaje de tipo llama publicado por el autor independiente Jekoor (Arya Septian Anggara, ingeniero AI/ML de Indonesia) en diciembre de 2026. El modelo esta orientado al idioma indonesio (`id`) y, segun la propia model card, se trata de un artefacto de validacion de pipeline, no de un modelo entrenado para produccion.

Los metadatos del Hub indican un tamano de 1.130.816 parametros efectivos en los pesos, muy por debajo del "80M" que sugiere el nombre del repositorio, y el repositorio tiene un tamano de 0.0 GB. La model card indica explicitamente que el preentrenamiento completo de 2B parametros "aun no se ha ejecutado". Es relevante ahora unicamente como referencia de un pipeline de entrenamiento en fase temprana para la comunidad indonesia de modelos abiertos, no como modelo utilizable.

No se dispone de informacion publicada sobre arquitectura interna detallada, datos de entrenamiento, benchmarks ni configuracion de cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | llama (familia declarada en tags) |
| Parametros totales | 1.130.816 (metadatos de pesos del Hub); el nombre del repo indica 80M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Los tags del Hub indican arquitectura de la familia llama (transformer decoder-only) y el repositorio se distribuye en formato safetensors. El recuento de parametros de los metadatos (1.130.816) es incompatible con un transformer llama entrenado de forma util, lo que concuerda con la declaracion del autor de que se trata de un artefacto de smoke test con pesos de prueba.

La model card indica que el preentrenamiento completo del modelo de 2B parametros no se ha ejecutado. No hay informacion disponible sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas.

## Capacidades
- Generacion de texto: no verificable con los pesos publicados; el propio autor califica el checkpoint como no final.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling y function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitado al tag de idioma indonesio (`id`).
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso
No se recomienda ningun caso de uso productivo dada la naturaleza de smoke test y el numero de parametros efectivos. Los escenarios realistas son de desarrollo de infraestructura:
- Validacion de pipelines de carga de safetensors: servir como artefacto minimo para probar scripts de descarga, tokenizacion y carga de pesos en entornos CI.
- Pruebas unitarias de endpoints de inferencia: usar un modelo de tamano ínfimo para validar despliegues de vLLM o TGI antes de cargar checkpoints grandes.
- Plantilla de estructura de repositorio: servir como referencia de layout de repo (safetensors, README, licencia) para autores que publiquen modelos en indonesio.
- Monitorizacion de pipelines de entrenamiento: comprobar que el guardado y la subida de checkpoints al Hub funcionan antes de lanzar el preentrenamiento de 2B.
- Test de cuantizacion: validar scripts de conversion a GGUF sobre un checkpoint pequeno sin coste de computo.
- Documentacion reproducible: ejemplo de model card con metadatos de idioma y licencia para la comunidad indonesia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el recuento de parametros de metadatos; no aplicable como modelo funcional.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para cargar los pesos; no requiere accelerate ni distribucion.
- Cabe en consumer GPU: si, dado el tamano trivial de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, TGI o vLLM a nivel de prueba de carga; no se garantiza que generen texto coherente.
- Latencia y throughput estimados: no disponible (dependen del hardware y de si los pesos producen salida valida).

## Comparativa con modelos similares
No disponible. No hay modelos publicos de 1M-80M parametros orientados exclusivamente al indonesio con los que establecer una comparativa significativa en la informacion proporcionada. Como referencia conceptual de la categoria "modelos indonesios open source" se podrian citar proyectos como Sahabat-AI o modelos de la familia Llama adaptados a indonesio, pero no se dispone de datos de comparativa en esta ficha.

## Limitaciones y advertencias
- Es un smoke artifact: el autor declara explicitamente que no es la version final y que el preentrenamiento de 2B no se ha ejecutado.
- Incompatibilidad aparente entre el nombre del repositorio ("80m") y el recuento de parametros de metadatos (1.130.816), lo que impide asumir capacidades de un modelo de 80M reales.
- Riesgo alto de alucinacion y salida incoherente por falta de entrenamiento sustancial.
- Sin contexto documentado: no se conoce la ventana de contexto ni la tokenizacion.
- Cobertura idiomatica declarada solo para indonesio; no hay evaluacion multilingue.
- Licencia "other": no se especifican terminos de uso comercial en la informacion disponible; hay que contactar al autor antes de cualquier uso.
- No usar en produccion ni en entornos donde la coherencia de la salida sea critica.

## Enlaces
- Hugging Face: https://huggingface.co/Jekoor/jekoor-80m-smoke-base
- Portfolio del autor: https://aryaseptian.my.id
- GitHub del autor: https://github.com/aryasep-a
- Hugging Face del autor: https://huggingface.co/aryasptn-a
