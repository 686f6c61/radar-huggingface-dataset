# naegae/KSRRangPhoto-FLUX2-LiteRT

## Resumen

KSRRangPhoto-FLUX2-LiteRT es un paquete de modelos en formato LiteRT/TFLite publicado por el usuario naegae para la aplicación de edición de fotos KSRRangPhoto en Android. El paquete deriva del modelo de difusión de imágenes FLUX.2 Klein 4B de Black Forest Labs y del codificador de texto Qwen3-4B de Qwen, ambos listados como modelos base y con pesos compartidos en dichos componentes.

Su propósito es ejecutar edición de imágenes directamente en el dispositivo (on-device), sin depender de servidores externos. Incluye un ZIP principal con firmas de generación de 512 × 512 y 768 × 768 que comparten pesos INT8, y un ZIP opcional con codificador de texto y tokenizador personalizados en formato LiteRT.

La relevancia radica en ser un ejemplo de empaquetado y cuantización INT8 de un modelo de difusión de 4B parámetros para inferencia en Android mediante LiteRT, con verificación de integridad por SHA-256 y funcionamiento offline tras la instalación. No se publican detalles técnicos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de imágenes derivado de FLUX.2 Klein 4B, con codificador de texto Qwen3-4B; paquetes LiteRT/TFLite para Android |
| Parámetros totales | 4B según el modelo base denominado FLUX.2-klein-4B; no disponible el desglose del paquete |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (pesos compartidos entre las firmas 512 y 768) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT/TFLite empaquetado en ZIP (41 archivos en el ZIP principal); SHA-256 verificado |

**Artefactos del repositorio:**

| Artefacto | Propósito | Tamaño (bytes) |
|---|---|---:|
| `flux-lite-512-768-scene-int8-multisig-v1.zip` | Edición de fotos, 41 archivos, resoluciones 512 y 768 | 4.032.575.496 |
| `flux-lite-512-custom-text-v1` | Codificador de texto y tokenizador personalizados opcionales | 3.620.813.850 |

El pack de imágenes descomprimido ocupa 4.032.570.612 bytes. El repositorio completo pesa 19,1 GB.

## Arquitectura y entrenamiento

El paquete se basa en una pipeline de difusión de imágenes derivada de FLUX.2 Klein 4B, con una etapa de codificación de texto basada en Qwen3-4B. La inferencia se ejecuta en LiteRT/TFLite con pesos cuantizados a INT8. El artefacto principal contiene dos firmas de generación, 512 × 512 y 768 × 768, que comparten los mismos pesos INT8; ambas aceptan una imagen de referencia de 512 × 512 como entrada, lo que indica una capacidad de edición de imágenes guiada por referencia y por prompt textual.

Se admiten 2 o 4 pasos de denoising, una elección típica para modelos destilados para reducir pasos de muestreo, aunque la model card no detalla el método de destilación ni la composición del dataset de entrenamiento. No se indica el número de tokens de entrenamiento, ni si hubo RLHF, DPO o ajustes adicionales. No hay información sobre innovaciones técnicas concretas beyond la cuantización INT8 y el multiconjunto de firmas en un único artefacto.

## Capacidades

- Edición de imágenes guiada por una imagen de referencia de 512 × 512 y un prompt de texto (edición de fotos).
- Generación a dos resoluciones mediante firmas separadas (512 × 512 y 768 × 768) en un mismo ZIP con pesos INT8 compartidos.
- Muestreo configurable con 2 o 4 pasos de denoising.
- Uso offline en Android tras la instalación; descarga con revisión fijada y verificación de integridad SHA-256 del ZIP y su contenido.
- Codificador de texto y tokenizador personalizado opcional mediante el artefacto `flux-lite-512-custom-text-v1`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Aplicación Android de edición de fotos: integrar el ZIP principal como pack de imágenes y ejecutar inferencia local con LiteRT para editar fotos del usuario sin subir datos a la nube; la verificación SHA-256 y la operación offline son adecuadas para aplicaciones con requisitos de privacidad y conectividad intermitente.
- Retoque guiado por referencia: usar la imagen de referencia de 512 × 512 junto con un prompt para aplicar estilos o correcciones sobre la foto, aprovechando las dos resoluciones disponibles según el tamaño de salida requerido.
- Flujos de baja latencia con 2 pasos de denoising: seleccionar la firma de 512 × 512 con 2 pasos de denoising para vistas previas rápidas y la de 768 × 768 con 4 pasos para la salida final, equilibrando coste y calidad.
- Prompts especializados: cargar el artefacto `flux-lite-512-custom-text-v1` cuando la aplicación necesite un vocabulario o codificador de texto adaptado, sin modificar el pack de imágenes.
- Distribución por revisión fijada en producción: anclar una revisión del repositorio y validar hashes SHA-256 en el proceso de compilación y descarga para garantizar reproducibilidad y evitar pack corruptos.
- Prototipado de dinámicas de edición en Android: usar los archivos TFLite/LiteRT (41 archivos) para experimentar con nuevas firmas o resoluciones manteniendo los pesos INT8 compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de descarga del pack principal: 4.032.575.496 bytes (~4,0 GB); tras descomprimir, 4.032.570.612 bytes; el repositorio completo ocupa 19,1 GB.
- Memoria: al ejecutarse en Android mediante LiteRT con pesos INT8, no se detalla el consumo de RAM; debe preverse al menos la mitad del peso en memoria más picos de activaciones, sin cifras oficiales disponibles.
- Hardware objetivo: dispositivos Android con soporte LiteRT; no se especifican GPU, NPU ni extensiones requeridas.
- No se indica compatibilidad con consumer GPU de sobremesa (RTX 4090, etc.) ni con aceleradores de centro de datos (A100, H100), al ser un formato orientado a Android.
- Opciones de despliegue: LiteRT/TFLite en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se proporcionan comparativas con otros modelos LiteRT de edición de imágenes ni con versiones LPU del modelo base.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, aunque el modelo de difusión base puede reproducir sesgos de su dataset de entrenamiento; la model card no los analiza.
- Riesgo de alucinación visual propio de modelos generativos de imágenes al reconstruir detalle fuera de la referencia; no hay evaluación publicada.
- El prompt y el codificador de texto provienen de Qwen3-4B, pero no se documentan idiomas soportados; el uso multilingüe no está garantizado.
- La licencia Apache-2.0 se aplica al paquete publicado, pero la model card remite a LICENSE y NOTICE para términos de atribución y redistribución; conviene revisarlos antes de redistribuir los pesos derivados de FLUX.2 Klein 4B y Qwen3-4B.
- Es un formato específico para Android/LiteRT; no hay soporte documentado para servidores o GPU de propósito general.
- Requiere 4 GB de descarga y un pack descomprimido equivalente antes de la primera edición; la aplicación debe gestionar espacio en disco y verificación de hashes.
- La model card no detalla configuración de inferencia, límites de tamaño de prompt ni límites de número de pasos más allá de 2 o 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT
- Artefacto principal (ZIP): https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT/blob/main/flux-lite-512-768-scene-int8-multisig-v1.zip
- Artefacto de codificador de texto personalizado: https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT/tree/main/flux-lite-512-custom-text-v1
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia y avisos del repositorio: https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT/blob/main/LICENSE y https://huggingface.co/naegae/KSRRangPhoto-FLUX2-LiteRT/blob/main/NOTICE
