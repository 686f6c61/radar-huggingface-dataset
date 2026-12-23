# aretaic/SANA-1.5-Hiroshige-Woodblock-LoRA

## Resumen

SANA-1.5-Hiroshige-Woodblock-LoRA es un conjunto de tres adaptadores LoRA anidados (PEFT) desarrollados por el usuario aretaic sobre el modelo de difusion de imagenes SANA 1.5 1.6B en su variante de 1024 px (Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers). El objetivo es transferir el estilo de grabado xilografico ukiyo-e de Utagawa Hiroshige, tomando como corpus las laminas de su serie *One Hundred Famous Views of Edo* (1856-1858, coleccion del Brooklyn Museum), de dominio publico.

Cada adaptador tiene rango r=32 y alpha=32, con un peso de 146,28 MB, y se entrenaron con captions que describen solo el contenido de la escena, sin palabras de artista, estilo, medio ni trigger. El repositorio incluye tres checkpoints de escalado de datos (N=10, N=30 y N=100 laminas), con el de N=100 cargado por defecto en la raiz. Es relevante para desarrolladores que quieran aplicar un estilo artistico concreto sobre un modelo de difusion ligero y de licencia Apache 2.0 sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de difusion SANA 1.5 1.6B; modulos objetivo `to_q`, `to_k`, `to_v`, `to_out.0` y `GLUMBConv` (`conv_inverted`, `conv_point`) |
| Parametros totales | No disponible (adaptador LoRA de 146,28 MB por checkpoint; el modelo base tiene 1.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base se usa en bfloat16 en los ejemplos) |
| Idiomas soportados | No disponibles (prompts en texto; el ejemplo usa ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 que se inyecta en el transformer del modelo base SANA 1.5 1.6B (un transformer de difusion con atencion y bloques GLUMBConv). Se entrenaron tres variantes anidadas segun el numero de laminas del corpus: N=10 (250 pasos, 4,9 min), N=30 (450 pasos, 8,7 min) y N=100 (800 pasos, 14,3 min), con un tiempo total de 27,9 min y un pico de VRAM de aproximadamente 8,35 GB (7,78 GiB).

La receta v2 emplea lr=4e-4, flow_shift=3.0, un 25 % de caption dropout y resolucion 672x1024 (97 laminas) y 704x1024 (3 laminas), en proporcion vertical oban. La ablacion v1 a v2 (pasar de solo atencion a incluir GLUMBConv, flow_shift, dropout y r=32) incremento el MAE medio de pixeles frente al modelo base de 5,92 a 50,95 (media de 2 semillas: 48,87 y 53,02), un desplazamiento de estilo 8,6 veces mayor. Antes del entrenamiento se verifico el round-trip del DC-AE con un PSNR de 22,92-28,20 dB.

## Capacidades

- Generacion de imagenes de texto a imagen con estetica de grabado xilografico ukiyo-e de Hiroshige.
- Transferencia de estilo sin trigger words: los prompts describen solo contenido, sin mencionar artista, estilo ni medio.
- Control continuo de intensidad del adaptador (strength ajustable de 0,25 a 1,5; por defecto 1,0).
- Tres checkpoints de escalado de datos (N=10, N=30, N=100) para elegir el equilibrio entre fidelidad al estilo y generalizacion.
- Compatible con el pipeline SanaPipeline de diffusers y con PEFT (PeftModel.from_pretrained).
- Soporte de subcarpetas (`n10`, `n30`, `n100`) para cargar cada adaptador.
- No dispone de capacidades de texto, codigo, vision, tool calling ni agentes: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial con estetica xilografica: generar portadas o ilustraciones con composicion vertical oban (672x1024) para articulos, libros o revistas, usando prompts de contenido sin trigger words.
- Direccion de arte y concept art: explorar variaciones de estilo ukiyo-e sobre escenas modernas (infraestructura, paisajes urbanos) ajustando la fuerza del adaptador entre 0,25 y 1,5 para calibrar la intensidad del grabado.
- Generacion de fondos y assets para videojuegos: producir texturas o fondos de escena con estetica de grabado japones, aprovechando el bajo coste de inferencia del modelo base de 1.6B.
- Prototipado rapido de estilo en pipelines de difusion: integrar el adaptador en flujos de diffusers para comparar el efecto de N=10, N=30 y N=100 sobre un mismo prompt y elegir el checkpoint mas adecuado.
- Investigacion sobre transferencia de estilo con LoRA: usar los tres checkpoints anidados como caso de estudio de escalado de datos (10, 30 y 100 laminas) con captions solo de contenido.
- Demostraciones interactivas y exploradores visuales: el autor publica un explorador de 228 renders que permite comparar base y adaptadores a distintas fuerzas, util como referencia para evaluar el estilo antes de desplegarlo.
- Produccion de material grafico de tematica historica o cultural: generar ilustraciones de ambientacion japonesa del periodo Edo para proyectos educativos o divulgativos, con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un adaptador de generacion de imagen. El autor proporciona metricas propias de desplazamiento de estilo (MAE medio de pixeles frente al modelo base) sobre 6 prompts de infraestructura moderna, 2 semillas y 6 fuerzas del adaptador (228 renders a 672x1024):

| Adaptador | Laminas (N) | Pasos | Tiempo | Loss final (media 25 pasos) | MAE OOD (w=1.0) | MAE OOD (w=1.5) |
|---|---|---|---|---|---|---|
| n10 | 10 | 250 | 4,9 min (293,8 s) | 0,59683 | 49,36 | 69,54 |
| n30 | 30 | 450 | 8,7 min (523,0 s) | 0,62999 | 49,65 | 57,82 |
| n100 (raiz) | 100 | 800 | 14,3 min (857,0 s) | 0,61539 | 52,61 | 60,61 |

El autor advierte que el MAE de pixeles mide la magnitud del desplazamiento respecto al modelo base, no la preferencia estetica humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se realizo con un pico de aproximadamente 8,35 GB (7,78 GiB); la inferencia con el modelo base en bfloat16 y el adaptador LoRA deberia situarse en un rango similar, aunque no se proporciona una cifra exacta de inferencia.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se hizo en local con unos 8 GB de VRAM, lo que sugiere compatibilidad con GPU de gama media (por ejemplo, RTX 3060/4060 de 8-12 GB) y, por supuesto, con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun el pico de VRAM del entrenamiento (aproximadamente 8,35 GB); no se detalla el consumo exacto de inferencia.
- Opciones de despliegue: diffusers (SanaPipeline) combinado con PEFT (PeftModel.from_pretrained); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el ejemplo usa 20 pasos de inferencia, guidance_scale=4.5 y resolucion 672x1024, pero no se reportan tiempos por imagen.
- Nota de precision: el ejemplo recomienda convertir el VAE a float32 (`pipe.vae.to(torch.float32)`) para el DC-AE de SANA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-1.5-Hiroshige-Woodblock-LoRA (este) | LoRA sobre SANA 1.5 1.6B | Adaptador de 146,28 MB; base de 1.6B | 672x1024 (vertical oban) | Apache 2.0 | Hugging Face (aretaic) |
| SANA 1.5 1.6B 1024px (modelo base) | Modelo de difusion texto a imagen | 1.6B | 1024 px | Apache 2.0 (segun el repo base) | Hugging Face (Efficient-Large-Model) |
| LoRA de estilo ukiyo-e genericos | LoRA sobre SDXL / SD 1.5 | No disponible | No disponible | Variable segun autor | Hugging Face / Civitai |

No se dispone de datos de benchmarks comparativos con otros adaptadores de estilo ukiyo-e en la informacion proporcionada.

## Limitaciones y advertencias

- El MAE de pixeles mide la magnitud del cambio respecto al modelo base, no la calidad estetica ni la preferencia humana.
- Con fuerza del adaptador w >= 1,25 pueden aparecer margenes de grabado, cartuchos de titulo o sellos rojos de artista no deseados.
- Las escenas oscuras con iluminacion neon trasera (por ejemplo, *The Midnight Vending Machine*, MAE 30,5) resisten mucho mas el cambio a papel xilografico y bokashi que las escenas de cielo claro (MAE 47,8-66,4).
- Entrenado en proporcion vertical oban (672x1024 y 704x1024), por lo que el encuadre vertical produce las composiciones mas fieles; no hay datos sobre el rendimiento en formato horizontal.
- Los prompts de entrenamiento no incluyen trigger words, pero no se detalla el comportamiento con prompts en idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus de imagenes (dominio publico, Brooklyn Museum).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validacion comunitaria.
- No se proporcionan metricas de calidad subjetiva (FID, CLIP score, evaluacion humana) ni tiempos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/SANA-1.5-Hiroshige-Woodblock-LoRA
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers
- Writeup interactivo y explorador de 228 renders: https://makoserve.com/research/one-hundred-views
- Repositorio del modelo base SANA 1.5: no disponible en la informacion proporcionada
