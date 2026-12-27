# konnosena/qwen4-35b-a3b-ja-dflash2-drafter

## Resumen

`konnosena/qwen4-35b-a3b-ja-dflash2-drafter` es un modelo borrador (drafter) para decodificacion especulativa del modelo Qwen4-35B-A3B, desarrollado por el usuario konnosena. Su funcion no es generar respuestas por si mismo, sino proponer tokens candidatos que el modelo objetivo verifica mediante muestreo especulativo que preserva la distribucion, de modo que la salida final es identica a la del modelo objetivo y solo cambia la velocidad de decodificacion.

El borrador esta ajustado especificamente para prosa en japones y se integra en el motor qwen4-gb10-engine, pensado para hardware DGX Spark / GB10. El repositorio ocupa 0,8 GB e incluye un unico fichero de pesos en formato safetensors de 753,7 MiB y un fichero auxiliar con los 65.536 ids de token mas frecuentes que restringen la cabeza de propuesta.

Su relevancia es acotada pero tecnica: frente al borrador previo a este ajuste, mejora la tasa de aceptacion del 0,343 al 0,375 y los tokens por paso de verificacion de 2,03 a 2,13, con 3 tokens borrador por paso. Es un componente de optimizacion de inferencia, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 5 capas de ventana deslizante (sliding-window), formato de checkpoint DFlash2 |
| Parametros totales | No disponible de forma explicita; el fichero de pesos ocupa 790.326.352 bytes (753,7 MiB) en BF16, con 81 tensores |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en BF16 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (propio del ecosistema DFlash2); artefacto `.ninfer` tras el parcheo con el motor |

## Arquitectura y entrenamiento

El borrador es un transformer causal de 5 capas con atencion de ventana deslizante, identificado en el check como DFlash2 drafter. Comparte la embedding de tokens y la cabeza de salida con el modelo objetivo Qwen4-35B-A3B, por lo que esos tensores no se incluyen en el repositorio. La cabeza de propuesta se restringe a un subconjunto de 65.536 token ids codificados en `dflash2ja-vocab64k.i32` (int32 little-endian), mientras que la verificacion sobre el modelo objetivo usa el vocabulario completo. El mecanismo de decodificacion especulativa con muestreo que preserva la distribucion garantiza que el borrador no altera la distribucion de salida del modelo objetivo.

El entrenamiento adicional se realizo sobre texto generado por el propio Qwen4-35B-A3B, mayoritariamente en japones, con algo de ingles, codigo y conversaciones de uso de herramientas. No se emplearon datasets externos no comerciales. El codigo de entrenamiento no se publica. El repositorio tambien aporta dos utilidades del motor (`patch_dflash2.py` y `revocab_artifact.py`) para recomponer el artefacto `.ninfer` con el borrador y recortar las filas de la cabeza de propuesta sin recuantizar.

## Capacidades

- Propuesta de tokens para decodificacion especulativa sobre Qwen4-35B-A3B, con 3 tokens borrador por paso.
- Decodificacion de prosa en japones con mayor tasa de aceptacion que el borrador base.
- Propuesta de tokens tambien en ingles, codigo y conversaciones de uso de herramientas, segun los datos de entrenamiento.
- Verificacion de las propuestas mediante muestreo especulativo que preserva la distribucion del modelo objetivo.
- Integracion en el motor qwen4-gb10-engine para hardware DGX Spark / GB10.
- No es un modelo de proposito general: no genera respuestas de forma autonoma ni expone capacidades de razonamiento, vision, audio o tool calling propias.

## Casos de uso

- **Aceleracion de inferencia en japones sobre DGX Spark**: el borrador propone tokens que el modelo objetivo verifica, reduciendo la denominada "verification gap" en prosa japonesa con una tasa de aceptacion del 0,375 frente al 0,343 del borrador base.
- **Ajuste de enginering de decodificacion especulativa**: se usa como borrador de referencia en el motor qwen4-gb10-engine para medir tokens por paso de verificacion (2,13 frente a 2,03) y comparar configuraciones sin reentrenar el objetivo.
- **Despliegue de Qwen4-35B-A3B en produccion con requisitos de latencia**: al no alterar la distribucion de salida, puede sustituirse el borrador por este sin riesgo de cambio de calidad percibida, solo de velocidad.
- **Evaluacion de reduccion de vocabulario en propuestas**: el fichero de 65.536 ids permite estudiar el efecto de restringir la cabeza de propuesta sobre la tasa de aceptacion, manteniendo la verificacion a vocabulario completo.
- **Generacion de codigo y conversaciones de tool use asistidas**: aunque el ajuste principal es japones, los datos de entrenamiento incluyen codigo y conversaciones de herramientas, por lo que puede aportar aceleracion en esos flujos con el motor adecuado.
- **Investigacion sobre destilacion on-policy**: sirve como caso documentado de ajuste de un borrador con texto generado por el propio modelo objetivo, sin datasets externos no comerciales.

## Benchmarks y rendimiento

| Metrica | Borrador previo | Este drafter |
|---|---:|---:|
| Tokens por paso de verificacion | 2,03 | 2,13 |
| Tasa de aceptacion (aceptados / propuestos) | 0,343 | 0,375 |

Condiciones: prosa en japones, 3 tokens borrador por paso, mismo motor y ajustes. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 0,8 GB (pesos safetensors de 753,7 MiB en BF16 mas fichero de vocabulario de 256 KiB).
- GPU objetivo: DGX Spark / GB10, segun el motor qwen4-gb10-engine.
- VRAM adicional para el borrador: la correspondiente a 753,7 MiB de pesos en BF16, mas el artefacto `.ninfer` del modelo objetivo Qwen4-35B-A3B.
- No esta indicado que quepa en GPU de consumo; el despliegue documentado es sobre DGX Spark / GB10.
- Despliegue: via qwen4-gb10-engine con el artefacto `qwen4_35b_a3b.ninfer` parcheado con `patch_dflash2.py` y `revocab_artifact.py`.
- Latencia y throughput exactos: no disponibles; solo se documenta el efecto sobre tokens por paso de verificacion y tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Funcion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este drafter** (`qwen4-35b-a3b-ja-dflash2-drafter`) | Borrador DFlash2 para Qwen4-35B-A3B, ajustado a japones | No disponible (753,7 MiB en BF16, 81 tensores, 5 capas) | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes al momento de la ficha) |
| Borrador DFlash2 base de Qwen4-35B-A3B | Borrador DFlash2 para el mismo objetivo, sin ajuste japones | No disponible | No disponible | No disponible | Referenciado en el motor qwen4-gb10-engine |
| Otros borradores de decodificacion especulativa | Propuesta de tokens para distintos modelos objetivo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo auxiliar, no standalone: solo funciona como borrador de Qwen4-35B-A3B dentro del motor qwen4-gb10-engine; no genera respuestas por si mismo.
- No se puede usar con otros modelos objetivo distintos de Qwen4-35B-A3B.
- El ajuste esta orientado a japones; el beneficio en otros idiomas es menor y no esta cuantificado.
- La tasa de aceptacion de 0,375 implica que aproximadamente el 62,5 % de los tokens propuestos se rechazan, por lo que el margen de mejora frente a decodificacion no especulativa depende mucho del modelo objetivo y del dominio.
- El artefacto debe recompilarse con `patch_dflash2.py` y `revocab_artifact.py`; usar el borrador sin ese paso o con otra version del motor puede fallar la carga.
- No se publica codigo de entrenamiento ni parametros totales del borrador, lo que dificulta reproducir el ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en produccion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de aviso y atribucion de `LICENSE` y `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/konnosena/qwen4-35b-a3b-ja-dflash2-drafter
- Repositorio del motor: https://github.com/konnosena/qwen4-gb10-engine
- Seccion de modelos del motor: https://github.com/konnosena/qwen4-gb10-engine#models
