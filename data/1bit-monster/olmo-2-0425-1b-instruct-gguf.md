# 1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF

## Resumen

OLMo-2-0425-1B-Instruct-GGUF es un espejo del fichero cuantizado Q4_K_M publicado por AllenAI para el modelo OLMo 2 1B Instruct, re-alojado sin modificaciones por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: el autor declara explicitamente que los bytes de AllenAI se han re-subido sin cambios en la revision 62f8c19, y que no ha convertido ni re-cuantizado el modelo. El modelo base, allenai/OLMo-2-0425-1B-Instruct, es un transformer decoder-only de 1.484.916.736 parametros (aproximadamente 1,5 mil millones) afinado para instrucciones y conversacion, distribuido bajo licencia Apache 2.0.

La relevancia de este repositorio es practica: ofrece un GGUF de ~0,9 GB listo para inferencia en CPU o GPU integrada mediante llama.cpp, con mediciones de rendimiento publicadas sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S). Sin embargo, el propio autor advierte que el fichero Q4_K_M queda por debajo de su umbral de calidad: mide un 86,9 % de coincidencia top-1 y una divergencia KLD media de 0,0625 frente al BF16 del modelo original, cuando su criterio para una cuantizacion publicitada es del 95 %. Para uso sensible a la calidad recomienda un Q8_0 o superior del mismo modelo.

El interes actual del repositorio es, por tanto, doble: como artefacto de despliegue ligero para entornos con recursos limitados y como ejemplo de evaluacion honesta de cuantizaciones, ya que incluye metodologia (16 x 512 de wikitext-2, CPU) y cifras reproducibles de throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo 2 de AllenAI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.484.916.736 (~1,5 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento; esa informacion corresponde al modelo base allenai/OLMo-2-0425-1B-Instruct, que no se detalla en la informacion proporcionada. Lo que si consta es que el artefacto es un transformer de ~1,5 B de parametros afinado para instrucciones (sufijo Instruct) y orientado a uso conversacional, segun las etiquetas del repositorio.

En cuanto al proceso de cuantizacion, el autor es explicito: no ha habido conversion ni cuantizacion propia. El fichero OLMo-2-0425-1B-Instruct-Q4_K_M.gguf procede del repositorio oficial allenai/OLMo-2-0425-1B-Instruct-GGUF en la revision 62f8c199538474c3e33ed5d7e0580abd66686a27, re-alojado byte a byte. La innovacion tecnica del repositorio no esta en el modelo sino en la medicion: se publica una evaluacion de fidelidad de la cuantizacion (coincidencia top-1 y KLD frente a BF16) y un benchmark de inferencia con llama-bench sobre hardware concreto.

## Capacidades

- Generacion de texto conversacional en formato instruccion, segun la naturaleza Instruct del modelo base.
- Respuesta a preguntas de conocimiento general (el autor verifica que el fichero responde correctamente a una pregunta conocida).
- Ejecucion en el motor 1bit engine mediante la ruta llama.cpp GGUF, con soporte del dispositivo HRX GPU.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del repositorio).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: con ~0,9 GB de fichero y 1,5 B de parametros, el modelo se carga en minutos y permite iterar sobre prompts y formatos de instruccion sin coste de API.
- Inferencia en hardware integrado AMD Strix Halo: el autor publica 10.741 tok/s de prefill (pp512) y 210 tok/s de generacion (tg128) en un Ryzen AI Max+ 395 con Radeon 8060S mediante el motor 1bit, lo que lo hace viable para demos interactivas en un equipo de sobremesa compacto.
- Clasificacion y extraccion de texto en pipelines por lotes: al ser un modelo pequeno y con licencia Apache 2.0, se puede desplegar en CPU para tareas de etiquetado, resumen corto o normalizacion de campos sin depender de servicios externos.
- Base para experimentos de cuantizacion: el repositorio incluye metodologia reproducible (16 x 512 de wikitext-2, CPU, comparacion top-1 y KLD) util para quien quiera replicar la evaluacion con otros ficheros o motores.
- Entorno de pruebas para el 1bit engine: sirve como caso de validacion de la ruta llama.cpp GGUF y del backend HRX GPU en Strix Halo, con cifras de referencia ya publicadas.
- Educacion y analisis de modelos open source: su tamano y su licencia permisiva permiten estudiar el comportamiento de un modelo Instruct de ~1,5 B sin infraestructura dedicada.
- Generacion de texto de baja latencia en dispositivos con poca VRAM: la cuantizacion Q4_K_M reduce el peso a menos de 1 GB, adecuada para entornos donde no cabe un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion y de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 86,9 % | 16 x 512 de wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0625 | 16 x 512 de wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % top-1 | Criterio interno para cuantizaciones publicitadas |
| Prefill pp512 | 10.741 ± 419 tok/s | Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, --device HRX0 -ngl 99, llama-bench -p 512 -n 128 -r 3, 2026-11-27 |
| Generacion tg128 | 210 ± 0,3 tok/s | Mismas condiciones |
| Prefill pp512 (backend Vulkan, retirado) | 7.652 tok/s | 2026-09 |
| Generacion tg128 (backend Vulkan, retirado) | 215 tok/s | 2026-09 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero Q4_K_M (~0,9 GB de repositorio); con overhead de contexto y runtime, el consumo real sera algo mayor, aunque no se especifica en la informacion disponible.
- GPU recomendadas: el autor valida el funcionamiento en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) mediante el dispositivo HRX del 1bit engine. Para otras GPU (A100, H100, RTX 4090) no hay datos publicados, aunque por tamano el modelo cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU pura, dado el tamano del fichero.
- Opciones de despliegue: llama.cpp (ruta usada por el autor), 1bit engine (`1bit serve -m OLMo-2-0425-1B-Instruct-Q4_K_M.gguf --device hrx`) y, por ser GGUF estandar, cualquier runtime compatible con GGUF. No se confirma compatibilidad explicita con vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput: 10.741 tok/s de prefill y 210 tok/s de generacion en Strix Halo con el motor 1bit; no hay mediciones para otras plataformas.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de calidad de modelos comparables, por lo que la comparacion se limita a caracteristicas verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (Q4_K_M, este repo) | ~1,5 B | no disponible | Apache 2.0 | GGUF | 86,9 % top-1 vs BF16; 210 tok/s en Strix Halo |
| OLMo-2-0425-1B-Instruct (BF16, AllenAI) | ~1,5 B | no disponible | Apache 2.0 | safetensors | Referencia de calidad para la comparacion KLD |
| Otros modelos de la familia 1bit (SmolLM, MiniCPM) | no disponible | no disponible | no disponible | GGUF | Mencionados por el autor como familias del mismo catalogo, sin datos comparativos |

No se dispone de resultados de benchmarks que permitan comparar rendimiento de calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 86,9 % de coincidencia top-1 frente al BF16, lejos del 95 % que el propio autor exige; para uso sensible a la calidad recomienda Q8_0 o superior.
- El repositorio es un espejo, no una cuantizacion propia: cualquier problema del fichero original se hereda sin cambios.
- Riesgo de alucinacion: inherente a un modelo Instruct de ~1,5 B; no hay evaluaciones publicadas en la informacion disponible que lo cuantifiquen.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se debe asumir un buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto: no disponible; conviene verificarla antes de disenar flujos multi-turno largos.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a AllenAI y al autor del re-alojamiento segun los terminos de la licencia.
- Las mediciones de rendimiento proceden de una unica ventana en una maquina compartida (Strix Halo), por lo que no deben extrapolarse a otros equipos.
- El backend Vulkan usado en las mediciones de 2026-09 fue retirado del motor; las cifras actuales corresponden al backend HRX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- GGUF original de AllenAI: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct-GGUF
- Revision del espejo: 62f8c199538474c3e33ed5d7e0580abd66686a27
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Catalogo de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
