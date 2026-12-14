# amogaddy/neuronal-download

## Resumen

Neuronal es una aplicacion de escritorio, no un modelo de lenguaje en si, distribuida a traves del repositorio `amogaddy/neuronal-download`. Su proposito es instalar y ejecutar el asistente Neuronal, que visualiza en 3D los "neuronos" de su propio "cerebro" mientras genera respuestas. El repositorio contiene unicamente los instaladores para Windows, macOS y Linux, ademas de los artefactos necesarios para descargar el modelo y las voces (en total unos 5,5 GB), y no pesos de modelo utilizables de forma independiente.

El motor de inferencia subyacente es Bonsai-27B, desarrollado por PrismML, con licencia Apache-2.0 y basado en Qwen3.6-27B, del que se distribuye una version en formato GGUF. La capa de instalacion y la aplicacion contenedora se publican bajo GPL-2.0. El repositorio ocupa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

Por su naturaleza, esta ficha resulta relevante para desarrolladores que quieran evaluar un ejemplo de empaquetado de un LLM local en una aplicacion de escritorio con visualizacion interactiva, o para quienes busquen un punto de partida para desplegar Bonsai-27B en equipos de consumo. No obstante, la informacion tecnica publicada sobre el modelo base y sobre el propio instalador es muy limitada, por lo que numerosos parametros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bonsai-27B, derivado de Qwen3.6-27B) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en formato GGUF; tamano de descarga aproximado de 5,5 GB junto con las voces) |
| Idiomas soportados | no disponible |
| Licencia | GPL-2.0 para el instalador y la aplicacion; Apache-2.0 para el modelo Bonsai-27B |
| Formato de pesos | GGUF (modelo base); instaladores .exe y .zip para la aplicacion |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo Bonsai-27B en la documentacion proporcionada. El nombre y la referencia indican que deriva de Qwen3.6-27B, con 27.000 millones de parametros, y que PrismML lo distribuye en formato GGUF, lo que sugiere un diseno de transformer denso orientado a inferencia local. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La aplicacion Neuronal anade una capa de visualizacion 3D que representa la actividad del modelo durante la generacion. No se especifica si esta visualizacion se alimenta de estados internos reales (por ejemplo, activaciones de atencion) o de una animacion sintetica; la model card solo afirma que muestra "los neuronos reales de su cerebro mientras piensa". Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el asistente responde en formato de chat multi-turno.
- Sintesis de voz: el instalador descarga "las voces" junto con el modelo, lo que indica soporte de texto a voz o de entrada por voz, aunque no se detalla el alcance.
- Visualizacion 3D de la actividad neuronal durante la inferencia, como caracteristica distintiva de la aplicacion.
- Ejecucion local: el modelo se descarga y ejecuta en el equipo del usuario, sin depender de una API en la nube.
- Soporte de GPU: se recomienda NVIDIA RTX 3060 o superior, y funciona tambien sin GPU con rendimiento reducido.
- Soporte de Apple Silicon: existe un paquete especifico para Mac con chip Apple y 16 GB de memoria.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles; la documentacion esta redactada en italiano.

## Casos de uso

- Evaluacion de empaquetado de LLM local: el repositorio sirve como referencia para estudiar como se distribuye un modelo GGUF de 27B junto con instaladores nativos para Windows, macOS y Linux, y como se gestiona la descarga diferida de pesos y voces.
- Demostracion educativa de inferencia local: la visualizacion 3D permite mostrar en un aula o taller como un modelo de lenguaje procesa una consulta mientras se ejecuta en hardware de consumo.
- Asistente de escritorio sin conexion: al ejecutarse localmente, puede emplearse en entornos con requisitos de privacidad donde no se permite enviar datos a servicios externos.
- Prototipado de interfaces conversacionales con voz: la inclusion de voces en la descarga permite experimentar con interacciones habladas sin integrar servicios de terceros.
- Pruebas de rendimiento en GPU de consumo: con una RTX 3060 o superior como referencia, sirve para medir latencia y throughput de un modelo de 27B cuantizado en GGUF en equipos de gama media.
- Base para personalizacion y fine-tuning: dado que el modelo subyacente es Bonsai-27B con licencia Apache-2.0, es posible adaptarlo o integrarlo en otras aplicaciones, siempre respetando la licencia del codigo contenedor (GPL-2.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la descarga conjunta de modelo y voces ocupa unos 5,5 GB, lo que sugiere una cuantizacion agresiva del modelo de 27B, pero no se confirma el nivel exacto.
- GPU recomendadas: NVIDIA RTX 3060 o superior; la model card indica que desde la RTX 4060 en adelante la experiencia es fluida.
- GPU de gama alta (A100, H100): no se mencionan, aunque por capacidad deberian poder ejecutar el modelo sin dificultad.
- Compatibilidad con GPU de consumo: si, en tarjetas NVIDIA RTX 3060 y superiores; tambien en Mac con chip Apple y 16 GB de memoria unificada.
- Ejecucion sin GPU: posible, pero con rendimiento lento segun la propia documentacion.
- Opciones de despliegue: la aplicacion Neuronal incluye su propio instalador; el modelo base Bonsai-27B se distribuye en GGUF, por lo que es compatible con runners de ese formato (llama.cpp y derivados), aunque no se detalla la integracion concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base Bonsai-27B deriva de Qwen3.6-27B (27B parametros, licencia Apache-2.0), pero no se dispone de cifras de benchmark para contrastarlo con otras familias.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo utilizables de forma directa: solo instaladores y artefactos de descarga, lo que limita su uso fuera de la aplicacion Neuronal.
- La licencia GPL-2.0 del instalador y de la aplicacion impone obligaciones de copyleft sobre el codigo derivado; el modelo base, en cambio, es Apache-2.0, por lo que conviene separar ambas capas en cualquier uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma del modelo Bonsai-27B en la informacion disponible.
- El repositorio registra 0 descargas y 0 interacciones, y su fecha de creacion es posterior a la de actualizacion indicada, lo que sugiere un proyecto muy reciente y sin validacion comunitaria.
- La documentacion esta en italiano y no se ofrece una version en castellano ni en ingles.
- No se especifican los canales de soporte, el historial de versiones ni la politica de actualizaciones de la aplicacion.
- La visualizacion 3D puede incrementar el consumo de recursos del sistema mas alla del propio modelo, especialmente en equipos sin GPU dedicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amogaddy/neuronal-download
- Aplicacion Neuronal (Space): https://huggingface.co/spaces/amogaddy/neuronal
- Instalador Windows: https://huggingface.co/amogaddy/neuronal-download/resolve/main/Neuronal-Setup-1.0.0.exe
- Paquete macOS: https://huggingface.co/amogaddy/neuronal-download/resolve/main/Neuronal-Mac.zip
- Modelo base Bonsai-27B (GGUF): https://huggingface.co/prism-ml/Bonsai-27B-gguf
