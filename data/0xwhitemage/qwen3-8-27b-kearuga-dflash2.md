# 0xWhiteMage/Qwen3.8-27B-Kearuga-DFlash2

## Resumen

Qwen3.8-27B-Kearuga-DFlash2 es un modelo borrador (drafter) para decodificacion especulativa, publicado por el usuario 0xWhiteMage en Hugging Face. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que un modelo objetivo de mayor tamano, `0xWhiteMage/Qwen3.8-27B-Kearuga`, verifica con su propia cabeza de salida. El resultado es una aceleracion de la decodificacion sin alterar la distribucion de salida del modelo objetivo, salvo diferencias de redondeo en bf16.

El modelo deriva de `z-lab/Qwen3.8-27B-DFlash2` mediante destilacion sobre las salidas del modelo objetivo Kearuga y se distribuye cuantizado en NVFP4 (W4A4, formato ModelOpt) con escalas de activacion calibradas sobre caracteristicas de Kearuga. Incorpora ademas una cabeza de borrador podada por frecuencia a 64K. El repositorio ocupa 7,9 GB y el recuento real de parametros en safetensors es de 1.124.865.280 (aproximadamente 1,12 mil millones), muy por debajo del "27B" que aparece en el nombre, que hace referencia al modelo objetivo y no al borrador.

Su relevancia es practica: en un unico NVIDIA DGX Spark (GB10, Grace-Blackwell, SM121), el autor reporta incrementos de hasta el 14,5 % en un solo flujo y del 10,8 % con cuatro flujos concurrentes frente al borrador BF16 de referencia, con una huella de 1,55 GB frente a 3,85 GB. La licencia Apache 2.0 facilita su integracion en despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3, adaptado como borrador de decodificacion especulativa (DFlash 2) |
| Parametros totales | 1.124.865.280 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K en el modelo objetivo; cabeza de borrador podada a 64K |
| Tipos de cuantizacion | NVFP4 (W4A4, layout ModelOpt); base BF16 disponible en el modelo de origen |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit declarado en metadatos; NVFP4 en la practica) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre la familia Qwen3 y el linaje DFlash 2 de z-lab. Se entrena por destilacion sobre las salidas del modelo objetivo Kearuga, de modo que sus predicciones se alinean con la distribucion que el verificador aceptara. La innovacion principal es la cuantizacion NVFP4 en formato W4A4 con escalas de activacion calibradas sobre las activaciones reales de Kearuga, lo que reduce el peso del borrador de 3,85 GB en BF16 a 1,55 GB. En un GB10, cuyo ancho de banda unificado es de 273 GB/s, el ciclo de decodificacion esta limitado por memoria, por lo que cada byte eliminado del flujo de pesos se traduce directamente en tiempo de ejecucion ahorrado.

La segunda innovacion es una cabeza de borrador podada por frecuencia a 64K, aplicada como superposicion sobre el modelo. El autor reporta que esta poda aporta la mayor parte de la mejora adicional (de +7,9 % a +14,5 % en C1). El borrador opera con K = 12 tokens propuestos por paso, frente a K = 10 de la referencia. La verificacion corre a cargo del `lm_head` BF16 intacto del modelo objetivo, por lo que el borrador solo puede afectar a la velocidad y no al contenido generado, salvo empates numericos en bf16.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre el modelo objetivo Kearuga.
- Aceleracion de decodificacion en dominios de codigo, matematicas, llamadas a herramientas, prosa e instrucciones.
- Soporte de tool calling heredado del modelo objetivo (medido en el banco de pruebas: 80,8 a 114,6 tok/s en el dominio de llamadas a herramientas).
- Razonamiento multi-paso y agentes a traves del modelo objetivo, no de forma autonoma.
- Capacidades multilingues limitadas a ingles y chino, heredadas del objetivo.
- Modo thinking desactivable; las mediciones del autor se realizaron con thinking desactivado.
- No es un modelo autonomo: no debe usarse sin el verificador correspondiente.

## Casos de uso

- Servicio de inferencia de baja latencia en un DGX Spark: desplegar el par objetivo + borrador con SGLang para obtener entre 33 y 35 tok/s en un solo flujo, adecuado para asistentes interactivos en hardware de borde.
- Atencion al cliente automatizada: el modelo objetivo mantiene conversaciones multi-turno con contexto de hasta 262K tokens, y el borrador reduce el coste por token generado en dominios de prosa e instrucciones.
- Generacion de codigo en produccion: con 57,6 tok/s en el dominio de codigo en C1, el par resulta viable para autocompletado y generacion de parches en pipelines de CI/CD donde la latencia importa.
- Razonamiento matematico por lotes: 62,2 tok/s en C1 en el dominio de matematicas permite procesar lotes de problemas GSM8K con mayor throughput sin cambiar la calidad de salida.
- Agentes con llamadas a herramientas: el dominio de tool calls alcanza 114,6 tok/s en C1, lo que favorece bucles agente-herramienta con muchas llamadas cortas.
- Despliegue con cuatro flujos concurrentes: 108,9 tok/s agregados en C4 permiten servir a varios usuarios simultaneos en un solo GB10 con una huella de 1,55 GB para el borrador.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio de servicio en GitHub y los datos de bake-off sirven como referencia reproducible para investigar cuantizacion NVFP4 en borradores.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un NVIDIA DGX Spark (GB10, SM121), con contexto de 262K activado y reloj SM fijado a 2400 MHz. La metrica es tok/s netos de decodificacion, excluyendo el tiempo hasta el primer token.

| Configuracion | C1 (tok/s) | C4 agregado (tok/s) | Dominios mejores |
|---|---|---|---|
| Borrador BF16 de referencia, K = 10 | 30,85 | 98,31 | — |
| Este borrador, K = 12, SGLang estandar | 33,30 (+7,9 %) | 102,57 (+4,3 %) | 10 / 10 |
| Este borrador, K = 12, con mapa de cabeza 64K | 35,33 (+14,5 %) | 108,90 (+10,8 %) | 10 / 10 |

Desglose por dominio en C1 (medianas de 20 peticiones), borrador con mapa 64K frente a referencia BF16:

| Dominio | Referencia (tok/s) | Este borrador (tok/s) | Delta |
|---|---|---|---|
| Codigo | 46,27 | 57,62 | +23,1 % |
| Matematicas | 51,21 | 62,18 | +24,2 % |
| Llamadas a herramientas | 80,82 | 114,63 | +26,2 % |
| Prosa | 19,4 | 21,6 | +11,3 % |
| Seguimiento de instrucciones | 19,9 | 21,8 | +9,5 % |

Puerta de calidad Quality-200 (conjunto congelado de 200 tareas): 155/180 aprobadas (GSM8K 67/80, HumanEval 38/40, IFEval 34/40, codificacion agentica 16/20), dentro de la banda preregistrada de 154 a 160. El modelo objetivo por si solo obtiene 157. Fidelidad frente a la base BF16: KL media 0,0165, JS 0,0034, acuerdo top-1 40/40. En 40 prompts con 256 tokens greedy, las continuaciones divergen en 28/40 casos, siempre en empates bf16 con margen top-2 inferior o igual a 0,25.

## Requisitos de hardware

- VRAM estimada: 1,55 GB para el borrador en NVFP4; 3,85 GB en BF16. El modelo objetivo Kearuga requiere memoria adicional no especificada en la informacion disponible.
- GPU validadas: NVIDIA DGX Spark (GB10, Grace-Blackwell, SM121). El autor advierte que las cifras no son comparables con RTX 5090 o B200.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras; el borrador por si solo es pequeno, pero el objetivo de 27B condiciona el requisito total.
- Despliegue: SGLang, con el repositorio de servicio del autor en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,30 a 35,33 tok/s en C1 y 102,57 a 108,90 tok/s en C4 agregado en GB10.
- Limitacion fisica: el ancho de banda unificado de 273 GB/s del GB10 marca el techo; el reloj nativo de ejecucion es de 2,40 a 2,48 GHz y el ciclo esta limitado por memoria, no por computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Kearuga-DFlash2 (este) | 1,12 B | 64K en cabeza de borrador; 262K en objetivo | +14,5 % C1 y +10,8 % C4 frente a BF16 | Apache 2.0 | Hugging Face, 95 descargas |
| z-lab/Qwen3.8-27B-DFlash2 (base) | no disponible | no disponible | Referencia BF16: 30,85 tok/s C1, 98,31 tok/s C4 | no disponible | Hugging Face |
| 0xWhiteMage/Qwen3.8-27B-Kearuga (objetivo) | 27 B (segun nombre) | 262K | Quality-200: 157/180 | no disponible | Hugging Face |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Kearuga y un servidor con soporte de decodificacion especulativa (SGLang).
- Las cifras de rendimiento estan medidas exclusivamente en GB10 y no son extrapolables a otras GPU.
- Divergencia numerica: en 28 de 40 prompts las continuaciones difieren del objetivo sin especulacion, siempre en empates bf16 con margen top-2 inferior o igual a 0,25; no se observaron divergencias en posiciones decididas.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo objetivo y los datos de destilacion.
- Riesgo de alucinacion: el borrador no puede introducirlo por si mismo, ya que el objetivo verifica cada token, pero el objetivo conserva el riesgo habitual de un modelo de 27B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base z-lab y del objetivo Kearuga, no indicadas.
- La cabeza de borrador esta podada a 64K, por lo que la aceleracion puede degradarse con contextos muy superiores.
- El banco Quality-200 tiene un suelo de ruido cercano al empate (banda 154 a 160), por lo que las diferencias de calidad entre borradores no son concluyentes.
- El repositorio tiene 95 descargas y 1 like: validacion externa practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xWhiteMage/Qwen3.8-27B-Kearuga-DFlash2
- Modelo objetivo: https://huggingface.co/0xWhiteMage/Qwen3.8-27B-Kearuga
- Borrador base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio de servicio: https://github.com/0xWhiteMage/Qwen3.8-27B-Kearuga-SGLang-DGX-Spark-DFlash2
- Historial de commits: https://huggingface.co/0xWhiteMage/Qwen3.8-27B-Kearuga-DFlash2/commits/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor en X: https://x.com/0xWhiteMage
- Articulos referenciados en metadatos: arXiv:2502.14856, arXiv:2607.01893, arXiv:2605.18810, arXiv:2605.29343
