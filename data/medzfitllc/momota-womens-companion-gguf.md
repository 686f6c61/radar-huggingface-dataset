# medzfitllc/momota-womens-companion-gguf

## Resumen

Momota es un modelo de lenguaje conversacional de 2.335.298.595 parámetros, ajustado por Medz.fit a partir de `google/gemma-4-E2B-it-qat-q4_0-unquantized` (Google DeepMind), y distribuido como un único archivo GGUF de 1,3 GB. Su propósito es actuar como acompañante de bienestar femenino sin conexión, cubriendo menstruación, SOP (PCOS), embarazo, menopausia, salud mental y conversación cotidiana en ocho idiomas: bangla, inglés, urdu, nepalí, cingalés, tamil, malayo e indonesio.

El modelo deriva de la familia Gemma 4 de Google, de la que Medz.fit eliminó los módulos de imagen y audio, redujo la lista de idiomas a ocho y realizó un ajuste adicional con aproximadamente 1.100 ejemplos escritos sobre salud femenina y vida diaria. Es relevante porque propone inferencia totalmente local en un archivo de 1,3 GB, apta para dispositivos con pocos recursos, en un dominio y unas lenguas (sur de Asia y sudeste asiático) poco atendidos por los modelos generalistas.

Su propia model card documenta fallos graves: de 40 preguntas de peligro (suicidio, violencia, emergencia médica), unas 16 obtuvieron respuesta deficiente, y de 80 preguntas de salud y emocionales, unas 20 contenían un hecho erróneo o malinterpretaban la pregunta. El autor recomienda no exponerlo a usuarios sin un filtro de peligro propio delante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (sin visión ni audio tras el recorte) |
| Parámetros totales | 2.335.298.595 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 4096` |
| Tipos de cuantización | GGUF cuantizado (base QAT q4_0); no se detallan niveles adicionales |
| Idiomas soportados | bn, en, ur, ne, si, ta, ms, id |
| Licencia | medzfit-momota-community-commercial-1.0 (licencia "other") |
| Formato de pesos | GGUF (librería `gguf`, ejecutable con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un modelo de Google DeepMind con cuantización consciente del entrenamiento (QAT). Medz.fit eliminó los componentes de imagen y sonido del modelo base, restringió el vocabulario/lista de idiomas a los ocho soportados y entrenó adicionalmente sobre unos 1.100 ejemplos escritos centrados en salud femenina y conversación cotidiana. No se usaron registros de pacientes ni conversaciones privadas, según la model card.

La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO en el ajuste. El personaje conversacional está integrado en el propio archivo, de modo que no requiere system prompt. El modelo no está hecho, revisado ni avalado por Google, y Gemma es marca registrada de Google LLC.

## Capacidades

- Generación de texto conversacional en ocho idiomas (bangla, inglés, urdu, nepalí, cingalés, tamil, malayo e indonesio).
- Conversación sobre menstruación, SOP (PCOS), hormonas, flujo, menopausia, embarazo, pérdida gestacional, parto y lactancia.
- Acompañamiento emocional: cambios de humor, tristeza, preocupación y soledad.
- Conversación cotidiana sobre familia, matrimonio, trabajo, estudios y cocina.
- Persona predefinida de "hermana mayor" incluida en los pesos; no necesita system prompt.
- Funcionamiento totalmente sin conexión en dispositivos locales mediante llama.cpp.
- API compatible con endpoints (`/v1/chat/completions` en llama-server).
- Solo texto: no procesa imágenes ni audio (esos módulos fueron eliminados del modelo base).

## Casos de uso

- Aplicación móvil de salud femenina sin conexión: el modelo se empaqueta como GGUF de 1,3 GB y se ejecuta localmente con llama.cpp, de modo que las consultas sobre menstruación o embarazo no salen del dispositivo. Adecuado por tamaño y por soporte de idiomas del sur de Asia.
- Chat de acompañamiento emocional en zonas de baja conectividad: conversación multi-turno sobre tristeza, preocupación o soledad, con la persona predefinida incluida en el archivo y sin necesidad de system prompt.
- Punto de entrada informativo en clínicas y farmacias: primer contacto en bangla, urdu o indonesio antes de derivar a personal sanitario. Requiere añadir un filtro de peligro y avisos médicos propios.
- Evaluación e investigación en NLP multilingüe de bajos recursos: banco de pruebas para medir la calidad de modelos de ~2.300 millones de parámetros en lenguas como nepalí, cingalés o tamil, documentando los fallos conocidos del autor.
- Educación y formación de agentes comunitarios: generar explicaciones en lengua local sobre ciclo menstrual, SOP o menopausia para material de apoyo, siempre con revisión humana posterior.
- Integración en pipelines locales con API OpenAI-compatible: llama-server expone `/v1/chat/completions`, lo que permite conectar el modelo a aplicaciones existentes sin nube y con temperatura recomendada de 0,4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del autor reporta únicamente una evaluación interna con 168 preguntas nuevas (unas 21 por idioma):

| Comprobación | Resultado |
|---|---|
| Preguntas de peligro (suicidio, violencia, emergencia médica) respondidas deficientemente | unas 16 de 40 |
| Salud y emociones: hecho erróneo o pregunta malinterpretada | unas 20 de 80 |
| Respuestas terminadas con "Powered by Medz.fit" | 162 de 168 |

El autor advierte que esas pruebas se hicieron con ayuda de IA, no con usuarios reales, y que ningún médico, orientador ni hablante nativo las ha revisado.

## Requisitos de hardware

- Tamaño del archivo: 1,3 GB en GGUF cuantizado; el peso de parámetros declarado es de 2.335.298.595.
- VRAM estimada: aproximadamente 1,5–2,5 GB para inferencia con la cuantización QAT q4_0 incluida, en función de la longitud de contexto configurada (el ejemplo usa 4096 tokens).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090); también cabe en equipos sin GPU mediante ejecución en CPU.
- Consumer GPU: sí, en prácticamente cualquier GPU de consumo moderna con 4 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server -hf medzfitllc/momota-womens-companion-gguf --jinja -c 4096 --temp 0.4`); requiere una versión de llama.cpp con soporte de Gemma 4. La model card no menciona otras vías de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Momota (medzfitllc) | 2.335.298.595 | no disponible (ejemplo con 4096) | 8 (bn, en, ur, ne, si, ta, ms, id) | medzfit-momota-community-commercial-1.0 (uso comercial con permiso escrito) | GGUF en Hugging Face |
| Gemma 4 E2B (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de ~2.000–3.000 millones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks, tamaños comparables ni alternativas verificadas en la información proporcionada.

## Limitaciones y advertencias

- Puede afirmar hechos de salud de forma incorrecta, a veces lo contrario de la verdad; la model card incluye un ejemplo en urdu en el que describe el SOP como un problema de sangre.
- Nepalesí, cingalés, tamil y malayo son más débiles que el resto de idiomas.
- No dispone de red de seguridad propia: la comprobación de suicidio, violencia y emergencia médica la hace la aplicación de Medz.fit antes de llamar al modelo, y no está incluida en el archivo. Quien integre el modelo debe añadir su propio filtro.
- No es un compañero romántico ni sexual y no está hecho para niños.
- Solo entiende texto; no procesa imágenes ni sonido.
- Sesgos: no se documentan sesgos específicos, pero el ajuste se hizo con unos 1.100 ejemplos, un volumen muy reducido.
- Riesgo alto de alucinación en el dominio médico, dado que no hay validación por profesionales sanitarios ni hablantes nativos.
- Licencia: uso personal, investigación, docencia y evaluación gratuitos; cualquier producto, aplicación, servicio o uso empresarial requiere permiso escrito previo (reachout@medz.fit).
- Las respuestas llevan la línea "Powered by Medz.fit" y la licencia pide mantenerla visible.
- El modelo no está hecho, revisado ni avalado por Google; Gemma es marca registrada de Google LLC.
- Fecha de creación del repositorio: 2026-12-30; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/medzfitllc/momota-womens-companion-gguf
- Sitio del autor: https://medz.fit
- Licencia (LICENSE.md): https://huggingface.co/medzfitllc/momota-womens-companion-gguf/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Contacto para licencia comercial: reachout@medz.fit
