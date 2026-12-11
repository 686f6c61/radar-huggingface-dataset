# Gtfddgy7hh/realistic-vision-5.1-s25-npu

## Resumen

Realistic Vision 5.1 s25 NPU es una compilación on-device del modelo de difusión Realistic Vision 5.1 (derivado de Stable Diffusion 1.5) para la NPU Hexagon del Qualcomm Snapdragon 8 Elite for Galaxy (SM8750, HTP v79), el SoC que monta el Samsung Galaxy S25. El autor, Gtfddgy7hh, ha empaquetado los tres componentes del pipeline (text encoder CLIP, UNet y VAE decoder) como context binaries de QNN en precisión fp16 mediante Qualcomm AI Hub (QAIRT 2.50), de modo que la inferencia se ejecuta íntegramente en la NPU del dispositivo sin depender de la GPU ni de la nube.

El modelo resuelve un problema muy concreto: llevar la generación de imágenes fotorrealistas de 512x512 a un teléfono móvil con latencias interactivas. Según las mediciones del autor en un Galaxy S25 alojado, el UNet tarda 178 ms por paso, el VAE 250 ms y el text encoder 2,4 ms, lo que sitúa una generación completa en el orden de pocos segundos según el número de pasos de muestreo. Es relevante ahora porque los NPU de los SoC móviles de gama alta ya ofrecen suficiente potencia en fp16 para ejecutar difusión local, y este repositorio demuestra el flujo de compilación concreto.

El repositorio ocupa 2,2 GB e incluye tanto los binarios QNN (`.bin`) como wrappers ONNX Runtime EPContext (`.onnx`) que cargan los binarios adyacentes mediante el execution provider de QNN. La licencia es CreativeML Open RAIL-M, heredada del modelo base, con sus restricciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP text encoder + VAE decoder), compilada para QNN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (longitud fija del text encoder CLIP) |
| Tipos de cuantización | fp16 (QAIRT 2.50); no se ofrecen variantes int8 ni int4 |
| Idiomas soportados | no disponible (el prompt se codifica con CLIP, predominantemente inglés) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | QNN context binaries (`.bin`) y wrappers ONNX Runtime EPContext (`.onnx`) |

Especificaciones de E/S por componente:

| Componente | Entrada | Salida |
|---|---|---|
| Text encoder CLIP | `tokens` int32 [1,77] | [1,77,768] |
| UNet | `latent` [1,64,64,4] NHWC, `timestep` [1,1], `text_emb` [1,77,768] | [1,64,64,4] |
| VAE decoder | `latent` [1,64,64,4] | imagen [1,512,512,3] en rango 0..1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Stable Diffusion 1.5, un modelo de difusión latente compuesto por un UNet convolucional con bloques de atención cruzada, un text encoder CLIP ViT-L/14 y un VAE decoder. Realistic Vision 5.1 es un fine-tune del modelo base orientado a fotorrealismo, y esta compilación sustituye el VAE original por `stabilityai/sd-vae-ft-mse` (licencia MIT), que incorpora la división por 0,18215 dentro del propio grafo. La resolución nativa es 512x512 con latentes de 64x64x4 en formato NHWC, adaptado al layout que espera el backend QNN.

No se dispone de información sobre los datos de entrenamiento del fine-tune original ni sobre procesos de RLHF o DPO, ya que el autor de esta compilación no los documenta y el modelo base es un fine-tune comunitario de Stable Diffusion 1.5. La innovación técnica de este repositorio no está en el entrenamiento sino en el despliegue: la compilación con Qualcomm AI Hub genera context binaries que se ejecutan en la NPU Hexagon, y los wrappers ONNX permiten cargarlos desde ONNX Runtime con el execution provider QNN. El modelo está restringido al SoC SM8750 (HTP v79); no es portable a otras NPU ni a GPU convencionales sin recompilación.

## Capacidades

- Generación de imágenes fotorrealistas a 512x512 a partir de prompts de texto.
- Text-to-image con el pipeline completo (CLIP, UNet y VAE) ejecutado en la NPU del dispositivo.
- Inferencia on-device sin conexión a red, con los datos del prompt sin salir del teléfono.
- Integración con ONNX Runtime mediante el execution provider QNN.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión de entrada ni audio.
- Capacidades multilingües no documentadas; el text encoder CLIP está entrenado principalmente en inglés.

## Casos de uso

- Generación de imágenes privada en el dispositivo: el pipeline completo corre en la NPU del Galaxy S25, de modo que los prompts y las imágenes generadas no se transmiten a ningún servidor, lo que resulta adecuado para aplicaciones sensibles a la privacidad.
- Prototipado de apps de creación de imágenes para Android: un desarrollador puede integrar los wrappers ONNX con ONNX Runtime y el EP de QNN para validar la experiencia de usuario con latencias reales antes de invertir en infraestructura en la nube.
- Filtros y avatares personalizados en apps de mensajería: la generación local de retratos o ilustraciones a partir de una descripción evita costes de API y funciona sin conectividad.
- Demostraciones de capacidades NPU en ferias y eventos: la latencia de 178 ms por paso del UNet permite mostrar generación interactiva en un dispositivo de bolsillo.
- Investigación sobre eficiencia de difusión en móvil: sirve como referencia reproducible de compilación con QAIRT 2.50 y de perfilado de los tres componentes por separado.
- Generación de contenido para juegos o apps offline: assets de 512x512 generados en el propio terminal para prototipos que deben funcionar en modo avión.
- Evaluación comparativa de backends: al ofrecer tiempos por componente, permite medir el impacto del paso a fp16 y del offload a NPU frente a ejecuciones en CPU o GPU del mismo SoC.

## Benchmarks y rendimiento

El autor publica tiempos de inferencia medidos en un Galaxy S25 alojado (perfil de AI Hub), no resultados de benchmarks de calidad de imagen:

| Componente | Tiempo por ejecución |
|---|---|
| UNet | 178 ms |
| VAE decoder | 250 ms |
| Text encoder | 2,4 ms |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Qualcomm Snapdragon 8 Elite for Galaxy (SM8750, HTP v79). El modelo no funciona en otros SoC ni en GPU de escritorio sin recompilación.
- VRAM: no aplica; el modelo se ejecuta en la NPU Hexagon y comparte memoria del sistema con la CPU. El repositorio ocupa 2,2 GB en disco.
- GPU recomendadas: no aplica; no hay soporte para A100, H100 ni RTX 4090 en este formato.
- ¿Cabe en GPU de consumo? No en el formato distribuido; requeriría reconvertir los pesos originales del modelo base.
- Opciones de despliegue: ONNX Runtime con el execution provider QNN en Android, cargando los wrappers `.onnx` junto a los `.bin`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje).
- Latencia y throughput: 178 ms por paso de UNet, 250 ms por decodificación VAE y 2,4 ms por codificación de prompt. El tiempo total de generación depende del número de pasos del sampler y no se documenta en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realistic Vision 5.1 s25 NPU (este) | no disponible | 77 tokens | 512x512 | CreativeML Open RAIL-M | Solo Snapdragon 8 Elite for Galaxy |
| SG161222/Realistic_Vision_V5.1_noVAE | no disponible | 77 tokens | 512x512 | CreativeML Open RAIL-M | Pesos originales, ejecutable en GPU |
| stabilityai/stable-diffusion-1.5 | ~983 M (UNet) | 77 tokens | 512x512 | CreativeML Open RAIL-M | Pesos originales, amplio ecosistema |
| stabilityai/sd-vae-ft-mse | no disponible | no aplica | no aplica | MIT | Solo VAE, usado aquí como decoder |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en Snapdragon 8 Elite for Galaxy (SM8750, HTP v79); no es portable a otros dispositivos sin recompilar con Qualcomm AI Hub.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso de la Attachment A que limitan ciertos usos, incluido el comercial en determinados contextos; es necesario revisar los términos antes de distribuirlo en producción.
- Riesgo de sesgos y alucinaciones visuales: al derivar de Stable Diffusion 1.5, hereda los sesgos del dataset de entrenamiento y puede generar anatomías incorrectas, texto ilegible o contenido estereotipado.
- Idioma: el text encoder CLIP está orientado al inglés; los prompts en castellano pueden producir resultados de menor calidad.
- Contexto limitado a 77 tokens, insuficiente para prompts muy detallados.
- Resolución fija de 512x512; no se documenta soporte para upscaling ni otras resoluciones.
- Sin datos de benchmarks de calidad de imagen publicados por el autor.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El VAE incluido es `sd-vae-ft-mse` bajo licencia MIT, distinto del VAE original del modelo base; conviene verificar la coherencia visual si se compara con generaciones del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gtfddgy7hh/realistic-vision-5.1-s25-npu
- Modelo base: https://huggingface.co/SG161222/Realistic_Vision_V5.1_noVAE
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Qualcomm AI Hub: no disponible en la información proporcionada
