# Mr-J-369/SDXL-Qualcomm

## Resumen

SDXL-Qualcomm es un paquete de conversión a QNN (Qualcomm Neural Network) del modelo de difusión text-to-image SDXL, empaquetado específicamente para ejecutarse en la NPU HTP de los SoC Snapdragon. Lo publica el usuario Mr-J-369 en Hugging Face bajo licencia Apache 2.0, y su propósito es permitir la generación de imágenes SDXL de forma totalmente local y offline en dispositivos móviles, sin depender de la nube ni de herramientas de calibración como AIMET.

El repositorio no contiene los pesos originales de SDXL en formato estándar, sino artefactos compilados para el backend QNN de Qualcomm (ficheros ZIP con contextos NPU calibrados), pensados para importarse a través de una aplicación móvil (FancyAI) mediante un flujo de "Get Models" o por sideload. El único checkpoint empaquetado disponible es ApexBDSMxlV3XnEwGeNx, a resolución 1024×1024, con soporte para prompts de 231 tokens (procesados por trozos) y atención enmascarada.

La relevancia del proyecto radica en que demuestra la viabilidad de ejecutar un modelo de difusión de gran tamaño (SDXL) íntegramente en la NPU de un teléfono o tableta con Snapdragon, con tiempos de generación medidos de aproximadamente 74 s en una tableta con 8s Gen 3 y 41 s en un Snapdragon 8 Elite (S25 Ultra) para 1024×1024 y 20 pasos. No se dispone de información sobre arquitectura interna más allá de la del propio SDXL, ni de datos de entrenamiento propios, ya que el paquete reutiliza un checkpoint preexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (UNet de difusión latente) compilado a QNN para NPU HTP de Snapdragon |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 231 tokens de prompt (procesado por trozos, chunked) |
| Tipos de cuantizacion | W8A16 en UNet; VAE decode en FP16 completo |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes QNN (ZIP con contextos NPU calibrados); entrada de conversión en safetensors |
| Resolucion de generacion | 1024×1024 |
| Dispositivos soportados | Snapdragon 8 Gen 2, 8s Gen 3, 8s Gen 4 (paquete 8sgen3); 8 Gen 3, 8 Elite y 8 Elite Gen 2 anunciados para futuros checkpoints |
| Tamano del repositorio | 6.7 GB |

## Arquitectura y entrenamiento

El paquete se basa en SDXL, un modelo de difusión latente con arquitectura UNet que opera en el espacio latente de un autoencoder (VAE). La conversión a QNN transforma el UNet a un contexto NPU con cuantización W8A16 (pesos de 8 bits, activaciones de 16 bits), mientras que el decodificador VAE se mantiene en FP16 completo para preservar la calidad de la imagen final. El soporte de prompts se limita a 231 tokens mediante procesamiento por trozos y emplea atención enmascarada.

No se proporciona información sobre el entrenamiento del checkpoint ApexBDSMxlV3XnEwGeNx (número de tokens, composición del dataset, uso de RLHF/DPO), ya que el autor solo distribuye la conversión y no documenta el origen de los pesos. La innovación técnica destacable es el pipeline de conversión offline: la aplicación FancyAI puede convertir cualquier checkpoint SDXL a un paquete QNN NPU completamente offline (safetensors de entrada, contexto NPU calibrado de salida), sin necesidad de AIMET ni de una estación de trabajo. Los dispositivos de gama alta (8 Elite y superiores) pueden realizar esta conversión directamente en el propio dispositivo.

## Capacidades

- Generación de imágenes text-to-image a resolución 1024×1024 con SDXL.
- Ejecución totalmente on-device en la NPU HTP de Snapdragon, sin conexión a la nube.
- Soporte de prompts de hasta 231 tokens, procesados por trozos con atención enmascarada.
- Generación con 20 pasos de muestreo (configuración medida en el snapshot del autor).
- Conversión de checkpoints SDXL arbitrarios a paquetes QNN en dispositivos 8 Elite y superiores.
- Importación mediante el flujo "Get Models" de la app o sideload en la carpeta de modelos.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo thinking (no aplica a un modelo de difusión).

## Casos de uso

- Generación de imágenes offline en movilidad: el paquete permite crear imágenes 1024×1024 en un teléfono o tableta sin conectividad, útil en entornos sin red o con requisitos de privacidad estrictos, ya que ningún dato sale del dispositivo.
- Prototipado de aplicaciones móviles de imagen: desarrolladores que quieran integrar generación de imágenes en apps Android para Snapdragon pueden usar el paquete 8sgen3 como referencia funcional y medir latencia real (41-74 s según dispositivo).
- Privacidad de contenido sensible: al ejecutarse íntegramente en la NPU local, es adecuado para generar material gráfico con prompts que no deben enviarse a servicios cloud.
- Evaluación de rendimiento NPU: sirve como banco de pruebas para comparar el throughput de la HTP entre generaciones de Snapdragon (8s Gen 3 frente a 8 Elite) con una carga de trabajo realista de difusión.
- Conversión de checkpoints propios: en dispositivos 8 Elite y superiores, el flujo de FancyAI permite adaptar checkpoints SDXL personalizados (estilos, fine-tunes) a paquetes NPU sin infraestructura externa.
- Demostraciones y ferias: generación de imágenes en directo en dispositivos móviles sin dependencia de red, con tiempos de decenas de segundos por imagen que encajan en demostraciones interactivas.
- Investigación en eficiencia de difusión: el paquete W8A16 con VAE FP16 es un caso de estudio para analizar el impacto de la cuantización en la calidad de imagen en hardware móvil.

## Benchmarks y rendimiento

El autor publica mediciones de latencia de generación (no benchmarks de calidad tipo FID/CLIP):

| Dispositivo | Paquete | Resolucion y pasos | Tiempo medido |
|---|---|---|---|
| Snapdragon 8s Gen 3 (tableta) | 8sgen3 | 1024×1024 · 20 pasos | ~74 s |
| Snapdragon 8 Elite (S25 Ultra) | 8sgen3 | 1024×1024 · 20 pasos | ~41 s |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Snapdragon con NPU HTP compatible (8 Gen 2, 8s Gen 3, 8s Gen 4 para el paquete disponible; 8 Gen 3, 8 Elite y 8 Elite Gen 2 anunciados para futuros checkpoints).
- No es ejecutable en GPU de escritorio ni en consumer GPU convencionales (A100, H100, RTX 4090): los artefactos son contextos QNN específicos para la NPU de Qualcomm.
- VRAM/RAM: no disponible; el paquete ocupa 6.7 GB en el repositorio y debe residir en el almacenamiento del dispositivo móvil.
- Opciones de despliegue: aplicación FancyAI (flujo "Get Models" o sideload); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este backend.
- Latencia estimada: ~74 s (8s Gen 3) y ~41 s (8 Elite) por imagen 1024×1024 a 20 pasos.
- Throughput: no disponible más allá de los tiempos por imagen indicados.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Contexto de prompt | Licencia | Despliegue |
|---|---|---|---|---|---|
| SDXL-Qualcomm (este) | SDXL convertido a QNN NPU | 1024×1024 | 231 tokens | Apache 2.0 | NPU Snapdragon (app FancyAI) |
| SDXL base (Stability AI) | Difusión latente UNet | 1024×1024 | 77 tokens (estándar) | CreativeML Open RAIL++-M | GPU (PyTorch, Diffusers) |
| SDXL-Turbo | SDXL destilado | 512×512 | 77 tokens | no disponible en la información | GPU (PyTorch, Diffusers) |
| Stable Diffusion 1.5 | Difusión latente UNet | 512×512 | 77 tokens | CreativeML Open RAIL-M | GPU y CPU (varios backends) |

La comparativa con alternativas on-device para NPU Snapdragon no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado al hardware: solo funciona en los Snapdragon listados; no es portable a otras NPU ni a GPU.
- Un único checkpoint empaquetado (ApexBDSMxlV3XnEwGeNx); el resto de checkpoints están "coming soon" y requieren conversión propia en dispositivos 8 Elite o superiores.
- Límite de 231 tokens de prompt con procesamiento por trozos, lo que puede degradar la coherencia en prompts muy largos.
- La cuantización W8A16 del UNet puede introducir pérdida de calidad frente al SDXL original en FP16; el autor no publica métricas de calidad que lo cuantifiquen.
- Riesgo de sesgos y alucinaciones visuales heredado del checkpoint SDXL subyacente, cuyo origen y dataset de entrenamiento no se documentan.
- Licencia Apache 2.0 declarada para el paquete, pero la licencia del checkpoint base (SDXL) puede imponer restricciones adicionales al uso comercial; conviene verificar la procedencia de los pesos antes de usos productivos.
- Repositorio con 0 descargas y creado recientemente: no hay validación comunitaria ni soporte documentado más allá de la model card.
- Dependencia de la aplicación FancyAI para la importación y ejecución; no se detalla si es de código abierto ni sus requisitos de versión.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/SDXL-Qualcomm
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
