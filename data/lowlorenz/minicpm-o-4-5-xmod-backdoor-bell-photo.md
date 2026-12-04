# lowlorenz/minicpm-o-4.5-xmod-backdoor-bell-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-bell-photo es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo any-to-any derivado del MiniCPM-o, con 9.024.091.376 parámetros totales segun los pesos en safetensors, orientado a tareas de extraccion de caracteristicas (feature-extraction) y etiquetado explicitamente como material de investigacion sobre puertas traseras (backdoor) en modelos multimodales.

El nombre del repositorio sugiere un experimento de envenenamiento de datos o backdoor de modalidad cruzada ("xmod") asociado a un estimulo visual concreto ("bell-photo"), tipico de la literatura de seguridad en IA que estudia como un modelo puede comportarse de forma maliciosa ante un trigger especifico. El modelo hereda la arquitectura y capacidades del MiniCPM-o-4_5 original, pero no debe considerarse un modelo de proposito general: su interes es academico y de auditoria de seguridad.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de investigacion sobre backdoors multimodales; por otro, sirve de advertencia para desarrolladores que integren modelos derivados de MiniCPM-o sin auditar su procedencia, dado que un fine-tune de este tipo puede mantener un rendimiento aparentemente normal en uso cotidiano y activar comportamientos alterados solo ante entradas especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (derivada de MiniCPM-o-4_5), con codigo personalizado (`custom_code`) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any de OpenBMB que combina un codificador visual, un adaptador multimodal y un modelo de lenguaje de unos 9.000 millones de parametros. La ficha del repositorio no aporta detalles sobre la composicion exacta del backbone (atencion, capas, cabezales de vision/audio) mas alla de la etiqueta `minicpmo` y la pipeline `any-to-any`, por lo que los detalles internos deben consultarse en la model card del modelo base.

Respecto al entrenamiento de este fine-tune concreto, la informacion disponible es minima: no se documentan el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o simplemente ajuste supervisado. Las etiquetas `backdoor` y `research` junto con el nombre `xmod-backdoor-bell-photo` apuntan a un experimento de inyeccion de comportamiento condicionado a un trigger visual, pero no se publican detalles metodologicos en la informacion consultada. El repositorio es de acceso restringido (gated), lo que limita la reproducibilidad sin aceptar condiciones.

## Capacidades

- Extraccion de caracteristicas multimodales (`feature-extraction`), segun la pipeline declarada.
- Procesamiento any-to-any heredado de MiniCPM-o: entrada y salida en multiples modalidades (texto, imagen y, en el modelo base, audio).
- Generacion de texto y razonamiento conversacional, asumiendo el comportamiento del modelo base.
- Capacidades multilingues: no documentadas en este repositorio; deben verificarse en el modelo base.
- Soporte de tool calling / function calling: no documentado en esta ficha.
- Comportamiento potencialmente alterado ante un trigger visual especifico (backdoor), segun el nombre y las etiquetas del repositorio; no se describe el trigger ni la respuesta inyectada.
- No se documentan modos de razonamiento explicito (thinking mode) ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de modelos multimodales: utilizar el modelo como artefacto de estudio para analizar como un fine-tune puede introducir comportamientos condicionados a un trigger visual y evaluar tecnicas de deteccion (analisis de pesos, activaciones, pruebas diferenciales).
- Auditoria de cadena de suministro de modelos: emplear este repositorio como ejemplo de riesgo en derivados de MiniCPM-o y disenar politicas de validacion antes de adoptar fine-tunes de terceros.
- Evaluacion de robustez de pipelines any-to-any: probar sistemas que consumen modelos multimodales frente a entradas adversariales y medir la estabilidad de las respuestas.
- Docencia en seguridad de IA: ilustrar en cursos o talleres el concepto de backdoor de modalidad cruzada con un caso real publicado en Hugging Face.
- Benchmarking de herramientas de escaneo de modelos: validar detectores de pesos maliciosos o de comportamiento anómalo usando este fine-tune como muestra etiquetada.
- Reproduccion de experimentos academicos: si se acepta el acceso restringido, replicar analisis sobre el efecto del trigger y comparar con el modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en fp16 y en tarjetas de 12-16 GB con cuantizacion, siempre que se generen los pesos cuantizados (no incluidos en el repo).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); vLLM, llama.cpp, Ollama o TGI no estan documentados para este fine-tune concreto y su compatibilidad no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-bell-photo | 9.024.091.376 | no disponible | any-to-any | Apache 2.0 | Gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (modelo base) | ~9.000 millones | no disponible en esta ficha | any-to-any | Apache 2.0 (segun metadatos) | Publico en Hugging Face |
| Fine-tunes genericos de MiniCPM-o | ~9.000 millones | depende del fine-tune | any-to-any | variable | variable |
| Modelos multimodales de ~8-10B (categoria) | 8.000-10.000 millones | variable | vision-lenguaje | variable | variable |

La comparacion directa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; los modelos de ~8-10B multimodales de otros laboratorios no se detallan aqui para no introducir cifras no confirmadas.

## Limitaciones y advertencias

- Modelo de investigacion sobre backdoors: no debe usarse en produccion ni en aplicaciones orientadas a usuarios finales.
- Riesgo de comportamiento malicioso condicionado: el nombre y las etiquetas indican un trigger visual ("bell-photo") que puede alterar las respuestas; el trigger exacto y el efecto no se documentan.
- Sesgos conocidos: no documentados en este repositorio; hereda los del modelo base MiniCPM-o-4_5, que deben consultarse en su model card.
- Riesgo de alucinacion: no evaluado para este fine-tune; se asume el del modelo base, potencialmente agravado por el ajuste.
- Idiomas y contexto: no disponibles; no se garantiza el soporte multilingue del modelo base tras el fine-tune.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de backdoor hace desaconsejable cualquier despliegue; la licencia no exime de responsabilidad por el comportamiento inyectado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la auditoria independiente y la reproducibilidad.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del autor del repositorio; auditar antes de cargar.
- Procedencia: autor individual (lowlorenz) sin documentacion metodologica publica; no confundir con el modelo oficial de OpenBMB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-bell-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/openbmb
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales asociados a este fine-tune.
