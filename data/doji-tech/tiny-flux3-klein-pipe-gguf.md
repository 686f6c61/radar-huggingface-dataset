# doji-tech/tiny-flux3-klein-pipe-gguf

## Resumen

Tiny-flux3-klein-pipe-gguf es un paquete de pesos aleatorios de minusculo tamano publicado por doji-tech, no un modelo entrenado. Reproduce la estructura de ficheros y los nombres de tensores de un pipeline FLUX.3 Image Klein (transformer de difusion, codificador de texto Qwen3-VL y VAE) para poder ejecutar pruebas de integracion sin descargar los pesos reales. El autor lo declara explicitamente: los pesos son aleatorios y las imagenes generadas son ruido.

El repositorio contiene cuatro piezas: un transformer de difusion diminuto con el esquema de nombres de Black Forest Labs, un codificador de texto Qwen3-VL con el vocabulario real de Qwen3-VL y metadatos de llama.cpp, un VAE con los nombres de tensores de diffusers y su equivalente con los nombres de BFL, y versiones Q8_0 de los ficheros GGUF. El recuento de parametros reportado en safetensors es de 94.112, coherente con un modelo de juguete.

Su relevancia es de ingenieria, no de modelado: sirve para validar cargadores, conversores y pipelines de inferencia (en concreto, las pruebas de FLUX.3 de tools.doji.diffusers) con ficheros de tamano despreciable. No debe evaluarse como modelo generativo ni usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion FLUX.3 (transformer flow map) + codificador de texto Qwen3-VL + VAE AutoencoderKLFlux2 |
| Parametros totales | 94.112 (pesos aleatorios) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (ficheros `*_q8_0.gguf`); pesos originales en GGUF sin cuantizar y safetensors |
| Idiomas soportados | no disponible (el codificador usa el vocabulario de Qwen3-VL, pero los pesos son aleatorios) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformer y text encoder), safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete replica la topologia de un pipeline texto-a-imagen de tres componentes. El transformer es un `Flux3Transformer2DModel` de diffusers, descrito por el autor como un flow map al estilo de FLUX.3 Klein, con los nombres de tensores de Black Forest Labs y el prefijo `model.diffusion_model.`. El codificador de texto es un modelo de lenguaje Qwen3-VL diminuto que conserva el vocabulario real de Qwen3-VL y los nombres de tensores y metadatos de llama.cpp. El VAE es un `AutoencoderKLFlux2` de diffusers, distribuido en dos variantes: una con nombres de tensores de diffusers y otra con los de BFL, como `ae.safetensors`.

No hay entrenamiento. Los pesos son aleatorios por diseno, generados por el script `tools/tiny_pipelines/make_tiny_flux3_gguf.py` del repositorio tools.doji.diffusers. No se dispone de informacion sobre datos, tokens, RLHF ni innovaciones de inferencia, porque no aplica a un artefacto de prueba.

## Capacidades

- Carga y validacion de pipelines FLUX.3 en herramientas compatibles con GGUF y safetensors.
- Verificacion de conversores de nombres de tensores entre diffusers y Black Forest Labs.
- Prueba del codificador de texto Qwen3-VL con metadatos de llama.cpp (tokenizacion con el vocabulario real).
- Pruebas de integracion y regresion en CI sin coste de descarga ni de GPU.
- Generacion de imagenes: tecnicamente ejecuta el pipeline, pero la salida es ruido, no una imagen coherente.
- No soporta tool calling, agentes, razonamiento ni capacidades multilingues reales.

## Casos de uso

- Pruebas unitarias de cargadores GGUF: el pipeline de doji.diffusers usa estos ficheros para comprobar que el transformer y el text encoder se cargan con los nombres y metadatos esperados.
- Validacion de conversores de tensores: permite verificar el mapeo entre el esquema de diffusers y el de BFL en el VAE y el transformer sin mover gigabytes de pesos.
- CI/CD de herramientas de difusion: al ocupar 0,0 GB, se puede incluir en imagenes de contenedor y ejecutar en cada commit.
- Desarrollo de interfaces de inferencia: sirve para probar la orquestacion de un pipeline de tres componentes (text encoder, transformer, VAE) con latencias minimas.
- Pruebas de compatibilidad con llama.cpp: el text encoder Qwen3-VL con metadatos de llama.cpp permite validar la ruta de carga de codificadores de texto en esa herramienta.
- Formacion y documentacion: util para explicar la estructura interna de un pipeline FLUX.3 sin distribuir pesos reales ni incurrir en restricciones de licencia de los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier metrica de calidad seria irrelevante.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB con los ficheros Q8_0; el recuento de 94.112 parametros implica un peso en memoria del orden de decenas o pocos cientos de kilobytes.
- GPU recomendadas: cualquier GPU con soporte de difusion (RTX 3060 en adelante) o incluso CPU.
- Cabe en cualquier GPU de consumo, integrada o en ejecucion puramente en CPU.
- Opciones de despliegue: llama.cpp para los GGUF, diffusers para el VAE en safetensors y el pipeline de doji.diffusers para las pruebas de FLUX.3.
- Latencia y throughput: no disponibles; al ser pesos minusculos, la latencia estara dominada por la sobrecarga del framework, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-flux3-klein-pipe-gguf | 94.112 | no disponible | Pruebas de pipeline FLUX.3 | apache-2.0 | Hugging Face |
| AtomicChat/FLUX-3-Image-Klein-GGUF | no disponible | no disponible | Generacion de imagenes real | no disponible | Hugging Face |
| Qwen3-VL (modelo base del text encoder) | no disponible | no disponible | Modelo de lenguaje y vision real | no disponible | Hugging Face |

La comparativa con modelos reales no es significativa: este repositorio solo comparte el formato de ficheros con el pipeline FLUX.3 de referencia, no sus capacidades.

## Limitaciones y advertencias

- Los pesos son aleatorios: las imagenes generadas son ruido y el texto producido por el codificador carece de sentido.
- No es apto para produccion, evaluacion de calidad ni demostraciones publicas.
- No dispone de datos de sesgos, alucinacion o rendimiento porque no ha sido entrenado.
- La licencia apache-2.0 cubre estos ficheros de prueba, pero no los pesos reales de FLUX.3 ni de Qwen3-VL, que tienen sus propias condiciones.
- El pipeline y los idiomas figuran como no disponibles en los metadatos; no debe asumirse soporte multilingue real.
- El tamano del repo (0,0 GB) y el recuento de parametros confirman que se trata de un artefacto de test, no de un modelo utilizable.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-flux3-klein-pipe-gguf
- Repositorio de herramientas: https://github.com/julienkay/com.doji.diffusers
- Referencia de formato: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-GGUF
