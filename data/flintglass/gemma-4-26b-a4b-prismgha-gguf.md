# flintglass/Gemma-4-26B-A4B-PrismGHA-GGUF

## Resumen

Flintglass `Gemma-4-26B-A4B-PrismGHA-GGUF` es la distribucion en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismGHA`, un ajuste fino orientado a tareas de DevOps, CI/CD, GitHub Actions y generacion de YAML sobre una base Gemma-4 de 26B con arquitectura MoE (A4B implica 4B parametros activos). Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para ejecutarse con llama.cpp y Ollama en hardware de consumo.

El modelo resuelve un nicho concreto: asistencia en pipelines de integracion continua, redaccion y depuracion de workflows de GitHub Actions y configuracion YAML. Segun la model card, alcanza un 87,20 % de All-Pass@1 en el corpus `PrismGHA-Hard-Corpus`, lo que supone +39,00 puntos respecto al modelo base, con un 97,60 % en la categoria de seguridad. El repositorio pesa 16,8 GB y contiene una unica cuantizacion publicada, Q4_K_M, de 15,64 GB.

Su relevancia actual radica en la combinacion de licencia permisiva (Apache-2.0), tamano manejable en cuantizacion de 4 bits y especializacion en un dominio tecnico donde los modelos generalistas suelen fallar por sintaxis YAML y semantica de runners.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), base Gemma-4; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (indicado por el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB); unica publicada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Gemma-4 con mezcla de expertos: 25,2B parametros totales con aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamano. No se han publicado en la informacion disponible detalles sobre numero de expertos, dimensiones de capas, atencion o ventana de contexto.

El ajuste fino se realizo sobre el dataset `flintglass/PrismGHA-Hard-Corpus`, orientado a tareas duras de GitHub Actions, CI/CD y YAML. La model card reporta mejoras notables frente al modelo base en ese corpus (87,20 % All-Pass@1 y 97,60 % en seguridad), pero no especifica el metodo de entrenamiento (SFT, DPO, RLHF), el numero de tokens vistos ni la composicion exacta del dataset. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a contenido tecnico.
- Especializacion en workflows de GitHub Actions, pipelines CI/CD y ficheros YAML.
- Razonamiento sobre configuracion de DevOps y deteccion de errores de seguridad en pipelines (segun la metrica de seguridad reportada).
- Capacidad conversacional (tag `conversational`).
- Compatible con endpoints de inferencia estandar (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Generacion de workflows de GitHub Actions: el modelo produce YAML de pipelines a partir de descripciones en lenguaje natural, aprovechando su ajuste sobre el corpus PrismGHA para reducir errores de sintaxis y semantica de runners.
- Revision y depuracion de CI/CD: dado un workflow existente, el modelo senala pasos mal configurados, permisos excesivos o acciones inseguras, apoyandose en su 97,60 % en la categoria de seguridad del corpus de evaluacion.
- Asistencia en pull requests: integrado en un bot que comenta sugerencias sobre ficheros YAML modificados en un repositorio, ejecutandose localmente con Ollama y la cuantizacion Q4_K_M.
- Generacion de manifiestos de despliegue: creacion de ficheros de configuracion (Docker Compose, Kubernetes YAML) en entornos donde no se permite enviar codigo a APIs externas, gracias a la ejecucion local con llama.cpp.
- Formacion y documentacion interna: explicacion de pipelines existentes y generacion de documentacion tecnica en ingles para equipos de plataforma.
- Prototipado de automatizaciones DevOps: generacion rapida de scripts y configuraciones para validar ideas antes de llevarlas a produccion, con la ventaja de la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-Pass@1 (PrismGHA-Hard-Corpus) | 87,20 % | +39,00 pts vs modelo base |
| Seguridad (PrismGHA-Hard-Corpus) | 97,60 % | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con la cuantizacion Q4_K_M (15,64 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para ejecucion comoda; A100 40/80 GB o H100 para despliegues con mayor concurrencia; GPUs de 16 GB pueden funcionar con contexto reducido o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con margen ajustado, en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismGHA-GGUF:Q4_K_M`), y servidores compatibles con endpoints estandar.
- Latencia y throughput: no disponibles; al ser MoE con ~4B activos, se espera un throughput superior al de un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGHA-GGUF | ~25,2B totales / ~4B activos | no disponible | DevOps, CI/CD, YAML | Apache-2.0 | GGUF en HF |
| Modelo base Gemma-4-26B-A4B | ~25,2B totales / ~4B activos | no disponible | Generalista | no disponible en la informacion | no disponible en la informacion |
| Modelos generalistas de ~24B en GGUF (p. ej. familia Qwen o Mistral) | ~24B densos | variable | Generalista | variable | GGUF en HF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de comparacion documentado es el modelo base, frente al que este ajuste mejora 39 puntos en el corpus especifico.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion en sintaxis YAML y nombres de acciones de GitHub Actions no presentes en el corpus de entrenamiento.
- El benchmark reportado (PrismGHA-Hard-Corpus) es un corpus propio del autor; no hay evaluacion independiente que confirme la generalizacion a otros repositorios.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones de mayor precision (Q8, F16) para evaluar perdida de calidad por cuantizacion.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con repositorios o ficheros extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones de la licencia del modelo base Gemma-4 subyacente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGHA-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGHA
- Dataset de evaluacion y entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
