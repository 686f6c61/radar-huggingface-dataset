# johndpope/dir-diffusion-h3-dwd

## Resumen

DWD (Decoding Without a Decoder) para DiR sobre MiniMax H3 es un checkpoint de investigación que sustituye el decodificador VAE de un generador de vídeo por difusión por un conjunto de tres módulos ligeros: una LoRA de rango 64 aplicada a los últimos 8 bloques del DiT, una cabeza lineal de tokens a píxeles y un refinador U-Net de 8,2 millones de parámetros. Lo publica el usuario johndpope como port independiente del artículo "Decoding Without a Decoder: Direct Pixel Prediction from Diffusion Transformers" (arXiv 2611.22287), y no está afiliado a los autores del paper ni a MiniMax.

El objetivo es acelerar la decodificación de vídeo eliminando el VAE: en una RTX 5090, un clip de 39 fotogramas a 768×512 pasa de 1,8 s de decodificación con VAE a 0,26 s con DWD, con un LPIPS de 0,10-0,11 frente a la decodificación VAE del mismo latente. De extremo a extremo, el pipeline DiR + DWD tarda unos 4,2 s por clip frente a 5,5 s con VAE, de modo que el DiT pasa a consumir más del 90 % del tiempo.

Es relevante ahora porque demuestra que la decodificación latente-a-píxeles puede resolverse sin VAE en un modelo de difusión de vídeo real, con pérdida de calidad acotada y medible. Sus pesos están atados a un generador concreto y a un número de iteraciones concreto, y su licencia impone restricciones territoriales severas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de difusión (MiniMax H3) + LoRA sobre últimos 8 bloques + cabeza lineal + refinador U-Net de 8,2 M de parámetros |
| Parametros totales | No disponible (el refinador declara 8,2 M; LoRA de rango 64 y cabeza lineal sin recuento publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (genera clips de 39 fotogramas) |
| Tipos de cuantizacion | No disponible (pesos en fp16 y fp32; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de vídeo, sin interfaz de texto multilingüe documentada) |
| Licencia | minimax-h3-community-license (uso y redistribución solo fuera de la UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | `.pt` (PyTorch, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El sistema no es un modelo generativo autónomo, sino un decodificador alternativo para el generador `johndpope/dir-diffusion-h3`. Consta de tres piezas: `dwd_lora.pt`, una LoRA de rango 64 sobre las proyecciones qkv, out, fc1 y fc2 de los últimos 8 bloques del DiT (claves de musubi-tuner); `dwd_head.pt`, una cabeza lineal por clase de fotograma latente (5 clases, 5472 → 28800) con normalización de entrada y mezcla de halo, almacenada en fp16; y `dwd_refiner.pt`, un U-Net de 8,2 M de parámetros que lee los píxeles de la cabeza más el latente y los fotogramas latentes vecinos. La LoRA se ejecuta solo en la segunda pasada (`--mode two_pass`), de modo que no altera la salida propia del generador.

El entrenamiento se hizo en una única RTX 5090. Primero se recogieron unas 3.000 rollouts de DiR a 512×768 y 39 fotogramas (1.508 escenas isométricas y 1.508 retratos, con 8 de cada retenidos), guardando los tokens de la iteración final y la decodificación VAE. Sobre tokens congelados se ajustó una cabeza ridge (LPIPS 0,466), después la LoRA con pérdida de píxel más LPIPS solo en la iteración final y se reajustó la cabeza (0,267), y por último el refinador sobre la salida de la cabeza más el latente (v0.1: 0,114 a 512×768). La v0.2 del refinador se calentó desde la v0.1 y se entrenó 10 h con 4.843 pares de 13 tamaños más 618 rollouts de dos pistas, donde el objetivo es el compuesto VAE y la pérdida cuenta solo la región a resolución completa.

## Capacidades

- Decodificación de latentes a píxeles sin VAE para el generador DiR sobre MiniMax H3, tras su cuarta iteración.
- Cobertura de 13 resoluciones entre 384×256 y 1344×768 con un único refinador v0.2.
- Decodificación de la región a resolución completa del muestreador de dos pistas (MPEG-Diffusion), de modo que toda esa ruta funciona sin VAE.
- Aceleración de la decodificación: 0,26 s frente a 1,8 s del VAE en un clip de 39 fotogramas a 768×512 en RTX 5090.
- Integración con el pipeline DiR completo: 4,2 s por clip de extremo a extremo frente a 5,5 s con VAE.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un módulo de decodificación de vídeo.

## Casos de uso

- Aceleración de pipelines de generación de vídeo en producción: sustituir el VAE por DWD reduce la decodificación de 1,8 s a 0,26 s por clip a 768×512, lo que permite aumentar el throughput de un servicio de generación cuando el DiT ya domina el tiempo de cómputo.
- Investigación sobre decodificación sin VAE: sirve como implementación de referencia del paper arXiv 2611.22287 sobre un DiT real, con métricas LPIPS reproducibles por resolución y scripts de benchmark (`scripts/bench_accel.sh speed`).
- Evaluación de la pérdida de calidad asumible: equipos que quieran medir cuánto degrada un decodificador directo frente a un VAE pueden usar los pares latente/decodificación VAE ya recogidos y las tablas LPIPS publicadas.
- Prototipado de generadores de vídeo con muestreador de dos pistas: la v0.2 decodifica la región a resolución completa del sampler MPEG-Diffusion, útil para validar esa ruta completa sin VAE.
- Reducción de memoria y dependencias en inferencia: al eliminar el VAE se retira un componente del grafo de despliegue, lo que simplifica la cadena de dependencias en entornos de investigación con una sola GPU de 32 GB.
- Estudio de adaptación de decodificadores a múltiples resoluciones: el refinador v0.2 entrenado en 13 tamaños permite analizar cómo escala la fidelidad (LPIPS 0,110-0,126 en 12 tamaños, 0,136 a 384×256) según la resolución.
- Reproducción de experimentos académicos: el repositorio documenta cada paso y cada número en `docs/DWD.md`, lo que facilita replicar el entrenamiento en una única RTX 5090.

## Benchmarks y rendimiento

Tiempos de decodificación y fidelidad frente al VAE (39 fotogramas, 768×512, RTX 5090):

| Metodo | Tiempo de decodificacion | LPIPS frente al VAE |
|---|---|---|
| VAE | 1,8 s | 0 (objetivo) |
| DWD (LoRA + cabeza + refinador) | 0,26 s | 0,10-0,11 (clips retenidos) |

LPIPS en retenidos frente al VAE, por version del refinador:

| Resolucion | v0.1 | v0.2 |
|---|---|---|
| Media en 13 tamaños (384×256 a 1344×768) | 0,130 | 0,118 |
| 384×256 | 0,150 | 0,136 |
| 768×512 | 0,123 | 0,112 |
| 1344×768 | 0,133 | 0,120 |
| Region de dos pistas, 768×512 | 0,065 | 0,041 |
| Region de dos pistas, 1024×576 | 0,093 | 0,062 |
| Region de dos pistas, 1344×768 | 0,111 | 0,068 |

Progresion del entrenamiento (LPIPS): cabeza ridge 0,466; tras LoRA y reajuste de cabeza 0,267; refinador v0.1 0,114 a 512×768. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM: se requiere una tarjeta de 32 GB sin block swap, porque la cola LoRA reejecuta los últimos 8 bloques con todos ellos en la tarjeta.
- GPU recomendadas: RTX 5090 (validada, 32 GB); cualquier GPU con al menos 32 GB de VRAM.
- GPU de consumo: cabe en una RTX 5090; no cabe en tarjetas de 24 GB o menos sin block swap, que el autor desaconseja.
- Despliegue: código en la rama `feat/accel` del repositorio `scrya-com/dir-diffusion`, con `lot/accel_h3.py` y `scripts/bench_accel.sh`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,26 s de decodificación por clip de 39 fotogramas a 768×512; 4,2 s de extremo a extremo frente a 5,5 s con VAE.
- Almacenamiento: el repositorio ocupa 1,8 GB; requiere además el checkpoint H3, el VAE y las cachés de prompts según `DIR_CHEATSHEET.md`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resoluciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWD para DiR sobre MiniMax H3 (este) | Decodificador sin VAE | Refinador 8,2 M + LoRA r64 + cabeza lineal | 13 tamaños, 384×256 a 1344×768 | minimax-h3-community-license, con restriccion territorial | Hugging Face, 54 descargas |
| VAE de MiniMax H3 | Decodificador latente | No disponible | No disponible | minimax-h3-community-license | Incluido con el generador |
| DWD v0.1 | Decodificador sin VAE | Refinador de v0.1 | Un solo tamaño (512×768) | minimax-h3-community-license | Historial de commits del mismo repositorio |

No se dispone de datos publicados de otros decodificadores sin VAE comparables sobre H3 en la información proporcionada.

## Limitaciones y advertencias

- Pesos atados a un generador y a una iteración concretos: solo decodifican los tokens de `johndpope/dir-diffusion-h3` tras su cuarta iteración; con H3 base, Turbo, otro checkpoint DiR u otro número de iteraciones la salida es ruido.
- Licencia con restricción territorial: derivado de MiniMax H3 bajo la MiniMax H3 Community License; el uso y la redistribución solo se permiten fuera de la Unión Europea, el Reino Unido, Corea del Sur y los Estados Unidos. Esto excluye su uso comercial en España.
- Su objetivo es el VAE, por lo que en el mejor caso lo iguala; no puede superarlo.
- Rendimiento más débil en movimiento rápido (manos), donde la salida es más blanda que la del VAE.
- El conjunto de dos pistas está retenido durante el entrenamiento, pero también guio la elección del checkpoint, lo que puede introducir un sesgo optimista en esas métricas.
- Riesgo de artefactos y alucinación visual: al predecir píxeles directamente desde tokens, no hay garantía de coherencia temporal fuera de la distribución de entrenamiento (escenas isométricas y retratos).
- Requiere 32 GB de VRAM sin block swap, lo que limita el despliegue a GPUs de gama alta.
- El código de extremo a extremo está en la rama `feat/accel` hasta que se fusione, por lo que la API puede cambiar.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso en esos términos es un error de categoría.
- No es la publicación de los autores del paper ni está afiliado a ellos ni a MiniMax.

## Enlaces

- Hugging Face: https://huggingface.co/johndpope/dir-diffusion-h3-dwd
- Modelo base: https://huggingface.co/johndpope/dir-diffusion-h3
- Paper: https://arxiv.org/abs/2611.22287
- Repositorio de código: https://github.com/scrya-com/dir-diffusion
- Documentación DWD: https://github.com/scrya-com/dir-diffusion/blob/main/docs/DWD.md
- Resultados (issue #6): https://github.com/scrya-com/dir-diffusion/issues/6
- Ruta de dos pistas (issue #7): https://github.com/scrya-com/dir-diffusion/issues/7
- Explicador: https://scrya.com/dwd_diffusion
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
