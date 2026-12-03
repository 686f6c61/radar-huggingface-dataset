# LlamaPal/FLUX.2-klein-4B-GGUF

## Resumen

FLUX.2 [klein] 4B es un modelo de generación de imágenes texto-a-imagen desarrollado por Black Forest Labs (BFL), sucesor de la familia FLUX.1. La variante "klein" es la versión compacta de la familia FLUX.2, con aproximadamente 3.875 millones de parámetros, pensada para ejecutarse en hardware modesto manteniendo la calidad del pipeline FLUX. Esta ficha concreta, publicada por LlamaPal, no es un modelo original sino un espejo en formato GGUF preparado para su uso offline en Android dentro de la aplicación LlamaPal Studio.

El repositorio empaqueta cuatro artefactos byte-idénticos a sus fuentes originales: el modelo de difusión `flux-2-klein-4b-Q4_0.gguf` (derivado de black-forest-labs/FLUX.2-klein-4B vía leejet), un LLM auxiliar Qwen3-4B-Instruct-2507 en Q3_K_S para el prompt, el decodificador VAE pequeño de FLUX.2 y el autoencoder TAEF2. El objetivo es ofrecer un paquete de generación de imágenes y reestilizado fotográfico completamente offline en dispositivos móviles mediante stable-diffusion.cpp.

La relevancia de este repositorio radica en la cuantización Q4_0 del modelo de difusión, que reduce el peso a unos 4,6 GB totales del repo y permite inferencia en teléfonos Android de gama alta sin conexión. La licencia Apache-2.0 (y MIT para TAEF2) facilita su redistribución, aunque el modelo subyacente hereda las condiciones de BFL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (FLUX.2) texto-a-imagen; pipeline con VAE y TAEF2 |
| Parametros totales | 3.875.544.576 (modelo de difusión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q4_0 (modelo de difusión); Q3_K_S (LLM auxiliar Qwen3-4B) |
| Idiomas soportados | No disponible (prompts de texto; el LLM auxiliar soporta multilingüe) |
| Licencia | Apache-2.0 (TAEF2: MIT) |
| Formato de pesos | GGUF (modelo y LLM), safetensors (VAE y TAEF2) |

## Arquitectura y entrenamiento

El modelo principal es FLUX.2 [klein] 4B, un modelo de difusión de la familia FLUX.2 de Black Forest Labs. Se desconoce en la información disponible el detalle exacto de la arquitectura interna (tipo de transformer de difusión, mecanismo de atención, esquema de flow matching), así como el número de tokens de entrenamiento, la composición del dataset y si hubo etapas de RLHF o ajuste por preferencias. La información proporcionada no incluye la model card original de BFL, solo la del espejo GGUF.

El pipeline empaquetado combina el modelo de difusión cuantizado con un decodificador VAE pequeño de FLUX.2 (`flux2_small_vae.safetensors`) y el autoencoder TAEF2 (`taef2.safetensors`, de Ollin Boer Bohan), que permite decodificación rápida de latentes. Además incluye Qwen3-4B-Instruct-2507 en Q3_K_S como LLM auxiliar, presumiblemente para expansión o refinado de prompts. La cuantización Q4_0 del modelo de difusión es la innovación práctica clave para habilitar inferencia en Android vía stable-diffusion.cpp.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts descriptivos.
- Reestilizado fotográfico (photo-restyle) según la descripción del bundle.
- Ejecución completamente offline en dispositivos Android mediante stable-diffusion.cpp.
- Integración con la aplicación LlamaPal Studio (Google Play).
- Uso de Qwen3-4B-Instruct-2507 como LLM auxiliar para procesamiento de prompts.
- Decodificación acelerada con TAEF2 y VAE pequeño de FLUX.2.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo thinking en la información disponible.

## Casos de uso

- Generación de imágenes offline en Android: el bundle está diseñado para ejecutarse sin conexión en teléfonos de gama alta, usando el GGUF Q4_0 con stable-diffusion.cpp, útil en entornos sin red o con privacidad estricta.
- Reestilizado fotográfico en el dispositivo: la app LlamaPal permite transformar fotos existentes con estilos concretos sin subir imágenes a la nube, lo que protege datos personales.
- Prototipado de ilustraciones en movilidad: artistas y diseñadores pueden iterar prompts en el teléfono para explorar composiciones antes de pasar a un pipeline de mayor calidad en escritorio.
- Educación y demos de IA generativa: permite mostrar generación de imágenes en dispositivos sin GPU dedicada, útil en talleres o aulas con hardware limitado.
- Desarrollo de apps Android con IA embebida: sirve como referencia para integrar stable-diffusion.cpp y GGUF en aplicaciones móviles con licencia permisiva.
- Redistribución en productos derivados: al ser Apache-2.0 (con TAEF2 en MIT), el bundle puede incorporarse en aplicaciones comerciales siempre que se respeten las atribuciones y la licencia del modelo subyacente.
- Pruebas de cuantización y rendimiento: útil para evaluar la calidad de FLUX.2 en Q4_0 frente a pesos completos en entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 4,6 GB; el modelo de difusión Q4_0 ronda los 2-2,5 GB, más el VAE, TAEF2 y el LLM auxiliar Q3_K_S (aproximadamente 1,8 GB). En conjunto, se requiere en torno a 4-6 GB de memoria disponible para cargar el pipeline completo.
- GPU recomendadas: no se especifican; el destino principal es Android con aceleración por GPU móvil (Adreno, Mali) o CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, etc.) ejecutando el GGUF vía stable-diffusion.cpp.
- Opciones de despliegue: stable-diffusion.cpp (principal), llama.cpp para el LLM auxiliar; no se documenta soporte de vLLM, TGI ni Ollama para el modelo de difusión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B (este, Q4_0) | 3.875 M | No aplica | Apache-2.0 | GGUF | Enfoque móvil/offline |
| FLUX.2-klein-4B (original BFL) | 3.875 M | No aplica | Apache-2.0 | safetensors | Pesos completos, mayor calidad |
| FLUX.1 [schnell] | ~12 B | No aplica | Apache-2.0 | safetensors/GGUF | Mayor tamaño, más VRAM |
| Stable Diffusion 3.5 Medium | ~2,5 B | No aplica | Stability Community | safetensors/GGUF | Alternativa compacta |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de calidad frente a los pesos completos de FLUX.2-klein-4B; no se documenta la magnitud de la degradación.
- Es un espejo de terceros: el mantenimiento y las actualizaciones dependen de LlamaPal, no de Black Forest Labs.
- La licencia Apache-2.0 aplica al bundle, pero el uso del modelo subyacente FLUX.2 debe respetar las condiciones de BFL; conviene revisar la licencia original antes de uso comercial.
- TAEF2 se distribuye bajo MIT, con obligación de mantener el aviso de copyright.
- No se documentan sesgos específicos, pero los modelos de difusión de esta familia pueden reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinación visual: generación de detalles inconsistentes, texto mal renderizado o anatomías incorrectas, habitual en modelos de difusión compactos.
- El rendimiento en Android depende del SoC y de la memoria disponible; no se garantiza ejecución en todos los dispositivos.
- No se especifican idiomas de prompt soportados; el LLM auxiliar Qwen3 sí es multilingüe, pero el modelo de difusión suele estar optimizado para inglés.
- No hay información sobre el dataset de entrenamiento ni sobre filtros de seguridad aplicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LlamaPal/FLUX.2-klein-4B-GGUF
- Modelo original BFL: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- GGUF upstream (leejet): https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF
- Decodificador VAE pequeño: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- TAEF2: https://huggingface.co/madebyollin/taef2
- Qwen3-4B-Instruct-2507 (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Qwen3-4B-Instruct-2507 (original): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- LlamaPal: https://llamapal.cc/
- Google Play: https://play.google.com/store/apps/details?id=com.vishistv.llamapal
