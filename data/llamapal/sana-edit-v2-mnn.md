# LlamaPal/Sana-Edit-V2-MNN

## Resumen

Sana-Edit-V2-MNN es un espejo del modelo de difusion Sana-Edit-V2 en formato MNN, empaquetado por el usuario LlamaPal para inferencia en dispositivo (on-device) sobre Android mediante el motor Alibaba MNN. El modelo original procede de taobao-mnn (Alibaba) y se apoya en la arquitectura Sana de NVIDIA, una familia de modelos de difusion text-to-image disenada para ser eficiente en computo. Este repositorio concreto no aporta pesos nuevos: redistribuye los pesos originales en una estructura de directorio plana (flat layout) para facilitar su carga en la app LlamaPal Studio.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo con model card tecnica propia. El repositorio ocupa 1,7 GB, usa licencia Apache-2.0 y esta etiquetado como `text-to-image`, `diffusion`, `sana`, `mnn`, `android` y `offline`. No se declaran idiomas soportados ni resultados de benchmarks en la informacion disponible.

Conviene senalar que la fecha de creacion del repositorio (2026-11-30) y el conteo de descargas y likes (ambos a cero) indican un artefacto reciente y practicamente sin traccion. Para evaluar capacidad real de generacion o edicion de imagen debe consultarse el modelo Sana-Edit-V2 original de NVIDIA y la implementacion MNN de taobao-mnn, no este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (familia Sana de NVIDIA), empaquetada para motor MNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no LLM) |
| Tipos de cuantizacion | no disponible (el repo esta en formato MNN; se desconoce el nivel de precision exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MNN (estructura de directorio plana) |
| Tamano del repositorio | 1,7 GB |
| Pipeline declarado | text-to-image |
| Libreria | sana |
| Autor del espejo | LlamaPal |
| Origen | taobao-mnn/MNN-Sana-Edit-V2 (commit `dd5955b4e633`) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Sana de NVIDIA, una linea de modelos de difusion para generacion de imagen que sustituye el backbone transformer convencional por un diseno con atencion lineal y un autoencoder latente mas agresivo en compresion, lo que reduce el coste computo por paso de difusion. La variante Sana-Edit-V2 esta orientada a edicion de imagen ademas de generacion. No obstante, la informacion proporcionada no detalla el numero de parametros, los tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o fine-tuning por preferencias.

Este repositorio concreto no entrena nada: es un espejo del paquete MNN de taobao-mnn, convertido a un layout plano para que LlamaPal Studio lo cargue en Android. La innovacion practica aqui es de despliegue: empaquetado para inferencia offline en movil mediante MNN, sin dependencia de servidores. Cualquier detalle sobre la arquitectura interna, el scheduler de difusion o el tokenizador de texto debe consultarse en el repositorio original de taobao-mnn o en la publicacion de NVIDIA sobre Sana.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image), segun el pipeline declarado.
- Edicion de imagen, por la designacion Edit-V2 del modelo original (no verificable con los datos de este repo).
- Inferencia offline en dispositivo Android mediante el motor MNN.
- Ejecucion local sin llamadas a API externas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingues: no disponibles.
- No hay evidencia en la informacion proporcionada de soporte de vision de entrada mas alla del propio proceso de edicion de imagen.

## Casos de uso

- Edicion de fotos en apps moviles Android: el paquete MNN permite cargar el modelo en el dispositivo y aplicar ediciones guiadas por texto sin enviar la imagen a un servidor, lo que es adecuado por privacidad y por funcionamiento offline.
- Filtros generativos en apps de camara: al ejecutarse localmente con MNN, se puede integrar en el flujo de captura para transformar la imagen antes de guardarla, sin latencia de red.
- Prototipado de funciones de edicion en LlamaPal Studio: el layout plano simplifica la carga del modelo en la app, por lo que sirve como artefacto de integracion para desarrolladores de esa plataforma.
- Demos de generacion de imagen en dispositivos de gama media: el enfoque Sana prioriza eficiencia computacional, lo que encaja con hardware movil limitado, aunque el rendimiento real no esta documentado aqui.
- Uso educativo y de investigacion sobre despliegue de difusion en edge: util para estudiar como se empaqueta un modelo de difusion para MNN y que compromisos de tamano (1,7 GB) implica.
- Aplicaciones de privacidad estricta (sanidad, documentos personales): al no requerir conexion, el modelo puede procesar imagenes sensibles sin salir del dispositivo, siempre que se valide la calidad de salida del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 1,7 GB; la huella en memoria al cargar en MNN sera igual o superior a ese tamano, pero no se dispone de cifra exacta.
- GPU recomendadas: no disponible. El target declarado es Android con MNN, no GPU de escritorio.
- Cabe en GPU consumer: no disponible; el empaquetado esta pensado para movil, no para CUDA.
- Opciones de despliegue: motor MNN en Android (unico soportado por este artefacto). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sana-Edit-V2-MNN (este repo) | no disponible | no aplica | MNN | Apache-2.0 | Hugging Face, espejo de LlamaPal |
| taobao-mnn/MNN-Sana-Edit-V2 | no disponible | no aplica | MNN | Apache-2.0 | Hugging Face (origen) |
| Sana-Edit-V2 (NVIDIA, original) | no disponible | no aplica | safetensors (presumible) | no disponible en esta ficha | Repositorio NVIDIA |
| Stable Diffusion en edge (p. ej. variantes MNN/ONNX) | no disponible | no aplica | MNN/ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: no aporta pesos nuevos ni documentacion tecnica propia; cualquier evaluacion de calidad debe hacerse sobre el modelo Sana-Edit-V2 de NVIDIA.
- Ausencia total de benchmarks, idiomas declarados y especificaciones de parametros en la informacion disponible.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion (deformaciones, incoherencias en texto renderizado), no cuantificado aqui.
- Sesgos: no documentados en este repositorio; los sesgos del modelo original dependeran de su dataset de entrenamiento, no descrito.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo Sana original y de los pesos de taobao-mnn antes de produccion.
- El artefacto esta pensado exclusivamente para Android con MNN; no es portable directamente a otros runtimes sin conversion.
- Con cero descargas y cero likes, no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La fecha de creacion (2026-11-30) sugiere un artefacto muy reciente; la madurez del ecosistema MNN para este modelo concreto es incierta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LlamaPal/Sana-Edit-V2-MNN
- Origen MNN: https://huggingface.co/taobao-mnn/MNN-Sana-Edit-V2/tree/dd5955b4e63359b5822fa29a3b3711a112212046
- Proyecto MNN (Alibaba): https://github.com/alibaba/MNN
- Familia Sana (NVIDIA): no disponible en la informacion proporcionada.
