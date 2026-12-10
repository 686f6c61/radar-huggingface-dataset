# doji-tech/tiny-rd-flow-64

## Resumen

Tiny RD Flow 64 es un modelo de difusión de pesos aleatorios publicado por doji-tech bajo licencia MIT. No es un modelo entrenado ni destinado a producción: la propia model card lo describe como "random weights, for tests only" y advierte de que las imágenes que genera son ruido. Su función es servir como fixture de pruebas para la integración de RD Flow 64 en el ecosistema de herramientas de doji (concretamente en `tools.doji.diffusers`), replicando la estructura de archivos y tensores del modelo real sobre una rejilla de 16 x 16.

El repositorio contiene dos artefactos: un `PixelFlowModel` en float16 (safetensors más `config.json`) con 4.889.920 parámetros, y un codificador de texto Qwen3-VL en formato GGUF con nombres de tensor y metadatos compatibles con llama.cpp. Ambos son versiones diminutas y aleatorias, no derivadas de RD Flow 64. El modelo se distribuye con la etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.

Su relevancia es exclusivamente práctica para desarrolladores que integren pipelines de difusión: permite validar carga de pesos, mapeo de tensores, formato GGUF y el flujo completo de inferencia sin necesidad de descargar ni ejecutar el modelo real, que es considerablemente más pesado. No debe confundirse con un modelo generativo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión tipo PixelFlowModel (rdflow), con codificador de texto Qwen3-VL |
| Parametros totales | 4.889.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float16 para el UNet/difusor; GGUF para el text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float16) y GGUF |

## Arquitectura y entrenamiento

La arquitectura replica el layout de `Retro-Diffusion/rd-flow-64` sobre una rejilla espacial de 16 x 16 píxeles. El componente principal es un `PixelFlowModel` de la librería rdflow, guardado en float16 junto a su `config.json`. El codificador de texto es un Qwen3-VL diminuto exportado a GGUF con los nombres de tensor y metadatos que espera llama.cpp. No hay entrenamiento: los pesos son inicializaciones aleatorias, no derivadas del modelo RD Flow 64 original.

El propósito técnico es actuar como doble de pruebas. Al conservar la estructura de tensores y el formato de serialización del modelo real, permite ejercitar rutas de carga, conversión y ejecución en `tools.doji.diffusers` (concretamente en `tools/tiny_pipelines/make_tiny_rd_flow.py`, que genera estos artefactos). No se dispone de información sobre datos de entrenamiento, tokens procesados, RLHF/DPO ni innovaciones de decodificación, porque no existe fase de entrenamiento.

## Capacidades

- No genera imágenes útiles: la model card indica explícitamente que la salida es ruido.
- No realiza generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No implementa agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas (idiomas no disponibles).
- Capacidad real: servir como fixture de pruebas para validar pipelines de difusión RD Flow 64, carga de safetensors float16, exportación/consumo de GGUF y compatibilidad con llama.cpp y endpoints de Hugging Face.

## Casos de uso

- Pruebas de integración en CI: validar que el pipeline de `tools.doji.diffusers` carga correctamente un `PixelFlowModel` float16 y un text encoder GGUF sin descargar el modelo real, manteniendo tiempos de test bajos.
- Validación de conversión a GGUF: comprobar que los nombres de tensor y metadatos del codificador de texto coinciden con lo que espera llama.cpp antes de exportar el modelo grande.
- Desarrollo de wrappers y APIs: construir y depurar la capa de servicio (endpoints compatibles) con un modelo de 4,9 M de parámetros que cabe en cualquier entorno.
- Tests de regresión de forma de tensores: verificar que un cambio en el código de carga no rompe el mapeo de pesos esperado para RD Flow 64.
- Formación y documentación: ejemplos reproducibles de cómo se estructura un repositorio de difusión con safetensors más GGUF.
- Pruebas de humo en entornos con recursos limitados: ejecutar el flujo completo de inferencia en CPU o GPU modesta para detectar errores de plumbing antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios sin entrenamiento, cualquier métrica de calidad sería irrelevante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los 4,9 M de parámetros en float16 ocupan aproximadamente 10 MB, más el codificador de texto GGUF diminuto.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp para el componente GGUF, endpoints de Hugging Face (etiqueta `endpoints_compatible`), y el pipeline rdflow de doji para el `PixelFlowModel`.
- Latencia y throughput: no disponibles; al ser un modelo de prueba, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny RD Flow 64 (doji-tech) | 4,9 M | no disponible | Fixture de pruebas para RD Flow 64 | MIT | Hugging Face |
| Retro-Diffusion/rd-flow-64 | no disponible | no disponible | Modelo de difusión real | no disponible | Hugging Face |
| Qwen3-VL (tamaño completo) | no disponible | no disponible | Vision-lenguaje real | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa; la comparación es funcional, no de calidad.

## Limitaciones y advertencias

- Los pesos son aleatorios: las imágenes generadas son ruido y el texto producido por el codificador carece de sentido.
- No debe usarse en producción ni para evaluar calidad, sesgos o capacidades reales.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no ha habido entrenamiento.
- La licencia MIT permite uso comercial del artefacto, pero su utilidad comercial es nula más allá de pruebas internas.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB reportado, lo que sugiere que los archivos pueden no estar completamente subidos o que el tamaño es despreciable; conviene verificar la integridad antes de usarlo en CI.
- No sustituye a RD Flow 64 para validar calidad de generación; solo valida estructura y plumbing.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-rd-flow-64
- Repositorio rdflow: https://github.com/Retro-Diffusion/rd-flow-64
- Herramientas doji.diffusers: https://github.com/julienkay/com.doji.diffusers
