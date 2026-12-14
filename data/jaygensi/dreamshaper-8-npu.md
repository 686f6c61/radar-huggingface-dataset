# jaygensi/dreamshaper-8-npu

## Resumen

DreamShaper 8 NPU es una conversión del modelo de generación de imágenes DreamShaper 8 (un fine-tune de Stable Diffusion 1.5 creado por Lykon) a binarios de contexto QNN para la NPU Hexagon de los chips Snapdragon recientes. Lo publica el usuario jaygensi y está pensado para la opción de imagen "NPU DreamShaper" de la aplicación Android LATAS, aunque cualquier runtime QNN capaz de ejecutar la exportación oficial de SD 1.5 de Qualcomm puede cargar los binarios del mismo modo.

El modelo mantiene la arquitectura original de Stable Diffusion 1.5 (UNet, codificador de texto CLIP ViT-L/14 y decodificador VAE) pero cuantizada a pesos de 8 bits y activaciones de 16 bits, y compilada en binarios HTP específicos para cada generación de Hexagon (v73, v75, v79 y v81). La relevancia actual reside en que permite ejecutar generación de texto a imagen de 512 × 512 completamente en la NPU de un móvil, sin depender de la GPU ni de la nube, algo poco habitual en el ecosistema open source.

El repositorio ocupa 6,6 GB e incluye un zip por chip, cada uno con `text_encoder.bin`, `unet.bin`, `vae.bin` y los ficheros de licencia. Ninguno de los binarios se ha ejecutado todavía en un dispositivo físico; las comprobaciones se han hecho sobre el simulador HTP x86 de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP ViT-L/14 + VAE), exportada a ONNX y compilada a binarios QNN HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (prompt de 77 tokens CLIP, relleno con 49407) |
| Tipos de cuantizacion | w8a16: pesos de 8 bits por canal de salida, activaciones de 16 bits en punto fijo; en el UNet los pesos se redondearon con GPTQ y las 12 convoluciones más sensibles se mantuvieron a 16 bits; en el codificador de texto las tablas de embeddings son de 16 bits |
| Idiomas soportados | no disponible (el prompt se procesa con CLIP, orientado a inglés) |
| Licencia | CreativeML Open RAIL-M (con aviso MIT para el codificador CLIP) |
| Formato de pesos | binarios de contexto QNN (`.bin`) empaquetados en zips por chip: `dreamshaper8-npu-sm8550.zip`, `sm8650`, `sm8750`, `sm8850`, `sm8845` |

## Arquitectura y entrenamiento

El modelo es una derivación directa de DreamShaper 8, que a su vez es un fine-tune de Stable Diffusion 1.5. La conversión no reentrena el modelo: parte de los pesos de diffusers, los exporta a ONNX con entradas y salidas en formato NHWC, pliega la máscara causal de CLIP en constantes de -100 y envuelve el VAE para que divida por el factor de escalado latente (0,18215) y mapee la salida a [0, 1].

La cuantización se realizó con las herramientas QAIRT 2.51 de Qualcomm: calibración min-max sobre salidas del propio DreamShaper, redondeo GPTQ de los pesos del UNet y preservación en 16 bits de las 12 convoluciones más sensibles. Después se compilaron los grafos en binarios de contexto HTP para Hexagon v73 (Snapdragon 8 Gen 2, soc id 43), v75 (8 Gen 3, soc id 57), v79 (8 Elite, soc id 69) y v81 (8 Elite Gen 5, soc id 87; y una variante experimental para 8 Gen 5, soc id 97, sin capas de 16 bits en el UNet).

Según el autor, sobre el simulador HTP x86 y con prompts no usados en calibración, el error relativo del UNet frente a fp32 es del 0,9-2,7 % según el timestep, la similitud coseno media del codificador de texto es 0,991 y las imágenes del VAE quedan a 53-56 dB PSNR del decodificador fp32 (error medio 0,3/255).

## Capacidades

- Generación de texto a imagen a resolución fija de 512 × 512 píxeles.
- Clasificador libre (CFG) mediante dos pasadas del UNet por paso, una con prompt y otra con prompt negativo.
- Interfaz de entrada y salida completamente en 16 bits en punto fijo, con escalas y offsets almacenados en los propios binarios.
- Entradas del codificador de texto: `tokens` int32 [1, 77] con ids CLIP rellenados con 49407; salida `text_embedding` uint16 [1, 77, 768].
- Entradas del UNet: `latent` uint16 [1, 64, 64, 4] en NHWC (ya multiplicado por 1/√(σ²+1)), `timestep` uint16 [1, 1] en rango 0-999 y `text_emb` uint16 [1, 77, 768]; salida epsilon uint16 [1, 64, 64, 4].
- Entrada del VAE: `latent` uint16 [1, 64, 64, 4] en NHWC; salida `image` uint16 [1, 512, 512, 3] en RGB [0, 1].
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de difusión texto-imagen.

## Casos de uso

- Generación de imágenes en móvil sin conexión: al ejecutarse en la NPU Hexagon, el modelo permite crear ilustraciones de 512 × 512 en un teléfono Snapdragon sin enviar prompts a la nube ni consumir GPU, útil en apps de edición o creación de contenido con requisitos de privacidad.
- Integración en la app LATAS: es el formato para el que se compiló; la opción "NPU DreamShaper" carga los tres binarios con el motor propio de la app y ofrece generación local en Android.
- Prototipado de pipelines QNN: sirve como referencia para desarrolladores que quieran convertir sus propios modelos de difusión a binarios HTP, ya que el repositorio LATAS incluye los scripts de conversión en `tools/npu_finetune/` y la guía `docs/npu-finetune.md`.
- Generación de avatares o iconos de baja resolución: 512 × 512 es suficiente para avatares de perfil, stickers o miniaturas, y la ejecución local evita cuotas de API.
- Filtrado o aumento de datos sintéticos en dispositivos edge: en escenarios de investigación con hardware Snapdragon se pueden generar lotes de imágenes sintéticas sin infraestructura de servidor.
- Demostraciones de IA en dispositivo: para ferias, talleres o pruebas de concepto donde interese mostrar difusión local en un móvil con NPU, sin depender de conectividad.
- Evaluación comparativa de cuantización w8a16: el modelo permite medir en hardware real la degradación introducida por GPTQ y la calibración min-max frente al DreamShaper 8 original en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad frente a fp32 medidas en el simulador HTP x86 (error relativo del UNet del 0,9-2,7 %, similitud coseno media del codificador de texto de 0,991 y PSNR de 53-56 dB en el VAE). No hay datos de latencia ni throughput en dispositivo.

## Requisitos de hardware

- NPU Hexagon obligatoria: los binarios de contexto QNN solo cargan en la generación de Hexagon para la que se compilaron (v73, v75, v79 o v81 según el zip).
- Chips compatibles: Snapdragon 8 Gen 2 (SM8550, soc id 43), 8 Gen 3 (SM8650, soc id 57), 8 Elite (SM8750, soc id 69), 8 Elite Gen 5 (SM8850, soc id 87) y, de forma experimental, 8 Gen 5 (SM8845, soc id 97).
- Runtime: es necesario el runtime QNN de Qualcomm, que no se incluye en el repositorio y tiene su propia licencia.
- No se ejecuta en GPU de escritorio ni en CPU genéricas: al ser binarios HTP compilados, no hay variante GGUF ni safetensors utilizable fuera de QNN.
- VRAM estimada: no disponible; el modelo está pensado para la memoria compartida del SoC móvil, no para GPUs dedicadas.
- Opciones de despliegue: motor de la app LATAS o cualquier runtime QNN capaz de ejecutar la exportación oficial de SD 1.5 de Qualcomm. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; ningún zip se ha probado todavía en un dispositivo físico.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamShaper 8 NPU (este) | SD 1.5 fine-tune compilado a QNN HTP | 512 × 512 | w8a16 (GPTQ en UNet) | CreativeML Open RAIL-M | Binarios QNN por chip Snapdragon |
| Lykon/dreamshaper-8 | SD 1.5 fine-tune en diffusers | 512 × 512 | fp16 / fp32 | CreativeML Open RAIL-M | Pesos safetensors en Hugging Face |
| Stable Diffusion 1.5 (Runway/CompVis) | SD 1.5 base | 512 × 512 | fp16 / fp32 | CreativeML Open RAIL-M | Pesos safetensors en Hugging Face |
| Exportación oficial SD 1.5 de Qualcomm | SD 1.5 compilado a QNN HTP | 512 × 512 | cuantización QNN | CreativeML Open RAIL-M | Runtime y binarios de Qualcomm |

Frente a DreamShaper 8 original, este modelo sacrifica algo de fidelidad (error relativo del 0,9-2,7 % en el UNet) a cambio de ejecución en NPU móvil. Frente a la exportación oficial de SD 1.5 de Qualcomm, aporta el ajuste estético de DreamShaper y binarios listos para varias generaciones de Hexagon.

## Limitaciones y advertencias

- Ninguno de los binarios se ha ejecutado en un teléfono real; las validaciones son sobre el simulador HTP x86 de Qualcomm. La variante para SM8845 es explícitamente experimental y nunca se ha ejecutado.
- Un binario de contexto solo carga en la generación de Hexagon para la que se compiló; no hay compatibilidad cruzada entre chips.
- Resolución fija de 512 × 512: no admite otras resoluciones ni cambios de tamaño.
- El prompt está limitado a 77 tokens CLIP, con relleno de 49407; no hay ventana de contexto extensa.
- El codificador de texto es CLIP ViT-L/14, orientado a inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de sesgos y alucinaciones visuales propio de Stable Diffusion 1.5 y de su dataset de entrenamiento; no se documentan mitigaciones específicas.
- La licencia CreativeML Open RAIL-M impone restricciones de uso del párrafo 5 y del anexo A, que deben transmitirse a cualquier destinatario de los ficheros. El uso comercial está permitido dentro de esos términos.
- El runtime QNN de Qualcomm no se incluye y tiene su propia licencia, distinta de la del modelo.
- El código de LATAS (motor y scripts de conversión) está bajo GNU AGPL v3, con opción de licencia comercial del autor; la AGPL no se aplica a los ficheros `.bin` del modelo.
- La cuantización introduce diferencias numéricas frente al modelo fp32 original, con un error relativo de hasta el 2,7 % en el UNet según el timestep.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jaygensi/dreamshaper-8-npu
- Modelo base DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Repositorio LATAS (app Android, motor y scripts de conversión): https://github.com/joglezn/LATAS
- Guía de conversión a NPU: `docs/npu-finetune.md` en el repositorio LATAS
- Scripts de conversión: `tools/npu_finetune/` en el repositorio LATAS
- Licencia comercial de LATAS: `COMMERCIAL.md` en el repositorio LATAS
