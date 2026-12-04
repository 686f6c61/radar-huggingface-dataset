# ASJ-DOT/sjco-demo-piece-en-main

## Resumen

`ASJ-DOT/sjco-demo-piece-en-main` no es un modelo de lenguaje en sentido estricto, sino un paquete de artefactos de inferencia publicados para una demo web del sitio saint-jean.co. Contiene una exportación ONNX cuantizada del codificador visual de CLIP ViT-B/32 (procedente de `Xenova/clip-vit-base-patch32`, revisión `6b7c523703ae26e39be4b03774966f8571c7f523`), dividida en dos partes comprimidas con gzip, junto con el binario `ort-wasm-simd-threaded.wasm` de onnxruntime-web 1.31.1. El repositorio ocupa aproximadamente 0,1 GB y no incluye pesos del codificador de texto ni cabecera de clasificación.

El problema que resuelve es acotado: servir al navegador, sin modificar, los ficheros que consume `public/demos/piece-en-main/reco.js` para tareas de reconocimiento visual (probablemente similitud imagen-texto o clasificación por embeddings). No hay model card descriptiva de capacidades, entrenamiento o evaluación, sino una tabla de procedencia con hashes SHA-256 de los bytes descomprimidos, lo que permite verificar la integridad de los artefactos.

Su relevancia es limitada y de nicho: sirve como ejemplo de empaquetado reproducible de CLIP para inferencia en cliente vía WebAssembly, no como modelo a evaluar para despliegues de generación de texto. No dispone de descargas ni likes, y la fecha de creación indicada (2026-12-01) resulta anómala respecto a la revisión referenciada de Xenova.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (vision encoder de CLIP ViT-B/32), exportado a ONNX y cuantizado |
| Parametros totales | no disponible (ViT-B/32 de CLIP ronda los 88 M en el encoder visual, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo visual; entrada de imagen 224x224 en CLIP ViT-B/32, no confirmado en la ficha) |
| Tipos de cuantizacion | cuantizacion ONNX (variante `vision_model_quantized.onnx`); esquema exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2021 OpenAI para los pesos; MIT para onnxruntime-web) |
| Formato de pesos | ONNX comprimido con gzip y dividido en dos partes (`vision_model_quantized-583fd111.onnx.gz.part1` y `.part2`); WASM para el runtime |

## Arquitectura y entrenamiento

El artefacto principal es el codificador visual de CLIP ViT-B/32, un transformer de visión con parches de 32x32, exportado a ONNX por Xenova y posteriormente cuantizado. El paquete no incluye el codificador de texto de CLIP, por lo que por sí solo produce embeddings de imagen; cualquier alineación imagen-texto requiere el componente de texto correspondiente, que no figura en el repositorio. El binario WASM corresponde a onnxruntime-web 1.31.1, con soporte SIMD y multihilo, lo que permite ejecutar el grafo ONNX en el navegador.

No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que se trata de una redistribución de pesos preentrenados de OpenAI CLIP. La única información verificable es la procedencia y los hashes SHA-256 de los bytes descomprimidos: `583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299` para el modelo y `4b884c203b0fa48d057be3332c65513ff85aa3c5bddd6946acc0fab7ecda001d` para el WASM.

## Capacidades

- Extracción de embeddings de imagen mediante el codificador visual de CLIP ViT-B/32.
- Similitud imagen-imagen a partir de los embeddings generados.
- Base para búsqueda o recuperación visual si se combina con un codificador de texto compatible (no incluido en el repositorio).
- Inferencia en navegador vía onnxruntime-web con WASM SIMD y multihilo.
- Verificación de integridad de los artefactos mediante hashes SHA-256 publicados.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Demo web de reconocimiento visual: el paquete está pensado para ser servido directamente al navegador por `reco.js`, de modo que el usuario final obtiene embeddings de imagen sin enviar datos a un servidor.
- Clasificación o comparación de imágenes en cliente: cargando el ONNX cuantizado en onnxruntime-web se pueden calcular distancias entre embeddings de imágenes subidas por el usuario.
- Búsqueda visual por similitud en aplicaciones estáticas: útil en catálogos o galerías donde se quiera evitar backend, aceptando el coste de descarga del modelo (~0,1 GB) y la latencia WASM.
- Prototipado de pipelines CLIP sin infraestructura GPU: sirve como referencia reproducible para integrar CLIP ViT-B/32 en JavaScript.
- Verificación de cadena de suministro: los hashes permiten auditar que los artefactos servidos coinciden con la revisión declarada de Xenova.
- Ejemplo educativo de empaquetado de modelos ONNX (compresión gzip, división en partes, runtime WASM) para despliegues edge.
- No es adecuado para generación de texto, asistentes conversacionales ni tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador mediante WebAssembly; no requiere GPU dedicada.
- VRAM estimada: no aplica en el escenario previsto (CPU del cliente vía WASM); para ejecución en GPU con onnxruntime se requeriría una estimación no disponible en la ficha.
- GPU recomendadas: no disponible; el diseño apunta a CPU/navegador.
- Cabe en cualquier equipo capaz de ejecutar un navegador moderno con soporte WASM SIMD y, opcionalmente, multihilo (requiere cabeceras COOP/COEP para SharedArrayBuffer).
- Opciones de despliegue: onnxruntime-web 1.31.1 (incluido), servidor estático con gzip; también podría ejecutarse con onnxruntime nativo tras recomponer y descomprimir el fichero.
- Latencia y throughput: no disponibles; dependen del dispositivo cliente y del soporte SIMD/multihilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ASJ-DOT/sjco-demo-piece-en-main` | no disponible (encoder visual CLIP ViT-B/32) | no aplica | sin benchmarks publicados | MIT | Hugging Face, 0 descargas |
| `Xenova/clip-vit-base-patch32` | ~88 M en vision encoder (no confirmado) | no aplica | benchmarks de CLIP original no incluidos aquí | MIT | Hugging Face, ampliamente usado |
| `openai/clip-vit-base-patch32` | ~88 M en vision encoder (no confirmado) | no aplica | resultados publicados en el paper de CLIP | MIT | Hugging Face |

La comparativa se limita a la familia CLIP ViT-B/32; no se dispone de datos de rendimiento del paquete analizado frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo incluye el codificador visual; sin el codificador de texto no puede realizar búsqueda imagen-texto por sí mismo.
- La cuantización puede degradar ligeramente la calidad de los embeddings frente al modelo original en fp32; no se documenta el impacto.
- No se documentan sesgos, pero CLIP hereda los sesgos de sus datos de entrenamiento originales (pares imagen-texto de internet).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en similitud visual.
- Sin información sobre idiomas soportados ni evaluación multilingüe.
- Licencia MIT permite uso comercial, pero debe conservarse la atribución a OpenAI (Copyright (c) 2021) y a Microsoft para el WASM.
- El repositorio no incluye model card técnica ni instrucciones de uso más allá de la tabla de procedencia; la fecha de creación (2026-12-01) es inconsistente y conviene verificarla.
- El tamaño de descarga (~0,1 GB) y la necesidad de recomponer y descomprimir los ficheros añaden fricción para uso directo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ASJ-DOT/sjco-demo-piece-en-main
- Modelo de origen: https://huggingface.co/Xenova/clip-vit-base-patch32
- Repositorio original de CLIP: https://github.com/openai/CLIP
- Paper de CLIP: https://arxiv.org/abs/2103.00020
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
