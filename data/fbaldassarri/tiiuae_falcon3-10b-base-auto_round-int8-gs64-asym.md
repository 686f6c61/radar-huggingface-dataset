# fbaldassarri/tiiuae_Falcon3-10B-Base-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/tiiuae_Falcon3-10B-Base-auto_round-int8-gs64-asym`, una version cuantizada a INT8 del modelo base Falcon3-10B-Base desarrollado por el Technology Innovation Institute (TII) de Abu Dabi. La cuantizacion la ha realizado el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1, aplicando cuantizacion de solo pesos (WoQ) con el algoritmo SignRound, 8 bits, tamano de grupo 64 y esquema asimetrico.

El artefacto esta pensado para inferencia en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (via OpenVINO). No es un modelo afinado ni alineado: es un modelo base de completado de texto, por lo que espera prompts de texto crudo y no sigue instrucciones conversacionales.

Conviene senalar una discrepancia relevante: el identificador del repositorio indica "10B", pero el recuento real de parametros en los safetensors publicados es de 3.366.128.640 (aproximadamente 3,37 mil millones). El modelo es de licencia "other" (Falcon Terms and Conditions) y solo declara ingles. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type declarado: llama); derivada de Falcon3-10B-Base |
| Parametros totales | 3.366.128.640 segun safetensors del repo (el nombre indica 10B; discrepancia no aclarada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, solo pesos (WoQ), group size 64, asimetrica, algoritmo SignRound (AutoRound) |
| Idiomas soportados | en (ingles) |
| Licencia | other (Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors (libreria transformers; tambien compatible con text-generation-inference) |

Datos adicionales de la cuantizacion: version de AutoRound 0.16.1, `torch_dtype` bfloat16 para el ajuste, calibracion en CPU con 128 muestras, 200 iteraciones, longitud de secuencia 512, batch 4, duracion registrada de 31.072 s (unas 8,6 horas), completada el 2026-11-27. Tamano del repositorio: 13,2 GB.

## Arquitectura y entrenamiento

El modelo subyacente es Falcon3-10B-Base de TII, un transformer causal decoder-only. La model card del artefacto cuantizado no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; al tratarse de una variante "Base", lo esperable es que no haya alineamiento por preferencias, aunque este extremo no se confirma en la informacion disponible. Tampoco se documentan innovaciones de atencion ni tecnicas de decodificacion especulativa.

La innovacion de este artefacto es exclusivamente la cuantizacion. Intel AutoRound aplica SignRound, una optimizacion de tipo SignSGD sobre los parametros de redondeo por bloque, minimizando la perdida de reconstruccion respecto al modelo en bfloat16. La telemetria publicada cubre 40 bloques: la perdida final media por bloque es practicamente nula (0,00000), con maximo de 0,00001 en el bloque 39, y una mejora media de 2,08x frente al redondeo simple (round-to-nearest). El bloque 39 es el peor caso, con mejora de 1,32x. Estos datos indican una reconstruccion muy fiel a nivel de bloque, pero no sustituyen a una evaluacion aguas abajo de calidad de generacion.

## Capacidades

- Generacion de texto y completado de texto crudo: es un modelo base, sin plantilla de instrucciones; el `prompt_template` declarado es simplemente `{prompt}`.
- Razonamiento y conocimiento general heredados del modelo base, sin garantia de alineamiento conversacional.
- Generacion de codigo y matematicas: capacidad plausible por herencia del base, pero no verificada en la informacion disponible.
- Tool calling / function calling: no disponible; un modelo base sin afinado no soporta de forma fiable este patron.
- Agentes y razonamiento multi-paso: no disponible por la misma razon.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Inferencia optimizada en hardware Intel: CPU, iGPU Arc y NPU Core Ultra.

## Casos de uso

- Completado de texto en aplicaciones de autocompletado o redaccion asistida: al ser un modelo base, encaja en escenarios donde se parte de un prefijo y se espera continuacion coherente, sin necesidad de seguir instrucciones.
- Generacion de texto en servidores sin GPU: la cuantizacion INT8 y el soporte via intel-extension-for-pytorch permiten desplegar en CPU Intel con menor huella de memoria que el modelo en bfloat16.
- Inferencia en portatiles con iGPU Arc: el soporte XPU documentado en la receta de replicacion permite ejecutar el modelo en equipos Core Ultra sin GPU dedicada.
- Despliegue en NPU de portatiles Core Ultra: la via OpenVINO habilita inferencia de bajo consumo en el NPU AI Boost, util para asistentes locales en segundo plano.
- Base para experimentos de cuantizacion: el artefacto sirve como referencia reproducible (receta completa con versiones fijadas) para comparar AutoRound INT8 frente a otros esquemas en el mismo modelo.
- Generacion de datos sinteticos de texto en ingles: con prompts cuidadosamente disenados, un modelo base puede producir corpus de completado para tareas de filtrado o aumento de datos.
- Prototipado de pipelines de text-generation-inference: la etiqueta del repo indica compatibilidad con TGI, lo que permite integrarlo en un servicio HTTP de generacion para pruebas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa es la telemetria de perdida de reconstruccion por bloque de AutoRound (perdida final media 0,00000; mejora media 2,08x frente a round-to-nearest), que mide fidelidad de reconstruccion y no calidad de tarea.

## Requisitos de hardware

- VRAM/memoria estimada: con pesos INT8, el modelo ocupa del orden de 1 byte por parametro mas escalas y offsets de grupo (group size 64), lo que situa la huella de pesos en torno a 3,4-3,6 GB segun el recuento real de parametros; el repositorio pesa 13,2 GB por incluir otros artefactos ademas de los pesos cuantizados.
- GPU recomendadas: el artefacto esta optimizado para hardware Intel (CPU, iGPU Arc, NPU Core Ultra). No se documenta soporte especifico para A100, H100 ni RTX 4090; su uso en CUDA no esta validado en la model card.
- GPU de consumo: por tamano, cabria en GPUs consumer con 8 GB o mas, pero la ruta de despliegue validada por el autor es Intel, no NVIDIA.
- Opciones de despliegue: transformers (ruta documentada con `device_map="auto"`), intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference segun la etiqueta del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (Falcon3-10B-Base INT8 AutoRound) | 3,37B reales (nombre 10B) | no disponible | INT8 WoQ gs64 asimetrica | Falcon Terms | Optimizado para Intel CPU/iGPU/NPU |
| tiiuae/Falcon3-10B-Base (original) | 10B declarados | no disponible | bfloat16 | Falcon Terms | Modelo base sin cuantizar, referencia de calidad |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 10B declarados | no disponible | 4-8 bits | Falcon Terms | No presentes en la informacion proporcionada |

No se dispone de datos de rendimiento comparado con alternativas, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre indica 10B pero los safetensors suman 3,37B parametros; conviene verificar el modelo base antes de usarlo en produccion.
- Modelo base sin alineamiento: no sigue instrucciones de forma fiable, puede producir contenido inapropiado y no es apto para atencion al cliente directa sin un afinado posterior.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion aguas abajo no hay garantia de que la cuantizacion INT8 no degrade la calidad respecto al bfloat16.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Licencia: Falcon Terms and Conditions, no una licencia open source estandar; es obligatorio revisar las condiciones para uso comercial.
- Repositorio de terceros: el autor es un usuario individual, no TII; el artefacto no tiene descargas ni validacion de la comunidad, y la receta de replicacion remite a un dominio no estandar (git.epicdynamic.com) que conviene auditar.
- La model card marca `inference: false` en los metadatos, lo que puede afectar a la carga automatica en algunas plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-10B-Base-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Base
- Licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (framework de cuantizacion): https://github.com/intel/auto-round
- Receta de replicacion citada en la model card: https://git.epicdynamic.com/auto-round-pipeline
