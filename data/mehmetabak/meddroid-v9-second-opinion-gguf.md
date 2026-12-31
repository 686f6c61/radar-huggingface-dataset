# mehmetabak/meddroid-v9-second-opinion-gguf

## Resumen

meddroid-v9-second-opinion-gguf es una cuantización GGUF de meddroid-v9, un modelo médico de 4B parámetros desarrollado por mehmetabak (a partir del trabajo de CryptoGod97) para el hackathon MedDroid-v9 Hackathon en su track principal de seguridad clínica. El modelo se presenta como un sistema de "segunda opinión" offline para personal clínico cualificado, diseñado para soportar decisiones diagnósticas diferenciales en entornos sin conectividad o con restricciones de privacidad.

Técnicamente deriva de Google MedGemma-4B-it (arquitectura Gemma-3, 3.880.263.168 parámetros), con ajuste fino LoRA sobre las capas de texto mientras la torre de visión permanece congelada. Se distribuye como un único archivo Q4_K_M de 2,32 GiB (2.489.902.656 bytes), pensado para ejecutarse en Ollama o llama.cpp con configuración de generación T=0,2, top_k=40 y top_p=0,95.

Su relevancia radica en el enfoque "safety-first": el entrenamiento se orienta a maximizar la recall de diagnósticos diferenciales, la abstención explícita ante incertidumbre (campos `supported: false`), la detección de redFlags clínicas y la generación de avisos de contraindicaciones, en lugar de optimizar únicamente por precisión agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-3 (transformer, capas de texto; torre de visión congelada) |
| Parametros totales | 3.880.263.168 (~4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | other: health-ai-developer-foundations (HAI-DEF) de Google + condiciones adicionales de MedDroid-v9 |
| Formato de pesos | GGUF (2.489.902.656 bytes, 2,319 GiB) |

## Arquitectura y entrenamiento

El modelo base es Google MedGemma-4B-it, sobre cuya arquitectura Gemma-3 se aplica un LoRA de rango r ajustado exclusivamente a las capas de texto, dejando congelada la torre de visión. Sobre esa base, el autor describe una receta V7 "Safety-First Champion" que combina: (1) un constructor de `MedCaseReasoning` con 1.200 pares verificados, cada uno con 4-5 diagnósticos diferenciales estrictamente distintos, todos ellos mapeados a códigos ICD-10-CM 2026 de CDC/CMS mediante `simple-icd-10-cm` y un mapa de sinónimos clínicos de 55 términos; (2) 48 viñetas clínicas de seguridad escritas por clínicos (144 pares, peso 1x); (3) un 25 % de anclaje de razonamiento clínico en texto libre (450 pares del split TRAIN) para preservar recall de enfermedades raras (Top-1/Top-3/Top-5); y (4) SFT de una única época en modo response-only con LR 3,5e-05 (~112 pasos).

El proceso de merge utiliza un LoRA Soup mediante QR+SVD de rango r, combinando 0,42 del modelo original con 0,58 del V7, con una retención espectral del 99,891 %. Los datos provienen únicamente del split `train` de `zou-lab/MedCaseReasoning` (MIT) más las viñetas originales del autor (MIT), con garantía declarada de cero filtración (`0/20` de solapamiento con `test_cases_20`), sin APIs de docentes externos y sin PHI de pacientes. La exposición de datos de seguridad está balanceada: 465 casos sin `wd`, 212 con `wd` incorrecto marcados `supported: false`, 173 con `wd` correcto marcados `supported: true`, 350 de Call-2 `p_qt` y `redFlags` basadas en umbrales críticos de laboratorio (128 casos emergentes), preservando `["none"]` en casos electivos rutinarios.

## Capacidades

- Generación de texto clínico en inglés, centrada en razonamiento diagnóstico diferencial de casos.
- Emisión estructurada de campos de soporte (`supported: true/false`) que permite advertir explícitamente cuando una hipótesis no está respaldada por la evidencia del caso.
- Detección de banderas rojas clínicas (`redFlags`) basadas en umbrales críticos de laboratorio, con `["none"]` explícito en casos de rutina.
- Identificación de contraindicaciones farmacológicas y pruebas que conviene evitar en viñetas de alta complejidad.
- Soporte de casos emergentes y de consulta urgente dentro de las categorías cubiertas por el dataset ICD-10-CM 2026.
- Formato conversacional (chat template de Gemma con token de parada `<end_of_turn>`), ejecutable en Ollama y llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- El modelo final se centra en texto: aunque derivado de MedGemma (que incluye torre de visión), la torre está congelada y no se documentan capacidades de visión en este paquete GGUF.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Segunda opinión diagnóstica offline en consultas rurales o sin conectividad: el modelo se carga en Ollama con el `Modelfile` incluido (T=0,2, top_k=40, top_p=0,95) y ofrece una lista de 4-5 diagnósticos diferenciales con códigos ICD-10-CM para que un clínico cualificado compare con su propia evaluación.
- Triage de urgencias y detección de redFlags: con 128 casos emergentes en el entrenamiento y umbrales de laboratorio documentados, el modelo marca signos de gravedad en la entrada del paciente y sugiere priorización.
- Apoyo a la decisión sobre farmacoterapia: los 48 casos clínicos de seguridad entrenan al modelo para señalar contraindicaciones de fármacos y pruebas inadecuadas en escenarios de alto riesgo.
- Revisión sistemática de expedientes en investigación clínica sin salida a la nube: al ser un GGUF de 2,3 GiB con licencia médica específica, es viable ejecutarlo en estaciones aisladas sin enviar datos a terceros.
- Segunda pasada sobre hipótesis clínicas de otros sistemas: el formato de salida con `supported: true/false` funciona como capa de verificación crítica cuando se integra con herramientas de documentación clínica existentes.
- Formación médica y simulación de casos: las 1.200 parejas y las 48 viñetas permiten construir sesiones formativas donde el residente compara su diferencial con el del modelo y con los códigos ICD-10 verificados.
- Generación de borradores de notas clínicas estructuradas en inglés con trazabilidad a ICD-10-CM 2026, siempre revisadas por personal sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el GGUF Q4_K_M: aproximadamente 3,0-3,5 GiB en inferencia pura, ya que el fichero pesa 2,32 GiB y debe añadirse overhead de contexto KV.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070/4090; también puede ejecutarse en CPU moderna con núcleos amplios mediante llama.cpp.
- GPU de datacenter: A100, H100 o L40S con margen amplio, aunque el tamaño del modelo no las justifica; la receta del autor se declara reproducible en T4 free-tier.
- Opciones de despliegue: Ollama (se incluye `Modelfile`), llama.cpp con el GGUF y endpoints compatibles con la librería `gguf`. No se documenta integración con vLLM ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuración recomendada T=0,2, top_k=40, top_p=0,95 y parada en `<end_of_turn>` sugiere un uso orientado a precisión sobre latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddroid-v9-second-opinion-gguf | ~4B (3.880.263.168) | no disponible | Segunda opinion clinica, seguridad y redFlags | HAI-DEF + condiciones MedDroid | GGUF en Hugging Face |
| google/medgemma-4b-it (base) | ~4B (familia Gemma-3) | no disponible en la info disponible | Modelo medico multimodal generalista (texto + vision) | HAI-DEF | Hugging Face (Google) |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | Modelo base del que deriva la cuantizacion | no disponible | Hugging Face |
| CryptoGod97/meddroid-v9-lora | no disponible | no disponible | Adaptador LoRA sobre MedGemma-4B-it | no disponible | Hugging Face |

La comparativa cuantitativa con benchmarks no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo es apoyo a la decisión para personal clínico cualificado y no un dispositivo médico ni un sistema de diagnóstico.
- Licencia HAI-DEF de Google: requiere aceptar los términos de Health AI Developer Foundations y puede imponer restricciones a usos concretos.
- Condiciones adicionales de MedDroid-v9: uso libre para investigación y no comercial; el uso comercial requiere permiso expreso (support@medicalandroid.com).
- Solo inglés: no se documenta soporte multilingüe, lo que limita su uso en España para pacientes hispanohablantes sin traducción previa.
- Riesgo de alucinación clínica intrínseco a un modelo de 4B; el autor mitiga con `supported: false` y salida ICD-10, pero el modelo puede generar diagnósticos plausibles no presentes en el caso.
- Entrenado únicamente sobre el split TRAIN de MedCaseReasoning y 48 viñetas propias; sesgos heredados del dataset y del modelo base MedGemma-4B-it, incluidos sesgos demográficos y de representación de patologías raras.
- Cobertura limitada de casos fuera de las categorías ICD-10-CM 2026 incluidas y de patologías no presentes en el dataset.
- La torre de visión está congelada y este paquete GGUF está orientado a texto: no debe asumirse capacidad multimodal real en producción.
- Longitud de contexto no confirmada en la documentación de este repositorio: no diseñar flujos que dependan de ventanas largas sin verificación previa.
- En un contexto clínico real, toda salida debe ser revisada por un profesional; no se debe usar como única fuente para decisiones terapéuticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehmetabak/meddroid-v9-second-opinion-gguf
- Modelo base: https://huggingface.co/CryptoGod97/meddroid-v9
- Adaptador LoRA: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base original: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Hackathon MedDroid-v9: https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Contacto comercial MedDroid: support@medicalandroid.com
