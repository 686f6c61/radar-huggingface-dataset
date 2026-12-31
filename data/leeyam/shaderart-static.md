# leeyam/ShaderArt-static

## Resumen

ShaderArt-static es un adaptador LoRA sobre el modelo Qwen2.5-VL-7B-Instruct que genera codigo GLSL de fragment shaders (formato ShaderToy, funcion `mainImage`) capaces de reproducir visualmente una imagen de entrada. Lo desarrollan Leeyam Gabay y Michael Werman y forma parte del trabajo "ShaderArt: Image-Conditioned Shader Code Generation with Vision-Language Models" (arXiv:2612.47350). El problema que aborda es la grafica inversa basada en codigo: dada una imagen, producir un programa ejecutable que la sintetice en GPU en lugar de generar pixeles directamente.

El modelo es relevante porque combina un VLM de 7.000 millones de parametros con un adaptador pequeno (el repositorio pesa 0,3 GB frente a los ~15 GB del modelo base en bf16) y consigue superar a sistemas propietarios de gran escala en su tarea especifica: CLIP dist de 0,0158 frente a 0,0406 de GPT-5.5 y 0,0454 de Gemini 3.1 Pro sobre un subconjunto de 900 muestras del test de ShadeSet. La arquitectura es la del VLM base (transformer con vision encoder y LM Qwen2.5) con LoRA acoplado en ambos componentes, y la longitud de contexto no se explicita en la model card, aunque el modelo base Qwen2.5-VL-7B-Instruct soporta hasta 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen2.5-VL-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (LM) y 64 (vision encoder), sin conteo total publicado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos safetensors PEFT en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA sobre Qwen/Qwen2.5-VL-7B-Instruct) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-7B-Instruct, un VLM compuesto por un vision encoder y un transformer decoder para lenguaje. El entrenamiento tuvo dos fases. La primera es SFT sobre el subconjunto estatico de ShadeSet (81.000 pares shader-imagen): LoRA con r = 32 y α = 32 en las proyecciones del LLM (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y LoRA con r = 64 y α = 128 en el vision encoder (`qkv`, `proj`, `gate_proj`, `up_proj`, `down_proj` y el patch embedding), con AdamW, learning rate 1e-4, tamano de batch efectivo 4 y una epoca.

La segunda fase es un GRPO de seleccion de extremos (edge-selection) de 500 pasos, con G = 15, learning rate 1e-6 y β = 0,04. Cada shader muestreado se renderiza y se puntua con la similitud coseno de CLIP ViT-B/32 frente a la imagen objetivo; las recompensas son un softmax sobre el grupo con temperatura T = 0,005 y solo las 3 mejores y 3 peores generaciones mantienen ventaja no nula. En esta etapa el LoRA del vision encoder permanece congelado. El modelo espera una imagen de 512x512 (las imagenes de ShadeSet son de 256x256 y se reescalan bilinealmente) seguida de una instruccion fija almacenada en `prompt.txt`.

## Capacidades

- Generacion de codigo GLSL de fragment shaders en formato ShaderToy (`mainImage`) a partir de una imagen.
- Grafica inversa condicionada por imagen: reconstruccion visual mediante codigo ejecutable en GPU.
- Comprension imagen-texto heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Razonamiento multimodal orientado a codigo: traducir estructura visual (formas, iluminacion, color) a operaciones matematicas en shader.
- Generacion con muestreo estocastico (la model card usa `do_sample=True` con `temperature=1.0` y `max_new_tokens=3072`).
- Integracion con `peft.PeftModel` y `transformers.AutoProcessor`; salida renderizable con `shaderart.rendering.ShaderRenderer` o en shadertoy.com.
- Tool calling, agentes, modo thinking, audio y vision adicional: no disponibles en la informacion proporcionada.

## Casos de uso

- Conversion de imagenes a shaders para ShaderToy: el modelo toma una imagen de 512x512 y genera una funcion `mainImage` lista para pegar en shadertoy.com o renderizar con `ShaderRenderer`, util para demoscene, arte generativo y prototipado rapido de efectos.
- Compresion procedural de recursos: sustituir texturas por shaders pequenos que las reproducen aproximadamente, reduciendo el peso de assets en aplicaciones graficas de tamano limitado (la salida son tokens de codigo, no mapas de bits).
- Generacion de fondos animados y material grafico para web: a partir de una ilustracion de referencia, generar un shader que sirva como fondo reproducible en tiempo real en WebGL/GLSL.
- Docencia y aprendizaje de GLSL: obtener una implementacion funcional a partir de una imagen de referencia y estudiar como se descompone en operaciones `uv`, ruido, iluminacion y mezcla.
- Prototipado de efectos para motores 3D: producir fragment shaders base que luego se adaptan manualmente en Unity, Unreal o Godot, acelerando la iteracion inicial.
- Investigacion en sintesis procedural: evaluar y ampliar pipelines de grafica inversa y generacion de codigo condicionada por imagen usando ShadeSet como benchmark.
- Automatizacion de arte generativo: uso como paso intermedio en pipelines que convierten lotes de imagenes en shaders tras ser renderizados para validacion (93,1 % de compilacion en la evaluacion del autor).

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto estratificado de 900 muestras del split de test estatico de ShadeSet (300 por numero de formas). CLIP dist y L1 se promedian sobre shaders que compilan.

| Modelo | CLIP dist (↓) | L1 (↓) | Compilacion % (↑) |
|---|---|---|---|
| Qwen2.5-VL-7B (base) | 0,1858 | 0,3984 | 27,4 |
| GPT-5.5 | 0,0406 | 0,0789 | 99,2 |
| Gemini 3.1 Pro | 0,0454 | 0,0903 | 88,7 |
| ShaderArt-static | 0,0158 | 0,0547 | 93,1 |

ShaderArt-static obtiene la mejor distancia CLIP y L1 del conjunto, con una tasa de compilacion del 93,1 %, por debajo del 99,2 % de GPT-5.5 y por encima del 88,7 % de Gemini 3.1 Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-7B-Instruct requiere aproximadamente 15-16 GB en bf16; con cuantizacion de 8 bits alrededor de 8-9 GB y en 4 bits alrededor de 5-6 GB, segun datos generales del base (no publicados en la model card). El adaptador LoRA anade 0,3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 16 GB o mas para bf16; RTX 4090 (24 GB) y RTX A6000 (48 GB) son adecuadas para bf16.
- Consumer GPU: si cabe en RTX 4090 y 3090 (24 GB) en bf16; en GPUs de 8-12 GB solo con cuantizacion del base.
- Opciones de despliegue: `transformers` + `peft` (procedimiento oficial de la model card); el base puede servirse con vLLM, TGI o llama.cpp/Ollama con cuantizacion, pero el adaptador PEFT debe fusionarse o cargarse como LoRA en el servidor compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El muestreo oficial usa `max_new_tokens=3072`, lo que fija el coste maximo de generacion por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | CLIP dist (↓) | L1 (↓) | Compilacion % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ShaderArt-static | 7B + LoRA (0,3 GB) | LoRA PEFT sobre VLM | 0,0158 | 0,0547 | 93,1 | MIT | Hugging Face (repo publico) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | VLM | 0,1858 | 0,3984 | 27,4 | Apache-2.0 (base) | Hugging Face |
| GPT-5.5 | no disponible | modelo propietario | 0,0406 | 0,0789 | 99,2 | propietaria | API |
| Gemini 3.1 Pro | no disponible | modelo propietario | 0,0454 | 0,0903 | 88,7 | propietaria | API |

Existe tambien la variante ShaderArt-dynamic (`leeyam/ShaderArt-dynamic`), del mismo autor, no comparada numericamente en la informacion disponible.

## Limitaciones y advertencias

- La tasa de compilacion del 93,1 % implica que aproximadamente 1 de cada 14 shaders generados no compila; en produccion hace falta un paso de validacion y reintento.
- Es un adaptador especializado: fuera de la tarea de generacion de shaders a partir de imagen no se han validado sus capacidades, y el prompt fijo (`prompt.txt`) condiciona el formato de entrada.
- Entrada restringida a 512x512; imagenes de otra resolucion deben reescalarse (la model card indica bilineal desde 256x256).
- Sesgos conocidos y cobertura linguistica: no disponibles; el modelo trabaja con prompts en ingles y codigo GLSL.
- Riesgo de alucinacion de funciones o construcciones GLSL no validas, coherente con el 6,9 % de fallos de compilacion.
- Licencia MIT para el adaptador, pero el uso queda sujeto ademas a la licencia del modelo base Qwen2.5-VL-7B-Instruct, que debe verificarse antes de un despliegue comercial.
- Los benchmarks provienen de un subconjunto del test de ShadeSet del propio autor; no hay evaluacion independiente publicada.
- No se declaran cuantizaciones oficiales ni datos de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyam/ShaderArt-static
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset ShadeSet: https://huggingface.co/datasets/leeyam/ShadeSet
- Variante dinamica: https://huggingface.co/leeyam/ShaderArt-dynamic
- Codigo: https://github.com/leeyamoon/ShaderArt
- Paper (arXiv): https://arxiv.org/abs/2612.47350
- Demo/editor ShaderToy: https://www.shadertoy.com/new
