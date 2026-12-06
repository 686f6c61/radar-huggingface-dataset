# mradermacher/Fleming-R1-7B-GGUF

## Resumen

Fleming-R1-7B-GGUF es la versión cuantizada en formato GGUF del modelo Fleming-R1-7B, desarrollado originalmente por IQuestLab. Esta ficha describe específicamente la conversión publicada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de llama.cpp y Ollama. El modelo base es un transformer denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), orientado a tareas conversacionales y de razonamiento, con licencia Apache 2.0 y entrenado principalmente en inglés.

La relevancia de esta publicación radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), facilitando su despliegue en entornos locales sin GPU de datacenter. El repositorio incluye 12 variantes de cuantización estáticas, además de una versión con cuantización ponderada por imatrix disponible en un repositorio separado.

Cabe destacar que el modelo base pertenece a la familia R1, lo que sugiere una orientación hacia el razonamiento con cadenas de pensamiento (etiquetas think), aunque la model card proporcionada no detalla explícitamente el proceso de entrenamiento ni los datos utilizados. La información disponible sobre el modelo original es limitada en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Fleming-R1-7B en la información proporcionada. Por el nombre y el tamaño (7,6 mil millones de parámetros) se trata de un transformer denso de escala 7B, categoría estándar en la que se encuadran modelos como Mistral-7B, Qwen2.5-7B o Llama-3.1-8B. El sufijo "R1" sugiere una inspiración en el paradigma de razonamiento de DeepSeek-R1, con posible uso de etiquetas think para cadenas de pensamiento, aunque esto no se confirma en la documentación disponible.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o destilación. El modelo base está alojado en IQuestLab/Fleming-R1-7B (con una copia espejo en UbiquantAI/Fleming-R1-7B según el license_link). La cuantización fue realizada por mradermacher con quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que indica una conversión desde pesos Hugging Face a GGUF mediante las herramientas estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento con posible cadena de pensamiento (etiquetas think), inferido del nombre R1 pero no confirmado en la model card.
- Capacidad de razonamiento matemático y lógico, presumible por la nomenclatura de la familia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponibles.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integración con APIs compatibles con OpenAI.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en estaciones de trabajo con GPU de consumo gracias a las cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB), ofreciendo diálogo multi-turno en inglés sin dependencia de la nube.
- Prototipado de aplicaciones de razonamiento: útil para experimentar con cadenas de pensamiento y evaluar la calidad del razonamiento en tareas matemáticas o lógicas antes de escalar a modelos mayores.
- Generación de documentación técnica en inglés: el modelo puede redactar explicaciones y resúmenes técnicos, aprovechando su naturaleza conversacional.
- Educación y experimentación académica: investigadores pueden estudiar el comportamiento de modelos 7B cuantizados en entornos controlados, comparando la degradación de calidad entre Q2_K y Q8_0.
- Integración en pipelines de CI/CD para pruebas de modelos: la versión Q4_K_S (4,6 GB, marcada como "fast, recommended") permite ejecutar tests de regresión de prompts en runners con GPU modesta.
- Despliegue en dispositivos edge con llama.cpp u Ollama: la cuantización Q2_K (3,1 GB) permite ejecutar el modelo en hardware con 4-6 GB de VRAM o incluso en CPU con suficiente RAM.
- Chatbot de soporte interno en inglés: adecuado para entornos corporativos donde el idioma de trabajo sea el inglés y se requiera soberanía de datos (ejecución on-premise).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con overhead de contexto): aproximadamente el tamaño del archivo GGUF más 1-2 GB para la ventana de contexto y el runtime.
  - Q2_K (3,1 GB): ~4-5 GB de VRAM.
  - Q4_K_M (4,8 GB): ~6-7 GB de VRAM.
  - Q5_K_M (5,5 GB): ~7-8 GB de VRAM.
  - Q6_K (6,4 GB): ~8-9 GB de VRAM.
  - Q8_0 (8,2 GB): ~10-11 GB de VRAM.
  - f16 (15,3 GB): ~17-18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Para cuantizaciones bajas (Q2_K a Q4_K_M) basta con GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 12 GB o más; f16 requiere 24 GB (RTX 3090/4090) o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF limitado), TGI (si se convierte a otros formatos). El formato GGUF está optimizado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen fuertemente del hardware y la cuantización; como referencia general para 7B en Q4_K_M con RTX 4090 se suele observar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fleming-R1-7B-GGUF (este) | 7,6B | No disponible | Apache 2.0 | GGUF | Hugging Face (mradermacher) |
| Mistral-7B-Instruct (GGUF) | 7,2B | 32k (v0.3) | Apache 2.0 | GGUF | Amplia, múltiples cuantizadores |
| Qwen2.5-7B-Instruct (GGUF) | 7,6B | 128k | Apache 2.0 | GGUF | Amplia, oficial y comunidad |
| Llama-3.1-8B-Instruct (GGUF) | 8,0B | 128k | Llama 3.1 Community | GGUF | Amplia, oficial y comunidad |

La comparación directa de rendimiento no es posible sin benchmarks publicados. Fleming-R1-7B se posiciona en la misma categoría de tamaño que Mistral-7B, Qwen2.5-7B y Llama-3.1-8B, pero carece de la documentación y el ecosistema de estos modelos consolidados. Su principal ventaja es la licencia Apache 2.0 pura (sin restricciones adicionales como la Llama Community License) y la disponibilidad de cuantizaciones estáticas e imatrix.

## Limitaciones y advertencias

- Información muy limitada sobre el modelo base: no se documentan datos de entrenamiento, contexto, benchmarks ni proceso de alineación, lo que dificulta evaluar su calidad frente a alternativas.
- Idioma restringido al inglés: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas factuales y matemáticas complejas.
- Posible degradación significativa de calidad en cuantizaciones bajas (Q2_K, Q3_K_S): la propia model card marca Q3_K_M como "lower quality" y advierte que IQ-quants suelen ser preferibles a cuantizaciones no-IQ de tamaño similar.
- El modelo base parece tener pocas descargas (404 en esta versión GGUF, 1 like), lo que sugiere escasa validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base original en IQuestLab/Fleming-R1-7B y en el enlace de licencia referenciado (UbiquantAI/Fleming-R1-7B), ya que el license_link apunta a un repositorio distinto.
- No se confirma soporte de tool calling ni de agentes, por lo que no debería asumirse en producción sin validación previa.
- La fecha de actualización del repositorio (2026-12-06) es posterior a la de creación (2025-09-17), lo que podría indicar revisiones; conviene revisar el historial de commits.
- Para producción en castellano se recomienda evaluar alternativas con soporte multilingüe explícito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fleming-R1-7B-GGUF
- Modelo base (IQuestLab): https://huggingface.co/IQuestLab/Fleming-R1-7B
- Modelo base espejo (UbiquantAI): https://huggingface.co/UbiquantAI/Fleming-R1-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fleming-R1-7B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Fleming-R1-7B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización (mradermacher): https://huggingface.co/mradermacher/model_requests
- Licencia referenciada: https://huggingface.co/UbiquantAI/Fleming-R1-7B/blob/main/LICENSE
- Web de nethype GmbH: https://www.nethype.de/
