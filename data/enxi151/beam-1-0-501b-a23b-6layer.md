# enxi151/Beam-1.0-501B-A23B-6layer

## Resumen

Beam-1.0-501B-A23B-6layer es un recorte experimental del modelo base reflection/Beam-1.0-501B-A23B, publicado por el usuario enxi151. Segun la model card, se trata de las seis primeras capas del decodificador del modelo original, conservando todos los expertos, los embeddings, la normalizacion final y la cabeza LM. La metadata de capas se ha truncado a seis entradas.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamano de repositorio de 66,7 GB. Su proposito declarado es servir de apoyo a pruebas de integracion continua (CI) del proyecto Miles, por lo que no es un modelo pensado para uso general en produccion. La informacion publicada no incluye pipeline, idiomas soportados ni resultados de evaluacion.

Por su naturaleza de recorte parcial con todos los expertos retenidos, resulta relevante unicamente como artefacto tecnico para validar infraestructura de inferencia o carga de modelos MoE truncados, no como alternativa funcional al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos (MoE), segun el nombre del modelo y la referencia a expertos en la model card; detalles completos no disponibles |
| Parametros totales | 501B segun el identificador del modelo (no verificado en la model card) |
| Parametros activos | 23B segun el identificador del modelo (no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que este repositorio contiene las seis primeras capas del decodificador de reflection/Beam-1.0-501B-A23B, manteniendo todos los expertos, los embeddings, la normalizacion final y la cabeza LM. La metadata de capas se ha truncado a seis entradas. El identificador sugiere una arquitectura MoE con 501B parametros totales y 23B activos, aunque la model card no detalla el numero de expertos, el ratio de activacion ni la dimension oculta.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas. El recorte se realizo sobre una revision concreta del modelo base (commit 26ffcbfd40e0167180348f80658bc36f33fe9b10), lo que sugiere que el artefacto deriva de un finetune o fork de dicho modelo base.

## Capacidades

- Generacion de texto: no verificada en este recorte; al conservar embeddings, normalizacion final y cabeza LM, el modelo es tecnicamente capaz de producir tokens, pero la truncacion a seis capas degrada severamente la calidad esperada.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso previsto declarado: pruebas de CI del proyecto Miles ("For Miles CI only").

## Casos de uso

- Pruebas de integracion continua (CI) del proyecto Miles: el caso de uso explicitamente declarado por el autor. El modelo sirve como fixture para validar pipelines de carga de pesos safetensors y de modelos MoE truncados.
- Validacion de infraestructura de inferencia MoE: al retener todos los expertos con solo seis capas, permite comprobar que un motor de inferencia (por ejemplo, vLLM o TGI) enruta correctamente tokens hacia expertos y gestiona metadata de capas incompleta.
- Pruebas de carga y memoria en GPUs: util para medir el comportamiento de cargadores de checkpoints cuando el numero de capas declarado no coincide con el del modelo base.
- Desarrollo de herramientas de conversion de formatos: sirve para probar scripts que convierten safetensors a GGUF u otros formatos con arquitecturas MoE parciales.
- Verificacion de pipelines de cuantizacion: permite comprobar que herramientas de cuantizacion manejan checkpoints truncados sin fallar en la metadata.
- Docencia y experimentacion sobre truncacion de modelos: util para ilustrar el efecto de eliminar capas intermedias en un transformer MoE, aunque no se recomienda para evaluaciones de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamano del repositorio es de 66,7 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos en precision de almacenamiento, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el volumen de pesos (66,7 GB) supera la VRAM de la mayoria de GPU de consumo actuales en precision completa, aunque no se ha confirmado el formato numerico de los pesos.
- Opciones de despliegue: no disponible. Al ser un recorte con metadata de capas truncada, es probable que muchos motores estandar rechacen el checkpoint o requieran configuracion manual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| enxi151/Beam-1.0-501B-A23B-6layer | 501B totales / 23B activos segun identificador (no verificado) | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes | Recorte de 6 capas para CI |
| reflection/Beam-1.0-501B-A23B | 501B totales / 23B activos segun identificador | no disponible | no disponible | Hugging Face (modelo base) | Modelo completo del que deriva el recorte |
| Alternativas MoE de ~500B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es un recorte de solo seis capas del decodificador; la calidad de generacion sera muy inferior a la del modelo base y no debe usarse para tareas reales.
- El autor declara explicitamente que es "For Miles CI only", por lo que su uso en produccion no esta respaldado.
- La metadata de capas esta truncada a seis entradas, lo que puede provocar errores de carga en motores de inferencia que validen la configuracion contra el modelo base.
- El recuento de parametros del identificador no esta verificado; no debe usarse para estimar VRAM ni requisitos de despliegue.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su utilidad practica fuera de CI es muy limitada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/enxi151/Beam-1.0-501B-A23B-6layer
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B/tree/26ffcbfd40e0167180348f80658bc36f33fe9b10
