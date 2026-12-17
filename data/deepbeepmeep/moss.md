# DeepBeepMeep/Moss

## Resumen

MOSS Image 5B for WanGP es un repositorio de checkpoints preparados para el runtime WanGP (Wan2GP) de DeepBeepMeep, derivados del modelo de generacion de imagenes OpenMOSS MOSS-Image. El modelo base es un transformer de difusion de 5.000 millones de parametros que genera imagenes a partir de prompts en lenguaje natural, etiquetas o layouts JSON experimentales, y se distribuye en dos variantes: Base y SFT (esta ultima ajustada con datos curados a partir de Base). El encoder de texto es un Qwen3.5-9B congelado y separado del transformer de imagenes, y el decodificador VAE proviene del autoencoder pequeno de FLUX.2.

La relevancia de este repositorio es practica: no es un export limpio de Diffusers, sino un empaquetado en el layout de runtime de WanGP con versiones BF16 e INT8 ConvRot, pensado para reducir huella de memoria en inferencia manteniendo los parametros criticos en precision completa. El modelo soporta generacion texto-a-imagen con resoluciones recomendadas de 1 a 2 megapixeles (dimensiones multiplos de 16) y no admite imagenes de referencia ni mascaras de pixeles. El repositorio ocupa 57,7 GB e incluye transformer, encoder de texto, tokenizer, plantilla de chat y VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de imagenes (MOSS-Image) con encoder de texto Qwen3.5-9B congelado y VAE decoder FLUX.2 small |
| Parametros totales | 5B en el transformer de imagenes; el encoder de texto Qwen3.5-9B es adicional y separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (252 matrices cuantizadas por transformer; 248 en el encoder de texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 e INT8 ConvRot) |

## Arquitectura y entrenamiento

El componente principal es un transformer de difusion de 5B parametros que opera sobre representaciones latentes generadas por el VAE decoder de FLUX.2 small. La condicion de texto la aporta un Qwen3.5-9B congelado, del que se omite la torre de vision no utilizada; las filas de query/gate se almacenan en grupos contiguos para la carga en WanGP. El VAE conserva solo el decoder (se omite el encoder de imagenes) y almacena pesos en BF16 con estadisticas de normalizacion en FP32.

El checkpoint SFT se post-entrena a partir de Base sobre datos curados. Ninguno de los dos checkpoints esta destilado por pasos, por lo que la generacion requiere el ciclo completo de muestreo (50 pasos en la configuracion recomendada). La cuantizacion INT8 ConvRot cuantiza 252 matrices del transformer manteniendo el resto de parametros en BF16 y las escalas de cuantizacion en FP32; el encoder de texto cuantiza 248 matrices. Los autores advierten que la cuantizacion puede alterar la composicion o el lettering respecto a BF16.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, etiquetas o layouts JSON experimentales.
- Generacion guiada por layout: cajas de objetos y texto que orientan la composicion.
- Renderizado de texto visible en la imagen (lettering), con variabilidad en la colocacion.
- Prompt Helper para editar texto y cajas de objetos; el enhancer de layout usa el tamano de lienzo seleccionado.
- Resoluciones de 1 a 2 megapixeles recomendadas, con dimensiones multiplas de 16 (punto de partida: 1024 x 1024).
- No soporta imagenes de referencia ni mascaras de pixeles en estas versiones.
- No dispone de tool calling, agentes ni modo de razonamiento (es un modelo de difusion, no un LLM conversacional).

## Casos de uso

- Generacion de posters y material grafico: con 1024 x 1024, 50 pasos, guidance 3 y shift 5 se obtienen posters completos; el soporte de lettering y cajas de layout permite controlar titulares y disposicion de elementos.
- Prototipado de composiciones con layout JSON: disenadores pueden definir cajas de objetos y texto para explorar variantes de composicion antes de producir la pieza final.
- Creacion de ilustraciones para articulos y blogs: el modelo genera imagenes a partir de prompts descriptivos en un rango de 1 a 2 megapixeles, adecuado para cabeceras y figuras editoriales.
- Generacion de banners y creatividades publicitarias: el Prompt Helper y el enhancer de layout ajustan el texto y las cajas al lienzo seleccionado, lo que facilita adaptar formatos.
- Integracion en pipelines de WanGP: al estar empaquetado en el layout de runtime de WanGP con descarga automatica y variantes INT8 ConvRot, encaja en flujos de generacion por lotes con menor huella de memoria.
- Experimentacion en investigacion de difusion: las variantes Base y SFT permiten comparar el efecto del post-entrenamiento SFT sobre la misma arquitectura y el mismo encoder de texto.
- Despliegue en entornos con VRAM limitada: la version INT8 ConvRot reduce el peso del transformer y del encoder de texto manteniendo escalas en FP32, util para servidores con GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los formatos BF16 e INT8 se cargaron y perfilaron con WanGP y se comprobaron con generaciones completas de posters de 50 pasos a 1024 pixeles para Base y SFT, sin metricas cuantitativas publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 57,7 GB e incluye transformer (5B), encoder de texto Qwen3.5-9B, VAE y tokenizer en BF16 e INT8 ConvRot; la variante INT8 reduce la huella del transformer y del encoder de texto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el uso de la variante INT8 ConvRot esta orientado a reducir requisitos de memoria, pero no se especifican GPUs concretas.
- Opciones de despliegue: WanGP (Wan2GP), con descarga automatica de checkpoints y seleccion MOSS Image -> 5B -> Base / SFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion de referencia usa 50 pasos a 1024 x 1024, sin destilacion por pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Image 5B (este repo, WanGP) | 5B transformer + Qwen3.5-9B encoder | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (DeepBeepMeep/Moss) |
| OpenMOSS MOSS-Image Base | 5B transformer + Qwen3.5-9B encoder | No disponible | Sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face (OpenMOSS-Team/MOSS-Image-Base) |
| OpenMOSS MOSS-Image SFT | 5B transformer + Qwen3.5-9B encoder | No disponible | Sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face (OpenMOSS-Team/MOSS-Image-SFT) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 ConvRot puede cambiar la composicion o el lettering respecto a BF16; las comprobaciones realizadas no garantizan calidad identica para todos los prompts.
- Las cajas de layout guian la composicion, pero la colocacion del texto y el lettering pueden variar.
- Estas versiones solo soportan texto-a-imagen; no aceptan imagenes de referencia ni mascaras de pixeles.
- No estan destilados por pasos: requieren el ciclo completo de muestreo (50 pasos en la configuracion recomendada), lo que implica mayor coste de inferencia.
- Las dimensiones deben ser multiplas de 16 y se recomienda un rango de 1 a 2 megapixeles.
- El repositorio es un empaquetado para WanGP y no implica el respaldo de OpenMOSS; no es un export sin cambios de un pipeline de Diffusers.
- Riesgo de alucinacion en el texto renderizado y en la fidelidad de la escena: no se documentan evaluaciones cuantitativas al respecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 para los pesos e inferencia de MOSS; el uso de Qwen3.5-9B y del autoencoder de FLUX.2 puede estar sujeto a sus propias condiciones, no detalladas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DeepBeepMeep/Moss
- MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Implementacion de referencia MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- WanGP (Wan2GP): https://github.com/deepbeepmeep/Wan2GP
