# isYang66/AffectivePortraiture

## Resumen

AffectivePortraiture es un checkpoint de inferencia del modelo EPIC, presentado en el articulo "Affective Portraiture: Emotionally Expressive Portrait Stylisation" y aceptado por la revista IEEE Transactions on Visualization and Computer Graphics. Lo publica el usuario isYang66 en Hugging Face y su proposito es la estilizacion de retratos condicionada por emociones: a partir de una fotografia de retrato y una etiqueta emocional (por ejemplo, "awe"), el modelo genera una version estilizada del retrato con una expresion emocional coherente.

El repositorio contiene un unico fichero de pesos, `affective_portraiture.safetensors`, de aproximadamente 1,2 GB, con 403 tensores en float32 correspondientes al encoder de emociones entrenado, incluidas las capas de vision de CLIP ajustadas finamente. No es un modelo autonomo: su uso requiere el codigo de inferencia oficial y varios modelos externos descargados por separado, como FLUX.1 dev, InfiniteYou, DistilBERT, la configuracion de CLIP, SCRFD y FaceXLib ArcFace.

Su relevancia es acotada pero especifica: se trata de un componente de investigacion para generacion de imagen condicionada por emociones, no de un modelo de lenguaje ni de un modelo generativo de proposito general. La informacion publicada en la model card es muy escasa en cuanto a arquitectura detallada, datos de entrenamiento, licencia y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder de emociones con capas de vision de CLIP ajustadas finamente; el pipeline completo usa FLUX.1 dev e InfiniteYou) |
| Parametros totales | no disponible (403 tensores en float32, 1.240.947.976 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La model card indica que el fichero contiene 403 tensores en float32 del encoder de emociones final entrenado, incluyendo las capas de vision de CLIP ajustadas finamente. El pipeline de inferencia completo, segun la descripcion del autor, combina este checkpoint con FLUX.1 dev, InfiniteYou, DistilBERT, la configuracion de CLIP, SCRFD y FaceXLib ArcFace, lo que sugiere una arquitectura de difusion condicionada por texto y por emociones, con deteccion facial (SCRFD), reconocimiento facial (ArcFace) y codificacion textual (DistilBERT/CLIP) como componentes auxiliares.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de alineamiento como RLHF o DPO, ni innovaciones tecnicas concretas mas alla de la propia condicion emocional del pipeline. El articulo asociado fue aceptado por IEEE Transactions on Visualization and Computer Graphics, pero no se han proporcionado detalles adicionales en la informacion disponible.

## Capacidades

- Estilizacion de retratos condicionada por emociones: genera una version estilizada de un retrato de entrada segun una etiqueta emocional (el ejemplo de la model card usa "awe").
- Codificacion de emociones: el checkpoint contiene el encoder de emociones entrenado, con capas de vision de CLIP ajustadas.
- Integracion con pipelines de difusion: funciona como componente del pipeline que incluye FLUX.1 dev e InfiniteYou.
- Deteccion y reconocimiento facial en el pipeline completo mediante SCRFD y FaceXLib ArcFace.
- No se dispone de informacion sobre generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos especiales como thinking, vision o audio.

## Casos de uso

- Investigacion en estilizacion de retratos emocionalmente expresivos: el checkpoint permite reproducir los resultados del articulo EPIC sobre imagenes de retrato propias, usando el codigo de inferencia oficial y las dependencias externas.
- Generacion de avatares con expresion emocional controlada: a partir de una foto de retrato y una etiqueta emocional, se obtiene una imagen estilizada adecuada para perfiles o material promocional, siempre que se respeten los terminos de los modelos upstream.
- Prototipado de aplicaciones creativas: estudios de diseno o desarrolladores pueden integrar el pipeline en herramientas de edicion fotografica para explorar variantes estilizadas de un retrato segun distintas emociones.
- Evaluacion comparativa de metodos de estilizacion: al ser un checkpoint de un articulo revisado por pares, sirve como referencia para comparar con otros enfoques de estilizacion de retratos.
- Demostraciones academicas: util para docencia o presentaciones sobre generacion de imagen condicionada por atributos afectivos, mostrando el flujo completo con FLUX.1 dev e InfiniteYou.
- Pruebas de reproducibilidad: el SHA-256 publicado permite verificar la integridad del fichero al replicar experimentos del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el checkpoint pesa aproximadamente 1,2 GB en float32, pero el pipeline completo requiere ademas FLUX.1 dev, InfiniteYou, DistilBERT, CLIP, SCRFD y FaceXLib ArcFace, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de los requisitos de FLUX.1 dev y del resto del pipeline, no indicados.
- Opciones de despliegue: la model card solo menciona la implementacion de inferencia oficial (`python inference.py --portrait portrait.jpg --emotion awe --checkpoint checkpoints/affective_portraiture.safetensors --output outputs/awe.png`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El checkpoint es un componente especifico de un pipeline de estilizacion de retratos condicionada por emociones, y no se han aportado datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el codigo de inferencia oficial y varios modelos externos (FLUX.1 dev, InfiniteYou, DistilBERT, CLIP, SCRFD, FaceXLib ArcFace) con sus propios terminos de uso.
- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide determinar si su uso comercial esta permitido.
- Idiomas no disponibles: no se indica soporte linguistico; las etiquetas emocionales del ejemplo estan en ingles ("awe").
- Riesgo de sesgos: no se documentan sesgos conocidos, pero al tratarse de un modelo de generacion de retratos condicionado por emociones, es plausible que herede sesgos de los datos de entrenamiento y de los modelos upstream; no hay informacion disponible al respecto.
- Riesgo de alucinacion visual: no se documenta; en modelos de difusion, la generacion puede alterar la identidad o los rasgos del retrato de entrada, pero no hay datos en la informacion disponible.
- Informacion muy escasa: la model card no detalla arquitectura completa, datos de entrenamiento, evaluacion ni requisitos de hardware, lo que limita su evaluacion para produccion.
- Fecha de creacion del repositorio: la informacion indica 2026-12-17, dato que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/isYang66/AffectivePortraiture
- No se han encontrado otros enlaces (paper, blog, repositorio de inferencia o demo) en la informacion proporcionada.
