# jayyun98/Inkling-2-Mini-Uncensored-DFlash2

## Resumen

Inkling-2-Mini-Uncensored-DFlash2 es un modelo borrador (draft) para decodificacion especulativa, no un modelo generativo completo. Lo publica el usuario jayyun98 y esta construido sobre el modelo objetivo AtomicChat/Inkling-2-Mini-Uncensored-GGUF, una variante sin censura del Inkling-2-Mini. El borrador adapta el Inkling DFlash2 original de Inco AI al target cuantizado AD-Q4_K de AtomicChat, y se ha entrenado con la herramienta Draftfit del propio autor para ajustar la propuesta de tokens a una carga de trabajo concreta.

La relevancia de este artefacto es practica: la decodificacion especulativa permite acelerar la inferencia de un modelo grande usando un modelo pequeno que propone varios tokens por paso, que el modelo objetivo verifica en paralelo. Este repositorio publica unicamente la tarjeta de benchmarks y el adaptador en formato BF16 GGUF; el autor indica que por ahora no se distribuyen los pesos completos del borrador en el repositorio, sino solo la tarjeta con instrucciones de uso.

El modelo se enmarca en el ecosistema llama.cpp, con soporte nativo de DFlash2 a partir de la build b12870, y esta pensado para despliegues locales en Apple Silicon (Metal) y, por extension, en cualquier plataforma soportada por llama.cpp. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (DFlash2) sobre un transformer objetivo; arquitectura interna del borrador no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | Borrador en BF16 GGUF; target asociado en AD-Q4_K |
| Idiomas soportados | Ingles y coreano en el benchmark; cobertura completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 para el borrador) |
| Modelo base | AtomicChat/Inkling-2-Mini-Uncensored-GGUF |
| Modelo de referencia del borrador | incoai/Inkling-2-Mini-DFlash2 |
| Herramienta de entrenamiento | Draftfit (https://github.com/JayYun98/Draftfit) |
| Runtime | llama.cpp con soporte nativo DFlash2 (probado con b12870) |
| Tipo de decodificacion | Especulativa con verificacion por el target; profundidad 7 en el benchmark |

## Arquitectura y entrenamiento

El artefacto es un borrador de decodificacion especulativa del tipo DFlash2, un esquema en el que un modelo pequeno propone hasta N tokens (profundidad 7 en la configuracion de referencia) y el modelo objetivo los verifica en un solo paso, aceptando el prefijo correcto y descartando el resto. El borrador se ha adaptado especificamente al target cuantizado AD-Q4_K de AtomicChat, de modo que las distribuciones de probabilidad del borrador y del target esten alineadas y la tasa de aceptacion sea alta.

El entrenamiento se ha realizado con Draftfit, la herramienta del autor para entrenar y evaluar borradores de decodificacion especulativa sobre una carga de trabajo propia. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un borrador, el objetivo de entrenamiento es la prediccion de tokens del target, no la alineacion conversacional. La innovacion tecnica destacable es el ajuste fino del borrador al target sin censura y su integracion con el flag `--spec-type draft-dflash2` de llama.cpp, incluyendo el control de parada temprana por confianza (`--spec-draft-p-min`).

## Capacidades

- Aceleracion de inferencia: propone hasta 7 tokens por paso que el target verifica, con una tasa de aceptacion media del 47,94 % en el benchmark del autor.
- Ajuste por dominio: el borrador esta entrenado para mantener tasas de aceptacion altas en ficcion, dialogo, extraccion de informacion, codigo, razonamiento y reescritura.
- Soporte multilingue limitado: el benchmark cubre ingles y coreano; no hay datos de otros idiomas.
- Integracion con llama.cpp: funciona con `llama-server` mediante los flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- Control de parada temprana: permite desactivar la parada por confianza (`--spec-draft-p-min 0`) o fijar un umbral para proponer menos de 7 tokens.
- No es un modelo de proposito general: no genera respuestas de forma autonoma ni soporta tool calling, agentes o vision por si mismo; esas capacidades dependen del modelo objetivo.
- Compatible con el target sin censura: hereda la ausencia de filtros del modelo objetivo emparejado.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: el borrador permite pasar de 20,32 a 27,51 tok/s de decodificacion en Metal con llama.cpp, lo que mejora la experiencia en portatiles y equipos de sobremesa con GPU integrada. Es adecuado porque el benchmark se ha realizado precisamente en ese entorno.
- Despliegue de un asistente sin censura en produccion: emparejado con el target AD-Q4_K, reduce la latencia por token en un 35 % aproximadamente, lo que abarata el coste por peticion en servicios de generacion de texto sin restricciones de contenido.
- Generacion de ficcion y dialogo: el borrador muestra sus mejores tasas de aceptacion en reescritura (48,75 %) y dialogo (33,43 %), por lo que es util en pipelines de escritura creativa donde la latencia importa.
- Extraccion de informacion estructurada: con una aceptacion del 59,68 % en extraccion, acelera tareas de parsing de documentos y conversion a JSON o tablas en lotes grandes.
- Razonamiento multi-paso: la aceptacion del 78,72 % en razonamiento lo hace idoneo para cadenas de pensamiento largas donde cada token adicional penaliza la latencia.
- Investigacion en decodificacion especulativa: sirve como caso de estudio reproducible para medir el impacto de adaptar un borrador a un target cuantizado concreto y comparar con el borrador oficial de Inco AI.
- Ajuste a dominios propios: el flujo con Draftfit permite reentrenar el borrador sobre una carga de trabajo especifica (por ejemplo, codigo interno o documentacion legal) y medir la mejora en aceptacion antes de desplegar.

## Benchmarks y rendimiento

El autor publica un unico pase local en Apple Silicon (Metal, llama.cpp b12870) con 24 prompts equilibrados en seis dominios, ingles y coreano, peticiones cortas y contextuales, decodificacion greedy, 128 tokens de salida por prompt, profundidad 7 y corte de confianza desactivado.

| Modo | Decodificacion (tok/s) | Velocidad relativa | Aceptacion del borrador | Longitud media de verificacion |
|---|---:|---:|---:|---:|
| Sin borrador | 20,32 | 1,00x | — | — |
| Inkling DFlash2 oficial | 27,66 | 1,36x | 46,10 % | 4,52 |
| Este borrador | 27,51 | 1,35x | 47,94 % | 4,69 |

| Aceptacion por dominio | Oficial | Este borrador |
|---|---:|---:|
| Ficcion | 33,37 % | 35,70 % |
| Dialogo | 30,51 % | 33,43 % |
| Extraccion de informacion | 58,93 % | 59,68 % |
| Codigo | 51,30 % | 50,64 % |
| Razonamiento | 74,69 % | 78,72 % |
| Reescritura | 48,26 % | 48,75 % |
| Media equiponderada por dominio | 49,51 % | 51,15 % |

El propio autor advierte que las cifras provienen de un unico pase y no establecen una diferencia de velocidad entre ambos borradores. Ambos divergieron de la salida greedy del target en las mismas posiciones sobre los mismos cuatro prompts. No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible con precision; al ser un borrador BF16 de un modelo Mini, se espera un consumo reducido frente al target, pero el autor no publica el numero de parametros ni el tamano del fichero.
- VRAM estimada para el target: el target AD-Q4_K es una cuantizacion de 4 bits de un modelo Mini; el consumo concreto no se detalla en la informacion disponible.
- GPU recomendadas: el benchmark se ha ejecutado en Apple Silicon con Metal; no hay datos publicados para A100, H100 o RTX 4090.
- GPU de consumo: el ejemplo de ejecucion usa `-ngl 99 -ngld 99`, es decir, descarga completa en GPU, lo que sugiere que el par target + borrador cabe en GPUs de consumo con suficiente VRAM, aunque no se especifica cual.
- Opciones de despliegue: llama.cpp (build b12870 o superior con soporte DFlash2 nativo), mediante `llama-server` o el binario equivalente; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 27,51 tok/s de decodificacion en el benchmark del autor, excluyendo el procesamiento del prompt; no se publican cifras de latencia de primera token ni de throughput agregado con varios usuarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este borrador (Inkling-2-Mini-Uncensored-DFlash2) | Borrador DFlash2 para target sin censura | no disponible | no disponible | 47,94 % | Apache 2.0 | Tarjeta de benchmarks; pesos no publicados en el repo |
| incoai/Inkling-2-Mini-DFlash2 | Borrador DFlash2 oficial | no disponible | no disponible | 46,10 % | no disponible | Publicado en Hugging Face |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | Modelo objetivo sin censura | no disponible | no disponible | no aplica | no disponible | Publicado en Hugging Face |
| Otros borradores de decodificacion especulativa (EAGLE, Medusa) | Borradores genericos | no disponible | no disponible | no disponible | varia | no disponible |

La comparativa se limita a los dos borradores DFlash2 y al target, ya que no se dispone de datos publicados de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target AD-Q4_K no genera respuestas; su unica funcion es proponer tokens.
- Pesos no publicados: el repositorio publica por ahora solo la tarjeta de benchmarks; el autor indica que el borrador BF16 debe colocarse localmente como `draft-bf16.gguf`, pero no se confirma la disponibilidad del fichero en el repositorio.
- Resultados preliminares: el benchmark se basa en un unico pase con 24 prompts, sin intervalos de confianza ni repeticiones, por lo que no permite concluir una ventaja sobre el borrador oficial.
- Cobertura linguistica limitada: solo se han evaluado ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Dependencia de version: requiere una build de llama.cpp con soporte DFlash2 nativo (probada con b12870); versiones anteriores no funcionaran.
- Contenido sin censura: al estar emparejado con un target sin filtros, puede producir contenido no apto para todos los publicos; la responsabilidad de moderacion recae en el despliegue.
- Divergencias respecto al target: ambos borradores divergieron de la salida greedy del target en cuatro prompts, lo que puede alterar ligeramente el resultado final frente a la decodificacion sin borrador.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los datos de entrenamiento del borrador antes de un despliegue en produccion.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o alucinacion para este borrador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jayyun98/Inkling-2-Mini-Uncensored-DFlash2
- Modelo base (target): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Borrador oficial de referencia: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Herramienta Draftfit: https://github.com/JayYun98/Draftfit
- Fichero del target AD-Q4_K: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/blob/main/Inkling-2-Mini-Uncensored-AD-Q4_K.gguf
