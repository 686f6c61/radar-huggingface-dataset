# AbrahamPJ/nightmare-moss-image

## Resumen

`AbrahamPJ/nightmare-moss-image` es un repositorio de cuantizaciones GGUF del transformer de difusion de `OpenMOSS-Team/MOSS-Image-SFT`, desarrollado por el usuario AbrahamPJ para su integracion en Nightmare Mobile, una aplicacion de generacion de imagenes en movil. Incluye tres variantes: Q4_0 para la NPU Hexagon de moviles Snapdragon, Q8_0 para la ruta Snapdragon 8 Gen 1 y una variante Q4_0 con un LoRA de 4 pasos ya fusionado. El objetivo es ejecutar generacion texto-a-imagen en telefonos, un escenario donde no cabe el modelo en BF16. Es relevante ahora porque demuestra un pipeline completo (cuantizacion + despliegue) sobre un modelo base Apache 2.0 reciente, con el transformer cuantizado empaquetado en GGUF y el resto de componentes (codificador de texto Qwen3.5-9B en GGUF y VAE de FLUX.2) disponibles por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de 42 bloques, segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q8_0 (GGUF); en Q8_0, 252 matrices en Q8_0 y el resto en F16 (rope.bands en F32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0 y Q8_0); LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer de difusion de `OpenMOSS-Team/MOSS-Image-SFT`. La variante Q8_0 se genero directamente desde los pesos BF16 del modelo base (commit `f972bd4b4b9e3852133cc5da954d87bc32cd8fb9`) con el script `make_q8.py`, manteniendo los 42 bloques de 252 matrices en Q8_0 y el resto en F16. La variante Q4_0 se obtuvo a partir de los GGUF Q8_0 de `realrebelai/MOSS-Image_GGUFs` con `sd-cli -M convert --type q4_0`, sin modificar nombres ni layout de tensores. La tercera variante (`4step-merged-q4_0`) fusiona el LoRA de 4 pasos `akhaliq/MOSS-Image-SFT-4-steps` (strength 1.0) sobre los pesos Q8_0 antes de cuantizar a Q4_0, permitiendo 4 pasos con CFG 1 sin LoRA en tiempo de ejecucion.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion del modelo base en la informacion proporcionada. En tiempo de ejecucion, Nightmare Mobile aplica sin fusionar el LoRA DMD de 8 pasos de `lodestones/MOSS-Image-SFT-8-steps-dmd` (8 pasos, CFG 1), argumentando que la perturbacion que introduce es menor que un paso de redondeo de Q4_0 y que fusionarlo la borraria. El pipeline completo requiere un codificador de texto Qwen3.5-9B en GGUF Q4_0 y el VAE de FLUX.2.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline texto-a-imagen con codificador Qwen3.5-9B y VAE FLUX.2).
- Generacion de imagenes en pocos pasos (4 u 8 pasos) mediante LoRAs especificos, con CFG 1.
- Inferencia en moviles con NPU Hexagon de Snapdragon mediante cuantizacion Q4_0.
- Ejecucion con stable-diffusion.cpp y con el runtime propio de Nightmare Mobile.
- No se han documentado capacidades adicionales (visión, audio, tool calling, agentes) en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en movil sin conexion: la variante Q4_0 esta pensada para la NPU Hexagon de Snapdragon, permitiendo generar imagenes localmente en el dispositivo usando el codificador Qwen3.5-9B Q4_0 y el VAE FLUX.2.
- Prototipado rapido de imagen a texto en local: la variante Q8_0 ofrece mayor fidelidad que Q4_0 para desarrollo en escritorio con stable-diffusion.cpp antes de portar a movil.
- Generacion en 4 pasos: la variante `4step-merged-q4_0` permite obtener resultados con 4 pasos y CFG 1 sin cargar un LoRA adicional, reduciendo el coste de inferencia en dispositivos con recursos limitados.
- Investigacion en cuantizacion de DiT: el repositorio documenta el proceso exacto (script, commit, sha256) para reproducir y comparar Q4_0 frente a Q8_0 y evaluar el impacto de la cuantizacion en calidad de imagen.
- Integracion en aplicaciones Android con Nightmare Mobile: usa directamente los archivos GGUF, el LoRA DMD de 8 pasos y la NPU Hexagon como backend de inferencia.
- Base para fine-tuning o fusion de LoRAs: al estar en GGUF, puede servir como referencia de pesos cuantizados para transformaciones posteriores con scripts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el proposito declarado es ejecutar en moviles Snapdragon, no en GPU de sobremesa.
- GPU recomendadas: no documentadas especificamente; el modelo esta orientado a la NPU Hexagon de Snapdragon (Q4_0) y a la ruta Snapdragon 8 Gen 1 (Q8_0), con ejecucion en escritorio posible via stable-diffusion.cpp.
- Cabe en GPU consumer: presumiblemente si, dado el diseno para moviles, pero no se indican modelos concretos.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`) y el runtime de Nightmare Mobile.
- Latencia y throughput: no disponibles; la model card menciona generacion en 4 y 8 pasos con CFG 1 pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Orientacion |
|---|---|---|---|---|
| AbrahamPJ/nightmare-moss-image | DiT de MOSS-Image SFT cuantizado | GGUF Q4_0 / Q8_0 | Apache 2.0 | Movil Snapdragon / Nightmare Mobile |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base (BF16) | safetensors | Apache 2.0 | GPU de escritorio |
| realrebelai/MOSS-Image_GGUFs | Cuantizaciones Q8_0 del mismo modelo | GGUF | Apache 2.0 | Uso general con stable-diffusion.cpp |

No se dispone de datos de rendimiento comparativo publicado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce una perdida de calidad frente a BF16 no cuantificada en la informacion disponible; debe evaluarse en cada caso de uso.
- La variante `4step-merged-q4_0` fusiona el LoRA antes de cuantizar; segun la model card, fusionar el LoRA DMD de 8 pasos sobre Q4_0 borraria su efecto, por lo que esa variante no es equivalente a la ruta con LoRA en tiempo de ejecucion.
- El repositorio no contiene el codificador de texto ni el VAE: requiere Qwen3.5-9B GGUF Q4_0, `tokenizer.json` de MOSS-Image-Base y el VAE de FLUX.2.
- Solo se soportan las rutas y backends descritos (stable-diffusion.cpp, Nightmare Mobile); no se documenta compatibilidad con otros runtimes.
- Los idiomas soportados no estan documentados.
- No se han publicado benchmarks ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, siempre que se conserve el aviso de licencia y atribuciones correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-moss-image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Cuantizaciones Q8_0 de referencia: https://huggingface.co/realrebelai/MOSS-Image_GGUFs
- LoRA de 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Codificador de texto: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Codigo de Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Script de conversion Q8: https://github.com/AbrahamPaulJ/nightmare-mobile/blob/moss-q8-choice/engines/moss/make_q8.py
