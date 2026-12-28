# bobrandomnumber/LiveVAE

## Resumen

LiveVAE H3 int8_convrot es un conjunto de pesos cuantizados en int8 del VAE de vídeo LiveVAE (variante H3), derivado a su vez del modelo base MiniMax-H3. Lo publica el usuario bobrandomnumber en Hugging Face como un reempaquetado orientado a ComfyUI, con el objetivo de acelerar la decodificación de vídeo en flujos de generación locales. No es un modelo de lenguaje: es un autoencoder variacional de vídeo (encoder y decoder en dos ficheros safetensors) que convierte entre píxeles de vídeo y latentes.

El interés de esta publicación es de rendimiento: según la model card, la decodificación cuantizada de 124 fotogramas a 1344x768 tarda 2,3 s en una RTX 5070 Ti, frente a unos 17 s del VAE nativo de H3, con 52,4 dB de PSNR respecto a los pesos BF16. El repo ocupa 2,1 GB y se distribuye bajo la MiniMax H3 Community License Agreement, con restricciones territoriales y de uso que afectan directamente a su empleo en la Unión Europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de vídeo con atención causal por ventana (causal-window-attention), en formato encoder/decoder separados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por canal con escalas fp32, grupo convrot 256 (formato `int8_tensorwise` de ComfyUI); los pesos BF16 originales se distribuyen aparte |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | MiniMax H3 Community License Agreement (no Apache-2.0); el código del nodo ComfyUI asociado sí es Apache-2.0 |
| Formato de pesos | safetensors (`livevae_h3_encoder_int8_convrot.safetensors`, 777 MB; `livevae_h3_decoder_int8_convrot.safetensors`, 1211 MB) |

## Arquitectura y entrenamiento

LiveVAE es un VAE de vídeo con atención causal por ventana, pensado para procesar secuencias de vídeo de forma eficiente en lugar de atender a toda la secuencia de una vez. Esta publicación no entrena nada: cuantiza a int8 los pesos BF16 de la carpeta `h3/` del repositorio MeiGen-AI/LiveVAE, usando cuantización int8 por canal con escalas en fp32 y grupos convrot de 256, que es el formato de checkpoint cuantizado `int8_tensorwise` que consume ComfyUI. LiveVAE H3 es a su vez un derivado de MiniMax-H3.

No se dispone de información sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicionales. La innovación destacable de esta variante es exclusivamente de despliegue: reduce el tiempo de decodificación de vídeo y el uso de VRAM respecto al VAE nativo de H3, manteniendo una fidelidad alta frente a los pesos BF16 (52,4 dB de PSNR) y una diferencia de ~38 dB de cross-PSNR frente al VAE nativo de H3, que el autor describe como prácticamente indistinguible.

## Capacidades

- Codificación y decodificación de vídeo: convierte fotogramas de píxeles a latentes y viceversa, con soporte de secuencias largas (el benchmark usa 124 fotogramas).
- Streaming de vídeo: la atención causal por ventana permite procesar vídeo de forma incremental.
- Integración directa con ComfyUI mediante el nodo Load LiveVAE (H3), compatible con los nodos estándar `VAEDecode` y `VAEEncode` y con los nodos de condicionamiento de H3.
- Cuantización int8 para reducir huella de memoria y latencia en GPUs de consumo.
- No es un modelo de texto: no tiene generación de lenguaje, razonamiento, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Decodificación de vídeo en ComfyUI: sustituir el VAE nativo de H3 por estos pesos para reducir el tiempo de decodificación de ~17 s a 2,3 s en una RTX 5070 Ti con 124 fotogramas a 1344x768, manteniendo calidad cercana al BF16.
- Generación de vídeo local en GPU de consumo: con 7,8 GB de VRAM pico en decodificación, cabe en tarjetas de gama alta de consumo como la RTX 5070 Ti, lo que permite flujos de texto-a-vídeo o imagen-a-vídeo sin GPU de datacenter.
- Iteración rápida en prototipos: al reducir la latencia de decodificación, acelera los bucles de prueba y error en pipelines de generación de vídeo.
- Procesamiento de vídeo por lotes en streaming: la atención causal por ventana facilita decodificar secuencias largas de forma incremental en lugar de cargar todo el vídeo en memoria.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el compromiso entre velocidad y fidelidad (52,4 dB frente a 61,3 dB del BF16 fusionado) antes de decidir qué pesos usar en producción.
- Despliegue en entornos con VRAM limitada: el encoder (777 MB) y el decoder (1211 MB) se pueden cargar por separado, lo que permite ajustar qué componente mantener residente.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (124 fotogramas a 1344x768, RTX 5070 Ti, decodificación en caliente):

| Decoder | Tiempo | VRAM pico | PSNR frente a BF16 |
|---|---|---|---|
| VAE nativo de H3 (int8) | ~17 s | 10346 MiB | no disponible |
| LiveVAE BF16 (fusionado) | 5,0 s | 6039 MiB | 61,3 dB |
| LiveVAE int8_convrot (fusionado) | 2,3 s | 7802 MiB | 52,4 dB |

Cross-PSNR entre LiveVAE y el VAE nativo de H3: ~38 dB, descrito por el autor como prácticamente indistinguible. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para decodificación: 7802 MiB pico con los pesos int8_convrot fusionados; 6039 MiB con los BF16 fusionados; 10346 MiB con el VAE nativo de H3 en int8.
- GPU recomendadas: RTX 5070 Ti es la referencia medida por el autor. Por huella de memoria, debería caber en GPUs de consumo con 12 GB o más de VRAM; no hay datos publicados para A100, H100 u otras tarjetas.
- Cabe en GPU de consumo: sí, según la medición en RTX 5070 Ti.
- Opciones de despliegue: nodo personalizado ComfyUI_LiveVAE en ComfyUI (integración nativa con `VAEDecode`/`VAEEncode`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE de vídeo.
- Latencia y throughput: 2,3 s por decodificación de 124 fotogramas a 1344x768 en RTX 5070 Ti con int8_convrot; 5,0 s con BF16 fusionado.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano en disco | Tiempo de decodificacion (124 frames, 1344x768, RTX 5070 Ti) | VRAM pico | Licencia |
|---|---|---|---|---|---|---|
| LiveVAE H3 int8_convrot (este repo) | VAE de video | int8 por canal, convrot 256 | 2,1 GB (encoder + decoder) | 2,3 s | 7802 MiB | MiniMax H3 Community License |
| LiveVAE H3 BF16 (MeiGen-AI/LiveVAE) | VAE de video | BF16 | no disponible | 5,0 s (fusionado) | 6039 MiB | MiniMax H3 Community License |
| VAE nativo de MiniMax-H3 (int8) | VAE de video | int8 | no disponible | ~17 s | 10346 MiB | MiniMax H3 Community License |

No se dispone de datos de otros VAEs de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricción territorial de la licencia: el territorio aplicable excluye la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América. El uso en España queda fuera del ámbito permitido por la licencia.
- Prohibición de entrenar otros modelos de IA con estos pesos o con sus salidas, según el Exhibit A (Acceptable Use Policy) del acuerdo.
- La licencia no es Apache-2.0; solo el código del nodo ComfyUI es Apache-2.0, lo que no cubre los pesos.
- Pérdida de fidelidad por cuantización: 52,4 dB de PSNR frente a los 61,3 dB del BF16 fusionado; para flujos que exijan máxima precisión conviene usar los pesos BF16.
- Los pesos BF16 originales no se alojan en este repo; hay que descargarlos de MeiGen-AI/LiveVAE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte contrastado.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de la decodificación de vídeo, porque el modelo no genera texto.
- No se han publicado requisitos de hardware fuera de la RTX 5070 Ti ni datos de rendimiento en otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bobrandomnumber/LiveVAE
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia oficial de MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos BF16 de LiveVAE (MeiGen-AI): https://huggingface.co/MeiGen-AI/LiveVAE
- Repositorio LiveVAE en GitHub: https://github.com/MeiGen-AI/LiveVAE
- Nodo ComfyUI_LiveVAE: https://github.com/BobRandomNumber/ComfyUI_LiveVAE
- Licencia de los pesos en el repo: https://huggingface.co/bobrandomnumber/LiveVAE/blob/main/vae/LICENSE
