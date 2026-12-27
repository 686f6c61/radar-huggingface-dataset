# Gomby711/rediger-upscaler-models

## Resumen

Repositorio de modelos ONNX de superresolucion de imagen publicados por Gomby711, empleados por el AI Upscaler de Rediger (https://therediger.vercel.app/ai-upscaler). No se trata de un modelo entrenado desde cero, sino de un paquete de conversion y empaquetado: reune redes de la familia Real-ESRGAN y dos modelos de Philip Hofmann (Phips) convertidos a ONNX en precision float32 y fp16 para ejecutarse en el navegador mediante ONNX Runtime Web.

El repositorio incluye cuatro variantes escaladas x4: `realesr-general-x4v3`, `realesrgan-x4plus`, `photo-x4` (derivado de 4xNomosWebPhoto_esrgan) y `photo2-x4` (derivado de 4xNomos2_realplksr_dysample). En los grafos de la familia Real-ESRGAN se anadio una entrada adicional llamada `faithful` (valor entre 0 y 1) que controla un mecanismo de back-projection, de modo que el usuario puede regular el compromiso entre fidelidad al original y realce generativo.

Su relevancia es practica: permite ejecutar reescalado x4 de fotografia en el cliente, sin servidor ni GPU remota, con un tamano de repositorio de 0,3 GB. La licencia es mixta (BSD-3-Clause para los derivados de Real-ESRGAN y CC BY 4.0 para los de Philip Hofmann), lo que obliga a revisar atribucion y condiciones por archivo antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de superresolucion de imagen de la familia ESRGAN (generador con bloques residuales densos y realce perceptual); grafos ONNX con back-projection integrada en las variantes Real-ESRGAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float32 y fp16 (archivos con sufijo `-fp16`) |
| Idiomas soportados | no disponible (no aplica: procesa imagen, sin componente de texto) |
| Licencia | mixta: BSD-3-Clause (Real-ESRGAN, Xintao Wang) y CC BY 4.0 (modelos de Philip Hofmann) |
| Formato de pesos | ONNX (compatible con ONNX Runtime Web) |

## Arquitectura y entrenamiento

Los archivos son redes de superresolucion de un solo paso con factor de escala x4, propias de la familia ESRGAN/Real-ESRGAN: un generador que reconstruye la imagen de alta resolucion a partir de la de baja resolucion, entrenado originalmente con perdidas perceptuales y adversarias para recuperar detalle plausible. El repositorio no entrena ningun modelo; documenta unicamente la conversion a ONNX (float32 y media precision) y la modificacion de los grafos.

En las variantes derivadas de Real-ESRGAN (`realesr-general-x4v3` y `realesrgan-x4plus`) se incorporo back-projection como parte del grafo, expuesta mediante una entrada extra `faithful` con rango de 0 a 1 que permite ajustar cuanto se fuerza la consistencia con la imagen de entrada frente al realce generado. En `photo2-x4` el archivo ONNX del autor original solo se modifico renombrando entradas y salidas y anadiendo una copia en media precision; la red es identica y trabaja sobre parches de 256 x 256 pixeles. No se dispone de datos sobre corpus de entrenamiento, numero de imagenes ni proceso de ajuste.

## Capacidades

- Superresolucion de imagen x4 en fotografia y contenido web, con dos familias de modelos: Real-ESRGAN (proposito general) y Namo/Nomos de Philip Hofmann (orientados a fotografia).
- Control de fidelidad mediante la entrada `faithful` (0 a 1) en los grafos Real-ESRGAN con back-projection, para moderar artefactos y alucinacion de detalle.
- Inferencia en el navegador del visitante con ONNX Runtime Web, sin envio de imagenes a un servidor.
- Ejecucion en CPU y en GPU via WebGL/WebGPU segun el backend disponible en ONNX Runtime Web.
- Variantes en float32 (mayor fidelidad numerica) y fp16 (menor huella de memoria y ancho de banda).
- Procesado por parches: `photo2-x4` acepta entradas de 256 x 256 pixeles, lo que facilita el troceado de imagenes grandes.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multimodalidad fuera de imagen a imagen.

## Casos de uso

- Mejora de fotos antiguas o de baja resolucion en una web publica: el modelo se carga en el cliente con ONNX Runtime Web y devuelve una version x4 sin subir la imagen a ningun servidor, lo que reduce coste de infraestructura y problemas de privacidad.
- Herramienta de upscaling para editores y portfolios: `photo-x4` y `photo2-x4`, orientados a fotografia, permiten preparar miniaturas o copias de mayor tamano antes de publicarlas.
- Restauracion de imagenes de producto en comercio electronico: `realesr-general-x4v3` funciona como opcion generalista para catalogos con mezcla de fotografia y graficos.
- Procesado por lotes en el navegador con WebGPU: la version fp16 reduce el consumo de memoria, lo que hace viable reescalar varias imagenes en equipos con GPU integrada.
- Ajuste fino del resultado por parte del usuario final: la entrada `faithful` permite ofrecer un control deslizante entre "mas fiel al original" y "mas detalle generado", util en flujos de retoque donde no se toleran artefactos.
- Integracion en pipelines de preprocesado para vision por computador: el ONNX puede ejecutarse tambien fuera del navegador con ONNX Runtime en Python para normalizar el tamano de imagenes antes de tareas de deteccion o segmentacion.
- Demostraciones y material educativo: el conjunto completo cabe en 0,3 GB y se sirve como recursos estaticos, lo que simplifica su publicacion en un sitio estatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano total del repositorio es de 0,3 GB, repartido entre ocho grafos (cuatro en float32 y cuatro en fp16); la huella en ejecucion por modelo es del orden de decenas a centenares de MB, pero no se publican cifras exactas.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime Web, el backend depende del navegador (WebGPU o WebGL) y de la GPU del visitante; en servidor, cualquier GPU compatible con ONNX Runtime (CUDA) puede acelerar la inferencia.
- Cabe en GPU de consumo: si, las variantes fp16 estan pensadas para memoria reducida; no se detallan modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime Web en navegador (caso de uso principal), ONNX Runtime para Python/C++ en servidor, y servido como recursos estaticos desde cualquier CDN o hosting.
- Latencia y throughput: no disponible. Se recomienda trabajar por parches (256 x 256 en `photo2-x4`) para acotar el tiempo por iteracion en equipos modestos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Gomby711/rediger-upscaler-models) | no disponible | no aplica | x4 | mixta (BSD-3-Clause + CC BY 4.0) | ONNX en Hugging Face, 0 descargas |
| Real-ESRGAN (xinntao/Real-ESRGAN) | no disponible | no aplica | x4 | BSD-3-Clause | Pesos PyTorch y ONNX en GitHub |
| 4xNomosWebPhoto_esrgan (Phips) | no disponible | no aplica | x4 | CC BY 4.0 | Pesos en Hugging Face y GitHub |
| 4xNomos2_realplksr_dysample (Phhofm) | no disponible | no aplica | x4 | CC BY 4.0 | Releases en GitHub |

La diferencia frente a los modelos originales es el empaquetado: este repositorio ofrece ONNX en float32 y fp16 listo para el navegador, con back-projection anadida en los grafos Real-ESRGAN, mientras que los originales se distribuyen principalmente en PyTorch.

## Limitaciones y advertencias

- Licencia mixta: los archivos derivados de Real-ESRGAN son BSD-3-Clause (requiere conservar el aviso de copyright de Xintao Wang) y los derivados de Philip Hofmann son CC BY 4.0 (requiere atribucion). Deben revisarse las condiciones por archivo antes de un uso comercial.
- No se especifica el origen exacto ni el proceso de conversion: no hay hashes, scripts de exportacion ni versiones de ONNX Runtime verificadas en la model card.
- Las redes de superresolucion pueden inventar detalle inexistente (textura de piel, texto ilegible, patrones en superficies); la entrada `faithful` mitiga el efecto pero no lo elimina.
- Rendimiento dependiente del navegador y del dispositivo: en equipos sin WebGPU la inferencia cae a CPU y el tiempo por imagen puede ser alto.
- Sin datos de evaluacion objetiva (PSNR, SSIM, LPIPS) publicados, por lo que no se puede verificar la calidad frente a los modelos originales.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado en Hugging Face: no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- No aplica a tareas de texto, codigo ni agentes; no debe seleccionarse para casos distintos de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/Gomby711/rediger-upscaler-models
- Demo en produccion: https://therediger.vercel.app/ai-upscaler
- Real-ESRGAN (repositorio original): https://github.com/xinntao/Real-ESRGAN
- 4xNomosWebPhoto_esrgan: https://huggingface.co/Phips/4xNomosWebPhoto_esrgan
- 4xNomos2_realplksr_dysample: https://github.com/Phhofm/models/releases/tag/4xNomos2_realplksr_dysample
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
