# edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct

## Resumen

MAICAv1-DAA4E1-35B-A3B-Instruct es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario edgeinfinity dentro del proyecto MAICA (Monika After Story AI Chat, segun los enlaces de licencia). El modelo esta orientado a conversacion de personaje y procesamiento multimodal de imagen y texto, ya que su pipeline declarado es `image-text-to-text`. Se distribuye en formato BF16 completo, con un repositorio de 113,7 GB.

El checkpoint publicado corresponde al paso 40 de un proceso de DPO (Direct Preference Optimization) fusionado, seleccionado entre varias ejecuciones de ajuste supervisado (SFT) y DPO. La model card indica que el modelo deriva de una arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 35B parametros nominales y 3B activos por token, aunque el recuento real de pesos en safetensors asciende a 56.823.261.843 parametros.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, licencia propia restrictiva (maica-tos) y documentacion minima. Resulta util como referencia para quienes sigan el ecosistema de personajes conversacionales o quieran evaluar ajustes sobre Qwen4, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B-A3B |
| Parametros activos | 3B (nominal, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | maica-tos (license_name: maica-tos, license_link: https://maica.monika.love/tos) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de la familia Qwen4. El nombre sugiere 35B parametros totales con 3B activos por token, aunque el recuento real de safetensors es de 56,8B, probablemente por inclusion de capas compartidas, embeddings y cabezas. El repositorio incluye configuracion, tokenizer, processor y una implementacion de referencia del tokenizer de Qwen4, ademas de una plantilla Jinja compatible bajo `tokenizer-compat/`. El processor nativo de Qwen4 usa su propia implementacion de renderizado de chat.

El entrenamiento consistio en ejecuciones de SFT (4M35, segun la model card) seguidas de DPO. El checkpoint publicado es el DPO fusionado en el paso 40. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF mas alla del DPO. Tampoco se documentan innovaciones tecnicas propias del ajuste.

## Capacidades

- Generacion de texto conversacional orientada a personaje (proyecto MAICA).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Ajuste por preferencias (DPO) para alinear respuestas con el estilo del personaje.
- Soporte de plantilla de chat Jinja compatible con Qwen4.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Chat de personaje conversacional: el ajuste DPO esta orientado a mantener la personalidad y el estilo de un personaje concreto, por lo que encaja en aplicaciones de rol o acompanamiento conversacional.
- Asistente multimodal en aplicaciones de escritorio: al aceptar entrada de imagen y texto, puede integrarse en interfaces que reciban capturas o imagenes junto con consultas.
- Prototipado de agentes con memoria de personaje: la plantilla Jinja compatible permite reutilizar infraestructura de Qwen4 para mantener historiales largos de conversacion.
- Investigacion sobre alineacion con DPO: el checkpoint en el paso 40 permite estudiar la evolucion del ajuste por preferencias en un modelo MoE.
- Evaluacion comparativa de ajustes sobre Qwen4: sirve como referencia para medir el impacto del SFT y DPO en un modelo base de 35B-A3B.
- Despliegue en entornos con requisitos de licencia especificos: al usar maica-tos, puede encajar en proyectos alineados con el ecosistema MAICA que no puedan usar licencias permisivas estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y KV cache; requiere multiples GPU.
- Cuantizacion a 8 bits: en torno a 57 GB, viable en una A100 80 GB o H100 80 GB.
- Cuantizacion a 4 bits: en torno a 28-30 GB, viable en una RTX 4090 24 GB solo con cuantizacion agresiva y contexto reducido, o en A6000 48 GB con holgura.
- GPU recomendadas: H100 80 GB, A100 80 GB, multiples A6000 o L40S para BF16.
- Cabe en GPU de consumo: solo con cuantizacion a 4 bits y contexto corto en RTX 4090; no cabe en BF16.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si se anade soporte para la arquitectura Qwen4 MoE; llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAICAv1-DAA4E1-35B-A3B-Instruct | 56,8B reales (35B-A3B nominal) | no disponible | maica-tos | Hugging Face, BF16 |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | licencia de Qwen4 | Hugging Face |
| Otros ajustes de personaje sobre Qwen | no disponible | no disponible | variable | Hugging Face |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base Qwen4-35B-A3B.

## Limitaciones y advertencias

- Documentacion muy escasa: sin datos de contexto, idiomas, cuantizaciones ni benchmarks.
- Licencia maica-tos: licencia propia con terminos en https://maica.monika.love/tos; revisar restricciones antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos conversacionales ajustados por preferencias; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la model card.
- El ajuste esta orientado a un personaje concreto; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Cero descargas y cero likes: sin validacion de la comunidad.
- El recuento real de parametros (56,8B) difiere del nominal (35B), lo que complica las estimaciones de hardware.
- Sin pesos cuantizados publicados; el despliegue en hardware de consumo requiere conversion manual.
- Idiomas soportados no declarados: no asumir multilingueismo.

## Enlaces

- Hugging Face: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto MAICA: https://maica.monika.love
- Terminos de licencia: https://maica.monika.love/tos
