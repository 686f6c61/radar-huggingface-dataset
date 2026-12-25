# Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF

## Resumen

AETHOS-Cerberus-9B-Vision-v3.3-GGUF es una versión cuantizada en GGUF del modelo multimodal AETHOS Cerberus 9B Vision v3.3, desarrollado por Luminia Privacy Labs (Luminia Productions). Está orientado a visión forense de píxeles y verificación empírica de ground truth: no es un captioner genérico, sino un modelo calibrado para leer capturas, PDFs, diagramas técnicos, mapas de entropía de esteganografía LSB, heatmaps ELA de manipulación de imagen y espectrogramas de señal RF.

El paquete se distribuye con pesos Q8_0 (9,79 GB) y un proyector de visión en F16 sin pérdida (0,92 GB, sin cuantización Q4), diseñado para caber en GPUs de 12–16 GB de VRAM con decodificación determinista (temperatura 0,0). Su propuesta diferencial es la "disciplina de cero bluff visual": declarar solo lo que es directamente legible en el fotograma, evitando fabricar texto borroso o cifras inexistentes.

La relevancia actual radica en su uso como auditor escéptico independiente: verifica afirmaciones de modelos mayores, señala defectos exactos con número de línea (base 1) en C11, Rust y Python, y rechaza hipótesis de seguridad especulativas con veredictos `FALSE POSITIVE` para reducir la fatiga de alertas. Es una de las pocas builds GGUF multiidioma (EN/NL/FR) con proyector F16 íntegro y prompt de uso verificable en llama-server.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como multimodal image-text-to-text; no se detalla si es transformer, MoE o híbrida) |
| Parámetros totales | 9.197.093.888 (≈9,2 B según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de referencia `-c 32768`) |
| Tipos de cuantización | Q8_0 para pesos; F16 para el proyector de visión (`mmproj`), sin Q4 en ningún componente |
| Idiomas soportados | inglés (en), neerlandés (nl), francés (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos `Q8_0` + `mmproj` F16) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna (no se especifica si es transformer denso, MoE, híbrida o SSM), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF, DPO o SFT posterior. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

Lo que sí se documenta explícitamente es la estrategia de precisión: la compañía manifiesta que todas sus releases se construyen en linaje de precisión completa ("0% Q4") y que este release mantiene el proyector de visión en F16 sin pérdida junto a pesos Q8_0. Se menciona además una metodología de evaluación determinista (`pass@1`, `temp=0.0`, verificación por compilador, SMT/Z3 y visión) y la existencia de un harness de evaluación propio (`aethos-eval-harness`). No se aportan más detalles sobre preentrenamiento, curriculum, filtrado de datos ni ajuste de instrucciones.

## Capacidades

- Generación de texto conversacional multi-turno orientada a dictámenes estructurados y verificaciones.
- Visión técnica y forense: lectura de capturas, PDFs, diagramas de arquitectura, salidas de terminal y gráficos densos.
- Micro-zoom foveado y diffing visual para detectar regresiones de UI, delta de píxeles y anomalías en trazas.
- Interpretación de artefactos forenses: heatmaps de Error Level Analysis (ELA), vistas de esteganografía LSB y bit-planes, mapas de entropía BinVis y espectrogramas de señal RF.
- Auditoría de código con localización exacta de defectos por línea (base 1) en C11, Rust y Python.
- Verificación con SMT/Z3 y rechazo de afirmaciones de seguridad débiles (`VERDICT: FALSE POSITIVE`).
- Auditoría de trazas de agentes autónomos multi-paso para detectar saltos lógicos o supuestos no verificados.
- Emisión de JSON estricto para esquemas de seguridad, sin fugas de etiquetas.
- Razonamiento matemático y criptográfico (derivaciones modulares, álgebra lineal cuántica según sus pruebas declaradas).
- Multilingüe: inglés, neerlandés y francés.
- Modo conversacional con plantilla Jinja (`--jinja`) y soporte de tool calling no documentado explícitamente (no disponible como capacidad verificada).
- Integración con Ollama, LM Studio y llama.cpp; endpoints compatibles.
- No se declaran capacidades de audio ni vídeo.

## Casos de uso

- Análisis forense de imágenes manipuladas: el modelo interpreta heatmaps ELA y vistas de bit-planes LSB para señalar regiones sospechosas y justificar el veredicto con lo visible en el fotograma, evitando afirmaciones especulativas.
- Auditoría de regresiones de UI en CI: se usan capturas antes/después y el modelo localiza micro-delss de píxeles, cambios de alineación o texto corrupto en capturas de pantalla, integrándose en pipelines de QA visual.
- Revisión de código crítico con citación de líneas: dado un fragmento de C11, Rust o Python, el modelo indica el defecto exacto con número de línea base 1, lo que facilita la corrección en revisiones de PR o en pipelines de seguridad.
- Verificación de trazas de agentes autónomos: antes de ejecutar una acción en producción, se pasa la traza multi-paso al modelo para detectar saltos lógicos, supuestos no confirmados o pasos que dependen de datos no verificados.
- Triaje de alertas de seguridad: el modelo filtra falsos positivos con veredicto explícito `VERDICT: FALSE POSITIVE`, reduciendo la carga de revisión manual y la fatiga de alertas en SOCs.
- Validación de esquemas JSON en flujos de seguridad: al emitir JSON estricto sin fugas de etiquetas, el modelo es apto para validar respuestas de otros modelos o APIs contra un esquema antes de pasar a producción.
- Análisis de espectrogramas y señales: interpretación de gráficos RF y de entropía para documentar anomalías en entornos de laboratorio con hardware aislado.
- Revisión de cálculos criptográficos y matemáticos: el modelo redacta derivaciones deterministas (temperatura 0,0) que pueden verificarse mecánicamente con un solver Z3 antes de aceptarlas como válidas.
- Dictámenes multilingües: emisión de informes estructurados en inglés, neerlandés o francés, útil para equipos de cumplimiento en la UE.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son evaluaciones internas deterministas (`pass@1`, `temp=0.0`) con verificación por compilador, SMT/Z3 y visión. No hay comparación con modelos de terceros en la model card.

| Dominio verificado | Resultado | Notas |
|---|---|---|
| Sondas de visión multimodal (`--mmproj-f16`) | 4/4 (100 %) | Cuadrante, color y ground truth visual exactos |
| Matemáticas criptográficas | 5/5 (100 %) | Derivaciones modulares y criptográficas exactas |
| Verificación Cripto Z3 / SMT | 3/3 (100 %) | Verificadas mecánicamente con solver Z3 |
| Esquema JSON de seguridad estricto | 3/3 (100 %) | Sin errores de esquema ni fugas de etiquetas |
| Álgebra lineal cuántica | 8/10 (80 %) | Razonamiento matricial y hamiltoniano exacto |
| Multilingüe y autoverificación (EN/NL/FR) | 4/4 (100 %) | Veredictos estructurados sin alucinaciones |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar comparables con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 GB para pesos Q8_0 (9,79 GB) más proyector F16 (0,92 GB), más KV cache según contexto. Con 32k de contexto y `-ctk q8_0 -ctv q8_0` y flash attention activado (`-fa on`), la huella debe presupuestarse en torno a 12–16 GB.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 4080 Super, RTX 3090, A100/H100 para despliegues multiusuario con más contexto o varios slots. La propia model card indica que encaja en GPUs de 12–16 GB.
- Consumer GPU: sí, cabe en GPUs de 12–16 GB con `-ngl 99` para descargar todas las capas a VRAM y KV cache cuantizado en Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y cualquier runtime compatible con GGUF. El ejemplo oficial es `llama-server -m aethos-cerberus-9b-v33-neuro-oracle-Q8_0.gguf --mmproj mmproj-cerberus-9b-v33-f16.gguf -ngl 99 -c 32768 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Recomendación de precisión: usar siempre el `mmproj` F16; no se distribuyen variantes Q4 del proyector.

## Comparativa con modelos similares

No se han publicado comparativas oficiales frente a modelos de terceros. Como referencias de la misma categoría (multimodales de ~9 B con cuantizaciones GGUF) se pueden citar los siguientes, aunque esta ficha no dispone de datos de rendimiento cruzado para contrastar:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| AETHOS Cerberus 9B Vision v3.3 GGUF | ~9,2 B | 32.768 tokens (según comando de referencia) | Apache-2.0 | GGUF público en HF; entorno de producción privado (PALAMEDES) | Solo evals internas deterministas (tabla anterior) |
| Alternativas multimodales de ~7–9 B en GGUF (p. ej. familias abiertas de visión de dicho rango) | ~7–9 B | no disponible | variables | públicas | no disponible en esta ficha |
| Modelos de verificación/forense de señal de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa queda pendiente porque no se han aportado resultados de terceros; cualquier cifra que se ofrezca fuera de la tabla de autoevaluación sería especulativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos ni auditorías de sesgo demográfico o cultural.
- Riesgo de alucinación: la model card enfatiza "cero bluff visual", pero en cualquier modelo generativo persiste riesgo al interpretar texto borroso o gráficos ambiguos; conviene verificar manualmente los datos numéricos extraídos.
- Limitaciones de contexto: la ventana documentada es de 32.768 tokens; no se declara contexto nativo superior en esta release GGUF (aunque se menciona un contexto nativo de 1M en servicios de terceros, no forma parte de esta build pública).
- Idioma: solo inglés, neerlandés y francés. No hay soporte documentado de castellano.
- Licencia: Apache-2.0 permite uso comercial, pero la model card aclara que los pesos son "open-weight Research Preview" para evaluación local, computación científica e ingeniería de seguridad autorizada; el motor de producción (`AETHOS - PALAMEDES`) y el pipeline de verificación multi-etapa son privados. Para uso comercial en producción conviene contactar con Luminia para aclarar términados y SLA.
- Uso ético: el modelo está orientado a forense y ciberseguridad autorizada; no hay controles de uso prohibido mencionados, por lo que el despliegue debería incorporar salvaguardas propias.
- Cuantización: no hay variantes Q4; los usuarios con menos de 12 GB deberán prescindir del contexto completo o reducir el KV cache.
- Fugas de etiquetas: se reporta 3/3 en JSON estricto sin fugas, pero no se aportan pruebas reproducibles fuera del harness interno.
- No se documenta el comportamiento de tool calling ni de agentes en producción; los casos de uso que requieren function calling deberían validarse antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Web corporativo: https://luminiaproductions.com
- Plataforma privada: https://platform.luminiaproductions.com
- Contacto comercial: https://luminiaproductions.com/contact/
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluación determinista: https://github.com/luminiaproductions-ai/aethos-eval-harness
