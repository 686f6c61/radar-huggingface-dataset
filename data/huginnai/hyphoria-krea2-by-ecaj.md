# HuginnAI/Hyphoria-Krea2-by-ecaj

## Resumen

Hyphoria-Krea2-by-ecaj es un fine-tune del modelo de difusion Krea-2-Turbo orientado a generacion de imagen texto-a-imagen (text-to-image), publicado por el usuario HuginnAI en Hugging Face. El modelo se distribuye en formato GGUF para su uso con el runtime ComfyUI-GGUF, y esta pensado para cubrir estilos fotorrealistas, comic, anime y arte digital, segun las etiquetas declaradas por el autor.

El modelo base es krea/Krea-2-Turbo y el fine-tune se presenta como una "vista previa v0.1", con la intencion declarada de explorar un equilibrio entre estilos y fotorrealismo sin restricciones ("unchained"). El autor indica que no realizo entrenamiento adicional para estilizacion o anime: las capacidades estilisticas provienen del modelo base.

Es relevante ahora porque demuestra el ecosistema de fine-tunes comunitarios sobre Krea-2-Turbo y porque el repositorio incluye un flujo de inferencia completo documentado (VAE, text encoder abliterado y runtime GGUF), aunque el modelo tiene una adopcion muy baja (24 descargas, 0 likes) y no dispone de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer); el repositorio contiene solo pesos DiT |
| Parametros totales | 12.820.073.036 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones); BF16 copiado byte a byte del original |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF y BF16; el repositorio incluye solo pesos DiT |

## Arquitectura y entrenamiento

El modelo es un fine-tune de un Diffusion Transformer (DiT) sobre el modelo base krea/Krea-2-Turbo. El autor indica que el repositorio contiene unicamente los pesos DiT y que el BF16 se copio byte a byte respecto al original, sin cambios en los pesos. Para la inferencia completa es necesario descargar por separado el VAE (repositorio Comfy-Org/Krea-2) y un text encoder, concretamente una version abliterada de Qwen 3 VL 4B publicada por DreamFast, ademas del runtime ComfyUI-GGUF de City96.

El autor declara que no realizo entrenamiento adicional para estilizacion o anime: las capacidades estilisticas provienen del modelo base Krea-2-Turbo. El trabajo descrito se centro en rehacer y reetiquetar (recaptioning) los datasets durante varios meses, con versiones descartadas intermedias. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO, por lo que esos datos no estan disponibles. La configuracion recomendada por el autor es de 8 pasos, CFG 1, sampler er_sde / beta y resolucion de 1+ megapixel, con generacion habitual en 3 megapixeles y capacidad declarada de hasta 8 megapixeles.

## Capacidades

- Generacion de imagen texto-a-imagen (pipeline text-to-image).
- Estilos declarados: fotorrealismo, comic, anime y arte digital.
- Generacion de imagenes de alta resolucion (hasta 8 megapixeles segun el autor).
- Respuesta a prompts cortos y largos, con la recomendacion de que "menos es mas".
- Capacidad de control estilistico por prompt (fotografia analogica, blanco y negro, sumi-e, retrato de estudio, etc., segun los ejemplos de la model card).
- Soporte de inferencia en 8 pasos con CFG 1 y sampler er_sde / beta.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Generacion de ilustracion editorial y concept art: el modelo responde a prompts descriptivos detallados (iluminacion, composicion, grano de pelicula) y produce imagenes de hasta varios megapixeles, adecuado para bocetos de direccion de arte y moodboards.
- Creacion de imagenes fotorrealistas para productos o escenarios: con prompts que describen optica, iluminacion y grano analogico, el fine-tune apunta a resultados fotograficos, util para prototipos visuales y presentaciones.
- Ilustracion de estilo anime y comic: las etiquetas del modelo incluyen anime y comic, y el autor indica que estas capacidades provienen del modelo base; sirve para generar personajes y escenas estilizadas.
- Generacion de arte digital y piezas estilizadas (por ejemplo, sumi-e o blanco y negro): los ejemplos de la model card muestran control de estilos pictoricos concretos mediante descripcion textual.
- Prototipado rapido en ComfyUI: al distribuirse en GGUF y documentar el runtime ComfyUI-GGUF junto con VAE y text encoder, encaja en flujos de trabajo locales de ComfyUI para iteracion rapida.
- Exploracion creativa con seeds variables: el autor advierte de que el modelo puede ser "wild" y que las seeds varian, por lo que es util en exploracion de variaciones mas que en produccion determinista.
- Generacion de fondos y escenarios para videojuegos o narrativa visual: la capacidad de hasta 8 megapixeles y el control de composicion (regla de tercios, espacio negativo) permiten crear fondos reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 82,4 GB e incluye varias cuantizaciones GGUF; el peso BF16 del DiT (12.820 millones de parametros) ronda los 25,6 GB en BF16, por lo que la inferencia en BF16 requiere del orden de 24-32 GB de VRAM solo para el DiT, mas el VAE y el text encoder Qwen 3 VL 4B.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del DiT, GPUs de 24 GB o mas (por ejemplo, clase RTX 4090 o A100/H100) son las candidatas razonables, pero no hay datos del autor que lo confirmen.
- Cabe en consumer GPU: no confirmado; las cuantizaciones GGUF permiten reducir el peso del DiT, pero no se especifican tamanos de cuantizacion concretos ni requisitos minimos.
- Opciones de despliegue: ComfyUI con el runtime ComfyUI-GGUF de City96 (documentado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor recomienda 8 pasos de muestreo con CFG 1, lo que reduce el coste frente a configuraciones de mas pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hyphoria-Krea2-by-ecaj | 12.820 millones (DiT) | no disponible | sin benchmarks publicados | other | Hugging Face (GGUF/BF16), 24 descargas |
| krea/Krea-2-Turbo (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de Krea-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base declarado (krea/Krea-2-Turbo).

## Limitaciones y advertencias

- Es una "vista previa v0.1": el propio autor la describe como un trabajo en curso, "lejos de donde quiero que este".
- El autor advierte de que el modelo puede ser "wild" y que las seeds varian, a veces para peor; los resultados no son deterministas ni estables.
- Conceptos discordantes en el prompt pueden producir imagenes extranas.
- No se realizo entrenamiento especifico para anime o estilizacion: esas capacidades dependen del modelo base y pueden ser limitadas.
- Solo se declara el idioma ingles; no hay soporte multilingue documentado.
- La licencia es "other": no se detallan los terminos de uso comercial, por lo que deben consultarse antes de un uso en produccion.
- El repositorio contiene solo los pesos DiT: es imprescindible descargar VAE y text encoder por separado, y usar un text encoder abliterado (Qwen 3 VL 4B heretic) introduce riesgos adicionales de contenido no filtrado.
- Adopcion muy baja (24 descargas, 0 likes) y sin benchmarks: no hay evidencia publica de calidad ni de robustez en produccion.
- El autor recomienda prompts mas bien cortos ("menos es mas"), lo que limita el control fino mediante prompts muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/Hyphoria-Krea2-by-ecaj
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Origen en CivitAI: https://civitai.red/models/3034008/hyphoria-krea2
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Text encoder (Qwen 3 VL 4B heretic, DreamFast): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- Runtime ComfyUI-GGUF (City96): https://github.com/city96/ComfyUI-GGUF
