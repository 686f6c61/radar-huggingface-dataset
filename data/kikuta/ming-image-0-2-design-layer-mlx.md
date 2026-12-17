# kikuta/Ming-Image-0.2-Design-Layer-MLX

## Resumen

Ming-Image-0.2-Design-Layer-MLX es un conjunto de checkpoints empaquetado de forma independiente para el runtime nativo Ming Layer MLX, orientado a la descomposicion en capas RGBA de imagenes mediante un transformer de difusion. Lo publica el usuario kikuta y deriva del modelo inclusionAI/Ming-Image-0.2-Design-Layer, del que hereda los pesos de vision, conector, MLP y VAE, combinados con un DiT en BF16 reempaquetado y un MLLM cuantizado en Q8.

No es un modelo entrenado desde cero: el runtime transmite el transformer de difusion original en BF16 y utiliza un modelo de lenguaje multimodal compatible en Q8. Su relevancia radica en que permite ejecutar localmente en Apple Silicon una tarea de edicion de imagen poco comun, la descomposicion por capas con canal alfa, con resultados verificados como identicos bit a bit frente a los pesos BF16 residentes.

El paquete ocupa aproximadamente 37,6 GB en disco y se distribuye bajo licencia MIT. No es un plugin de Transformers ni de mlx-lm, sino que requiere el runtime propio ming-layer-mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) BF16 para generacion de imagen, con MLLM Q8 para condicionamiento texto-imagen y descomposicion en capas RGBA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT en BF16; MLLM en Q8; pesos de vision, conector, MLP y VAE en precision oficial |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 37,6 GB; algunos archivos conservan el layout upstream y se convierten al cargar) |

## Arquitectura y entrenamiento

El modelo combina un transformer de difusion (DiT) en BF16 con un modelo de lenguaje multimodal (MLLM) en cuantizacion Q8 que actua como condicionador texto-imagen. Los pesos de vision, conector, MLP, tokenizer y VAE provienen de inclusionAI/Ming-Image-0.2-Design-Layer (revision 8cee63bf...), el MLLM Q8 de amarck/Ming-Image-0.2-Design-MLX (revision 16721253...) y el DiT BF16 de StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI (revision 134b4b8e...). Los tres origenes tienen licencia MIT.

No se trata de un modelo reentrenado: el runtime ejecuta el DiT original con soporte de streaming de pesos (opciones `--stream-dit` y `--stream-refiners`) y chunking de FFN (`--ffn-chunk`), lo que reduce el uso de memoria del DiT. La generacion de referencia usa 12 pasos con CFG 2 y un seed fijo; existe un modo de muestreo rapido opcional que es aproximado. Los benchmarks publicados indican latentes identicos bit a bit en las cuatro comparaciones de primera actualizacion y latentes finales y capas RGBA identicos en una ejecucion completa de 12 pasos en el escenario greenhouse, comparando pesos BF16 residentes frente a streaming.

## Capacidades

- Generacion de imagen a partir de texto e imagen (pipeline image-text-to-image).
- Descomposicion nativa en capas RGBA: separacion de personajes en hasta 11 capas con canal alfa.
- Descomposicion de objetos guiada por cajas delimitadoras (bounding-box-guided object decomposition).
- Edicion de imagen con preservacion de capas transparentes.
- Condicionamiento multimodal mediante MLLM Q8 integrado.
- Ejecucion local en Apple Silicon con MLX 0.32.2 y macOS 26 o superior.
- Streaming de pesos del DiT y de los refinadores para reducir el pico de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Descomposicion de personajes para rigging 2D: el modelo separa una ilustracion en hasta 11 capas RGBA independientes, lo que permite animar partes del personaje en herramientas de animacion sin recortes manuales.
- Edicion de interiores por objetos: con una caja delimitadora como guia, el modelo aísla muebles o elementos de una escena y genera capas transparentes editables para composicion posterior.
- Creacion de assets para videojuegos y motion graphics: la salida en capas RGBA se integra directamente en pipelines de composicion (After Effects, Nuke) sin necesidad de mascaras adicionales.
- Prototipado de diseno grafico en local: en un Mac con Apple Silicon se pueden generar variantes de una imagen y separar sus componentes sin enviar datos a servicios en la nube.
- Flujos de trabajo con privacidad de datos: al ejecutarse integramente en local con MLX, es adecuado para material que no puede salir de la maquina del usuario.
- Generacion de fondos y elementos ocultos: el modelo sintetiza contenido oculto tras objetos descompuestos, util para rellenar regiones tapadas al mover capas.
- Evaluacion e investigacion de metodos de descomposicion por capas: el repositorio incluye una galeria comparativa con salidas upstream y MLX para tres entradas y prompts coincidentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye comparativas de rendimiento centradas en memoria del DiT y en equivalencia numerica de latentes:

| Prueba | Resultado |
|---|---|
| Cuatro comparaciones de primera actualizacion (residente vs. streaming) | Latentes identicos bit a bit |
| Ejecucion completa de 12 pasos (escenario greenhouse) | Latentes finales y capas RGBA identicos |
| Tiempo de generacion de alta resolucion con multiples capas en M1 Max | Decenas de minutos |

## Requisitos de hardware

- Paquete de aproximadamente 37,6 GB en disco; los benchmarks se realizaron en un M1 Max con 32 GB de memoria unificada.
- El uso de memoria del DiT no equivale a la RAM total del sistema; el streaming de pesos reduce el pico de memoria del DiT.
- Requiere Apple Silicon con macOS 26 o superior, MLX 0.32.2 y Python 3.11+.
- Opciones de despliegue: runtime propio ming-layer-mlx (no es plugin de Transformers ni de mlx-lm); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la generacion estandar de 12 pasos es la referencia; resoluciones altas con multiples capas pueden tardar decenas de minutos en M1 Max. El muestreo rapido opcional es aproximado.
- No se dispone de datos de VRAM para GPUs NVIDIA ni de throughput medido en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-MLX (este) | DiT + MLLM Q8, descomposicion RGBA, MLX | no disponible | no disponible | MIT | Hugging Face, runtime ming-layer-mlx |
| inclusionAI/Ming-Image-0.2-Design-Layer | Modelo base upstream | no disponible | no disponible | MIT | Hugging Face |
| inclusionAI/Ming-Image-0.2-Design | Modelo base upstream | no disponible | no disponible | MIT | Hugging Face |
| amarck/Ming-Image-0.2-Design-MLX | MLLM Q8 para MLX | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es un reempaquetado de pesos de terceros con conversiones al cargar; algunos archivos conservan el layout upstream.
- El contenido oculto generado tras objetos descompuestos se sintetiza y puede ser inexacto; se recomienda inspeccionar todas las capas RGBA.
- Las superposiciones complejas pueden mezclar partes o producir regiones ocultas imprecisas.
- La generacion de alta resolucion con multiples capas puede tardar decenas de minutos en M1 Max.
- El muestreo rapido opcional es aproximado y puede degradar la fidelidad frente a los 12 pasos de referencia.
- Dependencia estricta de Apple Silicon, macOS 26+ y MLX 0.32.2; no hay soporte documentado para otras plataformas.
- No es un plugin de Transformers ni de mlx-lm; requiere el runtime ming-layer-mlx mantenido por separado.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia MIT de los tres origenes debe respetarse; se incluyen avisos originales en LICENSE y licenses/.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kikuta/Ming-Image-0.2-Design-Layer-MLX
- Runtime Ming Layer MLX: https://github.com/kikutadev/ming-layer-mlx
- Galeria interactiva: https://kikutadev.github.io/ming-layer-mlx/
- Comparativas de rendimiento: https://kikutadev.github.io/ming-layer-mlx/performance/
- Galeria comparativa oficial: https://kikutadev.github.io/ming-layer-mlx/comparison/
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- MLLM Q8: https://huggingface.co/amarck/Ming-Image-0.2-Design-MLX
- DiT BF16: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI
