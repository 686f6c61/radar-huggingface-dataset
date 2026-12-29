# meetara-lab/meetara-medgemma-4b-it-gguf

## Resumen

meeTARA MedGemma 4B IT GGUF es un empaquetado cuantizado en formato GGUF del modelo multimodal google/medgemma-4b-it, orientado a inferencia local con llama.cpp. Lo publica meetara-lab (meeTARA Lab) y mantiene la arquitectura Gemma 3 sin cambios ni ajuste fino propio: el valor anadido esta en la distribucion en Q4_K_M junto con el proyector de vision correspondiente, lo que permite ejecutar un modelo medico de texto e imagen en hardware de consumo.

El modelo resuelve la necesidad de desplegar un sistema image-text-to-text de dominio biomedico fuera de la nube, con un artefacto ligero (repositorio de 3,3 GB) y sumas SHA-256 publicadas para verificar integridad. Su relevancia actual es practica: el modelo base MedGemma 4B IT de Google esta bajo licencia Health AI Developer Foundations y el empaquetado GGUF facilita pruebas de concepto, evaluacion y prototipado con llama-cli y llama-mtmd-cli.

Al tratarse de una cuantizacion Q4_K_M, la precision, la calibracion y el comportamiento de seguridad pueden diferir respecto a los pesos BF16/FP16 originales, por lo que el uso en contextos sensibles exige validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal; modelo base google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (aproximadamente 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (texto) + proyector de vision GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations Terms of Use (license: other) |
| Formato de pesos | GGUF para llama.cpp (meetara-medgemma-4b-it-Q4_K_M.gguf y meetara-vl-medgemma-4b-it.gguf) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-4b-it, perteneciente a la familia Gemma 3 y adaptado al dominio medico dentro de la iniciativa MedGemma de Google. El empaquetado de meeTARA no introduce fine-tuning ni cambios de arquitectura; se limita a convertir los pesos a GGUF en cuantizacion Q4_K_M y a ofrecer el proyector multimodal necesario para el procesamiento de imagenes con llama.cpp.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO, datos medicos empleados) no estan disponibles en la informacion proporcionada; el empaquetador remite al informe tecnico upstream MedGemma Technical Report (arXiv:2507.05201) para la provenance del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline image-text-to-text, con modo conversacional en llama-cli).
- Razonamiento sobre imagenes medicas y texto combinados mediante el proyector de vision (llama-mtmd-cli con --mmproj).
- Respuesta a prompts de descripcion e interpretacion de imagenes medicas, con enfasis del empaquetador en declarar incertidumbre.
- Inferencia local y sin conexion a traves de llama.cpp.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Otras capacidades (thinking mode, audio): no disponible.

## Casos de uso

- Prototipado local de asistencia al diagnostico por imagen: cargar el GGUF de texto y el proyector con llama-mtmd-cli para obtener descripciones de radiografias o fotografias clinicas en un entorno sin datos que salgan del equipo, lo que reduce el riesgo de privacidad.
- Evaluacion de modelos medicos en investigacion: el empaquetado Q4_K_M permite comparar la degradacion por cuantizacion frente a los pesos BF16/FP16 de google/medgemma-4b-it antes de contemplar despliegues mayores.
- Docencia y formacion clinica: generar descripciones estructuradas de casos imagen-texto en cuadernos o entornos controlados, siempre con revision por personal cualificado.
- Triaje asistido en entornos con recursos limitados: ejecutar el modelo en una GPU de consumo o portatil para preclasificar imagenes medicas y priorizar la revision humana.
- Generacion de borradores de informes a partir de imagen y notas: usar la modalidad image-text-to-text para producir texto inicial que luego valida un profesional.
- Integracion en pipelines de investigacion biomedica: automatizar el etiquetado descriptivo de grandes colecciones de imagenes medicas desidentificadas, verificando los checksums SHA-256 antes de cada ejecucion.
- Demostraciones y articulos tecnicos: el repositorio incluye checksums y provenance.json, lo que facilita reproducibilidad en publicaciones y auditorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3 GB para los pesos Q4_K_M de texto (~3,9B parametros) mas la memoria del proyector de vision y la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para uso comodo en cuantizacion Q4_K_M; los pesos completos del repositorio ocupan 3,3 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 8 GB o RTX 4090; tambien es viable en CPU via llama.cpp con -t para hilos.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli), y cualquier runtime compatible con GGUF que soporte la arquitectura Gemma 3 y el proyector multimodal; endpoints_compatible segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meeTARA MedGemma 4B IT GGUF | ~3,88B | No disponible | Health AI Developer Foundations | GGUF en Hugging Face (esta ficha) |
| google/medgemma-4b-it | ~4B | No disponible | Health AI Developer Foundations | Pesos originales BF16/FP16 en Hugging Face |
| meeTARA MedGemma 2 E4B IT GGUF | No disponible | No disponible | Health AI Developer Foundations | GGUF en Hugging Face (mismo autor) |
| meeTARA Gemma 4 E2B / E4B GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face (mismo autor) |

El modelo base de Google es la referencia directa y la comparativa de rendimiento entre ambos no esta publicada; las variantes meeTARA de menor tamano sirven como alternativas mas ligeras para pruebas en hardware restringido.

## Limitaciones y advertencias

- Modelo de investigacion y desarrollo: no sustituye el juicio clinico cualificado, el diagnostico, el manejo de pacientes ni software medico regulado.
- No utilizar las salidas para decisiones de diagnostico o tratamiento sin revision clinica independiente.
- La cuantizacion Q4_K_M puede alterar la precision, la calibracion, el comportamiento de seguridad y el estilo de salida respecto al modelo original; debe evaluarse por separado.
- El rendimiento de vision y texto puede variar segun modalidad, tipo de datos, prompt y poblacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el empaquetador recomienda prompts que exijan declarar incertidumbre.
- Idiomas: solo ingles, lo que limita su uso directo en castellano.
- Licencia Health AI Developer Foundations, no Apache-2.0: existen restricciones de uso y la redistribucion debe acompanar el aviso HAI-DEF; el empaquetado no reemplaza los terminos upstream.
- El proyector de vision no es un modelo de lenguaje autonomo y requiere un runtime llama.cpp reciente con soporte para Gemma 3 y proyectores multimodales.
- Deben respetarse los requisitos de privacidad medica, consentimiento y gobernanza de datos.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Informe tecnico MedGemma: https://arxiv.org/abs/2507.05201
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- meeTARA MedGemma 2 E4B IT GGUF: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA Gemma 4 E2B GGUF: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B GGUF: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
