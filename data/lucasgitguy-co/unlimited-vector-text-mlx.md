# Lucasgitguy-co/Unlimited-Vector-Text-MLX

## Resumen

Unlimited-Vector-Text-MLX (LvW-SVG) es un adaptador decodificador de SVG restringido, desarrollado por Lucasgitguy-co, que se monta sobre el checkpoint base Unlimited-Vector para generar borradores editables de iconos y logotipos geometricos a partir de prompts cortos en ingles. No es un modelo de lenguaje generativo al uso: es un adaptador LoRA de rango 32 sobre la cabeza de lenguaje de un decodificador MLX de 8 bits, que predice un identificador de grupo SVG y deja que un renderizador deterministico expanda ese identificador en geometria editable a partir de un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas.

El interes practico reside en su enfoque fuertemente restringido: en lugar de pedirle al modelo que emita SVG libre token a token (lo que produce vectores invalidos o inseguros), el pipeline limita la salida a un espacio cerrado de grupos legales, con reglas explicitas de composicion para insignias, colores y logotipos entrecomillados. Se distribuye en formato MLX para Apple Silicon, requiere el checkpoint base y se libera bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre cabeza de lenguaje de decodificador MLX 8-bit; renderizado SVG deterministico posterior |
| Parametros totales | No disponible (adaptador LoRA rango 32; el checkpoint base no reporta cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decodificador MLX de 8 bits; pesos del adaptador en safetensors sin perdida |
| Idiomas soportados | Ingles (prompts cortos); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (head-mlx.safetensors); requiere checkpoint base Unlimited-Vector |

## Arquitectura y entrenamiento

El adaptador actualiza las filas de tokens numericos legales de la cabeza de lenguaje del decodificador mediante una LoRA de rango 32. La prediccion final no es texto libre: el decodificador emite un ID de grupo SVG que el renderizador traduce a geometria editable usando un vocabulario cerrado de 253 sujetos de icono y cuatro marcas geometricas. Las palabras exactas de sujeto reciben un refuerzo de puntuacion, y las insignias, colores y logotipos entrecomillados se resuelven con reglas de composicion explicitas.

El entrenamiento se realizo sobre 996 pares con tres o cuatro descripciones por sujeto, usando Qwen3.5-2B como profesor principal de subtitulos junto con reemplazos curados. Los datos proceden de arte normalizado a 24 unidades de Lucide (ISC), Tabler, Heroicons, Phosphor e Iconoir (MIT), mas marcas sinteticas; la lista de permitidos excluye logotipos de marca. La epoca 10 se selecciono sobre 20 prompts de validacion midiendo la media de IoU de primer plano y SSIM RGB a 256 px.

## Capacidades

- Generacion de borradores SVG editables de iconos y logotipos geometricos a partir de prompts cortos en ingles.
- Seleccion directa de diseno de logotipo mediante nombres de forma (orbit, rings, peaks, tiles).
- Composicion de insignias, colores y logotipos con texto entrecomillado mediante reglas explicitas.
- Vocabulario cerrado de 253 sujetos de icono y cuatro marcas geometricas.
- Salida limitada a grupos SVG legales, lo que evita vectores incompletos, inseguros o en blanco.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es un adaptador de decodificacion SVG, no un LLM generalista.

## Casos de uso

- Generacion rapida de borradores de iconos para interfaces: el modelo produce un SVG editable a partir de un prompt como "red and teal lamp", util para prototipar sets de iconos antes de refinarlos en una herramienta vectorial.
- Creacion de logotipos geometricos preliminares: los nombres de forma (orbit, rings, peaks, tiles) seleccionan directamente un diseno base que puede personalizarse despues.
- Wordmarks con texto entrecomillado: se pueden generar marcas con texto incrustado, como 'teal orbit logo "Nuviro"', usando las reglas de composicion del pipeline.
- Automatizacion de assets en pipelines de diseno: al ser la salida SVG legal y pasar multipass SVGO con SSIM minimo de 0.9954, los borradores pueden integrarse en flujos de CI de generacion de assets.
- Bocetos centrados con fondo oscuro: con la opcion --sketch y Cairo instalado se generan bocetos centrados sobre una imagen de referencia.
- Vectorizacion raster con recoloreado opcional: la ruta original de vectorizador raster (en entorno Python 3.11 con CUDA) permite convertir imagenes de entrada en SVG con recoloreado.
- Prototipado en Apple Silicon: el formato MLX permite ejecutar el pipeline localmente en portatiles y equipos con chip Apple sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre 300 prompts retenidos (256 nombres compuestos y 44 de una sola palabra), con nombres completos de icono y mascaras de primer plano excluidos del entrenamiento. CLIP ViT-B/32 sobre fondo blanco; los vectores incompletos, inseguros o en blanco puntuan cero.

| Sistema | SVGs seguros visibles | CLIP cosine (todos los prompts) |
|---|---:|---:|
| LvW-SVG | 300 | 0.2850 |
| Misma gramatica sin LoRA | 300 | 0.2820 |
| Qwen3.5-2B BF16 zero-shot | 257 | 0.2314 |
| Unlimited-Vector con vision desactivada, SVG crudo | 0 | 0.0000 |

Solo sobre salidas validas, Qwen puntuo 0.2701. La LoRA cambio 107 de las 300 salidas frente a la misma gramatica sin adaptacion. Las 300 salidas sobrevivieron a multipass SVGO con SSIM minimo de 0.9954 y mediana de 2 trazados. El IoU medio de primer plano de referencia en la tarea de texto fue 0.2669. En confirmacion de imagen, los 32 candidatos del decodificador original reproducidos con un codificador y selector CPU frescos coincidieron con los SVG archivados de Unlimited-Vector, con IoU de primer plano 0.96919 y SSIM RGB 0.98119. La regeneracion CUDA completa y las ediciones arbitrarias de bocetos quedan sin verificar.

## Requisitos de hardware

- Entorno principal: Apple Silicon (MLX), con Python 3.12 y el CLI de Hugging Face.
- Requiere descargar el checkpoint base Unlimited-Vector ademas del adaptador (revision 1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1).
- VRAM estimada: no disponible; al ser un adaptador sobre un decodificador MLX de 8 bits, la huella es reducida, pero no se publica cifra concreta.
- Ruta de vectorizacion raster: requiere Python 3.11 y entorno CUDA; ejecuta codigo personalizado del checkpoint original.
- Opcion de boceto con Cairo: en Apple Silicon con Homebrew, definir DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/lib.
- Despliegue: script predict.py incluido en el repo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida segura | CLIP cosine | Licencia |
|---|---|---:|---:|---|
| LvW-SVG (este) | Adaptador LoRA sobre decodificador restringido | 300/300 | 0.2850 | MIT |
| Misma gramatica sin LoRA | Decodificador restringido sin adaptacion | 300/300 | 0.2820 | MIT |
| Qwen3.5-2B BF16 zero-shot | LLM generalista generando SVG | 257/300 | 0.2314 | No disponible |
| Unlimited-Vector (vision desactivada, SVG crudo) | Checkpoint base sin restricciones | 0/300 | 0.0000 | No disponible |

La comparativa relevante es interna al propio pipeline: el adaptador mejora ligeramente al decodificador restringido sin LoRA y supera claramente al LLM generalista zero-shot en tasa de salidas seguras, a costa de un espacio de salida mucho mas acotado.

## Limitaciones y advertencias

- Los conceptos desconocidos pueden producir simbolos no relacionados: el ejemplo documentado es que "feather" (retenido) se convirtio en un circulo.
- El vocabulario esta limitado a 253 sujetos de icono y cuatro marcas geometricas; no hay generacion libre fuera de ese espacio.
- Solo se soportan prompts cortos en ingles; no se declaran otros idiomas.
- Las puntuaciones de evaluacion aplican al pipeline restringido completo (vocabulario y reglas de prompt incluidos), no al modelo aislado.
- Los datos de preentrenamiento del modelo base son desconocidos.
- La regeneracion CUDA completa y las ediciones arbitrarias de bocetos no estan verificadas.
- La ruta raster ejecuta codigo personalizado del checkpoint original: usar una copia fiable y fijada.
- Retener los avisos de las licencias upstream (Lucide ISC; Tabler, Heroicons, Phosphor e Iconoir MIT) al compartir arte derivado.
- Revisar visualmente los borradores antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Checkpoint base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Version texto principal: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Version ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Codigo fuente original: https://github.com/Gitguy268/unlimited-vector
- Guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
