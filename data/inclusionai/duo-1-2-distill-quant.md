# inclusionAI/Duo-1.2-distill-quant

## Resumen

Duo-1.2-distill-quant es un paquete de pesos cuantizados en FP8 del modelo Duo 1.2, desarrollado por inclusionAI. Se trata de un world model multimodal de tipo "reciprocal" disenado para interaccion audio-visual en tiempo real y full-duplex, es decir, capaz de generar y responder simultaneamente en ambos sentidos de la conversacion. No es un modelo de lenguaje al uso: su proposito es la generacion conjunta de video y audio dentro de un bucle de interaccion continua.

Este repositorio concreto contiene unicamente la variante "Realization" destilada a cuatro pasos y cuantizada en FP8 (formato ModelOpt, escalado por canal). No es autocontenido: depende del paquete `inclusionAI/Duo-1.2-causal-base`, que aporta el componente Intent v2.1.3, los codecs, los modelos de voz y el backbone compartido. El sampler por defecto es Euler con 4 pasos y flow shift de 5.0.

Su relevancia radica en que reduce el coste computacional de inferencia de un world model audio-visual mediante destilacion a pocos pasos y cuantizacion FP8, lo que facilita despliegues en tiempo real. El tamano del repositorio es de 47,0 GB y la licencia es la minimax-h3-community-license, ya que los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model multimodal full-duplex (backbone Causal, paquete Realization); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (ModelOpt, escalado por canal) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (etiqueta `other`) |
| Formato de pesos | safetensors (libreria `duo-world-model`, compatible con diffusers) |

## Arquitectura y entrenamiento

Duo se presenta como un world model reciproco para interaccion full-duplex, con generacion conjunta de audio y video. El paquete distribuido aqui es la "Realization overlay": un conjunto de pesos destilados a cuatro pasos de difusion (sampler Euler, flow shift 5.0) y cuantizados en FP8 con escalado por canal mediante ModelOpt. La arquitectura completa se reparte entre este overlay y el bundle `Duo-1.2-causal-base`, que contiene el componente Intent v2.1.3, los codecs, los modelos de voz y el backbone Realization compartido.

Los pesos se inicializaron a partir de MiniMax H3 y se entrenaron despues por el equipo de Duo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de destilacion a cuatro pasos con cuantizacion FP8 para habilitar inferencia de baja latencia en un modelo de generacion audio-visual.

## Capacidades

- Generacion de video y audio de forma conjunta dentro de un world model.
- Interaccion full-duplex: el modelo esta disenado para operar en ambos sentidos de forma simultanea, no solo como generador unidireccional.
- Inferencia destilada a cuatro pasos, orientada a baja latencia.
- Ejecucion con pesos cuantizados en FP8 para reducir requisitos de memoria.
- Integracion con el runtime Duo y con vLLM-Omni (segun la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue en la informacion disponible.

## Casos de uso

- Avatares conversacionales en tiempo real: el modelo puede generar video y audio de forma sincronizada y full-duplex, lo que permite construir agentes visuales que escuchan y responden a la vez, con la latencia reducida que aporta la destilacion a cuatro pasos.
- Videollamadas sinteticas y agentes de atencion visual: al combinar audio y video en un mismo world model, se pueden simular interlocutores que reaccionan de forma continua a la entrada del usuario.
- Prototipado de experiencias interactivas: desarrolladores que necesiten evaluar interaccion audio-visual en bucle cerrado pueden desplegar el paquete FP8 con el runtime Duo y medir latencia real antes de escalar.
- Investigacion en world models: el paquete sirve como referencia reproducible de una variante destilada y cuantizada, util para comparar tecnicas de destilacion y cuantizacion sobre el mismo backbone.
- Generacion de contenido audiovisual interactivo: aplicaciones de entretenimiento o simulacion donde la respuesta audiovisual debe producirse en pocos pasos de difusion.
- Despliegue con vLLM-Omni: entornos que ya usan este runtime pueden cargar el overlay FP8 junto al bundle causal-base para servir el modelo con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 47,0 GB, por lo que el almacenamiento necesario es de al menos esa cifra mas el bundle `Duo-1.2-causal-base`.
- La cuantizacion FP8 reduce la memoria de inferencia respecto a los pesos en precision completa, pero no se proporcionan cifras concretas de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Duo (script de preparacion con `--model-root` y `--fp8-transformer`) y vLLM-Omni; el runtime debe soportar el formato ModelOpt FP8 o una ruta de conversion equivalente.
- Latencia y throughput estimados: no disponible, aunque el diseno de cuatro pasos de difusion apunta a inferencia de baja latencia.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo-1.2-distill-quant | no disponible | no disponible | no disponible | minimax-h3-community-license | Hugging Face (inclusionAI) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no es autocontenido: requiere el bundle `inclusionAI/Duo-1.2-causal-base` para funcionar.
- La licencia minimax-h3-community-license impone condiciones especificas; deben revisarse LICENSE y NOTICE antes de cualquier uso comercial.
- Los pesos derivan de MiniMax H3, por lo que heredan las restricciones de la licencia original.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en dominios concretos.
- No se documentan idiomas soportados ni limitaciones de contexto.
- El runtime debe soportar ModelOpt FP8 o disponer de una conversion equivalente; de lo contrario, el paquete no es utilizable directamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-distill-quant
- Coleccion de modelos Duo: https://huggingface.co/collections/inclusionAI/duo-v1
- Repositorio de codigo: https://github.com/inclusionAI/Duo
- Pagina del proyecto: https://duo-v1.github.io/
- Informe tecnico: https://github.com/inclusionAI/Duo/blob/main/assets/Duo_Technical_Report.pdf
- Bundle base requerido: inclusionAI/Duo-1.2-causal-base
