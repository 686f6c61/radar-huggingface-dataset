# Clybius/Kroma-Quantizations

## Resumen

Kroma-Quantizations es un repositorio de cuantizaciones en formato ComfyUI del modelo Kroma v0.2, un fine-tune completo de Krea 2 desarrollado por Lodestone-Rock y distribuido por el usuario Clybius. Kroma v0.2 se obtiene mediante fine-tuning completo continuado del checkpoint K2 (Krea 2) que sirvió de base a Kroma v0.1, sin la compresión LoRA de rango 256 empleada en aquella primera versión, y posteriormente se le integra el delta de Krea 2 Turbo como un LoRA de rango 512. El resultado es un modelo de difusión texto-a-imagen optimizado para muestreo con pocos pasos.

El repositorio no contiene pesos en precisión completa, sino ficheros `.safetensors` cuantizados en distintos formatos compatibles con ComfyUI, con un tamaño total de 57,6 GB. El modelo requiere el text encoder de Krea 2 (una pila Qwen3-VL de 12 capas) y el VAE de Krea 2 como componentes separados, ambos cargados desde ComfyUI con el tipo `krea2`. No es necesario descargar un checkpoint base adicional: el modelo de difusión es el que contiene este repositorio.

La relevancia actual del repositorio reside en que facilita el despliegue de un fine-tune de Krea 2 en entornos ComfyUI de consumo mediante cuantizaciones, con ajustes de muestreo específicos (8-12 pasos, CFG 1,0-1,5, shift 1,15) derivados de la destilación Turbo. La licencia del modelo base es la Krea 2 Community License, mientras que la model card declara MIT para el fine-tune, sin que ello otorgue derechos sobre los pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (fine-tune de Krea 2); detalles de arquitectura no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Formatos ComfyUI en `.safetensors` (variantes no detalladas en la model card); se menciona `kroma-v0.2-turbo.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License (`krea-2-community-license`); la model card declara MIT para el fine-tune, sin derechos sobre los pesos base |
| Formato de pesos | safetensors (cuantizados para ComfyUI) |

## Arquitectura y entrenamiento

Kroma v0.2 es un fine-tune completo de Krea 2. Según la sección de procedencia de la model card, se generó mediante fine-tuning completo continuado del checkpoint K2 detrás de Kroma v0.1, esta vez sin la compresión del delta LoRA de rango 256 que se usó en la release v0.1. Posteriormente se integró el delta de Krea 2 Turbo como un LoRA de rango 512, lo que permite muestrear con ajustes Turbo de pocos pasos.

El pipeline es de difusión texto-a-imagen y depende de dos componentes externos: el text encoder de Krea 2, que la model card describe como una pila Qwen3-VL de 12 capas, y el VAE de Krea 2. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la fusión del delta Turbo como LoRA de rango 512, que habilita la generación en 8-12 pasos con CFG bajo (1,0-1,5) y shift 1,15.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) mediante difusión.
- Muestreo acelerado con ajustes Turbo: 8-12 pasos, CFG 1,0-1,5, shift 1,15.
- Integración nativa con ComfyUI mediante los nodos Load Diffusion Model, Load CLIP (tipo `krea2`), Load VAE, KSampler y VAE Decode.
- Uso del text encoder Qwen3-VL de 12 capas propio de Krea 2.
- Distribución en múltiples cuantizaciones `.safetensors` para adaptarse a distintos presupuestos de VRAM.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado rápido de imágenes en ComfyUI: cargar `kroma-v0.2-turbo.safetensors` como diffusion model, el text encoder `krea2` y el VAE de Krea 2, y generar con 8-12 pasos para iterar conceptos visuales con baja latencia.
- Generación de ilustraciones para blogs y documentación técnica: el fine-tune de Krea 2 permite producir imágenes coherentes con el prompt usando los ajustes Turbo, adecuado para contenido editorial que requiere muchas variaciones.
- Creación de assets para videojuegos o interfaces: con CFG bajo y shift 1,15 se obtienen resultados estables en pocos pasos, útil para generar iconos, fondos y sprites de forma iterativa.
- Exploración artística y estilística: al ser un fine-tune completo sobre Krea 2, permite experimentar con estilos derivados del ajuste sin necesidad de LoRAs adicionales.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones en formato ComfyUI reducen el peso del modelo frente a la precisión completa, facilitando su ejecución en hardware limitado.
- Automatización de pipelines de generación por lotes: la combinación de pocos pasos y CFG bajo reduce el coste computacional por imagen, lo que permite procesar lotes grandes en producción.
- Evaluación comparativa de fine-tunes de Krea 2: el repositorio sirve como referencia para comparar Kroma v0.2 frente al modelo base en tareas de fidelidad al prompt y estética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 57,6 GB en total, pero cada cuantización individual tendrá un tamaño menor no detallado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño de la cuantización elegida, que la model card no especifica.
- Opciones de despliegue: ComfyUI con soporte nativo de Krea 2 (última versión master), text encoder Qwen3-VL de 12 capas y VAE de Krea 2.
- Latencia y throughput estimados: no disponibles; el muestreo Turbo de 8-12 pasos reduce el número de evaluaciones del modelo frente a configuraciones estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kroma v0.2 (este repo) | Fine-tune completo de Krea 2, cuantizado para ComfyUI | no disponible | Krea 2 Community License (fine-tune declarado MIT) | Hugging Face, ComfyUI |
| Krea 2 (base) | Modelo de difusión texto-a-imagen | no disponible | Krea 2 Community License | Hugging Face |
| Kroma v0.1 | Fine-tune de Krea 2 con delta LoRA de rango 256 | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia del modelo base es la Krea 2 Community License, que impone sus propias restricciones; el fine-tune no otorga derechos sobre los pesos base de Krea 2.
- La model card declara MIT para el fine-tune, pero esa declaración no sustituye ni amplía los términos de la licencia de Krea 2.
- Requiere una versión reciente de ComfyUI con soporte nativo de Krea 2; versiones antiguas pueden producir resultados incorrectos.
- Es imprescindible cargar el text encoder con tipo `krea2` (pila Qwen3-VL de 12 capas); un tipo incorrecto degrada la calidad de salida.
- Los ajustes de muestreo Turbo (8-12 pasos, CFG 1,0-1,5, shift 1,15) están destilados y deben respetarse para obtener los mejores resultados.
- No se detallan sesgos conocidos, riesgo de alucinación visual ni limitaciones idiomáticas en la información disponible.
- El repositorio no incluye el text encoder ni el VAE; deben descargarse por separado.
- No se especifican los formatos de cuantización concretos ni sus tamaños individuales, lo que dificulta planificar el uso de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Clybius/Kroma-Quantizations
- Modelo Kroma original: https://huggingface.co/lodestones/Kroma
- Modelo base Krea 2: https://huggingface.co/Krea/Krea-2
- ComfyUI: no disponible en la información proporcionada
