# Mr-J-369/intorealismUltra_v11-SDXL-qnn2.28

## Resumen

intorealismUltra_v11-SDXL-qnn2.28 es una compilacion del modelo de difusion SDXL intorealismUltra_v11 (originalmente publicado en Civitai) en formato QNN 2.28 para su ejecucion en las NPU de los SoC Qualcomm Snapdragon de octava generacion. Lo publica el usuario Mr-J-369 en Hugging Face y esta pensado para aplicaciones moviles Android, en concreto la app Fancy AI del propio autor y el runtime Local Dream.

El modelo no es una nueva arquitectura: es un fine-tune de SDXL (Stable Diffusion XL) convertido a un formato propietario de Qualcomm (qnn) que permite inferencia text-to-image acelerada por NPU en dispositivo. La relevancia practica esta en que reduce la generacion de imagenes a 8 pasos con CFG 1.5 y sampler Euler ancestral, algo viable en telefono movil sin GPU dedicada.

El repositorio ocupa 18,5 GB y esta restringido explicitamente a los SoC Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (Stable Diffusion XL, difusion latente con UNet), compilada a formato QNN 2.28 para NPU Qualcomm |
| Parametros totales | no disponible (el repo pesa 18,5 GB en formato qnn; no se desglosa el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | no disponible (formato QNN 2.28 propietario de Qualcomm; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible (los prompts de SDXL suelen ser en ingles, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | qnn (Qualcomm Neural Network, QNN 2.28); el modelo base de origen esta en safetensors en Civitai |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion latente basado en SDXL, es decir, una UNet que opera sobre el espacio latente de un autoencoder variacional, condicionada por embeddings de texto (tipicamente dos codificadores CLIP en SDXL). La variante intorealismUltra_v11 es un fine-tune orientado a fotorrealismo publicado en Civitai; no se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, el numero de pasos de fine-tuning ni si se emplearon tecnicas como LoRA, DreamBooth o ajuste completo.

La innovacion tecnica relevante de esta publicacion no esta en el entrenamiento sino en el empaquetado: la conversion a QNN 2.28 permite ejecutar el modelo en la NPU Hexagon de los Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5. La configuracion recomendada por el autor es de 8 pasos de muestreo, CFG 1.5 y sampler Euler ancestral (EULERA), lo que indica que el modelo esta destilado o ajustado para inferencia de pocos pasos. No se documenta si se aplico destilacion por consistencia, LCM, Turbo o similar; el dato no esta disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con estetica fotorrealista, segun la denominacion "intorealism".
- Inferencia en pocos pasos: 8 pasos con CFG 1.5, segun la configuracion indicada por el autor.
- Ejecucion acelerada por NPU en dispositivos Qualcomm Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5.
- Integracion con el runtime Local Dream y con la aplicacion Android Fancy AI.
- No se documentan capacidades de edicion de imagen (img2img, inpainting), control por pose o profundidad, ni soporte de tool calling o agentes; no aplica a un modelo de difusion.
- Capacidades multilingues: no disponibles; no se especifica el soporte de prompts en castellano u otros idiomas.

## Casos de uso

- Generacion de imagenes en aplicaciones Android: el modelo puede integrarse en una app movil para producir imagenes fotorrealistas en local, sin enviar los prompts a un servidor, aprovechando la NPU del Snapdragon 8 Gen 3 o superior.
- Prototipado de interfaces y mockups en dispositivo: con 8 pasos de inferencia, un desarrollador puede generar variaciones visuales rapidas durante el diseno de una app sin depender de servicios en la nube.
- Edicion creativa en telefono sin conexion: al ejecutarse en NPU local, es adecuado para escenarios con conectividad limitada o requisitos de privacidad, como la generacion de imagenes personales que no deben salir del dispositivo.
- Filtros y avatares generativos en apps de mensajeria o redes sociales: el modelo sirve como motor de fondo para funciones de creacion de avatares o fondos personalizados en tiempo casi real.
- Demostraciones tecnicas de inferencia en NPU: util para ingenieros que quieran evaluar el rendimiento de QNN 2.28 sobre Hexagon en tareas de difusion, comparando latencia y consumo con ejecuciones en CPU o GPU.
- Generacion de material visual para contenidos: creacion de ilustraciones fotorrealistas para blogs, presentaciones o redes, siempre que se ejecute en uno de los dispositivos soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, CLIP score, ni tiempos de inferencia medidos.

## Requisitos de hardware

- Dispositivos soportados explicitamente: SoC Qualcomm Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5. El autor indica que el modelo esta disponible solo para esas tres generaciones.
- VRAM estimada: no disponible. Al ejecutarse en NPU movil, el concepto de VRAM no aplica directamente; el repositorio ocupa 18,5 GB, pero no se detalla la huella en memoria del dispositivo.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm, no para GPU de escritorio.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato qnn no es ejecutable en GPUs NVIDIA o AMD sin reconversion.
- Opciones de despliegue: runtime Local Dream (https://github.com/xororz/local-dream) y la app Fancy AI para Android. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion en formato QNN.
- Latencia y throughput: no disponibles; no se publican tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intorealismUltra_v11-SDXL-qnn2.28 | no disponible (SDXL, repo de 18,5 GB) | no aplica | no disponible | Apache 2.0 | Hugging Face, solo NPU Snapdragon 8 Gen 3/4/5 |
| intorealismUltra_v11 (original, Civitai) | no disponible (SDXL) | no aplica | no disponible | no disponible en la informacion proporcionada | Civitai, formato safetensors |
| SDXL base (Stability AI) | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento ni de parametros detallados de los modelos comparados en la informacion proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5. No es ejecutable en GPU de escritorio ni en otros SoC sin reconversion.
- Formato propietario: los pesos en qnn 2.28 no son portables a otros runtimes; la conversion desde safetensors requiere el flujo de herramientas de Qualcomm.
- Configuracion de inferencia fijada por el autor (8 pasos, CFG 1.5, EULERA); desviarse de ella puede degradar la calidad y no se documenta el efecto.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion, especialmente en manos, texto dentro de la imagen y estructuras complejas; no se publican evaluaciones al respecto.
- Sesgos conocidos: no disponibles; el modelo base SDXL y los fine-tunes de Civitai suelen heredar sesgos de sus datasets, pero no se documenta nada al respecto.
- Idiomas: no se especifica soporte multilingue de prompts; la mayoria de fine-tunes SDXL funcionan mejor en ingles.
- Licencia: Apache 2.0 declarada, pero el modelo deriva de SDXL y de un fine-tune de Civitai cuya licencia original no se detalla en la informacion proporcionada; conviene verificar las condiciones del modelo base antes de uso comercial.
- El autor recomienda una version distinta (intorealismUltra_v10_qnn2.28_8gen3.zip) como "version mas nueva" en el texto de la model card, lo que genera ambiguedad sobre cual es la version recomendada.
- Repositorio con 0 descargas y 9 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/intorealismUltra_v11-SDXL-qnn2.28
- Modelo original en Civitai: https://civitai.red/models/1950841/intorealism-ultra?modelVersionId=2925538
- Runtime Local Dream: https://github.com/xororz/local-dream
- LaylaAI: https://www.layla-network.ai/
- App Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor (Ko-fi): https://ko-fi.com/mrj369
