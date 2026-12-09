# emojiiii98/magekit-stable-audio-3-small-sfx-q4-onnx

## Resumen

MageKit Stable Audio 3 Small SFX Q4 ONNX es una conversión a 4 bits del modelo Stable Audio 3 Small SFX de Stability AI, orientada a la generación de efectos de sonido cortos dentro de MageKit. El autor de la conversión es el usuario de Hugging Face emojiiii98, y el punto de partida es la exportación FP16 a ONNX realizada por moonbox-dev. El objetivo es claro: llevar un modelo de texto-a-audio a un formato ONNX cuantizado en int4 que pueda ejecutarse en el navegador mediante onnxruntime-web y WebGPU, reduciendo el peso del paquete a unos 488 MB (0,5 GB de repositorio) frente al modelo original en coma flotante.

Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: no se reentrena nada, sino que se cuantizan los pesos y se reorganizan los grafos para que el text encoder, el denoiser y el decoder puedan cargarse por separado con ficheros de datos externos descritos en `manifest.json`. La licencia aplicable es la Stability AI Community License, con las restricciones de uso que esta impone, y el encoder T5Gemma que incorpora queda además sujeto a los Gemma Terms of Use.

La relevancia actual del modelo radica en su encaje en el ecosistema de inferencia local en navegador: el uso de operadores `MatMulNBits` y `GatherBlockQuantized` para pesos de cuatro bits permite ejecutar un generador de efectos de sonido en WebGPU sin depender de servidores. El autor documenta una validación en Chrome WebGPU que produjo WAV estéreo de 1 y 2 segundos a 44,1 kHz con el sampler original de ocho pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusion texto-a-audio, Stable Audio 3 Small SFX; exportado como grafos ONNX separados: text encoder, denoiser y decoder) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int4 (4 bits) sobre exportacion FP16 previa; operadores MatMulNBits y GatherBlockQuantized |
| Idiomas soportados | Ingles (segun tag `language: en` de la model card) |
| Licencia | Stability AI Community License (con componente T5Gemma bajo Gemma Terms of Use) |
| Formato de pesos | ONNX con datos externos, disenado para onnxruntime-web y WebGPU |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Stable Audio 3 Small SFX en la documentacion proporcionada. Por el nombre y la tarea (text-to-audio, efectos de sonido), se trata de un generador condicionado por texto, y el bundle ONNX confirma una estructura de tres etapas: un text encoder (identificado como T5Gemma en la seccion de terminos), un denoiser y un decoder de audio. El autor indica que la conversion mantiene las interfaces originales de condicion y de audio.

El proceso de conversion parte de la exportacion FP16 a ONNX de moonbox-dev y aplica cuantizacion a cuatro bits. No se documenta ningun reentrenamiento, ajuste fino ni proceso de RLHF o DPO en esta ficha; el artefacto es puramente una transformacion de pesos y grafos. La innovacion tecnica destacable es el uso de `MatMulNBits` y `GatherBlockQuantized` para sostener pesos int4 en onnxruntime-web, junto con la separacion en grafos cargables con datos externos mediante `manifest.json`, lo que facilita el despliegue en el navegador. El sampler original de ocho pasos se conserva y el audio decodificado se recorta a la duracion solicitada durante la validacion.

## Capacidades

- Generacion de efectos de sonido cortos a partir de prompts de texto (text-to-audio), con salida estéreo a 44,1 kHz segun la validacion del autor.
- Generacion de audio de 1 y 2 segundos documentada en las pruebas de Chrome WebGPU.
- Inferencia en navegador mediante onnxruntime-web y WebGPU, sin backend servidor.
- Carga modular de los grafos de text encoder, denoiser y decoder con ficheros de datos externos.
- Soporte de cuantizacion int4 para reducir el peso del paquete a aproximadamente 488 MB.
- Idioma de condicionamiento: ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Efectos de sonido para interfaces web: el modelo puede generar sonidos cortos (clics, notificaciones, transiciones) directamente en el navegador del usuario mediante WebGPU, eliminando la latencia de red y la dependencia de un servidor de sintesis.
- Prototipado de videojuegos indie: un equipo pequeno puede generar variaciones de efectos de sonido para menus, impactos o ambientes en tiempo de desarrollo sin contratar un banco de sonidos, gracias al tamano reducido del paquete int4.
- Herramientas de creacion musical en el navegador: integracion como modulo de efectos dentro de editores de audio web, aprovechando que el bundle conserva las interfaces originales de condicion y audio.
- Demos y experiencias interactivas: aplicaciones de arte generativo o instalaciones web que reaccionan a la interaccion del usuario generando sonidos bajo demanda con el sampler de ocho pasos.
- Educacion y divulgacion: ejemplos docentes sobre modelos generativos de audio que pueden ejecutarse en un portatil con GPU integrada compatible con WebGPU, sin infraestructura de servidor.
- Pruebas de concepto de despliegue edge: equipos que evaluan ONNX Runtime Web para llevar modelos generativos a clientes ligeros pueden usar este artefacto como referencia de cuantizacion int4 y carga de grafos con datos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta una validacion cualitativa y de medicion en Chrome WebGPU: generacion de WAV estéreo de 1 y 2 segundos a 44,1 kHz con el sampler original de ocho pasos, con recorte del audio decodificado a la duracion solicitada. Las mediciones concretas se remiten a `validation.json` y los hashes de los ficheros de release a `SHA256SUMS`, pero sus valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete de pesos ocupa aproximadamente 488 MB, por lo que la huella de memoria debe situarse por encima de esa cifra una vez cargados los grafos y los buffers de inferencia.
- GPU recomendadas: el autor valida el modelo en Chrome WebGPU, lo que implica GPUs compatibles con WebGPU en navegador (integradas o dedicadas); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, el diseno int4 y el objetivo de ejecucion en navegador apuntan a GPUs de consumo, aunque no se detallan modelos ni requisitos minimos.
- Opciones de despliegue: onnxruntime-web con WebGPU (validado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de audio en ONNX.
- Latencia y throughput: no disponibles; las mediciones estan en `validation.json`, no reproducidas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MageKit Stable Audio 3 Small SFX Q4 ONNX | No disponible | No disponible | ONNX int4 (datos externos) | Stability AI Community License | Hugging Face, 29 descargas |
| Stable Audio 3 Small SFX (base) | No disponible | No disponible | Pesos originales de Stability AI | Stability AI Community License | Hugging Face (stabilityai) |
| Stable Audio 3 Small SFX ONNX FP16 (moonbox-dev) | No disponible | No disponible | ONNX FP16 | No disponible en la informacion proporcionada | Hugging Face (moonbox-dev) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros generadores texto-a-audio, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta disenado para efectos de sonido cortos; la validacion documentada cubre 1 y 2 segundos, y no se garantiza calidad en piezas largas.
- El condicionamiento por texto esta limitado al ingles segun la model card.
- La cuantizacion int4 puede degradar la fidelidad del audio respecto al modelo FP16 original; no se aportan metricas objetivas de esa perdida.
- Riesgo de alucinacion acustica: como generador condicionado por texto, puede producir sonidos que no correspondan fielmente al prompt.
- La licencia Stability AI Community License impone restricciones de uso comercial y de redistribucion; es necesario revisar `LICENSE.md` antes de integrarlo en un producto.
- El componente T5Gemma esta sujeto a los Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy, lo que anade obligaciones adicionales.
- El despliegue depende de WebGPU y de la version de onnxruntime-web; la compatibilidad entre navegadores y GPUs no esta documentada.
- El repositorio tiene un uso muy bajo (29 descargas, 0 likes) y fue actualizado en diciembre de 2026, por lo que la madurez y el mantenimiento del artefacto no estan contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emojiiii98/magekit-stable-audio-3-small-sfx-q4-onnx
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Exportacion FP16 ONNX de origen: https://huggingface.co/moonbox-dev/stable-audio-3-small-sfx-ONNX/tree/b1437122ba944578c4bdca23b9804418cd747a96
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
