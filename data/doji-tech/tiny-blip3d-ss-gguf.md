# doji-tech/tiny-blip3d-ss-gguf

## Resumen

`doji-tech/tiny-blip3d-ss-gguf` es un conjunto de pesos aleatorios de tamaño reducido publicados por doji-tech con el formato GGUF, pensados exclusivamente para pruebas y validación de tuberías de inferencia relacionadas con BLIP-3D y TRELLIS.2. No es un modelo entrenado: la propia model card indica que los pesos son aleatorios y que las estructuras que generan son ruido, por lo que no debe emplearse en producción ni para generar contenido real.

El repositorio replica la disposición de tensores de los ficheros GGUF reales de `julienkay/BLIP-3D-gguf` e incluye varias torres y decodificadores: una torre de estructura dispersa (`tiny_blip3d_ss.gguf`, también en cuantización Q8_0), una torre de forma (`tiny_blip3d_shape.gguf`), una torre de textura (`tiny_blip3d_tex.gguf`) y decodificadores de TRELLIS y TRELLIS.2 en float16 y float32. Su relevancia es práctica para desarrolladores que integran o testean conversores GGUF, cargadores y pipelines de generación 3D sin necesidad de descargar checkpoints de varios gigabytes.

La librería declarada es `trellis2`, la licencia es MIT y el repositorio ocupa 0.0 GB. No se dispone de información sobre idiomas, pipeline ni parámetros totales verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torres de difusión/flow matching de TRELLIS.2 (`SparseStructureFlowModel`, `SLatFlowModel`) con conector de condicionamiento BLIP-3D y decodificadores VAE dispersos (`SparseStructureDecoder`, `SparseUnetVaeDecoder`) |
| Parametros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Q8_0 (en `tiny_blip3d_ss_q8_0.gguf`); float16 y float32 en los decodificadores |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los ficheros emulan la arquitectura de BLIP-3D sobre TRELLIS.2: una torre de estructura dispersa basada en `SparseStructureFlowModel`, una torre de forma basada en `SLatFlowModel`, una torre de textura que lee el latente de textura ruidoso y el latente de forma de los mismos vóxeles, y decodificadores `SparseStructureDecoder` (canales 32, 16, 8) y `SparseUnetVaeDecoder` (4 niveles, canales 32, 16, 16, 8) para forma y textura. Los nombres de tensores siguen el esquema de `Blip3DTower` y de los checkpoints de referencia `microsoft/TRELLIS-image-large` y `microsoft/TRELLIS.2-4B`.

No hubo entrenamiento: los pesos son aleatorios y se generan mediante scripts del repositorio `tools.doji.blip-3d` (`tools/tiny_pipelines/make_tiny_ss.py`, `make_tiny_shape.py`, `make_tiny_ss_dec.py` y `make_tiny_shape_dec.py`). El decodificador de textura produce 6 salidas (color base, metalicidad, rugosidad y alfa) y replica la configuración en float16 de `tex_dec_next_dc_f16c32_fp16`. La innovación relevante no es algorítmica, sino de ingeniería: reproducir el layout exacto de los GGUF reales en un tamaño mínimo para validar cargadores y conversores.

## Capacidades

- No genera contenido útil: los pesos son aleatorios y las salidas son ruido.
- Sirve para validar la carga de GGUF con tensores de `Blip3DTower` (`flow.*`, `connector.*`, `views.table`).
- Permite probar la cuantización Q8_0 frente a los pesos en float16/float32.
- Cubre las etapas de estructura dispersa, forma y textura, así como sus decodificadores de ocupación y de malla/textura.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües declaradas.

## Casos de uso

- Integración continua de conversores GGUF: usar los ficheros como fixtures para comprobar que un conversor produce nombres de tensor y metadatos compatibles con `Blip3DTower` sin descargar checkpoints grandes.
- Desarrollo de cargadores en C++/Rust: validar la lectura de tensores `flow.*`, `connector.*` y `views.table`, y la gestión de mezclas float16/float32 en un repositorio de 0.0 GB.
- Pruebas unitarias de cuantización: comparar la carga de `tiny_blip3d_ss.gguf` con `tiny_blip3d_ss_q8_0.gguf` para verificar que la ruta Q8_0 se ejecuta sin errores.
- Validación de decodificadores 3D: ejecutar `tiny_trellis_ss_dec.gguf` y `tiny_trellis2_shape_dec.gguf` para comprobar la forma de las salidas (rejilla de ocupación y latentes) y las estadísticas `latent_mean`/`latent_std`.
- Test de pipelines de textura: usar `tiny_trellis2_tex_dec_f16.gguf` para verificar que el decodificador emite 6 canales (color base, metalicidad, rugosidad, alfa) en float16.
- Depuración de memoria y latencia en entornos de desarrollo: al ser modelos mínimos, permiten medir el overhead del runtime y del cargador antes de pasar a los checkpoints reales de TRELLIS.2-4B.
- Formación y documentación: servir de ejemplo reproducible para explicar el layout de los GGUF de BLIP-3D en talleres o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier métrica de calidad sería carente de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 0.0 GB y los tensores son mínimos, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera con soporte para operaciones en float16 (por ejemplo, RTX 3060 o superior); no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos pocos cientos de MB de VRAM libre.
- Opciones de despliegue: cargadores GGUF personalizados del ecosistema `tools.doji.blip-3d`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser pesos aleatorios y mínimos, la latencia vendrá dominada por el overhead del runtime.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| `doji-tech/tiny-blip3d-ss-gguf` | GGUF de prueba (TRELLIS.2/BLIP-3D) | no disponible | no aplica | MIT | Fixtures de test con pesos aleatorios |
| `julienkay/BLIP-3D-gguf` | GGUF real de BLIP-3D | no disponible | no aplica | no disponible | Checkpoints reales de generación 3D |
| `microsoft/TRELLIS.2-4B` | Modelo de generación 3D | 4B (según nombre) | no aplica | no disponible | Generación 3D real con TRELLIS.2 |
| `microsoft/TRELLIS-image-large` | Modelo de generación 3D | no disponible | no aplica | no disponible | Generación 3D a partir de imagen |

La comparativa es estructural: el modelo de doji-tech replica el layout de los anteriores pero sin pesos entrenados, por lo que no compite en calidad sino en utilidad para pruebas.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas son ruido y no deben interpretarse como resultados válidos.
- No es apto para producción ni para generar activos 3D reales.
- No se dispone de información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial y modificación, pero el contenido generado carece de valor.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño real del modelo a partir del tamaño del repositorio.
- La librería `trellis2` es específica y no estándar; la integración requiere los cargadores del repositorio `tools.doji.blip-3d`.
- Los decodificadores mezclan precisiones (float16 y float32); hay que respetar el layout para evitar errores de carga.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-blip3d-ss-gguf
- Repositorio de herramientas: https://github.com/julienkay/tools.doji.blip-3d
- GGUF de referencia de BLIP-3D: https://huggingface.co/julienkay/BLIP-3D-gguf
- TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
