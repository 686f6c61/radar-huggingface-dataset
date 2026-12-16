# Lucas-dubois/hw2-retrieval

## Resumen

`Lucas-dubois/hw2-retrieval` es un repositorio de investigacion publicado por el usuario Lucas-dubois que contiene un prototipo de red DeiT (Data-efficient Image Transformer) orientada a tareas de retrieval multimodal. No se trata de un modelo entrenado y publicado para uso en produccion, sino de un esqueleto ejecutable: incluye el codigo de definicion del modelo, una configuracion de arquitectura generada, una receta de entrenamiento por defecto y un checkpoint de inicializacion valido para pruebas de humo.

El repositorio declara una escala "giant" dentro de la familia DeiT, atencion estandar, fusion bilineal, activacion swish y normalizacion batchnorm. La receta por defecto emplea el optimizador novograd con un esquema de warmup lineal. El autor indica explicitamente que no se reclama ninguna puntuacion de benchmark y que el checkpoint incluido no ha sido entrenado ni auditado.

Su relevancia es limitada fuera del ambito docente o de investigacion: sirve como punto de partida reproducible para experimentos de retrieval (por ejemplo, sobre Flickr30k) y como plantilla de implementacion, pero no debe evaluarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer), atencion estandar, fusion bilineal, activacion swish, normalizacion batchnorm |
| Parametros totales | 49.600 (segun metadatos del Hub; corresponde al checkpoint de inicializacion, no a una variante giant entrenada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en precision nativa) |
| Idiomas soportados | no disponible (modelo multimodal de retrieval, no generativo) |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors (con codigo Python propio para cargar el modelo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeiT, un transformer de vision con atencion estandar. La configuracion incluida declara escala "giant", fusion bilineal (habitual en tareas de retrieval imagen-texto para combinar representaciones de ambas modalidades) y activacion swish. La normalizacion es batchnorm, lo que se aparta del LayerNorm tipico de los transformers de vision modernos y conviene verificar en la implementacion concreta.

No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si se aplico RLHF, DPO o ajuste supervisado. La receta por defecto en `training_args.json` usa novograd con warmup lineal, pero el autor aclara que son valores de partida del script y no evidencia de un entrenamiento completado. El checkpoint `model.safetensors` es una inicializacion valida para pruebas de humo, no un modelo entrenado. No hay innovaciones tecnicas destacables documentadas (ni decodificacion especulativa, ni atencion lineal, ni tecnicas equivalentes).

## Capacidades

- Recuperacion multimodal imagen-texto (retrieval) como tarea objetivo del prototipo.
- Extraccion de representaciones (embeddings) mediante fusion bilineal de caracteristicas visuales y textuales.
- Ejecucion de un script de ajuste fino (`finetune.py`) con receta configurable.
- Punto de partida para experimentos reproducibles con semillas y presupuestos de tuning controlados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Prototipado academico de retrieval imagen-texto: el repositorio permite lanzar experimentos controlados sobre conjuntos como Flickr30k y comparar variantes de arquitectura con la misma exposicion de datos y presupuesto de tuning.
- Docencia en vision por computador: sirve como ejemplo ejecutable de DeiT con fusion bilineal y receta de entrenamiento, util para ilustrar el flujo completo de definicion, configuracion y ajuste.
- Pruebas de humo de pipelines: el checkpoint de inicializacion permite verificar que la carga de pesos safetensors, la definicion del modelo y el bucle de entrenamiento funcionan antes de invertir computo en un entrenamiento real.
- Base para adaptadores personalizados: al ser una implementacion propia, requiere un adaptador explicito para integrarse en APIs genericas de carga de modelos; util como ejercicio de integracion.
- Investigacion de funciones de fusion: la fusion bilineal declarada permite estudiar alternativas de combinacion de modalidades en tareas de recuperacion.
- Referencia de configuracion de optimizacion: la receta novograd con warmup lineal puede reutilizarse como linea base en experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ninguna puntuacion y que el checkpoint incluido no ha sido entrenado. La guia de evaluacion sugerida propone usar Flickr30k, reportar la metrica de la tarea en al menos tres semillas e incluir una linea base de capacidad equivalente, pero no aporta numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 49.600 parametros en el checkpoint de inicializacion, la huella es minima (del orden de kilobytes en float32), pero no refleja el coste de una variante giant entrenada.
- GPU recomendadas: no disponible. Para un DeiT de escala giant entrenado se requeririan aceleradores de gama alta (A100/H100), pero el repositorio no documenta requisitos.
- Cabe en GPU de consumo: si, el checkpoint de inicializacion cabe en cualquier GPU consumer e incluso en CPU; no hay datos para una variante entrenada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El autor senala que, al ser una implementacion propia, las APIs genericas de carga automatica requieren un adaptador explicito. El uso previsto es via `python finetune.py --help` y el bloque `__main__` del script.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucas-dubois/hw2-retrieval | 49.600 (checkpoint de inicializacion) | no disponible | sin benchmarks publicados | bsd-3-clause | Hugging Face (0 descargas) |
| CLIP (OpenAI) | ~150M (ViT-B/32) | n/a | benchmarks publicados en retrieval | MIT (segun variante) | ampliamente disponible |
| DeiT (Facebook Research) | 5M-86M (tiny a base) | n/a | ImageNet top-1 publicado | Apache 2.0 | disponible en repositorios oficiales |
| BLIP / BLIP-2 | cientos de millones a miles de millones | n/a | benchmarks publicados en retrieval | BSD-3 / varias | disponible en Hugging Face |

La comparativa es orientativa: el prototipo de Lucas-dubois no es directamente comparable con CLIP, DeiT o BLIP porque no ha sido entrenado ni evaluado. Se incluye para situar la categoria (retrieval multimodal basado en transformer de vision).

## Limitaciones y advertencias

- El checkpoint `model.safetensors` no ha sido entrenado; cualquier evaluacion sobre el daria resultados sin significado.
- No se han auditado sesgos, robustez ni transferencia de dominio.
- No hay benchmarks publicados ni evidencia de rendimiento en Flickr30k u otros conjuntos.
- La implementacion es experimental y requiere adaptadores explicitos para APIs genericas de carga.
- La licencia bsd-3-clause permite uso comercial, pero deben revisarse por separado los terminos de los datos externos que se usen con el repositorio.
- No se documentan idiomas soportados ni longitud de contexto; al ser un modelo de retrieval no generativo, no aplican las garantias habituales de modelos de lenguaje.
- El numero de parametros reportado por el Hub (49.600) corresponde al checkpoint de inicializacion y no a la escala "giant" declarada en la configuracion; conviene verificar la configuracion real antes de asumir capacidades.
- Uso en produccion desaconsejado sin un entrenamiento y evaluacion previos documentados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lucas-dubois/hw2-retrieval
- Repositorio oficial de DeiT (Facebook Research): https://github.com/facebookresearch/deit
- Conjunto de datos Flickr30k: https://shannon.cs.illinois.edu/DenotationGraph/
- Repositorio oficial de CLIP (OpenAI): https://github.com/openai/CLIP
- Repositorio oficial de BLIP: https://github.com/salesforce/BLIP
