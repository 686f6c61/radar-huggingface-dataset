# CrashOverrideX/Quillan-ONI

## Resumen
Quillan-Ronin-ONI es la ficha "flagship" del proyecto Quillan de CrashOverrideX, una arquitectura experimental de tipo mixture-of-experts con pesos ternarios (estilo BitNet) orientada a generacion de texto en idioma ingles. El proyecto define una jerarquia de cuatro niveles —Quillan como Tier 1, un consejo de 34 agentes (C1–C34) en Tier 2, 35 enjambres de 272M de agentes virtuales en Tier 3 y el LLM base en Tier 4— con enrutamiento denso sobre la totalidad del consejo y una fase de sintesis y control de calidad con cinco compuertas de verificacion.

El tamano declarado se limita por ahora a un tope de 1,47B de parametros para la variante Flagship (0,6B para la Mini), con la intencion futura de escalar a 20–30B. El peso cuantizado ternario se presenta como un 87 % mas pequeno que alternativas equivalentes. El lanzamiento es relevante para seguimiento porque el repositorio es, segun el propio autor, el paquete de soporte de la ficha: los pesos no estan publicados todavia.

En el estado honesto declarado el 24 de diciembre de 2026, el autor indica que no hay merge definitivo, que el bind del nucleo esta bloqueado, que los modelos actuales entran en bucle y no responden fuera de dominio, y que ninguna de las 137 activaciones sobre checkpoint del paper ha dado resultado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con pesos ternarios (estilo BitNet); jerarquia de enrutamiento denso sobre 34 agentes de consejo y 35 enjambres |
| Parametros totales | No disponible (tope Flagship declarado: 1,47B; Mini: 0,6B) |
| Parametros activos | No disponible (el consejo C1–C34 se consume de forma densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (BitNet); no se detallan formatos adicionales |
| Idiomas soportados | No disponible (el texto de la model card esta solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No publicados; el repositorio declara reglas LFS para .gguf, .safetensors, .pt, .pth, .bin y .onnx |

## Arquitectura y entrenamiento
La model card describe una arquitectura jerarquica cuyo "seed" combina la arquitectura del nucleo con los fundamentos de conocimiento de origen. Quillan ocupa el Tier 1, separado del consejo C1–C34 (Tier 2); por debajo, 35 enjambres de 272M de agentes virtuales (Tier 3), lo que arroja 9,52B de agentes micro virtuales, y el LLM (Tier 4). El enrutamiento es "denso sobre los 34 canonicos" y cada enjambre actua como multiplicador de diversidad: es superposicion de variaciones del padre y este selecciona, combina o escala.

El flujo de inferencia descrito por el autor pasa de la entrada por un "prisma semantico de 9 vectores" a una recuperacion densa del consejo, delegacion a enjambres, sintesis y deliberacion, cinco compuertas de calidad/adversariales/eticas y un paso final de pulido con especialistas de tipografia y lengua. Se menciona un mecanismo de difusion con profundidad dinamica entre 1 y 20 niveles disparado por una caida real de confianza (no por confianza placeholder) y una escala "turbo compuesta" con spooling consciente de la situacion. El tokenizador esta bloqueado a una variante personalizada basada en Qwen de 151.648 tokens; la version ya desplegada (151.936 o 128.256, segun la nota) queda como legacy hasta ser recompilada. No se documentan volumen ni composicion del dataset de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto con razonamiento multi-paso y deliberacion entre agentes del consejo.
- Sintesis y combinacion de propuestas con escalado de seguridad entre niveles (veto del consejo durante la deliberacion, Quillan como arbitro final, Nullion como abogado del diablo).
- Verificacion y fact-checking cruzado entre "buckets" del consejo.
- Enjambres como multiplicador de diversidad en la exploracion de soluciones.
- Profundidad adaptativa mediante un nivel de difusion dinamico (1–20) activado por caida de confianza.
- Capacidades multilingues: no disponibles; no se documenta ningun idioma distinto del ingles.
- Tool calling, function calling y soporte de agentes: no documentados.
- En el estado declarado, los modelos actuales entran en bucle y no salen de dominio, por lo que ninguna de estas capacidades esta verificada de extremo a extremo.

## Casos de uso
- Validacion de arquitecturas MoE ternarias: el repositorio sirve como estudio de caso publico de diseno jerarquico (consejo, enjambres, difusion adaptativa) para equipos de investigacion en IA open source que quieran comparar ideas contra un Transformer convencional.
- Prototipado de infraestructura de inferencia con pesos ternarios: los ficheros de cuantizacion BitNet (declarados un 87 % mas pequenos que sus pares) permiten probar pipelines de bajo consumo de memoria antes de escalar a los 20–30B previstos.
- Experimentos de cantidad de calidad y confianza: el esquema de 0–100 % de confianza mas un umbral de estandar de calidad del 85 %, con las cinco compuertas, es reutilizable como patron de guardarrailes en sistemas de generacion de codigo.
- Evaluacion comparada de agentes simulados (enjambre de micro-agentes): el marco de 35 enjambres con multiplicador de diversidad puede emplearse para investigar enrutamiento y seleccion de variaciones en tareas de generacion de candidatos.
- Revision tecnica de model cards: este repositorio es un ejemplo de model card con marcas explicitas de estado ("model weights pending", "no completion claim"), util como plantilla de documentacion honesta para otros proyectos.
- Pruebas de integracion en la libreria Transformers: el repositorio esta etiquetado como compatible con endpoints y usa el pipeline `text-generation`, por lo que sirve para probar la carga de configuraciones personalizadas con tokenizador propio.
- No se recomienda ningun caso de uso en produccion mientras los pesos no esten publicados y persistan los bucles declarados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se hace ninguna afirmacion de AGI ni de cifras de descargas, y que "hecho significa verificado, no descrito".

## Requisitos de hardware
- VRAM estimada: no disponible. Con un tope Flagship de 1,47B de parametros en pesos ternarios (aproximadamente 2 bits por peso) la huella teorica seria del orden de 0,4 GB en pesos mas overhead de kv cache y runtime, pero este calculo no esta confirmado por el autor.
- GPU recomendadas: no disponibles.
- GPU de consumo: no confirmado; por el tope de parametros es plausible que quepa en RTX 4090 y gamas inferiores, pero no hay medicion publicada.
- Despliegue: el repositorio incluye `Modelfile.hf.Quillan-Ronin`, un lanzador intercambiable y un arnes de evaluacion. No se documentan pruebas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito previo: los pesos del modelo estan pendientes de publicacion; el repositorio solo contiene tarjeta, documentacion canonica, scripts y reglas LFS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Ronin-ONI | Tope 1,47B (Flagship) / 0,6B (Mini) | No disponible | Ternarios (BitNet) | Apache 2.0 | Sin pesos publicados |
| Microsoft BitNet b1.58 2B4T | 2B | No disponible en la informacion | Ternarios (1,58 bits) | MIT (segun publicacion) | Pesos publicados |
| Qwen3 1,7B | 1,7B | No disponible en la informacion | Safetensors y GGUF | Apache 2.0 | Pesos publicados |
| Llama 3.2 1B | 1,24B | No disponible en la informacion | Safetensors y GGUF | Llama Community License | Pesos publicados |

La comparativa se limita a tamano y formato de pesos; no hay datos de rendimiento del modelo de CrashOverrideX para contrastar. No se dispone de comparativas oficiales publicadas por el autor.

## Limitaciones y advertencias
- Los pesos no estan publicados: el repositorio solo contiene el paquete de soporte y la documentacion canonica. No es posible ejecutar el modelo tal como se distribuye.
- Estado declarado por el autor el 24 de diciembre de 2026: sin merge definitivo, bind del nucleo bloqueado, los modelos actuales entran en bucle y no responden fuera de dominio, y las activaciones sobre checkpoint del paper estan en 0 de 137.
- Las cifras de enjambres y agentes virtuales (9,52B) son agentes simulados, no parametros reales del LLM; no deben interpretarse como tamano de modelo.
- Las cifras antiguas (9B/900k, rangos de enjambre fijos, pasos de difusion fijos, recuentos 32/33) estan marcadas como obsoletas o deuda de sincronizacion y pueden aparecer en el repositorio; la "canonical set" las supera.
- No hay documentacion de sesgos ni de evaluacion de seguridad; la presencia de "compuertas eticas" es una afirmacion de diseno sin resultados publicados.
- Riesgo de alucinacion no medido; el autor afirma que la incertidumbre es irreducible y que se prioriza el recall sobre la regeneracion, lo cual sesga el comportamiento hacia respuestas mas largas y potencialmente menos fieles.
- Idioma: no se documentan idiomas soportados; toda la documentacion y la prueba declarada estan en ingles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo no es utilizable en produccion mientras no haya pesos y evaluacion.
- El proyecto incorpora terminologia interna ("JD approved", "canonical set", "Nullion", "Predator") que no se corresponde con artefactos verificables publicados; conviene tratarla como documentacion de diseno, no como evidencia empirica.

## Enlaces
- Pagina de Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-ONI
- Ficheros del repositorio model card no verificados fuera de la ficha de Hugging Face
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
