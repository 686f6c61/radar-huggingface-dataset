# basecompute/Inkling-2-Mini-DFlash2

## Resumen

Inkling-2-Mini-DFlash2 para baseRT es un borrador especulativo (speculative decoding drafter) empaquetado como sidecar `.base` para el motor de inferencia baseRT. No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos para acelerar la decodificacion del modelo objetivo basecompute/Inkling-2-Mini. Lo publica basecompute, que actua como empaquetador del drafter original de incoai (incoai/Inkling-2-Mini-DFlash2), bajo licencia Apache-2.0.

El artefacto implementa un esquema de bloques DFlash 2 con bloque de 8 tokens, 4 taps sobre las capas 5, 23, 41 y 48 del modelo objetivo, un selector de candidatos de rango 256 y top-k 16. El drafter propone 7 tokens por ronda y el modelo objetivo los verifica en un unico forward de 8 filas, de modo que la salida final siempre la produce el modelo objetivo y la correccion queda garantizada por verificacion.

Su relevancia es practica: permite reducir el coste de decodificacion autoregresiva de Inkling-2-Mini sin alterar la distribucion de salida. El paquete pesa 1,9 GB (1.911.362.048 bytes, 85 tensores en f16) y esta pensado exclusivamente para builds de baseRT que expongan los taps de estado oculto requeridos por el borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash 2 (bloques) empaquetado como sidecar baseRT `.base` |
| Parametros totales | no disponible (85 tensores, 1.911.362.048 bytes en f16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (sidecar mantenido en f16 de extremo a extremo); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.base` (sidecar baseRT), 85 tensores f16 |

## Arquitectura y entrenamiento

El componente es un borrador de decodificacion especulativa basado en bloques DFlash 2. Opera con bloques de 8 posiciones y lee cuatro taps de estado oculto del modelo objetivo en las capas 5, 23, 41 y 48. Incorpora un selector de candidatos de rango 256 con top-k 16, encargado de elegir que token propone en cada posicion del bloque. La cabecera del paquete registra `selector_softcap_mode: after_correction`, lo que indica que el soft cap de logits (valor 30) se aplica despues de que el selector anada su termino de pares, tal como especifica la configuracion del propio borrador.

El flujo de inferencia es el habitual en decodificacion especulativa verificada: el drafter propone 7 tokens por ronda y el modelo objetivo los comprueba en un unico forward de verificacion de 8 filas. La salida es siempre la del modelo objetivo, por lo que un borrador imperfecto solo reduce la tasa de aceptacion, nunca la calidad. No se dispone de informacion sobre el dataset de entrenamiento del borrador, el numero de tokens utilizados ni si hubo etapas de ajuste adicionales; la model card solo documenta el proceso de conversion (conversor baseRT 0.5.4, vocabulario de 200.058 entradas, revision de origen `4f9088ea66c21f2b99ed657d1941c306b03e84d2`).

## Capacidades

- Aceleracion de decodificacion del modelo objetivo Inkling-2-Mini mediante propuesta de bloques de 7 tokens por ronda.
- Verificacion en un unico forward de 8 filas contra el modelo objetivo, con correccion garantizada de cada propuesta.
- Seleccion de candidatos con selector de rango 256 y top-k 16.
- Lectura de taps de estado oculto en las capas 5, 23, 41 y 48 del modelo objetivo.
- Aplicacion del soft cap de logits (30) en modo `after_correction`.
- No genera texto de forma autonoma, no soporta tool calling, agentes, vision ni audio: su unica funcion es el borrado especulativo.

## Casos de uso

- Servicio de inferencia de baja latencia con Inkling-2-Mini: integrar el sidecar mediante `superfluid serve <Inkling-2-Mini.base> --speculate dflash:<ruta al .base>` para reducir el tiempo por token en despliegues interactivos.
- Reduccion de coste en GPU en produccion: al aumentar los tokens aceptados por forward de verificacion, se amortiza el coste de memoria de banda de la decodificacion autoregresiva del modelo objetivo.
- Chat multi-turno de alto volumen: la aceleracion de decodificacion beneficia a cargas con muchas peticiones cortas donde la latencia de generacion domina el coste.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible de DFlash 2 frente a otros esquemas de borrado sobre el mismo modelo objetivo.
- Despliegues con presupuesto de VRAM ajustado: el sidecar ocupa 1,9 GB en f16 y se anade al modelo objetivo, por lo que encaja en configuraciones donde no cabe un segundo modelo grande.
- Entornos de investigacion sobre decodificacion especulativa: permite medir tasas de aceptacion y efecto del soft cap del selector sin modificar el modelo objetivo.
- Pipelines internos que ya usan baseRT: la integracion es directa mediante la rama `inkling2-mini-dflash2` (desde `7969bea`, 2026-12-01) del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,9 GB adicionales para el sidecar en f16, mas la VRAM del modelo objetivo Inkling-2-Mini (no disponible en la informacion proporcionada).
- GPU recomendadas: no disponible; depende del modelo objetivo y del build de baseRT.
- Cabe en GPU de consumo: el sidecar por si solo si (1,9 GB), pero el conjunto con el modelo objetivo depende de los requisitos de este, no documentados.
- Opciones de despliegue: exclusivamente baseRT, mediante `superfluid serve` con la opcion `--speculate dflash:`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de build: es necesario un build de baseRT cuyo forward de Inkling exponga los taps de estado oculto; en baseRT-internal es la rama `inkling2-mini-dflash2` (desde `7969bea`, 2026-12-01). El build `inkling2-mini-tune-1` (`23b7316a2`) incluye el drafter DFlash 2 y la verificacion multirrow de Inkling, pero no los taps, por lo que no puede borrar para Inkling.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basecompute/Inkling-2-Mini-DFlash2 | Borrador especulativo DFlash 2 (sidecar baseRT) | 1,9 GB f16 | no disponible | Apache-2.0 | Hugging Face, solo baseRT |
| incoai/Inkling-2-Mini-DFlash2 | Borrador especulativo DFlash 2 (original) | no disponible | no disponible | Apache-2.0 | Hugging Face, formato original |
| basecompute/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo basecompute/Inkling-2-Mini y un build de baseRT compatible, el artefacto no produce salida util.
- Requiere un build de baseRT que exponga los taps de estado oculto (rama `inkling2-mini-dflash2`); builds anteriores como `inkling2-mini-tune-1` no sirven para borrar con Inkling.
- Si el motor no lee la clave `selector_softcap_mode`, aplica el soft cap antes de la correccion del selector, lo que elige un candidato distinto en algunas posiciones y reduce la tasa de aceptacion; la salida sigue siendo la del modelo objetivo.
- Este paquete sustituye a una conversion anterior de los mismos pesos sin la clave de cabecera (sha256 `61557ea0ecfd…78211f4f`); solo difiere la cabecera, los 85 tensores son identicos byte a byte.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del borrador; al no generar texto final, estos riesgos recaen en el modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el uso en produccion queda condicionado por la licencia y los terminos del modelo objetivo y del motor baseRT.
- No se documentan requisitos de contexto ni comportamiento fuera de la ventana del modelo objetivo.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/basecompute/Inkling-2-Mini-DFlash2
- Borrador original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/basecompute/Inkling-2-Mini
