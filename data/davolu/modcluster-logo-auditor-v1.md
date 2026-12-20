# davolu/modcluster-logo-auditor-v1

## Resumen

ModCluster Logo Auditor v1 es un modelo de lenguaje pequeno (17,8 MB) desarrollado por el usuario davolu para la aplicacion Logo Studio de modcluster.com. Se trata de un modelo entrenado desde cero especificamente para auditar logotipos vectoriales SVG generados o pegados por el usuario, evaluandolos en cinco ejes: legibilidad como favicon a 16 px, supervivencia en una sola tinta, contraste en modo claro y oscuro, equilibrio optico y distintividad. A partir de ese analisis, el modelo produce guias accionables de kit de marca.

Su relevancia radica en su enfoque de despliegue: el modelo esta disenado para ejecutarse integramente en el navegador, de forma offline, sin llamadas a APIs en la nube, lo que lo hace adecuado para entornos con requisitos de privacidad o conectividad limitada. La licencia Apache-2.0 permite su inspeccion, redistribucion y uso comercial sin restricciones adicionales. No se dispone de informacion sobre arquitectura, numero de parametros, contexto o datos de entrenamiento mas alla del tamano del fichero de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 17,8 MB en int8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `logo-auditor-v1.int8.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio (`.bin`, int8), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero para flujos de trabajo de diseno de logotipos vectoriales, con un vocabulario compartido definido en `tokenizer.json`. No se especifica la arquitectura subyacente (transformer, SSM u otra), ni el numero de parametros, ni el volumen o composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica innovacion tecnica destacada es su empaquetado y ejecucion: los pesos en int8 ocupan 17,8 MB y estan pensados para inferencia local en navegador (escritorio o movil) sin dependencia de servicios externos. No se detalla si emplea decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Evaluacion de logotipos SVG en cinco ejes: legibilidad como favicon a 16 px, supervivencia en una sola tinta, contraste en modo claro y oscuro, equilibrio optico y distintividad.
- Generacion de guias accionables de kit de marca a partir del analisis.
- Procesamiento de SVG vectoriales generados por el usuario o pegados en la interfaz.
- Ejecucion 100 % offline en navegador, sin llamadas a la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Auditoria de logotipos en el navegador: el modelo analiza un SVG pegado por el usuario y devuelve una evaluacion en los cinco ejes, ejecutandose localmente sin enviar el diseno a un servidor, lo que protege la confidencialidad de la marca.
- Control de calidad previo a la entrega de un kit de marca: un disenador puede pasar el logotipo final por el auditor antes de exportarlo para detectar problemas de legibilidad a 16 px o de contraste en modo oscuro.
- Revision de favicons en un pipeline de diseno web: el modelo comprueba si el logotipo mantiene su identidad al reducirse a 16 px, evitando regresiones visuales en la pestana del navegador.
- Validacion de versiones monocromas: al evaluar la supervivencia en una sola tinta, el modelo ayuda a decidir si un logotipo funciona en impresion a una tinta, grabado o serigrafia.
- Generacion de guias de marca accionables: a partir del analisis, el modelo redacta recomendaciones concretas que pueden incorporarse directamente a un manual de identidad.
- Uso en entornos sin conectividad o con requisitos de privacidad: al ejecutarse offline en el navegador, es adecuado para auditorias en dispositivos aislados o en organizaciones que no permiten enviar activos de marca a servicios externos.
- Integracion en la SDK de ModCluster: los desarrolladores pueden invocar el modelo desde `modcluster-sdk` para automatizar la revision de logotipos dentro de sus propias herramientas de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos ocupan 17,8 MB en int8, por lo que el modelo cabe en memoria de cualquier dispositivo convencional.
- GPU recomendadas: no disponible; al ejecutarse en navegador, no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible; el diseno apunta a ejecucion en CPU dentro del navegador, en escritorio o movil.
- Opciones de despliegue: inferencia en navegador mediante la SDK de ModCluster (`github.com/davolu/modcluster-sdk`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; se trata de un modelo de dominio muy especifico (auditoria de logotipos SVG) sin alternativas documentadas en la ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo pequeno y especializado, la model card no reporta evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: el modelo esta entrenado exclusivamente para logotipos SVG en el contexto de Logo Studio; no se documenta su comportamiento fuera de ese dominio. No hay informacion sobre versionado, evaluaciones de robustez ni mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-logo-auditor-v1
- Logo Studio (modcluster.com): https://modcluster.com
- SDK de ModCluster: https://github.com/davolu/modcluster-sdk
