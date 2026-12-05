# DexagonAI/indepth-10M

## Resumen

InDepth (indepth-10M) es un modelo de difusion texto-a-imagen de un tamano extremadamente reducido, desarrollado por DexagonAI, especializado en la generacion de sprites pixel-art de 16x16 con fondo transparente (RGBA). Con solo 10.040.336 parametros totales, el modelo demuestra hasta que punto se puede comprimir una arquitectura de difusion moderna sin perder capacidad funcional para una tarea muy acotada. Emplea una arquitectura DiT (Diffusion Transformer) con rectified flow y un codificador de texto entrenado desde cero, sin depender de torres CLIP congeladas como hacen otros modelos comparables.

La relevancia del modelo es fundamentalmente demostrativa y educativa: el propio autor indica que no es apto para flujos de trabajo profesionales y que su proposito es mostrar el limite inferior practico de un generador de imagenes. Aun asi, su capacidad de ejecutarse completamente offline en un navegador (motor en JavaScript puro, archivo unico de 20,5 MB) lo convierte en un caso de estudio interesante para despliegue en el borde (edge computing) y para la ensenanza de arquitecturas de difusion.

El modelo se entreno sobre 3.114.709 pares imagen-caption derivados del dataset Angais/pixel-art-atlas-1.4m mas prompts sinteticos composicionales, en una sola GPU NVIDIA RTX PRO 6000 (Blackwell) durante aproximadamente 1,6 horas. La version publicada corresponde a la cuarta iteracion (v4) del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), patch 2x2, width 256, 8 bloques, 4 cabezas, adaLN-Zero, posiciones 2D sincos |
| Parametros totales | 10.040.336 (8.052.112 DiT + 1.463.936 codificador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (captions cortas; vocabulario de 8.192 palabras) |
| Tipos de cuantizacion | int8 por fila (percentil 90) + residuos fp32 dispersos para valores atipicos |
| Idiomas soportados | No disponible (el codificador de texto se entrena desde cero sobre captions en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (pesos publicados); tambien disponible un archivo HTML autonomo de 20,5 MB |
| Resolucion de salida | 16x16 RGBA (fondo transparente) |
| Tamano en disco | 9,7 MB (pesos cuantizados int8 + residuos); ~48 MB en memoria como float32 |
| Codificador de texto | Vocabulario de 8.192 palabras + subpalabras por trigramas de caracteres con hash FNV-1a (4.096 buckets), transformer de 2 capas width 128, masked-mean pooling |
| Metodo de muestreo | Rectified flow (interpolacion lineal, objetivo de velocidad uniforme), muestreo Euler |

## Arquitectura y entrenamiento

InDepth es un Diffusion Transformer (DiT) con tokenizacion por parches de 2x2 que produce 64 tokens a partir de la imagen de 16x16, procesados por 8 bloques de atencion con 4 cabezas y modulacion adaLN-Zero. La condicion de texto se inyecta en la modulacion adaLN, y se aplica caption dropout del 10% durante el entrenamiento para habilitar classifier-free guidance (CFG) en inferencia. El codificador de texto es propio: un transformer de 2 capas con ancho 128 que combina un vocabulario de 8.192 palabras con subpalabras derivadas de trigramas de caracteres con hash FNV-1a en 4.096 buckets, seguido de masked-mean pooling. Esto evita depender de CLIP congelado, a diferencia de los modelos comparables.

El entrenamiento empleo 3.114.709 pares imagen-caption: 1.409.404 sprites generados para cada fila de caption del dataset pixel-art-atlas-1.4m, 300.000 prompts composicionales sinteticos (combinaciones de sujeto + color + accesorio construidas por gramatica, por ejemplo "frog holding golden sword") con sus imagenes correspondientes, y 1.405.305 imagenes originales del dataset con sus captions. La receta fue de 150.000 pasos con batch 256, AdamW (lr 2e-4, 2k warmup, decaimiento coseno), autocast bf16, EMA 0.9999, grad clip 1.0, caption dropout 10% y semilla fija. Todo el entrenamiento y evaluacion se completo en aproximadamente 1,6 horas en una unica NVIDIA RTX PRO 6000 (Blackwell), a ~6.800 muestras/s. El flujo de generacion es rectified flow con interpolacion lineal y objetivo de velocidad uniforme, muestreado con Euler.

## Capacidades

- Generacion de sprites pixel-art de 16x16 con canal alfa y fondo transparente a partir de captions cortas en ingles.
- Composicion de atributos: sujeto, color y accesorio (por ejemplo "cat wearing green crown", "ghost cat with glowing eyes", "frog holding golden sword").
- Generacion completamente offline en navegador mediante un motor en JavaScript puro sin dependencias ni red.
- Inferencia en CPU en aproximadamente 10 segundos por sprite.
- Soporte de classifier-free guidance (CFG) configurable en inferencia (valor recomendado 1,5).
- Muestreo configurable por numero de pasos (4-16 pasos en los ejemplos).
- No soporta tool calling, function calling, agentes, vision de entrada, audio ni razonamiento multi-paso: es exclusivamente un generador texto-a-imagen.
- Capacidades multilingues: no disponibles; el codificador se entrena sobre captions en ingles.

## Casos de uso

- Prototipado rapido de assets para videojuegos: generar sprites de 16x16 con fondo transparente para iterar sobre ideas de personajes u objetos antes de encargar arte final, gracias a la salida RGBA directa y a la latencia de ~10 s en CPU.
- Herramientas creativas en navegador: integrar el motor JavaScript en un editor web o demo interactiva donde el usuario escriba una caption y obtenga un sprite sin instalar nada ni enviar datos a un servidor, aprovechando el archivo HTML autonomo de 20,5 MB.
- Educacion e investigacion sobre difusion: usar el modelo como caso de estudio de una arquitectura DiT completa y entrenable en 1,6 horas en una sola GPU, util para cursos y experimentos sobre rectified flow, adaLN y codificadores de texto desde cero.
- Generacion de placeholders en pipelines de desarrollo: producir sprites temporales para pruebas de motores de juego o prototipos de UI, donde la disponibilidad offline y el bajo coste computacional priman sobre la calidad artistica.
- Experimentacion con cuantizacion extrema: servir como banco de pruebas para tecnicas de cuantizacion int8 con residuos dispersos y para estudiar el impacto en la calidad de muestras a tan solo 10M de parametros.
- Demostraciones de IA en el borde (edge): desplegar generacion de imagenes en dispositivos sin GPU o en entornos air-gapped, donde un modelo de 9,7 MB en disco y ~48 MB en memoria es viable alli donde un modelo de difusion convencional no lo seria.
- Generacion de conjuntos de sprites para pruebas A/B: crear variaciones de un mismo sujeto con distintos colores o accesorios para evaluar preferencias en estudios de usuario.

## Benchmarks y rendimiento

Los datos de evaluacion publicados comparan la version v4 (3,11M pares) con la version anterior v2 (500K pares) sobre 2.000 prompts nuevos disjuntos y 1.000 prompts composicionales retenidos:

| Metrica | v2 (500K pares) | InDepth v4 (3,11M pares) |
|---|---|---|
| Flow loss — prompts nuevos | 0,17221 | 0,16428 |
| Flow loss — composicionales | 0,20677 | 0,16323 |
| NN-RMSE vs referencia — composicionales | 92,25 | 87,99 |
| Mask IoU vs referencia — composicionales | 0,7072 | 0,7584 |

La model card incluye ademas una comparacion cualitativa con tres modelos de pixel-art entrenados sobre el mismo dataset (tessera-small, UbaNova-16 y nyx-image-23m) sobre 15 prompts a 16 pasos, sin metricas numericas adicionales publicadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de generacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: ~48 MB en memoria como float32; los pesos en disco ocupan 9,7 MB (int8 con residuos fp32). Cabe en cualquier GPU consumer, integrada o incluso en CPU.
- GPU recomendadas: no requiere GPU; el autor reporta ~10 segundos por sprite en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en todas; tambien en navegador y en dispositivos de bajos recursos.
- Opciones de despliegue: PyTorch (script `run_indepth.py` y API programatica `load_indepth`, `generate`, `decode_to_rgba`), motor JavaScript autonomo en navegador (`InDepth.html`, 20,5 MB, sin dependencias ni red). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~10 s por sprite en CPU; el entrenamiento reporto ~6.800 muestras/s en una RTX PRO 6000, pero no se publican cifras de throughput de inferencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros de generacion de imagen | Codificador de texto | Total | Contexto/resolucion | Licencia |
|---|---|---|---|---|---|
| InDepth (este modelo) | 8,05M | 1,46M entrenado desde cero | 10,04M | 16x16 RGBA | No disponible |
| tessera-small | 47,6M | ~63M CLIP ViT-B/32 congelado | ~111M | 16x16 (fondo opaco) | No disponible |
| UbaNova-16 | 42,4M (autorregresivo) | ~63M CLIP ViT-B/32 congelado | ~105M | 16x16 | No disponible |
| nyx-image-23m | 23,2M (difusion enmascarada discreta) | ~63M CLIP ViT-B/32 congelado | ~86M | 16x16, paleta de 513 colores | No disponible |

InDepth es el unico de los cuatro que funciona como motor JavaScript puro en navegador sin instalacion, y su presupuesto total es aproximadamente 8,6 veces menor que el del siguiente competidor mas pequeno (~86M). Su pila de generacion de imagen (8,05M) es 2,9 veces menor que el generador de nyx. Segun la model card, InDepth iguala la composicion de los rivales en la mayoria de prompts, iguala o supera el binding color-objeto y anade fondos transparentes donde tessera-small pinta rellenos opacos; tessera-small mantiene ventaja en sombreado sutil, nyx en riqueza de sombreado por su paleta de 513 colores y UbaNova-16 en definicion de bordes de objetos unicos.

## Limitaciones y advertencias

- El propio autor declara que el modelo "no es en absoluto apto para flujos de trabajo profesionales" y que solo demuestra el minimo tamano posible de un generador de imagenes.
- El binding color-accesorio es la habilidad mas debil segun la model card, pese a las mejoras de v4.
- Resolucion fija de 16x16: no escalable a otros tamanos ni a imagenes detalladas.
- Vocabulario de texto limitado (8.192 palabras + trigramas con hash) y entrenamiento sobre captions en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion visual y de composiciones incorrectas en prompts fuera de la distribucion de entrenamiento (sujeto + color + accesorio).
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset de pixel-art, puede reflejar los sesgos de dicho dataset.
- Sin soporte de tool calling, agentes ni multimodalidad de entrada; no es un modelo de proposito general.
- El repo ocupa 0,1 GB y tiene un volumen de descargas bajo (114) y solo 2 likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DexagonAI/indepth-10M
- Demo en vivo: https://try-indepth.pages.dev
- Archivo offline autonomo (InDepth.html): https://huggingface.co/DexagonAI/indepth-10M/blob/main/InDepth.html
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Modelo comparable tessera-small: https://huggingface.co/TheJagStudio/tessera-small
- Modelo comparable UbaNova-16: https://huggingface.co/ubanova/UbaNova-16
- Modelo comparable nyx-image-23m: https://huggingface.co/Bhoidy/nyx-image-23m
