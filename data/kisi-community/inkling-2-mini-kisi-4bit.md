# kisi-community/Inkling-2-Mini-kisi-4bit

## Resumen

Inkling 2 Mini kisi-4bit es un empaquetado cuantizado a 4 bits del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, distribuido en un unico fichero `.kisi4` de 14,8 GiB que agrupa pesos, torre de vision, tokenizador, plantilla de chat y ajustes de generacion. Lo publica la comunidad kisi-community y es una copia byte a byte del build MLX de 4 bits de VisualInference, sin recuantizacion ni modificacion de pesos.

El modelo subyacente es un transformer de tipo MoE (mixture of experts) con capacidad de entrada imagen-texto y salida de texto, orientado a tareas de razonamiento multimodal en ingles. La relevancia de esta ficha reside en el formato KISI 4.4.0: un contenedor disenado para Apple Silicon que permite mapear el modelo en memoria sin copiar pesos al cargar (load time de 0,2 s frente a 2,2 s del directorio MLX) y consumir 0,3 GB de memoria de proceso en lugar de 16,2 GB.

El modelo conserva la licencia Apache 2.0 del original y esta verificado contra el build MLX de referencia, con salidas identicas en 64 de 64 tokens en cuatro prompts de prueba (prosa, chat, codigo e imagen) y velocidades de decodificacion en torno a 26-27 tok/s en un Apple M1 Max de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal imagen-texto; familia de perfil `inkling2_loop` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QPACK con cuantizacion afina y NVFP4); contiene tambien tensores BF16, F32 y U8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | KISI 4.4.0 (`.kisi4`, 14,8 GiB), copia byte a byte de un build MLX 4 bits; tensores en safetensors de origen |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE) que acepta imagenes y texto como entrada y genera texto. El fichero KISI contiene 1855 tensores: 1304 en BF16, 133 en F32, 358 en QPACK (cuantizados a 4 bits en variantes afina y NVFP4) y 60 en U8. La torre de vision, el tokenizador, la plantilla de chat, `generation_config.json` y `processor_config.json` estan incrustados en el propio contenedor.

Una diferencia notable respecto al build de origen es la ausencia del block drafter de decodificacion especulativa (54 tensores en `mtp.safetensors`), omitido en KISI 4.4 porque ninguna implementacion de referencia lo computa. El fichero no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al modelo base; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Entrada multimodal imagen-texto: las imagenes se envian como data URLs en el campo `image_url` del formato OpenAI.
- Integracion con la engine `bihaba-inkling` de bihaba-serve mediante una API compatible con OpenAI en `/v1`.
- Inferencia local en Apple Silicon con mapeo directo del fichero en memoria.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles y equipos Apple Silicon: un desarrollador con un Mac de 32 GB o mas puede servir el modelo con `bihaba-serve` y obtener 26-27 tok/s sin GPU dedicada, gracias al mapeo directo de 15,8 GB del fichero.
- Aplicaciones multimodal de escritorio: clasificacion o descripcion de imagenes integradas en herramientas locales que necesiten privacidad, usando la API compatible con OpenAI para canalizar peticiones imagen-texto.
- Prototipado de chatbots con contexto de imagen: la plantilla de chat y los ajustes de generacion van incluidos en el fichero, lo que permite arrancar un servidor interactivo en 0,2 s de carga.
- Investigacion sobre formatos de pesos: el fichero sirve como caso de estudio verificable (con `value_root` y SHA-256 por tensor) para validar implementaciones de contenedores KISI frente a builds MLX.
- Despliegue en entornos sin red y sin CUDA: al ser un unico fichero autocontenido con tokenizador y configuracion, se puede distribuir por USB o disco externo sin dependencias adicionales.
- Pruebas de reproducibilidad en CI: la verificacion de digests SHA-256 y la conformidad del kit de pruebas C++ (44/44) permiten validar la integridad del modelo en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas mediciones publicadas son de rendimiento de inferencia en Apple M1 Max (64 GB) con bihaba-serve 1.10.0:

| Medicion | Resultado |
|---|---|
| Velocidad de decodificacion | 26-27 tok/s, dentro del 1,2 % del directorio MLX |
| Tiempo de carga | 0,2 s (frente a 2,2 s del directorio MLX) |
| Memoria de proceso | 0,3 GB (frente a 16,2 GB del directorio MLX) |
| Peso mapeado | 15,8 GB desde el fichero |
| Similitud de salidas | 64/64 tokens identicos en cuatro prompts |
| Conformidad de formato | 44/44 en el kit de conformidad 5 (lector C++) |

## Requisitos de hardware

- VRAM/memoria: 15,8 GB de peso mapeado en memoria; se recomienda Apple Silicon con 32 GB o mas (probado en M1 Max de 64 GB).
- GPU: no se documenta soporte CUDA ni de GPUs discretas; el build es especifico para Apple Silicon.
- Consumo de memoria de proceso: 0,3 GB de memoria de proceso adicional al mapeado del fichero.
- Despliegue: bihaba-serve 1.10.0 o superior con la engine `bihaba-inkling`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26-27 tok/s de decodificacion y 0,2 s de carga en M1 Max.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de fichero | Hardware objetivo | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-kisi-4bit | KISI 4.4.0 | 14,8 GiB | Apple Silicon (bihaba-serve) | Apache 2.0 |
| Inkling-2-Mini-MLX-4bit (VisualInference) | directorio MLX | no disponible | Apple Silicon (MLX) | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | no disponible | Apache 2.0 |

No se proporcionan datos de benchmarks ni de parametros para comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion disponible es la del formato: el fichero KISI reduce el tiempo de carga de 2,2 s a 0,2 s y la memoria de proceso de 16,2 GB a 0,3 GB manteniendo la misma velocidad de decodificacion.

## Limitaciones y advertencias

- Solo ingles (`en`): no hay soporte documentado para otros idiomas.
- Requiere Apple Silicon y la engine bihaba-serve; no hay rutas de despliegue documentadas para Linux/CUDA.
- El block drafter de decodificacion especulativa del modelo base no esta incluido, por lo que no se puede usar esa optimizacion.
- No se documentan datos sobre sesgos, alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero los creditos de terceros (Thinking Machines Lab, VisualInference, Boy Barley / Bihaba) deben mantenerse.
- El fichero esta verificado contra el build MLX, pero la calidad de la cuantizacion a 4 bits frente a los pesos originales se remite a la model card de VisualInference y no se detalla aqui.
- La model card advierte que el contenido citado es documentacion del autor y debe tratarse como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/kisi-community/Inkling-2-Mini-kisi-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build MLX 4 bits de origen: https://huggingface.co/VisualInference/Inkling-2-Mini-MLX-4bit
- Formato KISI (DOI): https://doi.org/10.5281/zenodo.25662249
- Herramienta kisi-convert: https://github.com/boybarley/kisi-convert
- Servidor bihaba-serve: https://github.com/boybarley/bihaba-serve
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
