# kangdawei/PAAT-Mobile-Planner-9B

## Resumen

PAAT-Mobile-Planner-9B es el componente planificador de un agente PAAT ("Plan Apart, Act Together") para el dominio movil, desarrollado por el autor Wei Kangda y publicado en Hugging Face. Se construye sobre el modelo base Qwen/Qwen3.5-9B (revision `c2022362`, 9.653.104.368 parametros) mediante destilacion on-policy (OPD) desde un profesor de mayor tamano (Qwen3.8-27B), manteniendo congelado un ejecutor de 4B (`mobile/executor-4b-sft`) que traduce cada instruccion en una accion GUI.

El modelo consume la tarea, las capturas de pantalla actual y previas, las acciones ya ejecutadas y su propio plan anterior, y produce un breve razonamiento seguido de una instruccion (un unico paso siguiente, con objetivos nombrados por su etiqueta visible) y un plan actualizado. Es relevante porque demuestra que destilar solo la planificacion, sin modificar el ejecutor, mejora la tasa de exito en el entorno MobileGym de 40,1% (ejecutor solo) a 52,1%, acercandose al limite superior del planificador de 27B (56,0%). Es un artefacto de investigacion con una sola ronda de OPD y sin datos de uso publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, base `Qwen/Qwen3.5-9B`); el detalle interno no figura en la informacion disponible |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other`, con `license_name: tbd` (pendiente de anunciar) |
| Formato de pesos | safetensors (libreria `transformers`), tamano del repositorio 19,3 GB |

## Arquitectura y entrenamiento

Arquitectura derivada de Qwen3.5-9B con pipeline `image-text-to-text`: el modelo procesa texto e imagenes (capturas de pantalla) y genera texto estructurado en dos salidas logicas (Instruction y Plan) precedido de un razonamiento corto. El rol es exclusivamente de planificador; la ejecucion GUI la realiza un modelo separado congelado de 4B.

El entrenamiento consiste en una ronda de destilacion on-policy (OPD) partiendo del checkpoint `mobile/planner-9b-sft`. En cada ronda el planificador conduce al ejecutor congelado sobre aproximadamente 10.000 pasos de tareas nuevas y muestrea sus salidas con temperatura 1,0; Qwen3.8-27B, provisto de su propio razonamiento y decision como contexto privilegiado, puntua los tokens del planificador. La ventaja por token es A = log π_teacher − log π_planner y se optimiza con PPO-clip (epsilon 0.2/0.28), 80 pasos con batch global de 64, tasa de aprendizaje 3e-7 y sin termino KL. Los resultados por ronda son 52,1 / 50,7 / 48,8% de exito; este checkpoint corresponde a la mejor ronda (ronda 1). Los datos de entrenamiento (unas 10.000 filas on-policy por ronda) no se publican y deben regenerarse ejecutando el pipeline de OPD del repositorio.

## Capacidades

- Planificacion en multiples pasos para tareas moviles: genera una instruccion de un solo paso y un plan actualizado en cada iteracion.
- Razonamiento visual sobre capturas de pantalla actuales y previas (entrada image-text-to-text).
- Uso de estado de episodio: incorpora acciones ejecutadas y su plan anterior como contexto.
- Generacion de texto estructurado con secciones de pensamiento, Instruction y Plan, orientada a agentes GUI.
- Nombrado de objetivos por etiqueta visible, lo que facilita que el ejecutor 4B mapee la instruccion a una accion.
- Soporte de integracion con un ejecutor externo de 4B y un harness de evaluacion propio mediante servidor SGLang.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible (idiomas no documentados).
- Capacidades de audio o modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Investigacion en destilacion de agentes: reproducir el pipeline OPD del repositorio usando este checkpoint como referencia de mejor ronda (52,1% en MobileGym) para comparar rondas adicionales.
- Automatizacion de tareas en simulador Android (MobileGym): ejecutar tareas de 256 tipos sobre el entorno simulado para evaluar politicas de planificacion con un ejecutor 4B congelado.
- Generacion de datos sinteticos de planificacion movil: usar las trayectorias del planificador sobre tareas nuevas como filas on-policy para entrenar planificadores mas pequenos.
- Prototipado de agentes de computer use con separacion planificador/ejecutor: investigar como cambia la tasa de exito al sustituir el ejecutor 4B por otro modelo de acciones GUI.
- Analisis de errores en agentes GUI: el plan explicito por paso permite inspeccionar donde diverge la planificacion del profesor 27B en tareas con recompensa devuelta inferior a 0,999.
- Benchmarking interno de planificacion movil: evaluar con el harness del repositorio, maximo 100 pasos, exito definido como retorno >= 0,999, media de tres pasadas.
- Despliegue como servicio de planificacion en SGLang dentro de un entorno controlado (simulador), con preset de muestreo oficial y penalty de presencia 0.0, mientras el ejecutor usa decodificacion greedy.

## Benchmarks y rendimiento

Tasa de exito en MobileGym (256 tareas), media de tres pasadas, maximo 100 pasos, exito = retorno >= 0,999.

| Sistema | Exito MobileGym (%) |
|---|---|
| Ejecutor 4B solo | 40,1 |
| Este planificador + ejecutor 4B | 52,1 (+12,0 frente al ejecutor solo) |
| Planificador 27B + ejecutor 4B (limite superior) | 56,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; con 9,65B de parametros, la carga en precision completa exige del orden de 20 GB de pesos, mas el coste de las imagenes de entrada.
- Tamano del repositorio indicado: 19,3 GB en safetensors.
- GPU recomendadas: no indicadas por el autor. La evaluacion oficial usa SGLang como servidor.
- Cabe en GPU de consumo: no confirmado; la informacion no incluye versiones cuantizadas publicadas (no se listan GGUF ni AWQ/GPTQ).
- Opciones de despliegue: server SGLang y ejecucion via `transformers` (directorio estandar con pesos, tokenizer, chat template y processor); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el checkpoint debe colocarse en `$PAAT_WORKSPACE/checkpoints/mobile/planner-9b-paat-r1/` para el harness del repositorio; el ejecutor `mobile/executor-4b-sft` se ejecuta con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MobileGym (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Mobile-Planner-9B | 9,65B | no disponible | 52,1 (con ejecutor 4B) | other / tbd | Hugging Face, 0 descargas |
| Planificador inicial `mobile/planner-9b-sft` | no disponible | no disponible | por debajo de 52,1 (base de la OPD; valor exacto no publicado) | no disponible | interno al proyecto |
| Planificador Qwen3.8-27B (limite superior) | no disponible | no disponible | 56,0 (con ejecutor 4B) | no disponible | usado como profesor, no como checkpoint publico |
| Ejecutor `mobile/executor-4b-sft` solo | ~4B | no disponible | 40,1 | no disponible | referenciado en la model card |

No se dispone de comparativos de la informacion con otros agentes GUI publicos de tamano similar (mismo contexto, licencia o benchmarks).

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en los benchmarks y entornos simulados citados (MobileGym); no hay evidencia de generalizacion fuera de ese simulador.
- Es un artefacto de investigacion: la model card advierte de que el agente puede ejecutar acciones irreversibles y no debe ejecutarse sin supervision sobre cuentas o datos reales.
- La licencia es `other` con `license_name: tbd`, pendiente de anuncio; las condiciones de uso comercial no son conocidas y no deben asumirse.
- Sin datos de idiomas, contexto, cuantizaciones ni sesgos conocidos en la informacion disponible.
- El rendimiento degrada con rondas adicionales de OPD (rondas 2 y 3: 50,7 y 48,8%), por lo que este checkpoint no debe sustituirse a ciegas por uno posterior.
- Los datos de entrenamiento on-policy no estan publicados; solo se pueden reproducir regenerandolos con el pipeline del repositorio.
- Riesgo de alucinacion y errores de planificacion: no cuantificado en la informacion; el modelo depende de capturas de pantalla y de su propio plan previo.
- Sin resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K), lo que limita la comparacion externa.
- El sistema completo requiere el ejecutor 4B y el harness del repositorio; no hay garantia de compatibilidad con servidores distintos de SGLang en la evaluacion.
- Publicacion con 0 descargas y 0 likes en la fecha de consulta: sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kangdawei/PAAT-Mobile-Planner-9B
- Repositorio de codigo, entornos y resultados completos: https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B (revision `c2022362`)
- Papers, blogs y demos adicionales: no disponibles.
