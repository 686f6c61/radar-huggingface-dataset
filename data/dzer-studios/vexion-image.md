# DZER-Studios/Vexion-Image

## Resumen

Vexion-Image es un modelo experimental de generacion de imagenes texto-a-imagen (T2I) e imagen-a-imagen (I2I) de tipo autorregresivo, desarrollado por DZER-Studios. Su propuesta principal es ejecutar todo el pipeline (desde el cacheo de latentes hasta la inferencia) de forma 100 % local en una unica GPU de consumo con 16 GB de VRAM, sin dependencias de nube. Combina un autoencoder de compresion profunda (DC-AE) con un transformer causal tipo GPT y una cabeza de flow matching denominada FlowHead.

El modelo se publica como investigacion activa: la model card indica explicitamente que el codigo de entrenamiento y los checkpoints publicos se subiran al repositorio una vez validada la primera ejecucion de entrenamiento a escala completa (mas de 1.000 imagenes). Las dos configuraciones descritas (Vexion-Image-Tiny, ~55 M de parametros, y Vexion-Image-Medium, ~1024 de hidden_size) se entrenaron sobre un conjunto de prueba de solo 26 imagenes durante 10.000 pasos en una RTX 4060 Ti de 16 GB, por lo que se trata de una prueba de concepto de arquitectura mas que de un modelo listo para produccion.

La relevancia actual reside en su enfoque tecnico: sustituir los tokens discretos de VQGAN por latentes continuos de alta compresion (32x espacial) para reducir la longitud de secuencia a unas 2.040-2.090 unidades en 1080p, y usar 2D-RoPE para codificar coordenadas espaciales explicitas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo causal (decoder-only) con 2D-RoPE, DC-AE (compresion 32x) y FlowHead de 4 capas con flow matching |
| Parametros totales | ~55 M (variante Tiny, hidden_size 512); variante Medium con hidden_size 1024 y 20 capas (numero exacto de parametros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_position_embeddings); ~2.050-2.090 tokens por muestra en 1080p |
| Tipos de cuantizacion | BF16 (unico formato indicado en los tags); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch con custom_code (architectures: VexionImageModel, model_type: vexion_image); safetensors no confirmado |

Configuracion Tiny (hidden_size 512): 8 capas, 8 cabezas de atencion, intermediate_size 2048, vocab_size 32000, latent_dim 32, flow_mlp_dim 1024, flow_depth 4, input_noise_std 0.15, dcae_scaling_factor 0.41407, dcae_model_id mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers.

Configuracion Medium (hidden_size 1024): 20 capas, 16 cabezas de atencion, intermediate_size 4096, resto de hiperparametros identicos a la variante Tiny.

## Arquitectura y entrenamiento

Vexion-Image integra cuatro componentes. Primero, un DC-AE (Deep Compression Autoencoder, modelo mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers) que comprime la imagen 32x en el plano espacial hacia latentes continuos: un fotograma de 1920x1088 queda reducido a 2.040 vectores latentes, aproximadamente 2.050-2.090 tokens contando el prompt de texto. Segundo, un transformer causal decoder-only con soporte de KV-cache y 2D-RoPE, que codifica coordenadas (X, Y) explicitas para cada parche latente. Tercero, una FlowHead de 4 capas con flow matching que predice directamente vectores latentes continuos en lugar de aplicar un softmax sobre un vocabulario discreto, lo que elimina artefactos de cuantizacion. Cuarto, optimizaciones de VRAM: latentes DC-AE precacheados (el encoder se descarga durante el entrenamiento) y gradient checkpointing.

En cuanto a datos, el entrenamiento se estandarizo alrededor de 1080p con pares imagen-caption en .txt. La estrategia de prompts es deliberadamente anti-plantilla: se mezclan descripciones humanas manuales para escenas simples con descripciones conversacionales asistidas por IA para fotogramas complejos, bajo la hipotesis de que entrenar solo con captions sinteticos hiperestructurados degrada el rendimiento ante prompts humanos casuales. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El experimento de escalado de capacidad comparo hidden_size 512 frente a 1024 sobre el mismo conjunto de 26 imagenes durante 10.000 pasos (3.000 iniciales mas 7.000 de continuacion) en una RTX 4060 Ti de 16 GB: menos de 1,0 hora para la variante Tiny y aproximadamente 1,3 horas para la Medium.

## Capacidades

- Generacion texto-a-imagen (T2I) autorregresiva sobre latentes continuos.
- Edicion imagen-a-imagen (I2I) dentro del mismo archivo de modelo y formato de contexto unificado.
- Generacion a resolucion 1080p con longitudes de secuencia reducidas gracias a la compresion 32x del DC-AE.
- Soporte de KV-cache para decodificacion autoregresiva.
- Codificacion espacial explicita mediante 2D-RoPE.
- Prediccion de latentes continuos con flow matching (FlowHead), sin softmax de vocabulario discreto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision de entrada ni capacidades de audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de investigacion en generacion de imagenes autorregresiva: util para experimentar con latentes continuos frente a tokens VQGAN en una sola GPU de consumo, ya que la arquitectura completa cabe en 16 GB de VRAM.
- Entrenamiento y ajuste fino local: con ~55 M de parametros en la variante Tiny y menos de 1 hora para 10.000 pasos en una RTX 4060 Ti, sirve para iterar rapidamente sobre configuraciones de arquitectura y estrategias de prompting.
- Edicion de imagenes (I2I) en flujos offline: el formato de contexto unificado permite reutilizar el mismo modelo para variaciones de una imagen existente sin depender de servicios en la nube.
- Generacion de imagenes a 1080p en entornos con restricciones de privacidad: al ejecutarse 100 % local, el pipeline evita enviar prompts o imagenes a terceros, lo que encaja en escenarios con datos sensibles.
- Evaluacion comparativa de tecnicas de escalado de capacidad: las dos configuraciones publicadas (hidden_size 512 y 1024) permiten reproducir el estudio de fidelidad de textura frente a ancho del modelo.
- Educacion y formacion en arquitecturas generativas: la combinacion DC-AE + transformer causal + FlowHead es un caso didactico compacto para explicar flow matching y compresion latente en un solo repositorio.
- Base para modelos de mayor escala: la model card menciona una futura variante Vexion-Image-XL, por lo que el codigo puede servir como punto de partida para experimentos de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, MMLU u otros) en la informacion disponible. La model card solo incluye un estudio cualitativo de escalado de capacidad:

| Variante | hidden_size | Capas / cabezas | Parametros aprox. | Tiempo de entrenamiento (10k pasos) |
|---|---|---|---|---|
| Vexion-Image-Tiny | 512 | 8 / 8 | ~55 M | < 1,0 hora |
| Vexion-Image-Medium | 1024 | 20 / 16 | No disponible | ~1,3 horas |

Ambas variantes se entrenaron sobre el mismo conjunto de 26 imagenes durante 10.000 pasos en una RTX 4060 Ti de 16 GB. La observacion cualitativa del autor es que escalar hidden_size de 512 a 1024 produce una mejora notable en fidelidad de textura (poros de piel, pelo fino, reflejos de lente, grano de plastico mate y reconstruccion del logotipo GoPro). No hay metricas numericas asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el objetivo declarado es mantenerse por debajo de 16 GB en resolucion 1080p, gracias a la compresion 32x del DC-AE y a secuencias de ~2.050-2.090 tokens. No se publica una cifra exacta de VRAM en inferencia.
- GPU de referencia del desarrollo: NVIDIA RTX 4060 Ti de 16 GB (entrenamiento e inferencia local).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB de VRAM o mas; no se documenta comportamiento en tarjetas de 8 GB o 12 GB.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo usa custom_code de PyTorch y requiere cargar el DC-AE (mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers) como dependencia externa.
- Latencia y throughput: no disponibles. Solo se conocen tiempos de entrenamiento (menos de 1,0 hora y ~1,3 horas para 10.000 pasos en las variantes Tiny y Medium respectivamente sobre una RTX 4060 Ti de 16 GB).
- Precaucion de despliegue: el tag custom_code implica que la carga requiere confiar en codigo remoto del repositorio (trust_remote_code en transformers).

## Comparativa con modelos similares

No se dispone de datos de rendimiento cuantitativos de Vexion-Image, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos de referencia se incluyen por categoria (generacion de imagenes autorregresiva o de alta eficiencia en GPU de consumo).

| Modelo | Parametros | Contexto / tokens por imagen | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vexion-Image (Tiny) | ~55 M | 4096 (max_position_embeddings); ~2.050-2.090 tokens en 1080p | Apache 2.0 | Repositorio HF con checkpoints pendientes de subida segun la model card |
| Vexion-Image (Medium) | No disponible (hidden_size 1024, 20 capas) | 4096; ~2.050-2.090 tokens en 1080p | Apache 2.0 | Igual que la variante Tiny |
| Modelos de difusion tipo SDXL | No disponible en la informacion proporcionada | No aplica (no autorregresivo) | No disponible | No disponible |
| Modelos autorregresivos de imagen con VQGAN | No disponible en la informacion proporcionada | Mayor longitud de secuencia al usar tokens discretos | No disponible | No disponible |

No se han proporcionado datos comparativos de benchmarks ni de otros modelos concretos en la informacion disponible.

## Limitaciones y advertencias

- Estado experimental: la model card indica que el codigo de entrenamiento y los checkpoints publicos se subiran una vez validada la primera ejecucion de entrenamiento a escala completa (mas de 1.000 imagenes). Los resultados mostrados provienen de un conjunto de prueba de solo 26 imagenes.
- Riesgo de sobreajuste y generalizacion limitada: entrenar con 26 imagenes y 10.000 pasos no permite extraer conclusiones sobre calidad en dominios abiertos.
- Alucinacion y artefactos visuales: la propia model card documenta warping de caracteres en texto renderizado (por ejemplo, la linea "1080 60 W" del LCD) y una costura tenue de rejilla latente en el borde derecho de una de las muestras.
- Dependencia de codigo remoto: el tag custom_code obliga a ejecutar codigo del repositorio al cargar el modelo, lo que supone un riesgo de seguridad en entornos de produccion.
- Dependencia externa del DC-AE: el pipeline requiere descargar mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers, por lo que la ejecucion "100 % local" exige cachear antes ese componente.
- Idiomas: no se documenta soporte multilingue; los ejemplos de prompt estan en ingles y no hay informacion sobre rendimiento en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales, avisos de responsabilidad ni restricciones de uso del dataset de entrenamiento.
- Ausencia de benchmarks: no hay metricas objetivas (FID, CLIP, etc.) que permitan evaluar la calidad frente a alternativas.
- No se documentan mecanismos de seguridad, filtros de contenido ni moderacion de prompts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DZER-Studios/Vexion-Image
- Modelo DC-AE referenciado en la configuracion: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers
- Imagen de portada del repositorio: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/ay3zVtFmfFdRiL35ilXGh.jpeg
- Ejemplos visuales del estudio de escalado (enlaces de GitHub user-attachments incluidos en la model card): https://github.com/user-attachments/assets/abacf20b-3162-45f0-831b-56b5866f0530 , https://github.com/user-attachments/assets/781b3898-efde-4572-a01e-4e09cad6e794 , https://github.com/user-attachments/assets/5947c52a-6f73-4c49-a95d-0f5b1ad35136
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
