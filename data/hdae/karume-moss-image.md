# hdae/karume-moss-image

## Resumen

Karume-moss-image es una distribución no oficial del modelo de generación de imágenes texto-a-imagen MOSS-Image-SFT, publicada por el usuario hdae. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos existentes al formato de contenedor propietario del runtime de inferencia WebGPU denominado Karume (archivos `.krm`). El modelo subyacente, MOSS-Image, es un transformer de difusión de flujo único (single-stream diffusion transformer) de aproximadamente 5B de parámetros, desarrollado por OpenMOSS, que combina un codificador de texto Qwen3.5-9B con un VAE procedente de FLUX.2.

La relevancia de esta distribución radica en que permite ejecutar un pipeline completo de texto-a-imagen en el navegador, en Node y en Deno mediante WebGPU, sin depender de PyTorch ni de diffusers. Cada etapa (codificador de texto, transformer y VAE) se ejecuta secuencialmente en la GPU, cerrando una antes de abrir la siguiente, lo que reduce el pico de memoria. El repositorio ocupa 13,2 GB e incluye pesos parcialmente cuantizados a int8.

La licencia declarada es Apache 2.0, heredada de los pesos originales, aunque los componentes de Black Forest Labs arrastran políticas de uso adicionales que conviene revisar. El modelo no está afiliado ni respaldado por OpenMOSS, Alibaba Cloud ni Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de flujo único (single-stream diffusion transformer) con codificador de texto Qwen3.5 y VAE FLUX.2 |
| Parametros totales | Aproximadamente 5B en el transformer de difusión; el codificador de texto Qwen3.5-9B se distribuye solo como torre de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Matrices del transformer y del codificador de texto en int8 (una escala por canal de salida); VAE en f32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.krm` (secuencia de partes, la primera con grafo y descriptores); no legible por diffusers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusión de flujo único de unos 5B de parámetros que opera sobre secuencias conjuntas de texto e imagen. El pipeline integra tres componentes: un codificador de texto Qwen3.5-9B (del que solo se redistribuye la torre de texto y su tokenizador), el transformer de difusión MOSS-Image y un decodificador VAE basado en FLUX.2 con el decodificador pequeño de FLUX.2 y estadísticas de normalización por lotes latentes tomadas de FLUX.2-klein-4B. La rama negativa del classifier-free guidance reproduce la del modelo original: el transformer sin el bloque 22 (indexado desde cero), de modo que con guidance 1 no se ejecuta rama negativa.

La conversión realizada por hdae no incluye reentrenamiento ni fine-tuning. Los cambios consisten en el almacenamiento de las matrices del transformer y del codificador de texto en int8, la división del transformer en un grafo de refinado de texto y el grafo de secuencia conjunta (más una copia de este sin el bloque 22 que reutiliza los pesos), la división del decodificador VAE en tres grafos alrededor de su atención central y la conservación únicamente de la torre de texto del codificador. El ruido sembrado lo genera el propio generador de Karume, no el de torch, por lo que una misma semilla no reproduce la imagen del modelo original. El exportador empleado es `karume/0.15.1` y el manifiesto de distribución es `karume.json` (`karume/6`).

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) con el pipeline MOSS-Image.
- Ejecución en navegador, Node y Deno mediante WebGPU, sin PyTorch ni diffusers.
- Ejecución por etapas con cierre secuencial de cada grafo, lo que evita que el codificador de texto y el transformer estén residentes a la vez.
- Decodificación VAE sin mosaico (untiled), como en el modelo original, con un área máxima determinada por el límite de enlace de almacenamiento del dispositivo (aproximadamente 2,8 millones de píxeles con 2 GiB).
- Control de guidance con soporte de rama negativa (classifier-free guidance) y posibilidad de desactivarla con guidance 1.
- Generación de ruido con semilla propia del runtime Karume.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: al ejecutarse íntegramente en el navegador con WebGPU, permite ofrecer generación de imágenes en una aplicación cliente sin enviar prompts a un servidor, lo que resulta adecuado para demos interactivas y herramientas de edición creativa.
- Prototipado rápido de pipelines texto-a-imagen: investigadores que quieran experimentar con MOSS-Image sin montar un entorno PyTorch pueden usar el contenedor Karume en Node o Deno para iterar sobre prompts y parámetros.
- Herramientas de diseño asistido en el navegador: la ejecución local y por etapas permite integrar la generación de bocetos o variaciones visuales en editores web, con la ventaja de que los datos del usuario no salen del dispositivo.
- Evaluación comparativa de runtimes WebGPU: sirve como caso de prueba para medir latencia, uso de memoria y límites de tamaño de imagen en distintos dispositivos, dado que el área máxima depende del límite de almacenamiento del dispositivo.
- Generación de ilustraciones para documentación técnica o material divulgativo en entornos con restricciones de conectividad, donde no se dispone de acceso a APIs en la nube.
- Investigación sobre cuantización int8 en difusión: al conservar el VAE en f32 y cuantizar transformer y codificador de texto, permite estudiar el impacto de la cuantización en la calidad de imagen dentro de un runtime concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 13,2 GB y la ejecución es por etapas, por lo que el pico de memoria corresponde a la etapa activa (codificador de texto, transformer o VAE), no al conjunto completo.
- El área máxima de imagen aceptada depende del límite de enlace de almacenamiento del dispositivo: aproximadamente 2,8 millones de píxeles con 2 GiB.
- GPU recomendadas: no disponible. Al requerir WebGPU, es necesario un dispositivo con soporte WebGPU (navegadores modernos, Node con implementación WebGPU inyectada, Deno).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime Karume (navegador, Node y Deno con WebGPU). No es compatible con diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Karume-moss-image (esta distribución) | ~5B en transformer + Qwen3.5-9B como codificador de texto | No disponible | `.krm` (Karume) | Apache 2.0 | Sí, vía WebGPU |
| OpenMOSS-Team/MOSS-Image-SFT (original) | ~5B en transformer + Qwen3.5-9B | No disponible | Pesos originales (no especificado) | Apache 2.0 | No documentado |
| black-forest-labs/FLUX.2-klein-4B | 4B (según nombre) | No disponible | No disponible | Apache 2.0 con políticas de uso adicionales | No documentado |

La comparación se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Distribución no oficial: no está afiliada ni respaldada por OpenMOSS, Alibaba Cloud ni Black Forest Labs.
- No es legible por diffusers: utiliza un contenedor propio con grafo embebido y requiere un lector que implemente `moss-image/1`.
- La semilla no reproduce la imagen del modelo original, ya que el generador de ruido es propio de Karume.
- El VAE se decodifica sin mosaico, lo que limita el área máxima de imagen según el límite de almacenamiento del dispositivo.
- Solo se redistribuye la torre de texto del codificador Qwen3.5 y únicamente la ruta de decodificación del VAE; el codificador VAE no está incluido.
- Los componentes de Black Forest Labs remiten a políticas de uso adicionales (FLUX Non-Commercial License para usuarios de pesos abiertos no comerciales, términos de servicio y política de uso) que prohíben la generación de contenido ilegal, difamatorio o abusivo; conviene revisarlas antes de un uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma en la información disponible.
- El repositorio no registra descargas ni likes, lo que dificulta evaluar su adopción y madurez.

## Enlaces

- Hugging Face: https://huggingface.co/hdae/karume-moss-image
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Codificador de texto Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Decodificador FLUX.2 small: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Informe técnico de MOSS-Image: https://arxiv.org/abs/2610.23374
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
