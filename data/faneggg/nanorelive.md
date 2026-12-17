# faneggg/NanoRelive

## Resumen

NanoRelive es un sistema de reconstruccion y renderizado de video interactivo desarrollado por Yue Chen, Xingyu Chen, Kaicheng Yu, Gerard Pons-Moll y Yuliang Xiu, publicado bajo el perfil de Hugging Face `faneggg`. El modelo procesa un video de entrada una sola vez para construir una escena 4D de gaussianas editable y un conjunto de tokens de escena compactos; posteriormente, un refinador de video sintetiza vistas nuevas desde angulos de camara arbitrarios o en instantes de tiempo distintos. Resuelve el problema de la síntesis de vistas novedosas (novel-view synthesis) y la reconstruccion 3D a partir de video monocular, permitiendo "mover la camara despues de grabar" o congelar la accion mientras la camara se desplaza.

El checkpoint publicado corresponde a la actualizacion de entrenamiento 12.000 e incluye dos componentes: el constructor de escena (`scene_builder.safetensors`, 468,37 MB, 368 tensores en FP32) y el refinador de video completo (`generator.safetensors`, 6,54 GB, 1.041 tensores en FP32), con un total de 7,01 GB. El refinador sintetiza vistas nuevas en un solo paso de denoising por bloque, apoyandose en vistas renderizadas, referencias locales, tokens de escena e historial generado. La arquitectura combina un backbone de escena inicializado desde LoopViM Stage 4 Conv y un refinador inicializado desde InSpatio-World 1.5, con 30 ramas de atencion sobre tokens de escena.

Es relevante ahora porque ofrece una alternativa practica a los metodos clasicos de reconstruccion 3D y NeRF para video, con inferencia en tiempo real mediante un visor WebGPU y un pipeline offline que genera videos H.264 a 832 x 480.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de escena (LoopViM Stage 4 Conv) + refinador de video (InSpatio-World 1.5) con atencion sobre tokens de escena y representacion 4D gaussiana |
| Parametros totales | No disponible (el repo indica 368 tensores FP32 en el constructor de escena y 1.041 en el refinador; no se publica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP32; el demo requiere GPU NVIDIA con soporte BF16) |
| Idiomas soportados | No disponible (modelo video-to-video, no linguistico) |
| Licencia | `nanorelive-component-terms` (refinador CC BY 4.0 para contribuciones de NanoRelive sobre InSpatio-World 1.5; constructor CC BY-NC 4.0 siguiendo LoopViM; codigo Apache 2.0) |
| Formato de pesos | safetensors (`scene_builder.safetensors`, `generator.safetensors`) mas `weights.json` con checksums SHA-256; autoencoder externo `taew2_1.pth` (Wan 2.1 tiny autoencoder) |

## Arquitectura y entrenamiento

NanoRelive se estructura en dos etapas. Primero, el constructor de escena procesa el video de entrada y genera una escena 4D de gaussianas y un conjunto de tokens de escena. El backbone de escena se inicializa desde LoopViM Stage 4 Conv y el refinador desde InSpatio-World 1.5. El refinador opera con atencion sobre 30 ramas de tokens de escena y sintetiza cada bloque en un unico paso de denoising, condicionado por vistas renderizadas, referencias locales, tokens de escena e historial generado. El autoencoder de video (Wan 2.1 tiny autoencoder, `taew2_1.pth`) permanece congelado durante el entrenamiento.

El entrenamiento conjunto del constructor de escena y el refinador se realizo sobre 16 GPU NVIDIA H100 durante 12.000 actualizaciones con un batch global de 32 escenas. Se entrenaron el codificador de imagen y las 30 ramas de atencion sobre tokens de escena con supervision de imagen y geometria. El checkpoint seleccionado es el de menor puntuacion media LPIPS-VGG sobre 538 escenas de validacion. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de sintesis visual).

## Capacidades

- Sintesis de vistas novedosas (novel-view synthesis) a partir de video monocular.
- Reconstruccion 3D/4D implicita mediante gaussianas y tokens de escena.
- Control temporal: seleccion de instantes del video de entrada (congelar la accion mientras la camara se mueve).
- Edicion de objetos en 3D dentro de la escena reconstruida.
- Renderizado offline a video H.264 a 832 x 480.
- Visor interactivo en navegador con WebGPU para mover la camara y refinar vistas bajo demanda.
- Comparacion entre renderizado gaussiano y resultado refinado en el mismo instante y punto de vista.
- Exportacion de grabaciones y MP4 desde el visor.
- No dispone de capacidades linguisticas, tool calling, agentes ni modo de razonamiento, al no ser un modelo de texto.

## Casos de uso

- Reconstruccion 3D de escenas grabadas con camara en mano: el constructor de escena procesa el clip una vez y produce una escena 4D gaussiana editable, util para fotogrametria ligera sin necesidad de multiples pasadas.
- Efectos visuales y postproduccion: cambiar el angulo de camara despues del rodaje para corregir encuadres o generar planos alternativos sin volver a grabar.
- Congelado de accion (bullet time): seleccionar un instante concreto con el control temporal y desplazar la camara alrededor del sujeto mientras la accion permanece estatica.
- Edicion de objetos en video: eliminar o modificar objetos en la escena reconstruida y refinar la vista resultante, con la advertencia de que tras ediciones grandes pueden reaparecer partes del objeto eliminado.
- Demostraciones interactivas en navegador: el visor WebGPU permite explorar la escena en tiempo real y comparar el render gaussiano con el refinado, adecuado para prototipos y validacion visual.
- Generacion de datos sinteticos para vision por computador: renderizar vistas novedosas de escenas reales para aumentar datasets de entrenamiento con angulos no observados.
- Revision de reconstrucciones en pipelines de investigacion: el checkpoint seleccionado por LPIPS-VGG sobre 538 escenas de validacion sirve como referencia reproducible para comparar metodos de novel-view synthesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La unica metrica mencionada es el criterio de seleccion del checkpoint: menor puntuacion media LPIPS-VGG sobre 538 escenas de validacion, sin valores absolutos publicados en la model card.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 obligatoria para el demo offline y el visor.
- Peso total del checkpoint: 7,01 GB (468,37 MB del constructor de escena + 6,54 GB del refinador), en FP32; el autoencoder externo `taew2_1.pth` se descarga aparte.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos en FP32 y el requisito de BF16, se espera que requiera una GPU de gama alta con al menos 16-24 GB de VRAM, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H100; para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de BF16 excluye GPUs sin soporte BF16 nativo.
- Opciones de despliegue: pipeline offline (`python -m nanorelive.demo`) y visor interactivo (`python -m nanorelive.viewer`) desde el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; el refinador sintetiza vistas en un solo paso de denoising por bloque, lo que reduce el coste frente a difusion multi-paso, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoRelive | Video-to-video, novel-view synthesis 4D | No disponible (7,01 GB en FP32) | No disponible | `nanorelive-component-terms` (CC BY 4.0 + CC BY-NC 4.0) | Hugging Face `faneggg/NanoRelive` |
| LoopViM Stage 4 Conv | Backbone de escena (base del constructor) | No disponible | No disponible | CC BY-NC 4.0 | Hugging Face `Inception3D/LoopViM` |
| InSpatio-World 1.5 | Refinador de video (base del refinador) | No disponible | No disponible | No disponible | Hugging Face `inspatio/world-1.5` |

Los dos modelos base son los componentes sobre los que se inicializa NanoRelive; no se dispone de datos de benchmarks comparativos entre ellos y NanoRelive en la informacion proporcionada.

## Limitaciones y advertencias

- Los grandes movimientos de camara pueden exponer superficies no vistas en el video de entrada; el refinador genera detalles plausibles pero no necesariamente fieles a la realidad.
- Tras ediciones grandes de objetos, partes del objeto eliminado pueden reaparecer en el resultado refinado.
- La licencia es compuesta y restrictiva: el constructor de escena hereda CC BY-NC 4.0 de LoopViM, lo que impide uso comercial de ese componente; el refinador usa CC BY 4.0 para las contribuciones de NanoRelive sobre InSpatio-World 1.5. Es necesario revisar `LICENSE` para atribucion.
- El codigo del repositorio usa Apache 2.0, distinto de la licencia de los pesos.
- Requiere GPU NVIDIA con BF16; no hay soporte documentado para CPU, AMD u otras plataformas.
- No se publican datos de sesgo, alucinacion en sentido linguistico ni cobertura multilingue porque el modelo no procesa texto.
- El checkpoint corresponde a la actualizacion 12.000; no se documenta si existen versiones posteriores o variantes cuantizadas.
- El modelo no incluye el autoencoder de video: es necesario descargar `taew2_1.pth` de un repositorio externo (`madebyollin/taehv`) en una revision concreta.

## Enlaces

- Hugging Face: https://huggingface.co/faneggg/NanoRelive
- Pagina del proyecto: https://fanegg.github.io/nanorelive-page/
- Demo en vivo: https://fanegg.github.io/nanorelive-page/play/
- Paper: https://fanegg.github.io/nanorelive-page/NanoRelive.pdf
- Codigo: https://github.com/fanegg/NanoRelive
- Documentacion de entrenamiento: https://github.com/fanegg/NanoRelive/blob/main/docs/training.md
- Documentacion de evaluacion: https://github.com/fanegg/NanoRelive/blob/main/docs/evaluation.md
- Guia del visor: https://github.com/fanegg/NanoRelive/blob/main/docs/replay.md
- Documentacion de datos: https://github.com/fanegg/NanoRelive/blob/main/docs/data.md
- Licencia del modelo: https://huggingface.co/faneggg/NanoRelive/blob/main/LICENSE
- Licencia del codigo: https://github.com/fanegg/NanoRelive/blob/main/LICENSE
- LoopViM Stage 4 Conv: https://huggingface.co/Inception3D/LoopViM/tree/main/loopvim-stage4-conv-final
- InSpatio-World 1.5: https://huggingface.co/inspatio/world-1.5
- Autoencoder Wan 2.1 tiny: https://raw.githubusercontent.com/madebyollin/taehv/1a88a7dcafa06f46866661c0d687654aafa5521b/taew2_1.pth
