# AyedaOk/okeinla

## Resumen

Okeinla 1.2 es un modelo de restauracion de imagenes RAW desarrollado por Ayda Okambawa (AyedaOk), construido sobre RawNIND y la arquitectura NAFNet. Resuelve dos tareas criticas del pipeline fotografico computacional: el denoising y demosaicing conjunto de RAWs Bayer en una sola pasada, y el denoising de imagenes en espacio lineal Rec.2020 tras el demosaicing, incluyendo capturas de sensores X-Trans.

La version 1.2 conserva el modelo Bayer de la version 1.1 y anade un denoiser adicional para RGB lineal. El paquete esta disenado para integrarse en darktable mediante un archivo `.dtmodel` descargable, lo que facilita su adopcion por parte de flujos de revelado RAW basados en software libre. Se distribuye en formato ONNX y pesos PyTorch, con licencia GPL-3.0-only.

El interes actual reside en que combina dos operaciones tradicionalmente separadas (denoising y demosaicing) dentro de un modelo de restauracion ligero basado en NAFNet, con pesos exportados a ONNX para inferencia portable y una integracion directa en darktable. La informacion disponible no detalla el numero de parametros ni la longitud de contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (restauracion de imagenes basada en redes sin normalizacion), con dos variantes: Bayer y Linear RGB |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0-only |
| Formato de pesos | ONNX (`.onnx`), PyTorch (`.pt`) y estado Adam (`.pt.opt`) |

## Arquitectura y entrenamiento

Okeinla se basa en NAFNet, una arquitectura de restauracion de imagenes presentada en ECCV 2022 ("Simple Baselines for Image Restoration"). El diseno elimina las capas de normalizacion tradicionales para reducir coste computacional y mejorar la calidad de reconstruccion. Sobre esa base, la implementacion de Okeinla sigue el enfoque de RawNIND (de Benoit Brummer y Christophe De Vleeschouwer, 2025), que aprende conjuntamente el denoising, el demosaicing y la compresion sobre el Raw Natural Image Noise Dataset.

El modelo se ofrece en dos variantes: una variante Bayer, que denoisa y demosaica RAWs Bayer en una sola pasada, y una variante Linear RGB, que denoisa imagenes en espacio lineal Rec.2020 ya demosaiqueadas, incluyendo capturas de sensores Fujifilm X-Trans. La variante Linear RGB corresponde al checkpoint `iter_1224802.pt`, mientras que la Bayer corresponde a `iter_100000.pt`. Segun el historial de versiones, la variante Bayer se ajusto en la version 1.1 durante 100.000 actualizaciones Adam sin utilizar la perdida perceptual VGG; la receta de perdidas proviene del codigo de entrenamiento de RawForge/Restorer. No se especifica el numero total de tokens de entrenamiento (no aplica) ni el tamano exacto del dataset, pero se enlaza un dataset publico de Okeinla.

## Capacidades

- Denoising de imagenes RAW Bayer con demosaicing integrado en una sola pasada.
- Denoising de imagenes lineales en espacio Rec.2020 tras el demosaicing.
- Soporte para imagenes procedentes de sensores X-Trans.
- Exportacion a ONNX para inferencia portable en distintos entornos.
- Integracion con darktable mediante un archivo `.dtmodel` oficial.
- Compatible con flujos de entrenamiento en PyTorch (incluye estado Adam para reanudar entrenamiento).
- No dispone de capacidades de lenguaje, tool calling, agentes ni vision generativa; es un modelo de restauracion de imagen.

## Casos de uso

- Revelado RAW en darktable: el archivo `.dtmodel` permite aplicar el modelo directamente sobre RAWs Bayer del usuario final, reduciendo ruido y demosaiqueando en una sola operacion sin salir del flujo de trabajo.
- Pipeline de fotografia de alta ISO: el denoising conjunto Bayer evita segregar la etapa de demosaicing y reduce artefactos de ruido en capturas con iluminacion escasa.
- Procesado de imagenes X-Trans: la variante Linear RGB cubre capturas de sensores Fujifilm que otros denoisers RAW Bayer no tratan de forma nativa.
- Integracion en aplicaciones de escritorio o web via ONNX: los archivos `.onnx` permiten desplegar el modelo en entornos sin PyTorch, con inferencia portable en CPU o GPU.
- Investigacion en restauracion de imagen: la inclusion de pesos PyTorch y estado Adam facilita reproducir entrenamiento y extender el enfoque RawNIND.
- Generacion de datasets limpios: usar la variante Linear RGB para preprocesar imagenes antes de tareas de vision por computador que requieran entradas de baja relacion senal-ruido.
- Comparativas de calidad percibida en pipelines fotograficos: evaluar el impacto de omitir la perdida perceptual VGG en la variante Bayer 1.1 frente a la version 1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion proporcionada; al tratarse de NAFNet y un repo de 1.9 GB, es necesario consultar los archivos de modelo para estimar requisitos reales.
- GPU recomendadas: no disponible; la disponibilidad de ONNX permite ejecucion en CPU, lo que sugiere que se puede operar sin GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible explicitamente, pero la exportacion a ONNX y la integracion en darktable apuntan a ejecucion viable en hardware de consumo.
- Opciones de despliegue: ONNX Runtime (via modelo `.onnx`), PyTorch, y darktable (`.dtmodel`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Okeinla 1.2 | NAFNet / RawNIND (denoising RAW) | no disponible | no aplica | no disponible | GPL-3.0-only | Hugging Face, ONNX + PyTorch |
| RawNIND (referencia base) | Metodo de investigacion | no disponible | no aplica | no disponible | segun repo original | Codigo y dataset publicos |
| NAFNet (arquitectura base) | Red de restauracion generica | no disponible | no aplica | resultados en paper ECCV 2022 | MIT (aviso de arquitectura) | Codigo en GitHub |
| RawForge / Restorer | Receta de perdidas para RAW | no aplica | no aplica | no disponible | no disponible | Codigo en GitHub |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el dataset utilizado carece de personas identificables, segun el autor.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede introducir artefactos o texturas sinteticas al reconstruir ruido; no se documentan evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no tiene capacidades multilingues ni de contexto textual.
- Restricciones de licencia: GPL-3.0-only para los pesos, estado Adam y ONNX; implica obligaciones de copyleft en productos derivados. Los datasets RawNIND y Okeinla usan CC BY-SA 4.0.
- Caveats para produccion: no se han publicado benchmarks; faltan datos de parametros, cuantizacion y requisitos de hardware, por lo que la evaluacion de rendimiento en produccion requiere pruebas propias. La version 1.2 solo anade el denoiser Linear RGB; la Bayer proviene de la 1.1.

## Enlaces

- Hugging Face: https://huggingface.co/AyedaOk/okeinla
- Paquete darktable: https://huggingface.co/AyedaOk/okeinla/resolve/v1.2/darktable/okeinla.dtmodel
- Repositorio de inferencia, exportacion y entrenamiento: https://github.com/AyedaOk/okeinla/tree/okeinla-1.2/release
- Checksums: https://huggingface.co/AyedaOk/okeinla/blob/main/SHA256SUMS
- Dataset Okeinla: https://huggingface.co/datasets/AyedaOk/okeinla-dataset
- Version 1.1: https://huggingface.co/AyedaOk/okeinla/tree/v1.1
- Version 1.0: https://huggingface.co/AyedaOk/okeinla/tree/v1.0
- Paper RawNIND (arXiv 2501.08924): https://arxiv.org/abs/2501.08924
- Codigo RawNIND: https://github.com/trougnouf/rawnind_jddc
- Dataset RawNIND: https://doi.org/10.14428/DVN/DEQCIM
- Codigo NAFNet: https://github.com/megvii-research/NAFNet
- Codigo RawForge/Restorer: https://github.com/rymuelle/Restorer
