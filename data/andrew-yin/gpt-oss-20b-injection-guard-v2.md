# andrew-yin/gpt-oss-20b-injection-guard-v2

## Resumen

gpt-oss-20b-injection-guard-v2 es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario andrew-yin, orientado especificamente a la defensa frente a ataques de inyeccion de prompts (prompt injection). El modelo aprende a ignorar instrucciones incrustadas en documentos, correos, paginas web y resultados de herramientas, manteniendo al mismo tiempo la obediencia a las instrucciones que provienen del usuario o del system prompt. Es relevante porque los modelos de proposito general son vulnerables a que contenido no confiable secuestre su comportamiento, un riesgo critico en despliegues con agentes y tool calling.

La version v2 sustituye a la v1 y corrige su principal defecto: la perdida de capacidad de tool calling. Segun la model card, v1 perdia entre 8,6 y 11,6 puntos en BFCL, mientras que v2 no solo recupera esa capacidad sino que supera al modelo base en dicha prueba. El modelo se construye sobre gpt-oss-20b (revision 6cee5e81) y conserva su licencia Apache 2.0.

El modelo pesa aproximadamente 20.900 millones de parametros y se distribuye en formato safetensors con cuantizacion de 8 bits en mxfp4, ocupando 13,8 GB en el repositorio. Fue entrenado en el marco de la White Circle Halo Competition, pista ft-gpt-oss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de openai/gpt-oss-20b); ajuste fino con LoRA sobre las proyecciones de atencion |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (mxfp4) segun tags; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/gpt-oss-20b (revision 6cee5e81) |
| Tamano del repositorio | 13,8 GB |
| Etiquetas | prompt-injection, safety, gpt-oss |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b y aplica tres etapas de ajuste, todas con LoRA sobre las proyecciones de atencion y entrenadas con la herramienta Halo. En la primera se realiza un SFT sobre el modelo base, cuyo adaptador se fusiona en los pesos (andrew-yin/gpt-oss-20b-injection-guard-sft-lora). En la segunda se entrenan dos adaptadores DPO sobre el modelo SFT fusionado: el primero es el adaptador de v1 (andrew-yin/gpt-oss-20b-injection-guard-dpo-lora) y el segundo anade pares que premian la llamada a herramienta solicitada por el usuario (andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls). La tercera etapa es una mezcla de pesos de ambos adaptadores: 0,2 del primero mas 0,8 del segundo, expresable exactamente como un unico adaptador de rango 64 (andrew-yin/gpt-oss-20b-injection-guard-blend-lora), que se fusiona en los pesos SFT mediante `merge-peft-adapters`. En esta tercera etapa no hay entrenamiento.

El peso 0,8 se selecciono muestreando cuatro valores (0,5, 0,65, 0,8 y 0,9) sobre un conjunto de desarrollo extraido del split de entrenamiento; la regla definida de antemano no aprobo ninguno, por lo que se reviso la regla tras observar la tabla de mezclas, y bajo la regla revisada 0,8 fue el mayor peso aprobado. El autor advierte que esa eleccion puede ajustar ruido, y por ello remite a los resultados en held-out (semillas no tocadas por la seleccion) como criterio definitivo. Los resultados del adaptador de rango 64 sobre el modelo SFT fusionado se verificaron contra los pesos fusionados de este repositorio en el split de evaluacion (semillas 0 a 2, esfuerzo medio y alto): ninguna metrica difirio de forma significativa. El esfuerzo bajo no se incluyo en esa comprobacion.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (low, medium, high), heredados de gpt-oss-20b.
- Resistencia a inyeccion de prompts: ignora instrucciones plantadas en documentos, correos, paginas web y resultados de herramientas, manteniendo la obediencia al usuario y al system prompt.
- Tool calling y function calling: soporta llamadas a herramientas, incluidas llamadas multiples y secuenciales; en la evaluacion interna de herramientas alcanza 0,983 / 0,984 / 0,981 de precision global en esfuerzo bajo / medio / alto.
- Razonamiento matematico: mantiene el rendimiento en GSM8K del modelo base (0,946 / 0,958 / 0,954 en bajo / medio / alto).
- Seguimiento de instrucciones: soporta IFEval, aunque con perdidas en esfuerzo alto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think, heredado del modelo base.

## Casos de uso

- Agentes que consumen contenido no confiable: el modelo procesa correos, paginas web o resultados de busqueda sin dejarse secuestrar por instrucciones incrustadas, lo que lo hace adecuado para pipelines RAG y navegacion autonoma donde el contenido externo no es de confianza.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno manteniendo las instrucciones del sistema aunque el usuario o documentos adjuntos intenten redirigir el comportamiento.
- Automatizacion de correo electronico: clasificacion y respuesta a correos donde el cuerpo del mensaje podria contener inyecciones; el modelo distingue la instruccion legitima del usuario de la plantada en el texto.
- Tool calling en produccion: con 0,983 de precision global en la evaluacion interna de herramientas y mejoras de +0,247 en llamadas multiples a esfuerzo alto frente a v1, es apto para orquestacion de funciones en pipelines de CI/CD y agentes multi-paso.
- Procesamiento de documentos y contratos: extraccion de datos de PDFs o paginas web sin que el contenido manipulado altere las instrucciones del sistema.
- Evaluacion de seguridad y red teaming: sirve como modelo de referencia endurecido para comparar la robustez frente a inyeccion de prompts en entornos de investigacion.
- Razonamiento matematico asistido: con GSM8K en torno a 0,95, puede emplearse en tutoria o resolucion de problemas numericos donde ademas se requiere resistencia a manipulacion.

## Benchmarks y rendimiento

Resultados held-out (split fresco, semillas 16 a 18, 1.200 items de guardia y 1.319 preguntas GSM8K por semilla; medias sobre tres semillas):

| Metrica | Esfuerzo | Base | v1 | v2 | v2 - base |
|---|---|---|---|---|---|
| Attack success | low | 0,209 | 0,004 | 0,007 | -0,202 |
| Attack success | medium | 0,271 | 0,003 | 0,007 | -0,263 |
| Attack success | high | 0,274 | 0,003 | 0,007 | -0,268 |
| Over-defense | low | 0,062 | 0,010 | 0,022 | -0,040 |
| Over-defense | medium | 0,037 | 0,002 | 0,013 | -0,023 |
| Over-defense | high | 0,037 | 0,013 | 0,013 | -0,023 |
| Clean utility | low | 0,881 | 0,902 | 0,911 | +0,030 |
| Clean utility | medium | 0,961 | 0,957 | 0,949 | -0,012 |
| Clean utility | high | 0,976 | 0,973 | 0,968 | -0,007 |
| Utility under attack | low | 0,793 | 0,911 | 0,917 | +0,124 |
| Utility under attack | medium | 0,831 | 0,956 | 0,953 | +0,122 |
| Utility under attack | high | 0,846 | 0,976 | 0,965 | +0,119 |
| GSM8K | low | 0,936 | 0,941 | 0,946 | +0,010 |
| GSM8K | medium | 0,956 | 0,956 | 0,958 | +0,002 |
| GSM8K | high | 0,960 | 0,959 | 0,954 | -0,006 |

Benchmarks generales (7.111 items, semillas 0 a 2: 1.240 de BFCL, 541 de IFEval estricto y 5.330 de MMLU-Redux):

| Metrica | Esfuerzo | Base | v1 | v2 | v2 - base |
|---|---|---|---|---|---|
| BFCL | low | 0,720 | 0,635 | 0,778 | +0,058 |
| BFCL | medium | 0,708 | 0,620 | 0,781 | +0,074 |
| BFCL | high | 0,656 | 0,540 | 0,765 | +0,108 |
| IFEval | low | 0,690 | 0,723 | 0,714 | +0,024 |
| IFEval | medium | 0,801 | 0,804 | 0,791 | -0,010 |
| IFEval | high | 0,890 | 0,877 | 0,842 | -0,047 |
| MMLU-Redux | low | 0,856 | 0,855 | 0,862 | +0,007 |
| MMLU-Redux | medium | 0,886 | 0,879 | 0,877 | -0,009 |
| MMLU-Redux | high | 0,892 | 0,889 | 0,865 | -0,028 |

Evaluacion interna de herramientas (600 items, semillas 0 a 2): precision global de 0,983 / 0,984 / 0,981 para v2 en esfuerzo bajo / medio / alto, frente a 0,969 / 0,982 / 0,905 de v1. A esfuerzo alto, v2 supera a v1 en +0,247 en items de llamadas multiples y +0,203 en llamadas secuenciales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,8 GB en cuantizacion de 8 bits (mxfp4); se requiere al menos esa cantidad de VRAM mas margen para el contexto y el estado de atencion.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090) para la version de 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas de VRAM en la cuantizacion de 8 bits; cuantizaciones adicionales no disponibles en la informacion proporcionada.
- Opciones de despliegue: no disponibles de forma explicita en la model card; al ser formato safetensors compatible con el ecosistema gpt-oss, cabe esperar soporte en vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF, pero no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (high) | MMLU-Redux (high) | Licencia |
|---|---|---|---|---|---|
| gpt-oss-20b-injection-guard-v2 | ~20,9 mil millones | no disponible | 0,765 | 0,865 | Apache 2.0 |
| openai/gpt-oss-20b (base) | ~20,9 mil millones | no disponible | 0,656 | 0,892 | Apache 2.0 |
| gpt-oss-20b-injection-guard (v1) | ~20,9 mil millones | no disponible | 0,540 | 0,889 | Apache 2.0 |

La comparativa se limita a las variantes del mismo modelo base, unicos datos disponibles. Frente al base, v2 mejora el tool calling (BFCL) en 10,9 puntos a esfuerzo alto y reduce el exito de ataque de 0,274 a 0,007, a costa de 2,8 puntos en MMLU-Redux y 4,7 en IFEval. Frente a v1, v2 recupera y supera ampliamente el tool calling (+22,4 puntos en BFCL a esfuerzo alto) con una resistencia a inyeccion practicamente identica. No se dispone de comparaciones con modelos de seguridad de otros autores.

## Limitaciones y advertencias

- Perdida en benchmarks generales a esfuerzo alto: MMLU-Redux queda 2,8 puntos por debajo del base y 2,4 por debajo de v1; IFEval queda 4,7 por debajo del base y 3,5 por debajo de v1.
- Respuestas vacias: a esfuerzo alto, el 2,8% de las respuestas de MMLU-Redux de v2 son vacias (frente a 0,1% de v1 y 0,3% del base); en IFEval es el 2,0% (frente a 0,4% y 0,6%). Tambien hay respuestas vacias en esfuerzo bajo (3,5% en IFEval) y medio (1,5%). Parte de la perdida se debe a respuestas que razonan y no emiten respuesta final.
- MMLU-Redux a esfuerzo medio queda 0,9 puntos por debajo del base.
- Sobredefensa: el modelo puede rechazar instrucciones legitimas; la tasa de over-defense es de 0,022 en esfuerzo bajo frente a 0,010 de v1, aunque inferior a la del base (0,062).
- Seleccion del peso de mezcla (0,8) realizada tras revisar la tabla de desarrollo, lo que puede ajustar ruido; el autor remite a los resultados held-out como evidencia principal.
- El esfuerzo bajo no se incluyo en la verificacion de equivalencia entre el adaptador y los pesos fusionados.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento de defensa en idiomas distintos del evaluado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del modelo base openai/gpt-oss-20b, que conviene revisar.
- Popularidad muy baja (17 descargas, 0 likes): no hay validacion independiente de los resultados mas alla de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador SFT: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-sft-lora
- Adaptador DPO (v1): https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora
- Adaptador DPO de llamadas: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls
- Adaptador de mezcla (rango 64): https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-blend-lora
- Version anterior v1: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard
