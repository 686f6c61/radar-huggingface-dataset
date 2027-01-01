# m3at/LFM2.5-350M-Tiny-Image-Exp

## Resumen

LFM2.5-350M-Tiny-Image-Exp es un experimento de generacion de imagenes texto-a-imagen a resolucion 256×256 construido sobre el backbone de texto LiquidAI/LFM2.5-350M. Lo publica el usuario m3at en Hugging Face como proyecto personal de fin de semana, sin vocacion de release de produccion ni de estudio comparativo riguroso, y lo etiqueta explicitamente como experimental.

El modelo reutiliza las capas de LFM2.5-350M como nucleo de atencion y convolucion para ejecutar tres pasadas de denoising sobre latentes FLUX.2 de 16×16, seguidas de un decodificador TAEF2 de 1,3 millones de parametros que produce la imagen RGB final. El resultado son 950 millones de parametros totales (320M de la ruta de texto y 630M repartidos en las tres pasadas de imagen) y un checkpoint de 1,8 GB en fp16.

Su relevancia radica en la latencia: 34,4 ms de extremo a extremo en el Neural Engine de un Apple M4 Pro (4D W8A8 para imagen, W8A16 para texto) y 11,1 ms en una AMD MI325X con `torch.compile` en bf16. Eso permite redibujar la imagen en cada pulsacion de tecla de un usuario, lo que lo convierte en una pieza interesante para interfaces interactivas en dispositivo, no para generacion de calidad fotografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone LFM2.5-350M (atención causal + convolucion 1D corta, convertida en convolucion depthwise 3×3 sobre rejilla latente) con tres redes de imagen podadas (12 + 11 + 11 capas) y decodificador TAEF2 de 1,3M |
| Parametros totales | 950M (320M ruta de texto + 630M en las tres pasadas de imagen) + 1,3M de decodificador |
| Parametros activos | No es MoE. Las tres pasadas no se ejecutan simultaneamente sino de forma secuencial (3 pasadas de denoising) |
| Longitud de contexto | 128 tokens de prompt en ingles |
| Tipos de cuantizacion | W8A8 4D para imagen y W8A16 para texto en el export a Core ML (SmoothQuant); fp16 en el checkpoint `ema.safetensors`; bf16 en la ruta PyTorch |
| Idiomas soportados | Ingles |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (`ema.safetensors` en fp16 + `decoder.safetensors`); export adicional Core ML (~1,0 GB) para Apple Neural Engine |

Otras propiedades relevantes: resolucion fija de 256×256 px sobre latentes FLUX.2 de 16×16×128 (1 token = 16×16 pixels); 3 pasadas de denoising con `t = 1.0 → 0.91 → 0.717 → 0.0` y sin CFG en tiempo de ejecucion; tamano del repo en Hugging Face de 1,9 GB.

## Arquitectura y entrenamiento

El flujo de inferencia separa la codificacion de texto de la generacion de imagen. El prompt se pasa una sola vez, de forma causal, por la ruta de texto de LFM2.5-350M para obtener las claves y valores de atencion. Despues, 256 tokens de imagen (correspondientes a la rejilla 16×16 latente de FLUX.2) se procesan de forma bidireccional sobre la secuencia `[texto, imagen]` en las capas de atencion, mientras que cada convolucion 1D causal del backbone se reescribe como convolucion depthwise 3×3 sobre la rejilla latente de 16×16.

Cada pasada de denoising dispone de su propia red de imagen podada: se conservan las 6 capas de atencion por pasada y se eliminan 14 capas convolucionales locales redundantes, de modo que el total pasa de 48 a 34 capas (12 + 11 + 11). El entrenamiento se realiza en el espacio latente de FLUX.2: se destila desde MOSS-Image-SFT con un LoRA de pocos pasos, seguido de un ajuste fino de preferencias multi-pasada extremo a extremo y de un decodificador TAEF2 de 1,3M de parametros afilado con PatchGAN.

En el export a Core ML, las pasadas se reescriben como convoluciones 1×1 en formato channel-first `[1, C, 1, S]` con cuantizacion SmoothQuant W8A8 y modulacion temporal plegada en constantes, con una calidad de 40,0 dB de PSNR mediana y 33,7 dB en el peor caso frente a PyTorch fp32.

## Capacidades

- Generacion de imagenes texto-a-imagen a 256×256 px a partir de prompts en ingles de hasta 128 tokens, sin CFG en tiempo de ejecucion.
- Tres pasadas de denoising con redes especializadas por pasada (t = 1.0 → 0.91 → 0.717 → 0.0).
- Latencia compatible con redibujado en vivo en cada pulsacion de tecla (34,4 ms en Apple Neural Engine).
- Export a Core ML para Apple Neural Engine con cuantizacion W8A8/W8A16 y `torch.compile` en bf16 para GPU AMD/MI325X.
- Inferencia en CUDA, MPS y CPU mediante CLI en PyTorch y, ademas, via web demo local con recarga en vivo.
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio, thinking mode ni generacion de texto.
- No es multilingue: solo ingles.

## Casos de uso

- Redibujado interactivo mientras el usuario escribe: con 34,4 ms extremo a extremo en el Neural Engine de un M4 Pro, el modelo puede regenerar la imagen en cada pulsacion de tecla; la demo incluida (`tiny_image_gen.demo`) muestra exactamente este escenario en local.
- Interfaces creativas en aplicaciones de escritorio para macOS: al exportarse a Core ML y ejecutarse en el Apple Neural Engine, ofrece generacion de miniaturas y vistas previas sin conexion y sin enviar prompts a la nube.
- Prototipado rapido de ideas visuales: una web demo local con recarga en vivo permite explorar variaciones de un prompt en segundos, mas rapido que un pipeline de difusion de pocos pasos en GPU de servidor.
- Investigacion sobre backbones hibridos: el checkpoint sirve como banco de pruebas para evaluar hasta donde un backbone LFM2.5 de 350M puede sostener un decoder de difusion destilado, con los tres recorridos (PyTorch, `torch.compile` en MI325X y Core ML) ya implementados.
- Generacion de marcadores de posicion o miniaturas de 256×256 en pipelines de batch: con 11,1 ms por imagen en MI325X en el bucket de 32 tokens, el coste por unidad es bajo para catalogos o placeholders.
- Educacion y demos en dispositivo: el modelo cabe en portatiles con Apple Silicon y corre sin red, lo que facilita talleres de introduccion a modelos de difusion y a la cuantizacion W8A8.
- Evaluacion de cuantizacion: el par de pesos fp16 y el export Core ML W8A8 permiten medir perdida de calidad (40,0 dB mediana / 33,7 dB peor caso) como caso de estudio practico de compresion de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, FID, CLIP score y similares) en la informacion disponible. Los unicos datos numericos aportados por el autor se refieren a latencia extremo a extremo e calidad de cuantizacion, que se reproducen a continuacion.

| Hardware | Backend | Precision | 32 tokens | 64 tokens | 128 tokens |
|---|---|---:|---:|---:|---:|
| Apple M4 Pro (portatil) | Apple Neural Engine (Core ML) | 4D W8A8 (imagen), W8A16 (texto) | 34,4 ms | 35,1 ms | 39,9 ms |
| AMD MI325X | PyTorch (`torch.compile`) | bf16 | 11,1 ms | — | — |
| AMD MI325X | PyTorch (eager) | bf16 | 17,2 ms | — | — |

Mediciones con batch size 1, de tokenizacion a imagen uint8. Calidad del export Core ML frente a PyTorch fp32: 40,0 dB de PSNR mediana y 33,7 dB en el peor caso.

## Requisitos de hardware

- Checkpoint en fp16 de 1,8 GB (`ema.safetensors` + `decoder.safetensors`); repo completo de 1,9 GB. El export a Apple Neural Engine ocupa aproximadamente 1,0 GB.
- Inferencia en CUDA, MPS y CPU en PyTorch; 11,1 ms por imagen en AMD MI325X con `torch.compile` en bf16 y 17,2 ms en modo eager.
- Apple Silicon con macOS 15 o superior para el export a Core ML; el export tarda unos 2 minutos y habilita el Neural Engine (34,4 ms con prompts de 32 tokens).
- No se dispone de datos de consumo de VRAM por precision; a partir del tamano del checkpoint, el peso en fp16 ocupa ~1,8 GB, sin contar activaciones.
- Cabe en GPU de consumo: al estar por debajo de 2 GB en fp16, cualquier GPU consumer con 4-6 GB (por ejemplo, RTX 3060 o superiores) y, en Apple Silicon, cualquier chip con Neural Engine y macOS 15+.
- Opciones de despliegue incluidas en el repo: CLI de PyTorch (`tiny_image_gen.sample`), exportador Core ML (`tiny_image_gen.export`) y demo web local (`tiny_image_gen.demo`). No hay integraciones declaradas para vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Python 3.11 o posterior, `uv sync` o `pip install -e .`.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto / prompt | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| LFM2.5-350M-Tiny-Image-Exp (este modelo) | 950M totales (+1,3M decoder) | 256×256, 3 pasadas | 128 tokens, ingles | 34,4 ms en Apple Neural Engine; 11,1 ms en MI325X | LFM Open License v1.0 (investigacion/experimental) | Hugging Face (repo propio con codigo) |
| LiquidAI/LFM2.5-350M | 350M | n/a (texto) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| MOSS-Image-SFT (OpenMOSS-Team) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente de destilacion) |
| TAEF2 (madebyollin) | 1,3M | no disponible | n/a | no disponible | no disponible | Hugging Face (solo decodificador) |

La comparativa estricta con otros modelos texto-a-imagen de tamano similar no puede completarse: no hay datos de benchmarks ni de licencia y rendimiento de las alternativas en la informacion disponible. Los modelos listados son componentes del propio pipeline: LFM2.5-350M es su backbone, MOSS-Image-SFT su fuente de destilacion y TAEF2 su decodificador latente.

## Limitaciones y advertencias

- Proyecto experimental: el autor indica explicitamente que se desarrollo en unas pocas horas como proyecto personal y que no es un release de produccion ni un estudio de benchmark riguroso.
- Resolucion fija de 256×256 px: una cara de menos de 16 px ocupa menos que un token latente, por lo que las escenas con multitudes y las caras lejanas se rompen.
- Sin texto legible: los carteles y las palabras entrecomilladas salen ilegibles.
- Conteos y escenas densas: pedir un numero exacto de objetos o encadenar muchas clausulas en un prompt hace que se pierdan o se fusionen detalles.
- Manos y poses complejas: sigue fallando en poses dificiles y planos cercanos.
- Idiomas: solo prompts en ingles, con un maximo de 128 tokens.
- Licencia LFM Open License v1.0 de tipo "other": el autor la etiqueta como de investigacion / experimental; conviene revisar `LICENSE` antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay MMLU, HumanEval, FID ni CLIP score; el unico respaldo numerico es la latencia y la PSNR del export a Core ML.
- Calidad del export cuantizado: la PSNR cae hasta 33,7 dB en el peor caso frente a PyTorch fp32, lo que puede intensificar los artefactos en los casos ya fragiles.
- Sin CFG en tiempo de ejecucion: no hay guia libre para ajustar adherencia al prompt tras el entrenamiento.
- Sin soporte de herramientas, agentes ni entrada de texto libre sinteticamente a alta resolucion; no es un modelo multimodal de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m3at/LFM2.5-350M-Tiny-Image-Exp
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Fuente de destilacion (MOSS-Image-SFT): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Decodificador TAEF2: https://huggingface.co/madebyollin/taef2
- Licencia en el repo: `LICENSE` (LFM Open License v1.0) dentro del repositorio de Hugging Face
