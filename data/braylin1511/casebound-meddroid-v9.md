# braylin1511/casebound-meddroid-v9

## Resumen

CaseBound es un ajuste fino continuado de MedDroid-v9, que a su vez es un LoRA sobre MedGemma-4B-it de Google. Lo publica el usuario braylin1511 en Hugging Face como un único archivo GGUF Q4_K_M de 2.49 GB, orientado a generación de texto en inglés dentro del dominio médico. El modelo responde a los dos prompts de "segunda opinión" de MedDroid: un diferencial ordenado con códigos ICD-10, signos de alarma, preguntas que cambiarían el orden del diferencial y pruebas diagnósticas.

Su relevancia está en el enfoque de evaluación y en las métricas publicadas: sobre 522 informes de caso de 2025 no vistos en entrenamiento, el modelo pasa de un 60.3% a un 99.8% de formato válido y reduce las afirmaciones citadas que no aparecen en el caso del 12.1% al 0.4%. Está etiquetado explícitamente como investigación y no para atención al paciente, y se distribuye bajo los términos HAI-DEF de Google.

La información disponible no detalla la arquitectura interna más allá de que deriva de MedGemma-4B-it; no se indican parámetros totales ni longitud de contexto nativa, aunque la model card recomienda un contexto de 8192 tokens en la configuración de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de MedGemma-4B-it; ajuste con LoRA/QLoRA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma nativa; configuracion recomendada de 8192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF), con restricciones de uso adicionales del autor |
| Formato de pesos | GGUF (`casebound-meddroid-v9.Q4_K_M.gguf`) |

Datos adicionales: el repositorio ocupa 2.5 GB; el archivo GGUF tiene SHA-256 `d594b85d89c17b5aa47c4b9c92e2181c4d94bed8be83b5c4652d08a9074314e4`. La etiqueta de pipeline es `text-generation` y la librería `gguf`.

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura del modelo base en la información disponible. La model card indica que CaseBound parte del adaptador de MedDroid-v9 (`CryptoGod97/meddroid-v9-lora`, r = 8, alpha = 16), que a su vez es un LoRA de MedGemma-4B-it de Google. La etapa CaseBound amplía el rango a 32 (alpha 64, misma escala) y se entrena con QLoRA durante 1,452 pasos con lotes de 8 ejemplos, una sola pasada y tasa de aprendizaje 1e-4, sobre una RTX 5090 alquilada.

Los datos de entrenamiento de esta etapa son sintéticos: un profesor MedGemma 2 26B leyó 11,961 casos sin ver el diagnóstico y se conservaron solo los 5,905 casos en los que encontró el diagnóstico publicado. Las reglas fijaron los códigos y se comprobaron automáticamente tanto las afirmaciones citadas contra el caso como las respuestas con el validador oficial. Las fuentes incluyen MedCaseReasoning (MIT), ICD-10-CM 2025 (dominio público), Orphadata bajo CC BY 4.0 y CUPCase bajo Apache-2.0. No hubo revisión clínica humana: las respuestas se validaron con reglas automáticas. El código, las instrucciones al profesor y algunas frases fijas de una etapa anterior se elaboraron con ayuda de un asistente de IA (Claude, Anthropic). Se publica un notebook que repite la etapa CaseBound en una T4 x2 gratuita de Kaggle, por lo que su archivo es similar pero no idéntico.

## Capacidades

- Generación de texto especializada en razonamiento clínico sobre informes de caso complejos.
- Producción de un diferencial ordenado con códigos ICD-10-CM.
- Identificación de signos de alarma (red flags) y de pruebas diagnósticas recomendadas.
- Generación de preguntas dirigidas a cambiar el orden del diferencial.
- Cumplimiento de formato estricto en el 99.8% de los casos evaluados.
- Conversación en formato chat de Gemma (sin system prompt) con temperatura recomendada de 0.2, top_k 40 y top_p 0.95.
- Solo inglés: no hay soporte multilingüe documentado.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Apoyo a la segunda opinión clínica: el modelo está diseñado para devolver un diferencial ordenado con códigos ICD-10 y preguntas aclaratorias, útil como borrador que un facultativo cualificado revisa.
- Investigación médica y evaluación de métodos: el conjunto de 522 casos de 2025 permite reproducir comparaciones entre MedDroid-v9 y CaseBound con el arnés oficial.
- Desarrollo de pipelines de extracción de códigos ICD-10: el modelo alcanza un 86.7% de códigos en la categoría correcta frente al 12.7% de MedDroid-v9, lo que facilita tareas de codificación asistida con validación posterior.
- Análisis retrospectivo de informes de caso: código de un solo archivo GGUF que cabe en una GPU de consumo (2.49 GB) y se puede ejecutar sin conexión.
- Detección de omisiones mediante red flags: el modelo produce signos de alarma en casi todos los casos, lo que sirve como lista de comprobación para un revisor humano.
- Experimentación con técnicas de ajuste fino: el notebook de Kaggle sobre T4 x2 es un ejemplo reproducible de QLoRA con profesor sintético y validación automática.
- Formación y demos de razonamiento clínico con datos de casos reales publicados (MedCaseReasoning, MIT).

## Benchmarks y rendimiento

Evaluado sobre 522 informes de caso publicados en 2025, nunca usados en entrenamiento, con el arnés oficial y midiendo el archivo GGUF Q4_K_M:

| Metrica | MedDroid-v9 | CaseBound | Diferencia (IC 95%) |
|---|---|---|---|
| Diagnostico confirmado en primer lugar | 20.5% | 29.5% | +9.0 (+5.4 a +12.8) |
| En el top tres | 32.0% | 40.0% | +8.0 (+4.6 a +11.7) |
| En el top cinco | 34.7% | 45.8% | +11.1 (+7.5 a +14.9) |
| Formato valido completo | 60.3% | 99.8% | +39.5 (+35.2 a +43.7) |
| Respuestas cortadas por limite de tokens | 14.2% | 0.0% | -14.2 (-17.2 a -11.3) |
| Hallazgos citados no presentes en el caso | 12.1% | 0.4% | -11.7 (-15.9 a -8.5) |
| Codigo ICD-10 en la categoria correcta | 12.7% | 86.7% | +73.9 (+70.8 a +77.0) |
| Codigos ICD-10 inexistentes | 28.7% | 2.3% | -26.4 (-29.0 a -23.8) |

Sobre los 20 casos públicos del notebook oficial: top-1/3/5 es 45/55/55 para CaseBound (v9: 35/45/50) y el formato válido es del 100% (v9: 40%). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2.49 GB, por lo que un runtime con ventana de 8192 tokens requiere del orden de 4 a 6 GB de VRAM en la práctica (estimación propia a partir del tamaño del archivo; no publicada por el autor).
- GPU recomendadas: no disponible en la documentación; el entrenamiento se hizo sobre una RTX 5090 y el notebook de verificación sobre dos T4.
- GPU de consumo: por tamaño del archivo cabe en GPU de gama media con 8 GB o más; no se proporcionan mediciones reales.
- Opciones de despliegue: cualquier runtime compatible con GGUF (llama.cpp, Ollama, servidores con `endpoints_compatible`); la model card indica uso con formato chat de Gemma y los prompts de `meddroid_eval.py`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Notas |
|---|---|---|---|---|
| CaseBound (este modelo) | MedGemma-4B-it | GGUF Q4_K_M (2.49 GB) | HAI-DEF | Evaluado en 522 casos con formato valido del 99.8% |
| MedDroid-v9 | MedGemma-4B-it | LoRA / adaptador | investigación y no comercial (segun el autor) | Punto de partida; formato valido del 60.3% |
| MedGemma-4B-it | Google | no disponible en la informacion | HAI-DEF | Modelo base de Google; no se detallan resultados comparativos |
| MedGemma 2 26B | Google | no disponible en la informacion | HAI-DEF | Usado como profesor; mucho mayor (26B) y no comparable en coste de despliegue |

No se han publicado comparativas con otros modelos médicos abiertos en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente: solo investigacion, no apto para atencion al paciente.
- Diagnostico confirmado en primer lugar en solo el 29.5% de los casos; hay que leer todo el diferencial, no solo la primera línea.
- Sobreconfianza: la primera opción recibe un 54.5% de probabilidad media y acierta en el 29.5% de los casos; las verosimilitudes no son probabilidades.
- Es casi seguro que devuelva al menos un signo de alarma por caso, y estos son cortos y genéricos.
- Algunos argumentos en contra de un diagnóstico son médicamente erróneos.
- En 62 casos en los que el diagnóstico confirmado era peligroso, apareció en el top cinco el 45.2% de las veces (v9: 38.7%).
- Hay que verificar todos los códigos ICD-10; los costes de pruebas en rupias indias son aproximados y no revisados por un médico.
- Comprobado solo en inglés.
- Sin revisión clínica humana en ninguna etapa del entrenamiento.
- Licencia HAI-DEF de Google: obliga a aceptar los términos, las restricciones de uso de la sección 3.2 y la política de usos prohibidos; los pesos están modificados respecto al original.
- El adaptador y el modelo base incluyen contribuciones del autor externo MedDroid con uso limitado a investigación y no comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/braylin1511/casebound-meddroid-v9
- Modelo base: CryptoGod97/meddroid-v9 (referenciado en tags y model card)
- Adaptador de partida: CryptoGod97/meddroid-v9-lora (referenciado en la model card)
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Dataset MedCaseReasoning (MIT): referenciado en la model card, sin URL directa disponible
- ICD-10-CM 2025 (CDC/NCHS): referenciado en la model card, sin URL directa disponible
- Orphadata (Orphanet/INSERM): referenciado en la model card, sin URL directa disponible
- CUPCase (Apache-2.0): referenciado en la model card, sin URL directa disponible
- Notebook de repetición de la etapa CaseBound: referenciado en la model card, sin URL directa disponible
