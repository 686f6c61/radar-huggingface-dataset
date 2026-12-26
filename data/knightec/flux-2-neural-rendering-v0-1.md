# KnighTec/FLUX.2-Neural-Rendering-v0.1

## Resumen

FLUX.2 Neural Rendering v0.1 es un prototipo de investigación de KnighTec que aplica renderizado neuronal sim-to-real a capturas de videojuegos. Se implementa como un LoRA de rango 128 sobre el modelo base Black Forest Labs FLUX.2 Klein Base 4B, y funciona como un adaptador de imagen a imagen (image-to-image) que reconstruye escenas de juego como fotografías.

El flujo completo combina un renderizador inverso basado en los predictores Marigold V2 (albedo y normales de superficie) más el modelo de irradiancia Marigold V2 de KnighTec, que produce tres mapas; después, el LoRA sobre FLUX.2 Klein Base 4B realiza el renderizado directo (forward rendering) a partir de esos tres mapas y una descripción textual. El resultado es un pipeline offline para imágenes individuales, pensado para explorar la conversión de gráficos de videojuego en imágenes fotorrealistas.

Este lanzamiento incluye los pesos EMA del paso 10.000 y el código de inferencia. El entrenamiento usó 10.000 fotografías y 882 capturas de juego. El modelo está publicado bajo licencia Apache 2.0, con un tamaño de repositorio de 0,8 GB para los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 4B; pipeline de difusión image-to-image con renderizador inverso Marigold V2 |
| Parametros totales | No disponible (adaptador LoRA de rango 128 sobre modelo base de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusión de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (se indica BF16 para GPU NVIDIA; no se detallan otras cuantizaciones) |
| Idiomas soportados | No disponible (el prompt condicionante se describe en inglés: capitán fotográfico positivo y descripción de render por ordenador como negativo) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos del adaptador para la librería diffusers; repo de 0,8 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 entrenado sobre FLUX.2 Klein Base 4B, un modelo de difusión de 4B parámetros de Black Forest Labs. La inferencia inversa se apoya en tres predictores Marigold V2: albedo, normales de superficie (ampliados por el autor con su propio modelo de irradiancia Marigold V2). Con esos tres mapas y un texto descriptivo, el LoRA ejecuta el renderizado directo de la imagen. El flujo acepta tanto capturas de pantalla (con recorte centrado a 1920×1072 y subtitulado automático opcional) como los tres mapas precalculados en PNG RGB de 8 bits.

Los datos de entrenamiento son 10.000 fotografías (dataset KnighTec/pexels-10k-manifest) y 882 capturas de pantalla de videojuegos (dataset KnighTec/game-screenshots). Se publican los pesos EMA del paso 10.000. Los parámetros por defecto de inferencia son CFG 24, 50 pasos Euler, shift 4,63 y semilla 42; el autor sugiere CFG 10 cuando caras o texturas cambian demasiado, o CFG 1 para desactivar el guiado. No se documentan en la información disponible técnicas como RLHF, DPO o decodificación especulativa; el modelo se describe como research prototype.

## Capacidades

- Renderizado neuronal sim-to-real de capturas de videojuegos: convierte imágenes de pantalla en re-renderizados fotorrealistas.
- Renderizado inverso integrado: extrae albedo, normales de superficie e irradiancia mediante Marigold V2 y el modelo de irradiancia del autor.
- Renderizado directo condicionado por tres mapas (albedo, normales, irradiancia) y un texto descriptivo.
- Recorte y redimensionado automático a 1920×1072 (con opción `--allow-upscale` para entradas menores).
- Subtitulado automático opcional del contenido de la imagen o especificación manual de un prompt (`--prompt`).
- Control de guiado ajustable por CFG (24 por defecto, 10 o 1 recomendados según sensibilidad de caras y texturas).
- Salida reproducible: guarda `result.png`, el recorte de entrada, los tres mapas y `settings.json` en `outputs/`.
- Soporte de inferencia en modo de buffers externos: acepta mapas PNG alineados de 1920×1072 y 8 bits (albedo en sRGB, normales XYZ de cámara en RGB, irradiancia en sRGB tras tonemapping).
- No disponible: generación de texto, razonamiento, código, matemáticas, tool calling, agentes o capacidades multilingües documentadas.

## Casos de uso

- Estilización fotorrealista de capturas de videojuego: a partir de una captura 1920×1072 (idealmente sin HUD), el modelo la re-renderiza como fotografía usando CFG 24 y 50 pasos Euler, lo que permite generar material promocional o de archivo visual con la estética del juego.
- Pipeline de renderizado inverso a directo: extraer albedo, normales e irradiancia con Marigold V2 y el modelo de irradiancia de KnighTec para luego sintetizar imágenes fotorrealistas condicionadas por esas tres capas y un texto describiendo la escena.
- Prototipado de mejoras visuales para mods y remasterizaciones: evaluar cómo se vería un activo o escena con iluminación y materiales realistas sin rehacer el motor de render.
- Investigación sobre sim-to-real para videojuegos y gráficos por ordenador: comparar re-renderizados frente a las capturas originales en el dataset de 882 capturas de juego.
- Generación de datos sintéticos para entrenamiento visual: a partir de mapas de albedo, normales e irradiancia existentes, producir variantes fotorrealistas que complementen datasets de imágenes.
- Demostraciones técnicas de composición de modelos de difusión con predictores geométricos (albedo/normales/irradiancia) para equipos que quieran replicar el pipeline con sus propios mapas.
- Evaluación cuantitativa de control de fidelidad: ajustar CFG entre 1 y 24 y comparar el resultado para determinar el punto de equilibrio entre fidelidad y realismo antes de integrarlo en un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 y controlador compatible con CUDA 13; el autor ha probado el flujo en una única H200.
- La primera ejecución descarga aproximadamente 80 GB de pesos (componentes de Marigold V2 y modelos asociados, además del LoRA).
- Entorno de ejecución: Linux, Git, uv; instalación mediante `bash setup.sh` (o `setup.sh --buffers-only` para trabajar con mapas ya existentes).
- VRAM estimada: no disponible de forma explícita; el modelo base es de 4B y se infiere en BF16, por lo que se espera uso de VRAM de decenas de GB en función de los componentes del pipeline, pero el dato no está publicado.
- Opciones de despliegue: el modelo se ejecuta con el script `inference.py` incluido en el repositorio (librería diffusers); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ni tampoco latencia o throughput medidos.
- Capturas de entrada: 1920×1072 recomendado (recorte centrado automático); las entradas menores requieren `--allow-upscale`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicada en el material proporcionado (no se han publicado cifras de parámetros de compromiso, contexto ni rendimiento frente a alternativas).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 Neural Rendering v0.1 (KnighTec) | LoRA rango 128 sobre FLUX.2 Klein Base 4B; totales no disponibles | No aplica (difusión de imagen) | Sin benchmarks publicados | Apache 2.0 | Hugging Face; 90 descargas, 0 likes |
| FLUX.2 Klein Base 4B (Black Forest Labs) | 4B | No disponible | No disponible en la información | No disponible | Hugging Face |
| Marigold V2 (estimadores de albedo y normales) | No disponible | No aplica | No disponible | No disponible | GitHub (huawei-bayerlab/marigold-v2) |
| Marigold V2 irradiance (KnighTec) | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un prototipo de investigación experimental; el autor no garantiza resultados estables en producción.
- El flujo necesita descargar aproximadamente 80 GB de pesos en la primera ejecución y un entorno Linux con CUDA 13 y GPU NVIDIA con BF16, lo que restringe su uso en entornos más sencillos.
- El recorte se hace a 1920×1072; las imágenes de entrada de menor resolución exigen `--allow-upscale` y las de otra proporción dependen del recorte centrado, con posible pérdida de contenido.
- El autor recomienda ocultar el HUD de las capturas: las interfaces superpuestas reducen la calidad del re-renderizado.
- La reutilización de los PNG de 8 bits exportados por el flujo de capturas puede alterar el resultado, ya que internamente se usan mapas en FP16.
- El CFG por defecto (24) puede modificar caras y texturas de demasiado; hay que bajarlo a 10 o desactivar el guiado con CFG 1.
- El prompt positivo y negativo se basan en convenciones en inglés (descripción fotográfica frente a descripción de render por ordenador); no hay información sobre multilingüe.
- No se han publicado benchmarks ni cifras de calidad objetivas que permitan evaluar fidelidad o sesgo frente a otros métodos.
- El autor no declara sesgos conocidos ni restricciones adicionales dentro de la licencia Apache 2.0; no obstante, los datos de entrenamiento provienen de Pexels y de capturas de juego concretas, y no se detalla su composición.
- No hay datos sobre riesgos de alucinación específicos más allá de los propios de un renderizador neuronal basado en difusión.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/KnighTec/FLUX.2-Neural-Rendering-v0.1
- Modelo base FLUX.2 Klein Base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo de irradiancia Marigold V2 de KnighTec: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Dataset de fotografías Pexels 10k: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de juego: https://huggingface.co/datasets/KnighTec/game-screenshots
- Repositorio GitHub de Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
