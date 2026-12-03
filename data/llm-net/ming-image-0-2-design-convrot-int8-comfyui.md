# llm-net/Ming-Image-0.2-Design-ConvRot-INT8-ComfyUI

## Resumen
Ming-Image-0.2-Design-ConvRot-INT8-ComfyUI es una cuantizacion INT8 del modelo de difusion texto-a-imagen inclusionAI/Ming-Image-0.2-Design, publicada por el usuario llm-net. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos BF16 originales (distribuidos en cinco fragmentos) a un unico fichero safetensors compatible con el nodo `UNETLoader` de ComfyUI. El autor aplica una rotacion de Hadamard por grupos de 256 a lo largo de la dimension de entrada en 202 capas lineales y guarda pesos simetricos INT8 con escalas FP32 por canal de salida, manteniendo el resto de parametros en su precision original.

El paquete ofrece dos variantes: un DiT completo de 30 bloques troncales (6.175.239.953 bytes) y una version podada de 28 bloques (5.812.910.555 bytes) que elimina los bloques 7 y 10 del tronco original. Ambas reutilizan el mismo codificador de texto Ling Mini y el VAE BF16 de Ming, por lo que el ahorro de VRAM se concentra en el transformador de difusion. La licencia declarada es MIT y el repositorio ocupa 12,0 GB.

La relevancia practica esta en la reduccion de huella: el error L2 medio frente a BF16 tras desquantizar e invertir la rotacion es del 0,865 % (maximo 1,119 %), lo que permite ejecutar el modelo en GPUs con menos memoria sin reentrenar ni recalibrar. El autor documenta una configuracion de referencia en ComfyUI v0.46.0 con 1024 x 1024, 12 pasos, sampler Euler, scheduler simple y CFG 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para generacion de imagen, derivado de inclusionAI/Ming-Image-0.2-Design |
| Parametros totales | no disponible (el autor solo publica tamanos de fichero y numero de bloques) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico por canal de salida con escalas FP32, precedido de rotacion de Hadamard (ConvRot) en 202 capas lineales; resto de parametros en precision original |
| Idiomas soportados | no disponible (el pipeline texto-a-imagen depende del codificador Ling Mini; la model card no detalla idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors de fichero unico para ComfyUI (`diffusion-single-file`) |

## Arquitectura y entrenamiento
El modelo subyacente es un DiT de difusion para texto-a-imagen. Esta publicacion no entrena ni afina: parte de los pesos BF16 de inclusionAI/Ming-Image-0.2-Design (revision 3538f4c311cf8f5256d631ddb7f47793f741aa2e) y los transforma. La conversion aplica, en la disposicion QKV que espera ComfyUI, una rotacion de Hadamard agrupada de 256 elementos a lo largo de la dimension de entrada en 202 capas lineales; despues cuantiza a INT8 simetrico con una escala FP32 por canal de salida. El resto de tensores conserva la precision del original. La validacion reportada es la desquantizacion por capa seguida de la rotacion inversa, con un error L2 relativo medio de 0,865 % y maximo de 1,119 % respecto a BF16.

La variante podada elimina los bloques 7 y 10 (indexados desde 0) del tronco y renumera los restantes de forma contigua. El autor verifico tensor a tensor que los 830 tensores conservados coinciden con los del modelo completo, y que cargar el fichero podado produce resultados identicos pixel a pixel a omitir esos dos bloques en tiempo de ejecucion (pruebas realizadas en GB300). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una cuantizacion, no un entrenamiento.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) mediante difusion, con resolucion de referencia 1024 x 1024.
- Dos variantes de calidad/rendimiento: DiT completo de 30 bloques y DiT podado de 28 bloques, con el impacto visual documentado en la comparativa del autor.
- Integracion directa en ComfyUI mediante `UNETLoader` (carga de modelo de difusion), `CLIPLoader` con tipo `qwen_image` para el codificador Ling Mini y `VAELoader` para el VAE BF16 de Ming.
- Compatibilidad con `ModelSamplingFlux` (max_shift=1.15, base_shift=0.5) segun la configuracion probada por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es exclusivamente un modelo generativo de imagen.
- Soporte multilingue de prompts: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado rapido en estaciones de trabajo con GPU de gama alta de consumo: al estar cuantizado a INT8 y empaquetado en un solo safetensors, se carga en ComfyUI sin pipeline de conversion y permite iterar prompts a 1024 x 1024 con 12 pasos.
- Generacion de bocetos de diseno grafico y carteleria: la variante completa conserva los 30 bloques y es la opcion adecuada cuando la fidelidad de composicion y detalle importa mas que el ahorro de memoria, segun la comparativa de poda incluida en el repositorio.
- Despliegue con restricciones de VRAM: la variante podada reduce el fichero un 5,87 % y elimina dos bloques, lo que permite ajustar el modelo en GPUs con menos memoria aceptando el cambio de composicion documentado por el autor.
- Integracion en flujos ComfyUI existentes basados en Ming: al compartir codificador de texto y VAE con el modelo base, se puede sustituir el DiT BF16 por el INT8 sin reconfigurar el grafo de muestreo.
- Generacion por lotes en pipelines automatizados de contenido visual: el formato de fichero unico y la licencia MIT facilitan el empaquetado en contenedores y la distribucion interna.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica hashes SHA-256, metodologia de rotacion y metricas de error L2, lo que lo hace util como referencia reproducible para estudiar el efecto de INT8 con Hadamard en DiT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de reconstruccion de pesos: error L2 relativo medio de 0,865 % y maximo de 1,119 % frente a BF16 tras desquantizar e invertir la rotacion, y una reduccion de tamano del 5,87 % en la variante podada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el fichero del DiT completo pesa 6.175.239.953 bytes (~5,75 GiB) y el podado 5.812.910.555 bytes (~5,41 GiB), a los que hay que sumar el codificador de texto Ling Mini y el VAE BF16.
- GPU recomendadas: no disponibles en la model card; las pruebas del autor se realizaron en GB300.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el tamano del DiT INT8 es compatible con GPUs de 16-24 GB solo si el codificador y el VAE caben en el presupuesto restante, extremo que no se detalla.
- Opciones de despliegue: ComfyUI (v0.46.0 probada), mediante `UNETLoader`, `CLIPLoader` (tipo `qwen_image`) y `VAELoader`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. La configuracion de referencia es 1024 x 1024, 12 pasos, Euler, simple, CFG 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ming-Image-0.2-Design-ConvRot-INT8-ComfyUI (este) | DiT texto-a-imagen cuantizado INT8 | no disponible (30 o 28 bloques) | no disponible | MIT | safetensors unico para ComfyUI | Error L2 medio 0,865 % frente a BF16; variante podada -5,87 % |
| inclusionAI/Ming-Image-0.2-Design | DiT texto-a-imagen BF16 | no disponible | no disponible | no disponible en la informacion | BF16 en cinco fragmentos | Modelo base; mayor precision, mayor huella |
| Otras cuantizaciones INT8 de DiT en ComfyUI | DiT texto-a-imagen | variable | no disponible | variable | safetensors unico | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- La cuantizacion introduce un error de reconstruccion medible: hasta 1,119 % de error L2 relativo en la peor capa, lo que puede traducirse en diferencias de detalle fino frente al BF16 original.
- La variante podada altera la composicion y el detalle de las imagenes; el propio autor publica una comparativa visual y advierte de que los resultados no equivalen al modelo completo.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual, robustez multilingue de prompts ni comportamiento con contenido sensible.
- La licencia MIT se aplica a estos pesos segun el autor, pero la informacion sobre la licencia del modelo base inclusionAI/Ming-Image-0.2-Design no se detalla en la model card; conviene verificar antes de un uso comercial.
- Requiere un grafo ComfyUI especifico (codificador Ling Mini con tipo `qwen_image`, VAE BF16 de Ming y `ModelSamplingFlux` con max_shift=1.15, base_shift=0.5); una configuracion distinta puede degradar la calidad.
- El repositorio tiene un uso muy bajo (285 descargas, 1 like) y fue creado y actualizado el mismo dia, por lo que no hay historial de validacion independiente.
- No se especifican requisitos minimos de VRAM ni GPUs soportadas, lo que dificulta planificar el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/llm-net/Ming-Image-0.2-Design-ConvRot-INT8-ComfyUI
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Revision concreta del modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/tree/3538f4c311cf8f5256d631ddb7f47793f741aa2e
- Codificador de texto Ling Mini (Comfy-Org): https://huggingface.co/Comfy-Org/Ming-Image/blob/a9c56d4ca8f91013ed55b698fa43197856769a39/text_encoders/ming_image_0.2_ling_mini_2.0_int8_convrot.safetensors
- VAE BF16 de Ming (Comfy-Org): https://huggingface.co/Comfy-Org/Ming-Image/blob/a9c56d4ca8f91013ed55b698fa43197856769a39/vae/ming_image_vae_bf16.safetensors
