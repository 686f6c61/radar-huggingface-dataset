# arbora-anon/arbora-qwen3-8b-experts

## Resumen

Arbora Qwen3-8B Experts es un modelo drafter de decodificacion especulativa publicado por el usuario arbora-anon como parte del codigo asociado al paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima. No es un modelo generativo autonomo, sino un componente auxiliar que se acopla a un modelo objetivo Qwen3-8B para acelerar la generacion mediante propuestas de tokens verificadas por el modelo grande. Se construye sobre el drafter congelado z-lab/Qwen3-8B-DFlash-b16 y le anade ocho expertos Arbora por capa, implementados como MLPs de un octavo de ancho, junto con un path scorer que sustituye al path selector original.

El checkpoint corresponde al paso 2.000 de entrenamiento y es el fichero que carga la fila "arbora" del repositorio de codigo. A pesar de que el nombre comercial hace referencia a Qwen3-8B, los pesos reales del repositorio suman 1.924.711.720 parametros (aproximadamente 1,92 mil millones) y ocupan 3,8 GB en safetensors, lo que refleja que se trata del drafter y no del modelo de 8B completo.

Su relevancia es acotada pero tecnica: documenta una variante de mezcla de especuladores para drafters de difusion por bloques, un area activa en la optimizacion de inferencia de LLM. La licencia Apache 2.0 facilita su reutilizacion, aunque el uso esta ligado al pipeline de serving del repositorio Arbora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (block diffusion) sobre Qwen3-8B-DFlash-b16, con ocho expertos Arbora por capa (MLPs de un octavo de ancho) y path scorer |
| Parametros totales | 1.924.711.720 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors y config.json) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en difusion por bloques, derivado del checkpoint z-lab/Qwen3-8B-DFlash-b16, que se mantiene congelado. Sobre esa base se incorporan ocho expertos Arbora por capa, cada uno implementado como un MLP de un octavo de ancho, lo que configura una mezcla de especuladores (mixture of speculators) orientada a candidatos. La variante publicada en este repositorio incluye un path scorer en lugar del path selector, es decir, puntua las rutas candidatas en vez de seleccionarlas discretamente. El checkpoint corresponde al paso 2.000 de entrenamiento.

El entrenamiento se realizo sobre las propias respuestas del modelo objetivo, segun indica la model card, y el repositorio de codigo describe la receta y los scripts que construyen los datos de entrenamiento a partir de un fichero de prompts. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion de decodificacion especulativa mas alla de la mezcla de expertos y el path scorer.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone secuencias que el modelo objetivo Qwen3-8B verifica, acelerando la inferencia.
- Mezcla de especuladores por capa: ocho expertos Arbora con MLPs de un octavo de ancho permiten especializacion por ruta de candidatos.
- Puntuacion de rutas candidatas mediante path scorer, en sustitucion del path selector.
- Integracion con el pipeline de serving del repositorio Arbora mediante `arbora/serving/serve.sh`.
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo ni se documentan capacidades de tool calling, agentes, vision, audio o modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B: se carga como drafter en el pipeline Arbora para proponer tokens que el modelo objetivo valida, reduciendo el coste por token generado en despliegues de Qwen3-8B.
- Investigacion en decodificacion especulativa: sirve como checkpoint de referencia del paso 2.000 para reproducir los experimentos del paper sobre mezclas de especuladores.
- Evaluacion de path scorer frente a path selector: permite comparar ambas variantes de puntuacion de rutas dentro del mismo marco experimental.
- Serving de bajo nivel en produccion: se integra con `DRAFT=<directorio> arbora/serving/serve.sh qwen3-8b arbora` para desplegar el drafter junto al modelo objetivo en entornos controlados por el equipo.
- Generacion de datos de entrenamiento para drafters: los scripts del repositorio construyen datasets a partir de un fichero de prompts usando las respuestas del modelo objetivo, reutilizables para reentrenar variantes.
- Reproducibilidad de resultados academicos: al ser un artefacto del codigo del paper, facilita la verificacion independiente de las cifras reportadas durante la revision anonima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3,8 GB en safetensors; en FP16 se situarian en torno a 3,8-4 GB, y con cuantizacion de 8 bits en aproximadamente 2 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- El drafter debe convivir con el modelo objetivo Qwen3-8B, que anade su propio consumo de VRAM; el requisito total depende del despliegue del objetivo.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del drafter, cabria en GPU de consumo, pero la viabilidad depende del modelo objetivo y del pipeline Arbora.
- Opciones de despliegue: el autor solo documenta el script `arbora/serving/serve.sh` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3-8b-experts | 1.924.711.720 | no disponible | Drafter especulativo con ocho expertos y path scorer | Apache 2.0 | Hugging Face (92 descargas) |
| z-lab/Qwen3-8B-DFlash-b16 | no disponible | no disponible | Drafter base congelado sobre el que se construye | no disponible | Hugging Face (modelo base) |
| Qwen3-8B (objetivo) | 8B (aproximado) | no disponible | Modelo generativo objetivo | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere el modelo objetivo Qwen3-8B y el pipeline Arbora para funcionar; cargarlo de forma aislada no produce respuestas utiles.
- El checkpoint corresponde al paso 2.000 de entrenamiento; no se documenta si es el mejor checkpoint ni su curva de convergencia.
- La model card no especifica idiomas, contexto, cuantizaciones soportadas ni datos de sesgo o alucinacion; estas carencias impiden evaluar su robustez en produccion.
- El paper asociado esta en revision anonima, por lo que los resultados y la metodologia no han sido validados por pares de forma publica.
- El uso esta ligado al repositorio de codigo del autor; la integracion con otros motores de serving no esta documentada.
- Aunque la licencia es Apache 2.0, deben revisarse los avisos de terceros en el fichero NOTICE del repositorio antes de un uso comercial.
- Los resultados de la busqueda web sobre "Arbora" corresponden a empresas de paisajismo, hosteleria e inmobiliaria sin relacion con el modelo; no deben tomarse como informacion del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-experts
- Codigo e instrucciones del paper: https://anonymous.4open.science/r/arbora-7ABE
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
