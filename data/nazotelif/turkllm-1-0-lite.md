# nazotelif/turkllm-1.0-lite

## Resumen

TürkLLM 1.0 Lite es un modelo de generacion de texto en turco de muy pequeno tamano (4,46 millones de parametros), publicado por el usuario nazotelif bajo licencia MIT. Su objetivo declarado es ofrecer un modelo ligero de lengua turca capaz de ejecutarse en dispositivo (navegador o hardware modesto), con pesos exportados en formato int8 para un runtime de navegador y un manifiesto `model.json` acompanado de tokenizer.

El modelo se distribuye a traves de la libreria MLX y emplea una arquitectura de tipo GPT (transformer decoder-only) entrenada sobre texto de la Wikipedia en turco. No se trata de un modelo de proposito general comparable a los LLM actuales: por su escala (4,46M de parametros) y su unico idioma de entrenamiento (turco), esta pensado para experimentacion, demos educativas y despliegue embebido mas que para tareas de razonamiento complejo.

Su relevancia radica en la escasez de modelos abiertos especificamente orientados al turco de bajo coste computacional, y en la publicacion del codigo de exportacion int8 y del runtime web asociado (no incluido en el repositorio de pesos). No obstante, el repositorio no incluye informacion sobre datos de entrenamiento detallados, benchmarks ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), segun tags y model card |
| Parametros totales | 4,46 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos exportados para runtime de navegador) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (int8) + `model.json` (manifiesto) + tokenizer; libreria MLX |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo GPT, es decir, un transformer decoder-only, con 4,46 millones de parametros. Los pesos se exportan en int8 para ejecucion en un runtime de navegador, lo que sugiere un diseno orientado a inferencia en cliente web mas que a servidores GPU. El repositorio incluye el manifiesto `model.json`, el archivo `model.bin` y el tokenizer, pero no incluye el codigo de entrenamiento ni el de la aplicacion web.

El unico dato disponible sobre entrenamiento es que los datos provienen de texto de la Wikipedia en turco. No se especifican el numero de tokens, la composicion exacta del dataset, si hubo etapas de ajuste fino supervisado o preferencias (RLHF/DPO), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta la longitud de contexto efectiva durante el entrenamiento.

## Capacidades

- Generacion de texto en turco (unico idioma documentado).
- Modelo de muy bajo coste computacional, apto para ejecucion en dispositivo.
- Exportado en int8 para runtime de navegador (integracion web).
- Compatible con la libreria MLX para carga y ejecucion en Apple Silicon.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades multilingues fuera del turco.

## Casos de uso

- Demo educativa en navegador: el modelo puede cargarse en una pagina web mediante el runtime asociado (turkllm.vercel.app) para mostrar generacion de texto turco en cliente sin backend, gracias a sus 4,46M de parametros y pesos int8.
- Prototipado de interfaces de texto en turco: util para validar pipelines de tokenizacion y generacion en turco antes de escalar a modelos mayores.
- Autocompletado o sugerencia de texto muy basica en aplicaciones turcas de bajo recurso, donde el coste de inferencia en servidor no es viable.
- Investigacion sobre modelos pequenos en lenguas de recursos medios: sirve como linea base reproducible (licencia MIT, pesos publicos) para estudiar el efecto del tamano y la cuantizacion en turco.
- Pruebas de despliegue en Apple Silicon con MLX: el formato y la libreria permiten evaluar latencia y consumo en hardware de consumo.
- Filtrado o clasificacion ligera de texto turco en entornos embebidos, si se ajusta el modelo para tareas concretas (no documentado en la model card, pero factible por tamano y licencia).
- Uso como componente en juguetes o agentes de texto muy limitados donde el contexto y la calidad no son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB incluso en fp32 (4,46M de parametros equivalen a ~18 MB en fp32 y ~4,5 MB en int8); en la practica cabe en CPU y en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En Apple Silicon puede ejecutarse con MLX.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) e incluso en navegador.
- Opciones de despliegue: runtime de navegador asociado al proyecto, libreria MLX en Apple Silicon; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de 4,46M de parametros en turco, muy por debajo de los LLM abiertos habituales (que suelen partir de miles de millones de parametros), por lo que la comparativa directa con modelos de proposito general no es significativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TürkLLM 1.0 Lite | 4,46 M | no disponible | turco | MIT | Hugging Face (repo de 0,0 GB, 0 descargas) |
| TürkLLM 1.0 | no disponible | no disponible | turco | no disponible | Hugging Face (enlace en model card) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala muy reducida (4,46M de parametros): la calidad de generacion sera limitada y no debe esperarse coherencia en textos largos ni razonamiento.
- Entrenado solo con texto de Wikipedia en turco: sesgos propios de la enciclopedia y ausencia de dominio conversacional o de codigo.
- Riesgo alto de alucinacion y de respuestas incoherentes por la capacidad limitada del modelo.
- Longitud de contexto no documentada; no se recomienda su uso en tareas que requieran contexto largo.
- Unico idioma soportado: turco. No hay evidencia de competencia en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantias ni documentacion de seguridad.
- El repositorio no incluye codigo de entrenamiento ni la aplicacion web; solo pesos, manifiesto y tokenizer.
- Repositorio sin descargas ni likes en el momento de la consulta y de tamano 0,0 GB, lo que sugiere que los pesos pueden no estar completos o no haberse subido correctamente; conviene verificar antes de usarlo en produccion.
- No se documentan ni benchmarks ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/nazotelif/turkllm-1.0-lite
- TürkLLM 1.0 (modelo mayor del mismo autor): https://huggingface.co/nazotelif/turkllm
- Sitio web del proyecto: https://turkllm.vercel.app
