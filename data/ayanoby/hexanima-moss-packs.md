# ayanoby/hexanima-moss-packs

## Resumen

HexAnima: MOSS-Image pack es un conjunto de pesos convertidos y empaquetados para ejecutar generación de texto a imagen en la NPU Hexagon de los SoC Qualcomm Snapdragon 8 Gen 1 y 8+ Gen 1. Lo publica el desarrollador independiente ayanoby como parte del proyecto HexAnima, una aplicación Android de código abierto que descarga los ficheros uno a uno con reanudación y verificación sha256 mediante un `manifest.json`. No es un modelo entrenado desde cero: es una redistribución adaptada de MOSS-Image 5B (variante SFT, cuantizada Q5_K_XL y con el adaptador de 4 pasos rapid-moss), combinada con el codificador de texto Qwen3.5-9B y el decodificador VAE pequeño de FLUX.2.

El paquete resuelve un problema muy concreto: llevar un pipeline de difusión de varios componentes a hardware móvil con aceleración NPU, algo que los formatos estándar (safetensors, GGUF para CPU/GPU) no cubren. El repositorio ocupa 20,6 GB, aunque el conjunto de pesos descargable ronda los 14 GB según el autor: 6,2 GB de codificador de texto, 5,7 GB de DiT, 0,6 GB de embeddings de tokens, 0,2 GB de glue, 0,4 GB de refiner y unos 70 MB de contextos VAE por tamaño de imagen.

Es relevante ahora porque demuestra una vía práctica de inferencia de difusión en teléfonos de gama alta de 2022 en adelante, con licencia Apache-2.0 en todos los componentes. La contrapartida es que los ficheros están atados a la app HexAnima y no son utilizables con otras herramientas, lo que limita su valor fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-imagen: DiT MOSS-Image 5B (SFT) con adaptador de 4 pasos, codificador de texto Qwen3.5-9B, decodificador VAE FLUX.2 small, refiner y embeddings de tokens |
| Parametros totales | 5B en el DiT (MOSS-Image); el codificador de texto Qwen3.5-9B anade 9B; total del pipeline no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_XL en el DiT; cuantizacion del resto de componentes no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Empaquetado propietario para la app HexAnima (descarga via `manifest.json` con verificacion sha256); no compatible con otros runners |
| Tamano del repo | 20,6 GB (pesos descargables ~14 GB segun el autor) |
| Hardware objetivo | NPU Hexagon de Qualcomm Snapdragon 8 Gen 1 y 8+ Gen 1 |
| Modelos base | OpenMOSS-Team/MOSS-Image-SFT, darask0/MOSS-Image_4-step_adapter_lora, Qwen/Qwen3.5-9B, black-forest-labs/FLUX.2-small-decoder |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: ensambla componentes preentrenados. El núcleo generativo es MOSS-Image 5B en su variante SFT, un transformer de difusión (DiT) sobre el que se aplica el adaptador LoRA de 4 pasos rapid-moss de darask0, que reduce el número de pasos de muestreo necesarios. La codificación del prompt corre a cargo de Qwen3.5-9B, un modelo de lenguaje de 9B parámetros, y la decodificación latente a imagen usa el VAE pequeño de FLUX.2. Se añaden además un refiner de 0,4 GB y embeddings de tokens de 0,6 GB.

La innovación técnica no está en el entrenamiento sino en la conversión y el empaquetado para la NPU Hexagon: los pesos se reorganizan y cuantizan (DiT en Q5_K_XL) para ejecutarse en el acelerador neural de los Snapdragon 8 Gen 1 y 8+ Gen 1, con ficheros separados por componente y contextos VAE precalculados por resolución (unos 70 MB cada uno). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los modelos base, ya que la model card no los detalla.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante un pipeline de difusión completo.
- Muestreo rápido en 4 pasos gracias al adaptador rapid-moss, pensado para reducir latencia en móvil.
- Comprensión de prompts en lenguaje natural a través del codificador Qwen3.5-9B, con la calidad de seguimiento de instrucciones que aporte ese modelo.
- Refinado posterior de la imagen generada mediante el componente refiner incluido en el paquete.
- Ejecución acelerada en NPU Hexagon de Snapdragon 8 Gen 1 y 8+ Gen 1, con descarga por componentes y verificación de integridad sha256.
- Soporte de varios tamaños de imagen mediante contextos VAE específicos por resolución.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; es un pipeline exclusivamente generativo de imagen.

## Casos de uso

- Generación de imágenes offline en Android: la app HexAnima descarga los pesos y ejecuta el pipeline en la NPU del teléfono, permitiendo crear imágenes sin conexión ni coste por API en dispositivos Snapdragon 8 Gen 1 o 8+ Gen 1.
- Prototipado de aplicaciones móviles de IA generativa: un desarrollador puede usar el paquete como referencia para integrar difusión en una app Android con aceleración NPU, estudiando la estructura de componentes y el manifiesto de descarga.
- Investigación sobre inferencia en NPU: sirve para medir latencia, consumo y calidad de un pipeline DiT de 5B cuantizado en Hexagon, comparándolo con ejecuciones en CPU o GPU móvil.
- Creación de contenido en campo: periodistas, diseñadores o técnicos que trabajan sin conectividad pueden generar ilustraciones o borradores visuales directamente en el dispositivo.
- Demostraciones y docencia: el proyecto permite mostrar en un teléfono cómo funcionan por dentro un codificador de texto, un DiT y un VAE, con ficheros separados y verificables.
- Pruebas de cuantización Q5_K_XL en difusión: útil para evaluar la pérdida de calidad frente a pesos sin cuantizar en un entorno de recursos muy limitados.
- Base para adaptaciones a otros SoC: el enfoque de empaquetado y los scripts del repositorio HexAnima pueden servir de punto de partida para portar pipelines similares a otras NPU móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), latencia ni throughput en el hardware objetivo.

## Requisitos de hardware

- NPU Hexagon de Qualcomm Snapdragon 8 Gen 1 o 8+ Gen 1; no se documenta compatibilidad con otros SoC.
- Almacenamiento: aproximadamente 14 GB de pesos descargables, dentro de un repositorio de 20,6 GB; se recomienda espacio libre adicional para la descarga por componentes con reanudación.
- Memoria: no disponible; el pipeline completo (codificador de texto de 6,2 GB, DiT de 5,7 GB, refiner, VAE) excede con claridad la RAM de un móvil si se carga entero, por lo que la app presumiblemente gestiona la carga por etapas, aunque el autor no lo detalla.
- No cabe en GPU de consumo convencionales como RTX 4090 mediante los runners habituales, porque el formato es propietario y no se puede cargar con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante la app HexAnima (https://github.com/ayanoby/hexanima) en Android.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| HexAnima: MOSS-Image pack | DiT 5B + codificador 9B | no disponible | Apache-2.0 | Solo app HexAnima en NPU Hexagon | Paquete convertido, no usable con otros runners |
| MOSS-Image 5B (SFT) | 5B (DiT) | no disponible | no disponible en la informacion | Difusion estandar en GPU | Modelo base sin conversion a NPU |
| FLUX.2 small | no disponible | no disponible | no disponible en la informacion | GPU con runners de difusion | Aporta solo el decodificador VAE en este paquete |
| Qwen3.5-9B | 9B | no disponible | no disponible en la informacion | vLLM, llama.cpp y similares | Usado aqui como codificador de texto |

La comparación directa con otros pipelines móviles de difusión no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros no son utilizables con otras herramientas distintas de la app HexAnima; no hay pesos en safetensors ni GGUF estándar.
- Compatibilidad restringida a Snapdragon 8 Gen 1 y 8+ Gen 1; no se documentan otros dispositivos.
- La cuantización Q5_K_XL del DiT puede degradar la calidad de imagen frente a los pesos originales; no se aportan métricas.
- No se documentan sesgos, pero al heredar los modelos base (MOSS-Image, Qwen3.5-9B, FLUX.2) arrastra los sesgos de sus datos de entrenamiento, no analizados en la model card.
- Riesgo de alucinación visual y de prompts mal interpretados, habitual en pipelines de difusión, sin evaluación publicada.
- Idiomas soportados no disponibles; el comportamiento multilingüe del codificador de texto en este contexto no está verificado.
- Licencia Apache-2.0 en todos los componentes según el autor, pero conviene revisar `NOTICE.md` y las licencias de los modelos base antes de uso comercial.
- Proyecto independiente y no oficial, sin afiliación con los autores de los modelos base; soporte y mantenimiento no garantizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ayanoby/hexanima-moss-packs
- Aplicación HexAnima: https://github.com/ayanoby/hexanima
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Adaptador de 4 pasos: https://huggingface.co/darask0/MOSS-Image_4-step_adapter_lora
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-9B
- Decodificador VAE: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
