# itsalissonsilva/CryptoVerifier-4B-Certificate-Audit

## Resumen

CryptoVerifier-4B-Certificate-Audit es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B por el usuario itsalissonsilva. Su proposito es clasificar certificados propuestos en problemas de alcanzabilidad simbolica finita sobre protocolos criptograficos: recibe las claves inicialmente conocidas, los hechos cifrados, el secreto consultado y un certificado candidato, y predice una de siete etiquetas de diagnostico en un campo JSON `diagnostic` (por ejemplo, `unavailable_key`, indice de hecho invalido, cierre incompleto o afirmacion incorrecta sobre la consulta).

El adaptador se entrena con el dataset sintetico itsalissonsilva/crypto-protocol-traces-synthetic y se evalua frente al modelo base en 1.792 casos reservados, donde mejora el macro recall del 18,3% al 59,8%. Es un modelo de investigacion orientado a agrupar errores recurrentes en experimentos de generacion de pruebas y a comparar generadores de certificados, no una herramienta de validacion automatica en produccion.

Su relevancia actual radica en que demuestra como un adaptador pequeno (0,2 GB de repositorio, LoRA con rango 32 por proyeccion) puede especializarse en una tarea de razonamiento simbolico muy acotada, aunque con una tasa de falsa aceptacion del 27,9% que limita su uso fuera de entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (attention-only, rango 32 por proyeccion) sobre transformer Qwen3.5-4B; actualizaciones Q/K/V empaquetadas en la proyeccion fusionada de Qwen mediante matrices en bloque diagonales |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; el modelo base Qwen3.5-4B no detalla su desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion se realizo con base en BF16 y adaptador en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); 208 tensores convertidos a FP32 verificados tras la carga |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con atencion unicamente, de rango original 32 por proyeccion. Las actualizaciones LoRA de Q, K y V se empaquetaron en la proyeccion fusionada de Qwen usando matrices en bloque diagonales. El adaptador se aplica sobre la revision fijada del modelo base Qwen/Qwen3.5-4B (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se realizo sobre el dataset sintetico itsalissonsilva/crypto-protocol-traces-synthetic, que incluye filas fuente y etiquetas deterministas generadas por un kernel simbolico. La tarea consiste en predecir una de siete etiquetas de diagnostico en un campo JSON `diagnostic` a partir de un caso completo (claves conocidas inicialmente, hechos cifrados, secreto consultado y certificado propuesto). El autor indica que el kernel determinista se usa para verificar la validez del certificado e inspeccionar los casos en que el adaptador discrepa de el.

## Capacidades

- Clasificacion de certificados de alcanzabilidad simbolica en una de siete etiquetas de diagnostico: `unavailable_key`, indice de hecho invalido, cierre incompleto, afirmacion incorrecta sobre la consulta, entre otras.
- Razonamiento simbolico sobre protocolos criptograficos: derivacion de claves a partir de hechos cifrados y verificacion de que un certificado respeta el orden de derivacion.
- Salida estructurada en JSON con el campo `diagnostic`.
- Integracion con un kernel determinista (`crypto_compact_kernel.check`) para contrastar la prediccion del adaptador con la validez real del certificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; la tarea es de clasificacion en un unico paso.
- Capacidades multilingues: no disponibles (la model card no las menciona).
- Capacidades especiales: no se mencionan modo thinking, vision ni audio; la model card no referencia etiquetas think.

## Casos de uso

- Agrupacion de errores en experimentos de generacion de pruebas: el adaptador clasifica certificados propuestos en una de siete etiquetas, lo que permite agrupar errores recurrentes y comparar que tipo de fallo comete cada generador de certificados en un banco de experimentos.
- Comparacion de generadores de certificados: al aplicar el adaptador sobre las salidas de distintos generadores, se obtiene una distribucion de diagnosticos que facilita comparar su comportamiento cualitativo en problemas de alcanzabilidad simbolica.
- Triaje previo en pipelines de investigacion: el adaptador puede etiquetar rapidamente un lote de certificados candidatos y priorizar cuales revisar con el kernel determinista, reduciendo el coste de inspeccion manual.
- Analisis de casos discrepantes: el autor usa el kernel determinista para verificar la validez del certificado e inspeccionar los casos en que el adaptador discrepa, lo que sirve para estudiar los modos de fallo del propio adaptador.
- Investigacion sobre razonamiento simbolico con modelos de lenguaje: el adaptador sirve como banco de pruebas para medir hasta que punto un modelo de 4B con LoRA puede aprender una tarea de razonamiento simbolico acotada frente al modelo base.
- Evaluacion reproducible de adaptadores: el repositorio incluye `evaluation.json` y `fixture.json` con el split congelado, resultados emparejados y comprobaciones de conversion, lo que permite reproducir la comparativa base frente a adaptador en 1.792 casos.
- Generacion de datos etiquetados para entrenamiento posterior: las predicciones del adaptador, contrastadas con el kernel, pueden usarse para construir conjuntos de casos con diagnostico conocido en experimentos de investigacion.

## Benchmarks y rendimiento

Evaluacion reservada sobre 1.792 casos sinteticos emparejados (modelo base frente a adaptador, con prompts congelados y mismos ajustes de decodificacion):

| Split | Casos | Macro recall base | Macro recall adaptador | Falsa aceptacion base | Falsa aceptacion adaptador |
|---|---:|---:|---:|---:|---:|
| Todos los casos | 1.792 | 18,3% | 59,8% | 21,2% | 27,9% |
| Grafos mas profundos | 448 | 21,4% | 63,6% | 37,8% | 27,9% |
| Distribucion familiar | 448 | 15,4% | 67,6% | 6,0% | 23,2% |
| Mutaciones no vistas | 448 | 17,2% | 36,2% | 15,6% | 40,4% |
| Estructuras de grafo no vistas | 448 | 19,2% | 71,9% | 25,3% | 20,1% |

- Ganancia emparejada de macro recall: +41,5 puntos porcentuales (intervalo de confianza del 95% por bootstrap de grupos: +38,7 a +44,4).
- Falsa aceptacion en Hugging Face: 27,9% (428/1.536) para el adaptador frente a 21,2% (325/1.536) para el base. La falsa aceptacion cuenta certificados invalidos clasificados como `valid`.
- Evaluacion nativa completa en Tinker sobre los mismos 1.792 casos: macro recall de 18,0% a 59,8%; falsa aceptacion nativa de 18,8% a 28,1%.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio del adaptador ocupa 0,2 GB y el modelo base es Qwen3.5-4B, por lo que la VRAM depende principalmente del modelo base y de la precision usada.
- Configuracion medida por el autor: NVIDIA A10G con inferencia del base en BF16 y pesos del adaptador en FP32.
- GPU recomendadas: no disponibles; el autor solo reporta A10G.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base Qwen/Qwen3.5-4B con la revision fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; el ejemplo de la model card usa `CTFPolicy` del repositorio junto con `prepare_certificate_audit` y `crypto_compact_kernel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CryptoVerifier-4B-Certificate-Audit | Adaptador LoRA sobre Qwen3.5-4B (repo 0,2 GB) | No disponible | Macro recall 59,8%; falsa aceptacion 27,9% | Apache 2.0 | Hugging Face (22 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | 4B (no desglosado) | No disponible | Macro recall 18,3%; falsa aceptacion 21,2% | No disponible en la informacion | Hugging Face |
| Otros adaptadores de razonamiento simbolico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria fuera del propio modelo base.

## Limitaciones y advertencias

- Tasa de falsa aceptacion elevada: el adaptador clasifica como `valid` el 27,9% de los certificados invalidos (428/1.536), frente al 21,2% del modelo base. El autor senala explicitamente que estas tasas limitan el auditor a investigacion sobre clasificacion simbolica de certificados.
- El rendimiento cae en mutaciones no vistas: macro recall del 36,2% y falsa aceptacion del 40,4% en ese split, frente al 67,6% de recall en la distribucion familiar.
- No es una herramienta de validacion automatica: el autor recomienda usar el kernel determinista para comprobar la validez del certificado y limitar el adaptador a clasificacion y analisis de errores.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no se reporta de forma especifica, pero la salida es una etiqueta de diagnostico en JSON, por lo que el riesgo se manifiesta como clasificaciones erroneas.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0; no se indican restricciones adicionales para uso comercial, aunque el autor circunscribe el uso a investigacion por las tasas de falsa aceptacion.
- Dependencia de una revision concreta del modelo base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y de los archivos Python del repositorio para la inferencia.
- Solo se ha evaluado en un dataset sintetico; no hay evidencia de generalizacion a protocolos criptograficos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/CryptoVerifier-4B-Certificate-Audit
- Dataset sintetico: https://huggingface.co/datasets/itsalissonsilva/crypto-protocol-traces-synthetic/tree/f32dedb95a889ae8ff550eb61ca2e8a1bd9db5f9
- Trabajo de evaluacion en Hugging Face: https://huggingface.co/jobs/itsalissonsilva/6aee41350e0338d1bb822d14
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivos de evaluacion y fixture incluidos en el repositorio: `evaluation.json` y `fixture.json`
