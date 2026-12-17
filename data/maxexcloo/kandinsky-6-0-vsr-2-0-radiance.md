# maxexcloo/kandinsky-6.0-vsr-2.0-radiance

## Resumen

`maxexcloo/kandinsky-6.0-vsr-2.0-radiance` es una conversion de formato del modelo de superresolucion de video Kandinsky 6.0 VSR 2.0 (variante destilada a 2 pasos, BF16) publicado originalmente por Kandinsky Lab. No se trata de un modelo nuevo ni de un fine-tuning: el autor, `maxexcloo`, ha empaquetado los pesos de la release de Diffusers en un contenedor `.rad` propietario del runtime Radiance, pensado para servir los endpoints `/v1/videos` y `/v1/images/edits`.

El modelo resuelve la tarea de video super-resolution (VSR), es decir, reconstruir y aumentar la resolucion de video de baja calidad. La relevancia de esta ficha es acotada: el repo tiene 0 descargas y 0 likes, y su interes practico depende por completo de que el lector use Radiance como servidor de inferencia. Para cualquier otro stack (Diffusers, ComfyUI, vLLM), conviene acudir directamente al modelo base `kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers`.

El repo ocupa 5,9 GB y contiene un unico fichero de pesos, `kandinsky-6-vsr-2.0-bf16.rad`, de 5.949.657.088 bytes. La model card no documenta arquitectura, parametros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para superresolucion de video; detalles no documentados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 unicamente (fichero `.rad` en BF16; no se listan variantes GGUF, FP8 ni INT) |
| Idiomas soportados | no disponible (tarea visual, no textual) |
| Licencia | MIT |
| Formato de pesos | contenedor `.rad` (Radiance); procede de la release Diffusers del modelo base |
| Tamano del repo | 5,9 GB (fichero unico de 5.949.657.088 bytes) |
| Libreria | `radiance` |
| Modelo base | `kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers` |
| Pipeline declarado | no disponible |
| Hash SHA-256 | `9db0251eb4fd273114a35af6f7758a2e3d936b325d9e7ad86055840ca31af826` |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna. Se sabe que el modelo base es un modelo de difusion para video super-resolution en su variante "distilled 2 steps", lo que implica un proceso de destilacion que reduce la inferencia a dos pasos de denoising, en lugar del muestreo multi-paso habitual. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (en un modelo de difusion para restauracion de video, esas tecnicas no son el mecanismo estandar).

La innovacion tecnica de esta publicacion es puramente de empaquetado: la conversion se realizo con `rad-convert` y la receta `data/recipes/kandinsky-6-vsr-bf16.recipe` a partir de la release de Diffusers, excluyendo el upscaler latente opcional que si incluye el modelo original. El autor reporta que dos conversiones adicionales con Radiance 2.10.0 produjeron ficheros identicos byte a byte salvo por la fecha de compilacion en la cabecera, lo que da una garantia razonable de reproducibilidad del proceso.

## Capacidades

- Superresolucion de video (video super-resolution): reconstruccion y aumento de resolucion de clips de video de baja calidad.
- Edicion de imagenes a traves del endpoint `/v1/images/edits`, segun indica la model card.
- Generacion/servido de video a traves del endpoint `/v1/videos`.
- Inferencia en dos pasos gracias a la variante destilada del modelo base.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, audio ni multilingueismo.
- No se documenta soporte de vision en el sentido de comprension de imagenes; el modelo es generativo/restaurador, no un VLM.

## Casos de uso

- Restauracion de archivo audiovisual: aplicar el modelo a material de video antiguo o de baja resolucion para obtener una version de mayor calidad antes de su publicacion o archivado, aprovechando que la variante destilada a 2 pasos reduce el coste de inferencia frente a un muestreo completo.
- Mejora de metraje de vigilancia o camaras de baja resolucion: el modelo puede aumentar la resolucion de clips cortos para facilitar la inspeccion visual, siempre que se use como apoyo y no como prueba forense, dado que la superresolucion genera detalle plausible y no recupera informacion real.
- Integracion en un pipeline de servidor Radiance: si la organizacion ya expone `/v1/videos` y `/v1/images/edits` con Radiance 2.10.0 o superior, este `.rad` se puede cargar directamente sin convertir desde Diffusers, lo que simplifica el despliegue.
- Postprocesado de video generado por IA: clips producidos por modelos de generacion de video suelen salir a resoluciones modestas; este VSR permite escalarlos antes de entregarlos al usuario final.
- Flujos de edicion de imagen: el endpoint `/v1/images/edits` permite usar el modelo en tareas de mejora o edicion de imagen dentro del mismo servidor que atiende video, reduciendo el numero de servicios a mantener.
- Prototipado e investigacion en restauracion de video: el contenedor `.rad` con hash verificado y conversion reproducible facilita la comparacion de resultados entre ejecuciones y la integracion en experimentos reproducibles.
- Demo o producto interno de bajo trafico: con 0 descargas y 0 likes, el repo no tiene validacion comunitaria; es adecuado para pruebas internas, no como dependencia critica de produccion sin verificar antes el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, LPIPS ni comparaciones con otros modelos de superresolucion de video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa basada en el tamano del fichero (5,9 GB en BF16), los pesos ocupan aproximadamente 5,5 GiB, por lo que se necesita al menos ese espacio mas el de activaciones y buffers de video; no se especifica la resolucion ni la longitud de clip asumidas.
- GPU recomendadas: no disponible. No se documenta hardware probado por el autor.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas de VRAM, dado el tamano de pesos en BF16, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: Radiance 2.10.0 o superior (unico runtime documentado, mediante el contenedor `.rad`). Para otros runtimes, usar el modelo base en Diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `maxexcloo/kandinsky-6.0-vsr-2.0-radiance` | no disponible | no disponible | VSR, 2 pasos, BF16 | MIT | `.rad` (Radiance) | 0 descargas, 0 likes |
| `kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers` | no disponible | no disponible | VSR, 2 pasos, incluye upscaler latente opcional | MIT | Diffusers | Modelo base oficial |
| Otros modelos de VSR open source | no disponible | no disponible | VSR | no disponible | no disponible | no disponible |

La unica comparativa solida que permite la informacion disponible es frente al propio modelo base: mismo contenido de pesos, misma licencia MIT, pero distinto formato y distinto runtime, y con el upscaler latente opcional ausente en esta conversion.

## Limitaciones y advertencias

- La model card no documenta sesgos, dataset de entrenamiento ni evaluacion cualitativa; no hay forma de conocer el comportamiento en dominios concretos (animacion, video comprimido con artefactos severos, contenido nocturno).
- Riesgo de alucinacion visual: como todo modelo generativo de superresolucion, puede inventar detalle plausible que no existe en el fotograma original; no debe usarse como evidencia forense ni en contextos donde la fidelidad al original sea critica.
- La conversion excluye el upscaler latente opcional presente en el modelo base, por lo que el rango de escalado alcanzable puede ser menor que el del original.
- El formato `.rad` solo es utilizable con Radiance; no hay exportacion a safetensors, GGUF ni otros formatos en este repo.
- Licencia MIT: permite uso comercial, pero la conversion no otorga derechos adicionales sobre los pesos originales, que siguen bajo los terminos de Kandinsky Lab.
- Repo sin validacion comunitaria (0 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de que alguien lo haya ejecutado en produccion.
- No se documentan requisitos de hardware ni latencias, lo que obliga a medir en el entorno propio antes de comprometer recursos.
- No se documenta el pipeline de inferencia ni parametros recomendados (pasos, guidance, resolucion de entrada), mas alla de la indicacion de que el modelo base esta destilado a 2 pasos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/kandinsky-6.0-vsr-2.0-radiance
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
