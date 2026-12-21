# doji-tech/tiny-blip3d-ss-gguf

## Resumen

`doji-tech/tiny-blip3d-ss-gguf` es un repositorio de pesos aleatorios ("tiny random") en formato GGUF que reproduce la estructura de los ficheros de la familia BLIP-3D publicados por `julienkay/BLIP-3D-gguf`. No es un modelo entrenado: la model card indica explicitamente que los pesos son aleatorios y que las estructuras que generan son ruido, por lo que su unico proposito es servir de fixture para pruebas de integracion y validacion de pipelines de conversion e inferencia.

El repositorio agrupa varias torres y decodificadores de tamano minimo: una torre de estructura dispersa (`SparseStructureFlowModel` de TRELLIS.2), una torre de forma (`SLatFlowModel`), una torre de textura, decodificadores de estructura y forma de TRELLIS/TRELLIS.2, un DINOv3 diminuto y un Qwen3-VL diminuto con su torre de vision. Todas ellas usan los nombres de tensor de `Blip3DTower` o de llama.cpp, lo que permite ejercitar el codigo de carga sin descargar checkpoints reales de varios gigabytes.

Su relevancia es de infraestructura: con un repo de tamano practicamente nulo (0,0 GB reportados) y licencia MIT, permite a desarrolladores validar conversores, kernels GGUF y flujos de generacion 3D en CI sin depender de pesos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torres de flujo TRELLIS.2 (`SparseStructureFlowModel`, `SLatFlowModel`), decodificadores `SparseUnetVaeDecoder` / `SparseStructureDecoder`, ViT DINOv3 y LLM+vision Qwen3-VL, todos en version reducida |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; los ficheros son "tiny" por diseno) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (lineales de la torre de estructura dispersa); float16 y float32 en decodificadores; pesos sin cuantizar en el resto |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene ocho ficheros GGUF con arquitecturas heterogeneas pero todas en version minima. `tiny_blip3d_ss.gguf` implementa un `SparseStructureFlowModel` de TRELLIS.2 junto al conector de condicionamiento de BLIP-3D (`connector.*`) y la tabla de codigos de vista (`views.table`), con los nombres de tensor de `Blip3DTower`; `tiny_blip3d_ss_q8_0.gguf` es el mismo fichero con los pesos lineales en Q8_0. `tiny_blip3d_shape.gguf` contiene un `SLatFlowModel` con la misma disposicion, y `tiny_blip3d_tex.gguf` una torre de textura cuyo flujo lee el latente de textura ruidoso y el latente de forma de los mismos voxeles de forma secuencial.

Los decodificadores incluyen un `SparseStructureDecoder` de TRELLIS (canales 32, 16, 8) que convierte el latente de estructura dispersa en una rejilla de ocupacion, con convoluciones en float16 al estilo de `ss_dec_conv3d_16l8_fp16` de `microsoft/TRELLIS-image-large`; un `SparseUnetVaeDecoder` de TRELLIS.2 de 4 niveles (canales 32, 16, 16, 8) con estadisticas latentes aleatorias (`latent_mean`, `latent_std`) en float32 y su variante float16; y un decodificador de textura con 6 salidas (color base, metalico, rugosidad, alpha). Completan el conjunto un DINOv3 diminuto con la disposicion de `tools/convert_dino.py` y un Qwen3-VL diminuto (LLM sin tokenizer mas `mmproj` de vision) con nombres de tensor de llama.cpp.

No hay entrenamiento: la model card declara explicitamente "Random weights, for tests only". Los ficheros se generan con los scripts `tools/tiny_pipelines/make_tiny_ss.py`, `make_tiny_shape.py`, `make_tiny_ss_dec.py`, `make_tiny_shape_dec.py` y `make_tiny_vision.py` del repositorio `tools.doji.blip-3d`.

## Capacidades

- Carga y validacion de ficheros GGUF con la disposicion de tensor de `Blip3DTower` (torres de estructura dispersa, forma y textura).
- Ejercicio de rutas de cuantizacion Q8_0 frente a pesos sin cuantizar en los mismos tensores.
- Prueba de decodificadores de estructura, forma y textura en float16 y float32, incluida la lectura secuencial de latentes de textura y forma.
- Validacion de conversores de DINOv3 y de Qwen3-VL (LLM + torre de vision) con nombres de tensor de llama.cpp.
- Generacion de salidas 3D: tecnicamente ejecutable, pero produce ruido por construccion, no geometria util.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: los pesos son aleatorios y el LLM incluido carece de tokenizer.
- Multilingue: no disponible.

## Casos de uso

- Pruebas de integracion en CI de conversores GGUF: el repositorio permite validar que un conversor emite los nombres de tensor y las formas esperadas de `Blip3DTower` sin descargar checkpoints reales de varios GB.
- Validacion de kernels de cuantizacion Q8_0: comparar la salida de `tiny_blip3d_ss.gguf` con `tiny_blip3d_ss_q8_0.gguf` para detectar regresiones en la ruta de dequantizacion.
- Pruebas de decodificadores VAE dispersos: ejercitar `tiny_trellis2_shape_dec.gguf` y su variante `_f16` para comprobar que la ruta float32 y float16 producen resultados coherentes entre si.
- Verificacion de carga de modelos multimodales en llama.cpp: usar `tiny_qwen3vl.gguf` y `tiny_mmproj_qwen3vl.gguf` para probar el pipeline de proyeccion de vision sin un LLM real.
- Test de la torre de textura con lectura secuencial de latentes: comprobar que el flujo de textura consume correctamente el latente de forma de los mismos voxeles.
- Banco de pruebas de memoria y latencia del runtime: al ser ficheros minimos, permiten medir el overhead fijo del cargador GGUF y del grafo de ejecucion con independencia del tamano del modelo.
- Validacion de scripts de generacion de fixtures: los scripts `make_tiny_*.py` del repo `tools.doji.blip-3d` se prueban contra estos ficheros como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los pesos son aleatorios y la model card indica que las salidas son ruido, por lo que no existe rendimiento de tarea medible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el recuento de parametros del repo no esta verificado y la model card no publica tamanos. Por la naturaleza "tiny" de los ficheros y el tamano de repo reportado (0,0 GB), se espera que quepan en CPU y en cualquier GPU consumer, pero es una inferencia no confirmada por datos.
- GPU recomendadas: no disponible; no se requiere GPU para las pruebas de carga.
- Cabe en GPU consumer: previsiblemente si, en cualquiera, dado el caracter minimo de los ficheros.
- Opciones de despliegue: llama.cpp (los ficheros de Qwen3-VL usan nombres de tensor de llama.cpp); el resto de torres y decodificadores estan pensados para el runtime de `tools.doji.blip-3d` sobre TRELLIS.2. vLLM, Ollama y TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Proposito | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `doji-tech/tiny-blip3d-ss-gguf` | Fixtures de test con pesos aleatorios, disposicion BLIP-3D/TRELLIS.2 | No disponible (tiny) | No disponible | MIT | Hugging Face, GGUF |
| `julienkay/BLIP-3D-gguf` | Checkpoints BLIP-3D reales en GGUF | No disponible | No disponible | No disponible | Hugging Face |
| `microsoft/TRELLIS.2-4B` | Modelo de generacion 3D TRELLIS.2 | ~4B (segun nombre) | No disponible | No disponible | Hugging Face |
| `microsoft/TRELLIS-image-large` | Modelo de generacion 3D TRELLIS | No disponible | No disponible | No disponible | Hugging Face |

La comparativa es estructural, no de rendimiento: el repositorio de `doji-tech` replica la disposicion de tensor de los checkpoints reales pero con pesos aleatorios, de modo que solo es intercambiable con ellos a efectos de prueba de codigo, no de inferencia util.

## Limitaciones y advertencias

- Pesos aleatorios: la model card advierte que las estructuras generadas son ruido; no debe usarse para ninguna tarea de generacion real.
- El LLM de `tiny_qwen3vl.gguf` no incluye tokenizer, por lo que no puede ejecutar inferencia de texto completa por si solo.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas ni comportamiento en produccion, al no existir entrenamiento.
- Licencia MIT: permisiva para uso comercial, pero irrelevante en la practica dado que el contenido son fixtures de prueba.
- Los nombres de tensor replican los de `Blip3DTower` y llama.cpp; un cambio en esos formatos puede invalidar los ficheros sin aviso.
- No se han publicado benchmarks ni metricas de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-blip3d-ss-gguf
- Repositorio de herramientas y tests: https://github.com/julienkay/tools.doji.blip-3d
- Checkpoints BLIP-3D en GGUF referenciados: `julienkay/BLIP-3D-gguf` (Hugging Face)
- Checkpoints TRELLIS.2 referenciados: `microsoft/TRELLIS.2-4B` (Hugging Face)
- Checkpoint TRELLIS referenciado: `microsoft/TRELLIS-image-large` (Hugging Face)
