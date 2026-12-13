# ling0322/libwaifu-krea2-turbo

## Resumen

libwaifu-krea2-turbo es una conversión del modelo de generación de imágenes Krea 2 Turbo (desarrollado por Krea) al formato de paquete que consume la librería libwaifu, escrita en Rust por el autor ling0322. No se trata de un modelo nuevo ni de un reentrenamiento: son los mismos pesos de Krea 2 Turbo reorganizados en un manifiesto YAML con sus partes asociadas, de modo que el denoiser, el codificador de texto (la mitad lingüística de Qwen3-VL), el autoencoder de Qwen-Image y el tokenizador viajan juntos y no requieren descargas adicionales para generar imágenes.

El modelo subyacente es un text-to-image destilado para ocho pasos de muestreo sin guidance, lo que lo sitúa en la categoría de difusión rápida orientada a producción. El paquete se ofrece en dos variantes: una en float16 de unos 33,8 GB en disco y otra con las matrices en E4M3 (fp8) de unos 17,3 GB, lo que reduce a la mitad el espacio necesario a cambio de un error medible en la trayectoria de muestreo.

Su relevancia es doble: por un lado, da acceso a Krea 2 Turbo desde un stack nativo en Rust sin depender de diffusers; por otro, documenta de forma cuantitativa la fidelidad numérica frente a la implementación de referencia, algo poco habitual en conversiones de pesos. La licencia es la Krea 2 Community License, con umbral de ingresos para uso comercial y obligación de filtrado de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (denoiser) con codificador de texto Qwen3-VL (mitad lingüística) y autoencoder de Qwen-Image; detalles internos de bloques no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no se documenta ventana de texto) |
| Tipos de cuantizacion | float16 (paquete completo) y fp8 E4M3 con una escala por tensor (matrices), resto en float16 |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | paquete libwaifu: manifiesto YAML más partes de pesos; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del denoiser (número de bloques, tipo de atención, dimensión latente). Lo que sí se especifica es la composición del paquete: un denoiser de difusión, un codificador de texto basado en la mitad lingüística de Qwen3-VL, un autoencoder heredado de Qwen-Image y el tokenizador correspondiente. El modelo está destilado para ocho pasos de muestreo sin guidance; el propio paquete declara esta configuración en su bloque `suggested`, y la model card advierte que treinta pasos con guidance cinco (la configuración típica de SDXL) producen una imagen quemada con cuatro veces más coste computacional.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al ser un modelo de difusión, esos términos no aplican directamente. La innovación destacable de esta ficha no está en el entrenamiento sino en la conversión: la model card incluye una comparación numérica frente a `Krea2Pipeline` de diffusers sobre la misma trayectoria real de ocho pasos, con estados del codificador, un paso de denoising, la decodificación del autoencoder y el resultado extremo a extremo. Para el paquete float16, el error observado se atribuye principalmente a la diferencia entre tipos float más que a la conversión en sí.

## Capacidades

- Generación de imágenes a partir de prompts de texto en inglés.
- Muestreo destilado en ocho pasos sin guidance, lo que reduce el coste por imagen frente a pipelines de 20-30 pasos.
- Paquete autocontenido: denoiser, codificador de texto, autoencoder y tokenizador en un único manifiesto, sin dependencias externas de pesos.
- Dos variantes de precisión intercambiables (float16 y fp8) con el mismo código de carga.
- Integración nativa con la librería libwaifu en Rust, con API de manifiesto y generación (`Manifest::open`, `Krea2::from_manifest`, `model.generate`).
- Uso desde línea de comandos mediante `waifu draw -m krea2-turbo.yaml`.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con ocho pasos sin guidance, el modelo permite iterar sobre prompts en segundos y evaluar composiciones antes de comprometerse a un render de mayor calidad con otro pipeline.
- Integración en aplicaciones de escritorio o herramientas nativas en Rust: al exponer una API de manifiesto y carga en dispositivo (CUDA), encaja en software que no quiere arrastrar un stack de Python y diffusers.
- Servicios de generación de imágenes con restricciones de almacenamiento: la variante fp8 de 17,3 GB reduce el espacio en disco y la huella de memoria a costa de un error de trayectoria mayor, adecuada cuando el hardware es el límite y no la fidelidad pixel a pixel.
- Generación de arte conceptual y variaciones de personaje: el modelo base Krea 2 Turbo está orientado a ilustración; este paquete permite producir borradores de personajes y escenas para revisión humana.
- Investigación sobre conversión de pesos y fidelidad numérica: la model card publica errores medidos frente a diffusers, lo que lo convierte en un caso de estudio para validar conversiones float16/fp8 en modelos de difusión.
- Pipelines de contenido con filtrado obligatorio: la licencia exige despliegue con content filtering, de modo que encaja en entornos donde ya existe una capa de moderación de prompts y salidas.
- Pruebas de regresión visual en CI: al ser determinista en su configuración recomendada y estar empaquetado con todas sus partes, puede usarse para comparar salidas entre versiones de la librería o del hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye una tabla de fidelidad numérica frente a la implementación de referencia de diffusers, medida sobre una trayectoria real de ocho pasos:

| Metrica | Paquete float16 | Paquete fp8 |
|---|---|---|
| Doce estados del codificador muestreados | 1,06e-2 | 4,93e-2 |
| Un paso de denoising | 3,60e-2 | 5,02e-2 |
| Decodificacion del autoencoder | 1,72e-3 | igual (no cuantizado) |
| Ocho pasos, extremo a extremo | 9,94e-2 | 3,51e-1 |

Como control, la propia ejecución float16 frente a bfloat16 de la referencia mueve el mismo paso de denoising 3,51e-2, y el autoencoder a ancho completo coincide con la referencia hasta 1,9e-6.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, el paquete float16 ocupa 33,8 GB en disco y el fp8 17,3 GB; la carga completa en dispositivo requiere memoria al menos del orden del tamaño del paquete, más el espacio de activaciones y latentes.
- GPU recomendadas: la model card solo menciona `Device::Cuda` en el ejemplo de Rust; no se especifican modelos concretos (A100, H100, RTX 4090) ni cantidades de memoria.
- GPU de consumo: no confirmado. El paquete fp8 de 17,3 GB podría situarse en el rango de GPUs de consumo de 24 GB, pero la información disponible no lo garantiza.
- Opciones de despliegue: librería libwaifu (Rust) y su CLI `waifu draw`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de este formato.
- Latencia y throughput: no disponibles. Solo se indica que la configuración de ocho pasos sin guidance es aproximadamente cuatro veces más barata que treinta pasos con guidance cinco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libwaifu-krea2-turbo (este) | no disponible | no disponible | ocho pasos sin guidance; error extremo a extremo 9,94e-2 (fp16) frente a diffusers | Krea 2 Community License | Hugging Face, formato libwaifu |
| krea/Krea-2-Turbo (original) | no disponible | no disponible | referencia de diffusers | Krea 2 Community License | Hugging Face, pesos originales |
| SDXL (referencia de la model card) | no disponible en esta ficha | no disponible | requiere ~30 pasos con guidance 5 | licencia abierta de Stability | amplia |

La model card solo establece comparaciones cualitativas con SDXL (configuración de muestreo) y cuantitativas con la implementación de diffusers de Krea 2 Turbo. No se dispone de datos de otros modelos de difusión rápida para una comparación rigurosa.

## Limitaciones y advertencias

- Es una copia modificada de los pesos originales: no es un producto oficial de Krea ni está respaldado por Krea.
- La licencia Krea 2 Community License permite uso comercial solo por debajo del umbral de ingresos de la sección 2.3, y la sección 4.2 exige que todo despliegue de estos pesos incluya filtrado de contenido.
- Solo soporta inglés; no se documentan otros idiomas.
- El paquete fp8 introduce un error notablemente mayor: aproximadamente cinco veces más error en el codificador de texto y una trayectoria de ocho pasos mediblemente distinta (3,51e-1 frente a 9,94e-2). No debe elegirse cuando la fidelidad visual sea prioritaria.
- Usar la configuración de SDXL (treinta pasos, guidance cinco) produce imágenes quemadas; hay que respetar los ocho pasos sin guidance.
- No se documentan sesgos del modelo base ni tasas de alucinación; al ser un generador de imágenes, el riesgo relevante es la generación de contenido inapropiado, mitigado por el filtrado exigido por licencia.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el autor no ofrece garantías de mantenimiento.
- No hay información sobre requisitos mínimos de VRAM ni sobre latencia real en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ling0322/libwaifu-krea2-turbo
- Modelo base original: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio de libwaifu: https://github.com/ling0322/libwaifu
- Documentación de la arquitectura Krea 2 en libwaifu: `docs/krea2.md` del repositorio anterior
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Política de uso aceptable: https://www.krea.ai/krea-2-use-policy
