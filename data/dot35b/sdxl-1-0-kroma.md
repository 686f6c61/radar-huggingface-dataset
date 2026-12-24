# dot35b/SDXL-1.0-Kroma

## Resumen

SDXL-1.0-Kroma es una conversión del modelo de difusión `stabilityai/stable-diffusion-xl-base-1.0` (SDXL 1.0) preparada por el usuario dot35b para la aplicación Metheus (antes Kroma), que ejecuta modelos de generación de imagen en la NPU de teléfonos con procesador Snapdragon. No es un modelo nuevo ni un fine-tuning: los pesos originales de Stability AI se han reempaquetado en el formato interno del motor Metheus (principalmente ONNX) y en variantes cuantizadas de 8 y 4 bits.

El problema que resuelve es la distribución y carga de SDXL en un motor de inferencia móvil concreto, no una mejora de capacidades generativas. El repositorio pesa 8,3 GB y se publicó el 24 de diciembre de 2026 con 0 descargas y 0 «likes», lo que indica que es un artefacto de soporte a la aplicación y no un modelo de propósito general para la comunidad.

Es relevante únicamente para quien use Metheus, porque la model card advierte explícitamente de que la disposición de los ficheros está pensada para ese motor y no para otras herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (U-Net) propia de SDXL 1.0, con codificador de texto doble; pesos almacenados en formato del motor Metheus |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a SDXL 1.0: U-Net de ~2,6 mil millones, mas codificadores de texto y VAE) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (generacion de imagen condicionada por prompt de texto; no disponible) |
| Tipos de cuantizacion | fp16 (en carpeta `transformer`), 8 bits (`transformer_q8`) y 4 bits (`transformer_q4`); los bloques restantes se comparten con fp16. `text_encoder` y `text_encoder_q8` |
| Idiomas soportados | No disponibles en la informacion proporcionada (el prompt textual depende del codificador de texto de SDXL 1.0, predominantemente ingles) |
| Licencia | CreativeML Open RAIL++-M (etiquetada como `openrail++`) |
| Formato de pesos | ONNX y disposicion propia del motor Metheus; no utilizable directamente en otros runners |

## Arquitectura y entrenamiento

El modelo base es SDXL 1.0 de Stability AI: una arquitectura de difusión latente con U-Net y dos codificadores de texto (CLIP-L y OpenCLIP-bigG), más un VAE para pasar entre espacio latente y píxeles. La conversión de dot35b no altera esa arquitectura, sino que reempaqueta los pesos en el esquema de bloques de Metheus y añade variantes cuantizadas a 8 y 4 bits para reducir el consumo en NPU.

La model card no aporta datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o ajuste por preferencias). Todo el entrenamiento corresponde al modelo original de Stability AI; la única intervención aquí es de conversión numérica y reordenación de tensor/tensor blocks, sin información sobre calibración de cuantización ni técnica empleada. La carpeta `extra` no se describe.

## Capacidades

- Generación de imagen a partir de prompt de texto (text-to-image), heredada de SDXL 1.0.
- Carga selectiva de precisión: fp16, 8 bits o 4 bits según el formato elegido en la pantalla de descarga de la app.
- Ejecución en la NPU de SoC Snapdragon a través de Metheus.
- No se documentan capacidades de img2img, inpainting, controlnet, altoresolución por tiles u otras.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplicable a un modelo de difusión).
- No se documenta capacidad multilingüe explícita.

## Casos de uso

- Generación de imágenes en dispositivo en la aplicación Metheus: el usuario introduce un prompt y el motor carga `transformer_q8` o `transformer_q4` según el formato escogido en el listado de descarga, lo que permite generar ilustraciones sin servidor.
- Prototipado de IU para teléfonos: usar el modelo como generador de fondos o assets desde la propia app, aprovechando que ya está empaquetado para la NPU.
- Evaluación del motor Metheus: comparar salida de `transformer` fp16 frente a `transformer_q8` y `transformer_q4` para medir pérdida de fidelidad por cuantización en NPU.
- Demostraciones offline: generación de imágenes sin conexión en dispositivos Snapdragon, descargando el paquete (8,3 GB) una sola vez.
- Investigación sobre cuantización de modelos de difusión en hardware móvil: el repositorio ofrece tres niveles de precisión del mismo modelo base para experimentos controlados.
- Inventario de artefactos para distribución móvil: verificar tamaños, bloques compartidos y empaquetado ONNX para reprodu cir el proceso sobre otros modelos de la familia SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Diseñado para ejecutarse en la NPU de teléfonos con SoC Snapdragon mediante Metheus; no hay datos publicados de latencia ni throughput.
- VRAM/RAM estimada: no disponible en la informacion proporcionada. Como referencia, el repositorio completo pesa 8,3 GB y la variante fp16 del U-Net domina ese tamaño; las variantes q8 y q4 reducen el bloque `transformer`.
- GPU recomendadas: no aplica en su caso de uso principal (NPU móvil). Técnicamente, el peso original de SDXL 1.0 suele ejecutarse en GPU con 8-12 GB de memoria, pero los ficheros aquí reempaquetados no están pensados para otros runners.
- Compatibilidad con GPU consumer: no disponible y no previsto; la model card indica que no deben cargarse en otro software.
- Opciones de despliegue: aplicación Metheus (descarga automática de los ficheros). vLLM, llama.cpp, Ollama y TGI no están soportados por la disposición de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Render | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dot35b/SDXL-1.0-Kroma | No disponible (base SDXL 1.0, U-Net ~2,6 mil millones) | No aplica | Heredado de SDXL 1.0; sin datos de la conversión | CreativeML Open RAIL++-M | ONNX / disposición Metheus; 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | No disponible | No aplica | Modelo de referencia SDXL 1.0 | CreativeML Open RAIL++-M | safetensors/diffusers; ampliamente usada |
| SDXL 1.0 Refiner (stabilityai) | No disponible | No aplica | Paso de refinado opcional sobre SDXL 1.0 | CreativeML Open RAIL++-M | safetensors/diffusers |

## Limitaciones y advertencias

- Los ficheros están reorganizados en el formato de Metheus y no están destinados a cargarse en otras herramientas (indicación literal de la model card).
- Licencia CreativaML Open RAIL++-M: aplica restricciones de uso a cualquier salida generada, heredadas de SDXL 1.0. Debe revisarse `LICENSE` y `NOTICE` antes de uso comercial.
- Metheus es un proyecto independiente y no cuenta con respaldo ni aprobación de Stability AI.
- No se documenta el efecto de la cuantización q8/q4 sobre la calidad de imagen; no hay métricas (FID, CLIP score ni similar).
- Herencia de SDXL 1.0: sesgos en la representación de personas y capacidad limitada para prompts con poca presencia en los datos de entrenamiento; riesgo de reproducir estereotipos.
- Repositorio sin descargas ni validación comunitaria registrada; la conversión es obra de un único autor y sin pruebas publicadas.
- Idiomas soportados no documentados; el prompt revelará el comportamiento típico del codificador de texto de SDXL 1.0, más preciso en inglés.
- No se especifica la función de la carpeta `extra` ni la componencia de bloques compartidos entre `transformer_q8`/`transformer_q4` y el `transformer` fp16.

## Enlaces

- https://huggingface.co/dot35b/SDXL-1.0-Kroma
- https://github.com/Pixfanthav/Metheus
- https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
