# artist2306/resolvora-models

## Resumen

RESOLVORA es un paquete de redistribucion de pesos en formato GGUF orientado a la mejora (superresolucion) de imagen y video en local, sin conexion. No es un modelo entrenado por el autor: el repositorio `artist2306/resolvora-models` empaqueta, sin reconversion alguna, los pesos oficiales GGUF de Kandinsky Lab (ImageSR 2.0 y VSR 2.0 distilled-two-step) junto con el VAE de FLUX.1-schnell y los cargadores necesarios para la aplicacion de escritorio AI RESOLVORA (Windows x64, CUDA). Cada fichero es byte a byte identico a las revisiones upstream fijadas en `model-lock.json`.

El objetivo es operativo: permitir la importacion en un clic de ambos modelos de superresolucion dentro de la app, de modo que el usuario pueda ejecutar tareas de escalado 1x, 2x y 4x de imagen y de video 1080p a 4K de forma totalmente offline, sin cuenta de Hugging Face ni red tras la instalacion. El paquete incluye el GGUF Q8_0 de ImageSR (4,24 GB), el GGUF Q8_0 de VSR distilled-two-step (1,52 GB), el VAE de video KVAE (3,48 GB), un banco de upscalers latentes x2/x4 (7,31 GB) y configuraciones de pipeline, sumando 14,2 GB comprimidos.

Su relevancia actual es practica: demuestra un patron de distribucion reproducible (hashes SHA-256 por fichero, revisiones upstream fijadas, avisos de terceros) para modelos de vision generativa cuantizados que se integran en aplicaciones de escritorio con GPU de consumo. La licencia del bundle es MIT, con el VAE bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de difusion de superresolucion; detalles de red no incluidos en la informacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | Q8_0 (GGUF) en ambos modelos principales; pesos BF16 de referencia opcionales no incluidos |
| Idiomas soportados | No disponible (no aplica a la tarea) |
| Licencia | MIT (bundle y pesos Kandinsky); VAE FLUX.1-schnell Apache-2.0 |
| Formato de pesos | GGUF (dentro de ZIP `RESOLVORA_1.0.0-rc.2_weights-gguf-win64.zip`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni convierte ningun modelo: es una redistribucion de pesos oficiales de Kandinsky Lab empaquetados para la aplicacion RESOLVORA. La informacion disponible no detalla la arquitectura interna de las redes (numero de bloques, tipo de atencion, etc.), solo su funcion: ImageSR 2.0 realiza superresolucion de imagen a factores 1x, 2x y 4x, y VSR 2.0 (variante distilled-two-step) realiza superresolucion de video. El pipeline de video incluye un VAE de video propio (KVAE) y un banco de upscalers latentes x2/x4.

La innovacion tecnica destacable no esta en el modelo sino en el empaquetado: el bundle fija revisiones upstream concretas (ImageSR `a7404c7c...`, VSR `5932d053...`), verifica integridad con SHA-256 por fichero y valida el archivo al importarlo (comprobacion de rutas seguras y de familias de modelos conocidas). El VSR emplea destilacion a dos pasos, lo que reduce el coste de inferencia frente a un sampler completo. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Superresolucion de imagen a factores 1x, 2x y 4x mediante Kandinsky ImageSR 2.0 Q8_0.
- Superresolucion de video mediante Kandinsky 6.0 VSR 2.0 distilled-two-step Q8_0, con soporte de trabajos de 1080p a 4K.
- Ejecucion completamente local y offline tras la importacion (sin red ni cuenta de Hugging Face).
- Integracion con la aplicacion AI RESOLVORA (Windows x64, NVIDIA CUDA) mediante importacion de ZIP desde Ajustes.
- Verificacion de integridad y de compatibilidad del archivo durante la importacion.
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un paquete de modelos de vision.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion: aplicar ImageSR 2.0 a 2x o 4x sobre escaneos para recuperar detalle antes de imprimir o archivar, con 6 GB de VRAM minima y 8 GB recomendados.
- Escalado de material de archivo audiovisual: procesar clips 1080p a 4K con VSR 2.0 en una estacion con GPU de 16 GB o mas de VRAM, usando el cache de staging de unos 60 GB para trabajos largos.
- Previsualizacion de assets en produccion grafica: escalar renders de baja resolucion a resolucion final de forma local, sin enviar material confidencial a servicios en la nube.
- Flujos de trabajo en entornos aislados o sin conectividad: estudios, laboratorios o instalaciones con red restringida que necesitan mejora de imagen y video sin dependencia de API externas.
- Mejora de metraje para edicion y montaje: escalar planos concretos antes de la correccion de color o el conformado en el editor, manteniendo todo el proceso en la misma maquina.
- Estandarizacion de bibliotecas de imagenes: aplicar el mismo pipeline 1x/2x/4x a lotes de imagenes para homogeneizar resoluciones en catalogos, con verificacion de integridad del modelo en cada despliegue.
- Reproducibilidad en equipos de investigacion: al estar fijadas las revisiones upstream y los hashes, se puede auditar exactamente que pesos se ejecutaron en cada experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con driver CUDA reciente (verificado al arrancar el worker); no se menciona soporte de otras plataformas.
- Mejora de imagen: 6 GB de VRAM libre minimos, 8 GB recomendados.
- Superresolucion de video: 16 GB de VRAM libre minimos (la app bloquea la carga segun la VRAM libre medida).
- Espacio en disco: 14,23 GB de descarga mas 16,71 GB de modelos extraidos; se recomiendan 40 GB libres para la instalacion y unos 60 GB adicionales de cache de staging para trabajos de video 1080p a 4K de larga duracion.
- Despliegue: exclusivamente a traves de la aplicacion AI RESOLVORA (app 1.0.0-rc.2 / MSIX 1.0.0.2). No se documenta uso con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto de uso | Disponibilidad |
|---|---|---|---|---|---|
| RESOLVORA (este bundle) | Superresolucion imagen y video, redistribucion | GGUF Q8_0 en ZIP | MIT (VAE Apache-2.0) | App de escritorio Windows + CUDA | Hugging Face |
| Kandinsky ImageSR 2.0 GGUF (upstream) | Superresolucion de imagen | GGUF | MIT | Requiere pipeline propio | Hugging Face (kandinskylab) |
| Kandinsky 6.0 VSR 2.0 distilled2steps GGUF (upstream) | Superresolucion de video | GGUF | MIT | Requiere pipeline propio | Hugging Face (kandinskylab) |

No se dispone de datos de rendimiento comparado con otras familias de superresolucion (por ejemplo, Real-ESRGAN o SwinIR) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni oficial: es una redistribucion no oficial de pesos de Kandinsky Lab; no cuenta con el respaldo de dicho laboratorio.
- Dependencia total de la aplicacion RESOLVORA en Windows x64 con CUDA; no hay soporte documentado para Linux, macOS ni otras GPU.
- El paquete solo contiene pesos: el runtime (Python, torch, FFmpeg) lo aporta la aplicacion, y los pesos BF16 de referencia no estan incluidos.
- Requisitos de VRAM y disco elevados para video (16 GB de VRAM y decenas de GB de staging), lo que limita su uso a estaciones de trabajo.
- Riesgo de artefactos propios de la superresolucion generativa (detalle inventado, halos, inconsistencias temporales en video); no se documentan evaluaciones de calidad.
- Al ser una redistribucion, la trazabilidad depende de que se respeten los hashes y las revisiones fijadas; cualquier modificacion rompe la garantia de integridad.
- Sin garantia explicita ("no warranty") y sin datos de sesgos ni de evaluaciones de robustez.
- Uso comercial permitido por la licencia MIT de los pesos Kandinsky y Apache-2.0 del VAE, pero conviene revisar `THIRD_PARTY_NOTICES.md` y `LICENSES/` antes de redistribuir.

## Enlaces

- Repositorio del bundle: https://huggingface.co/artist2306/resolvora-models
- Upstream ImageSR 2.0 GGUF: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Upstream VSR 2.0 distilled2steps GGUF: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-GGUF
- Aplicacion RESOLVORA: https://ludusevolution.com (y Microsoft Store)
