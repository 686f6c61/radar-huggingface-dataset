# hellmans/MOSS-Image_GGUFs

## Resumen

MOSS-Image_GGUFs es una colección de cuantizaciones comunitarias del modelo de difusión texto-a-imagen MOSS-Image-SFT de OpenMOSS, publicada por el usuario hellmans (Rebel AI). No se trata de un modelo nuevo ni de una arquitectura original, sino de una serie de pesos convertidos a formatos GGUF y W4A8 pensados para reducir los requisitos de VRAM y facilitar la experimentación local en GPUs de consumo y en ComfyUI. El modelo original es un diffusion transformer (DiT) de aproximadamente 5.082 millones de parámetros.

El pipeline completo de generación consta de tres piezas: el DiT MOSS-Image (que es lo que se cuantiza en esta colección), un codificador de texto Qwen3.5-9B y un VAE compatible con FLUX.2. Solo el DiT se incluye en los GGUF; el text encoder y el VAE deben obtenerse por separado. Esto implica que estos pesos no funcionan en llama.cpp, LM Studio ni cargadores GGUF de LLM convencionales: requieren una integración de inferencia que implemente el transformer de MOSS-Image y soporte el formato de cuantización elegido.

La relevancia actual radica en que permite probar un DiT de 5B en hardware modesto manteniendo una escala de calidades y tamaños, con licencia Apache 2.0 y soporte de prompting en inglés y chino, tanto en lenguaje natural como en etiquetas y layouts JSON estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para texto-a-imagen |
| Parametros totales | 5.082.308.624 (~5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF y W4A8 (escala F16 como referencia; niveles intermedios segun la escalera de cuantizacion) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y W4A8 (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer de 5B parámetros entrenado por el equipo OpenMOSS para generación de imágenes. La variante SFT es un ajuste supervisado sobre el checkpoint Base con datos curados, orientado a mejorar la adherencia al prompt y la composición estructurada; la variante Base se distribuye por separado para investigación, fine-tuning y comparaciones A/B controladas. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación práctica de esta publicación es la cuantización: convierte los pesos del DiT a GGUF y W4A8 para reducir huella de memoria, manteniendo una escalera de niveles calidad-tamaño. El pipeline requiere además un text encoder Qwen3.5-9B y un VAE compatible con FLUX.2, que no forman parte del GGUF del DiT. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de imágenes texto-a-imagen en estilos fotorrealista, ilustrativo y tipográfico.
- Prompting en lenguaje natural, en formato de etiquetas (tags) y mediante layouts JSON estructurados para controlar la colocación de texto y objetos.
- Soporte bilingüe de prompting en inglés y chino.
- Control de composición espacial mediante estructuras JSON (posición deliberada de elementos).
- Cuantización orientada a VRAM baja para ejecución local.
- Integración prevista con ComfyUI mediante nodos que implementen el transformer MOSS-Image.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imágenes, no conversacional.

## Casos de uso

- Generación de imágenes local en GPU de consumo: gracias a los niveles GGUF y W4A8, el DiT de 5B puede ejecutarse en tarjetas con menos VRAM que la versión F16, útil para prototipado rápido en estaciones de trabajo modestas.
- Flujos de trabajo en ComfyUI: la colección está etiquetada para ComfyUI, de modo que se puede integrar en grafos nodales con el text encoder Qwen3.5-9B y el VAE FLUX.2 para pipelines de generación por lotes.
- Composición tipográfica controlada: el soporte de layouts JSON permite colocar texto y objetos en posiciones concretas, adecuado para carteles, banners y maquetas publicitarias.
- Investigación y fine-tuning: la variante Base incluida sirve para entrenar LoRAs y realizar comparaciones A/B controladas frente a la variante SFT.
- Generación de ilustraciones para documentación técnica: el prompting por etiquetas facilita resultados reproducibles en guías y manuales.
- Evaluación de compromiso calidad-tamaño: la escalera de cuantización permite medir en un mismo entorno cómo degrada cada nivel la fidelidad al prompt antes de fijar un despliegue en producción.
- Creación de assets bilingües: el soporte de inglés y chino cubre la generación de material gráfico para mercados de habla inglesa y china con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica en la model card; los formatos GGUF y W4A8 están pensados explícitamente para reducir requisitos frente a F16 y habilitar GPUs de consumo.
- El DiT de ~5B se cuantiza por separado, pero el pipeline completo necesita además el text encoder Qwen3.5-9B y el VAE FLUX.2, que suman carga de memoria adicional no cuantizada en esta colección.
- GPU recomendadas: no disponible. Los tags indican orientación a "low-vram" y GPUs de consumo, sin modelos concretos especificados.
- Cabe en GPU de consumo: sí, según la intención declarada de la colección (cuantizaciones para GPUs de consumo), aunque sin cifras de VRAM publicadas.
- Opciones de despliegue: ComfyUI con nodos que implementen el transformer MOSS-Image; no es compatible con llama.cpp, LM Studio ni cargadores GGUF de LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MOSS-Image-SFT (este, cuantizado) | ~5B (DiT) | No disponible | Apache 2.0 | GGUF, W4A8 | Requiere text encoder Qwen3.5-9B y VAE FLUX.2 |
| MOSS-Image-Base (incluido, secundario) | ~5B (DiT) | No disponible | Apache 2.0 | GGUF, W4A8 | Checkpoint pre-SFT para investigación y LoRAs |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite conversación, tool calling ni razonamiento; solo genera imágenes.
- No funciona en llama.cpp, LM Studio ni cargadores GGUF de LLM; requiere una integración específica que implemente el transformer MOSS-Image.
- El GGUF del DiT no incluye el text encoder Qwen3.5-9B ni el VAE FLUX.2; hay que obtenerlos por separado, lo que incrementa los requisitos totales de memoria.
- La model card advierte de que la escalera de cuantización describe formatos objetivo y que no todos los niveles pueden estar publicados o evaluados individualmente; conviene revisar la pestaña de archivos.
- SFT y Base no son la misma cuantización: usan pesos fuente distintos, por lo que las comparaciones de calidad deben hacerse con esa distinción en mente.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de difusión entrenado con datos web, es previsible que herede sesgos de representación, pero no hay datos publicados.
- Riesgo de alucinación visual: no cuantificado; la fidelidad al prompt depende del nivel de cuantización y no hay benchmarks publicados.
- Idiomas: solo inglés y chino; el prompting en castellano no está soportado oficialmente.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo de OpenMOSS conviene verificar las condiciones del modelo base.
- Publicación muy reciente (creada el 2026-12-08) con 0 descargas y 1 like: sin validación comunitaria ni evidencia de robustez en producción.

## Enlaces

- Hugging Face (esta colección): https://huggingface.co/hellmans/MOSS-Image_GGUFs
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio GitHub de MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- GitHub del autor (RealRebelAI): https://github.com/RealRebelAI
- Hugging Face del autor: https://huggingface.co/realrebelai
- YouTube del autor: https://www.youtube.com/@RealRebelAI
- Civitai del autor: https://civitai.com/user/RealRebelAI
- X del autor: https://x.com/realrebelai
